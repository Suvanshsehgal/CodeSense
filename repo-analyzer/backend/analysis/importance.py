"""
importance.py — AI-powered, context-aware line importance analysis.

Replaces the old static keyword-matching logic with a two-tier approach:
  1. Fast heuristic pass  (instant, no API call)
  2. Optional LLM pass   (deeper semantic understanding, cached per file)

Importance Levels
-----------------
CRITICAL  — Entry points, class/function definitions, decorators, exports
HIGH      — Control flow (if/for/while/try/with), key assignments, raises
MEDIUM    — Regular assignments, function calls, imports
LOW       — Comments, blank lines, closing braces, pass/continue/break
"""

from __future__ import annotations
import re
import hashlib
import json
import os
from typing import Literal

# --------------------------------------------------------------------------- #
# Types                                                                        #
# --------------------------------------------------------------------------- #

Level = Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]

LINE_META = dict  # {"line": str, "level": Level, "tokens": list[str]}

# --------------------------------------------------------------------------- #
# Heuristic Rules (zero-latency, no API)                                       #
# --------------------------------------------------------------------------- #

# Order matters — first match wins
_RULES: list[tuple[re.Pattern, Level]] = [
    # CRITICAL
    (re.compile(r"^\s*(async\s+)?def\s+\w+"),                  "CRITICAL"),
    (re.compile(r"^\s*class\s+\w+"),                           "CRITICAL"),
    (re.compile(r"^\s*@\w+"),                                   "CRITICAL"),  # decorator
    (re.compile(r"^\s*(export\s+)?(default\s+)?(function|class|const arrow)"), "CRITICAL"),
    (re.compile(r"^\s*module\.exports\s*="),                    "CRITICAL"),
    (re.compile(r"^\s*if\s+__name__\s*=="),                    "CRITICAL"),

    # HIGH
    (re.compile(r"^\s*(if|elif|else|for|while|try|except|finally|with)\b"), "HIGH"),
    (re.compile(r"^\s*raise\b"),                                "HIGH"),
    (re.compile(r"^\s*return\b"),                               "HIGH"),
    (re.compile(r"^\s*yield\b"),                                "HIGH"),
    (re.compile(r"^\s*await\b"),                                "HIGH"),
    (re.compile(r"^\s*(import|from)\s+\w+"),                   "HIGH"),
    (re.compile(r"^\s*\w+\s*=\s*.{10,}"),                      "HIGH"),   # meaty assignment

    # MEDIUM
    (re.compile(r"^\s*\w+\s*[+\-*/%&|^]?=\s*"),               "MEDIUM"),  # any assignment
    (re.compile(r"^\s*\w+\("),                                  "MEDIUM"),  # function call
    (re.compile(r"^\s*print\(|^\s*console\.log\("),            "MEDIUM"),
    (re.compile(r"^\s*assert\b"),                               "MEDIUM"),

    # LOW — comments / blank
    (re.compile(r"^\s*#"),                                      "LOW"),
    (re.compile(r"^\s*//"),                                     "LOW"),
    (re.compile(r"^\s*/\*"),                                    "LOW"),
    (re.compile(r"^\s*\*"),                                     "LOW"),
    (re.compile(r"^\s*$"),                                      "LOW"),
    (re.compile(r"^\s*(pass|break|continue)\s*$"),             "LOW"),
    (re.compile(r"^\s*[\}\]\)]\s*,?\s*$"),                     "LOW"),     # closing bracket
]


def _heuristic_level(line: str) -> Level:
    for pattern, level in _RULES:
        if pattern.search(line):
            return level
    return "LOW"


# --------------------------------------------------------------------------- #
# Token Extraction (for UI badges / tooltips)                                  #
# --------------------------------------------------------------------------- #

def _extract_tokens(line: str) -> list[str]:
    """Pull notable identifiers from a line for tooltip display."""
    tokens = re.findall(r"\b([A-Za-z_]\w{2,})\b", line)
    stop = {"def", "class", "return", "import", "from", "for", "while",
            "if", "else", "elif", "try", "except", "with", "None", "True",
            "False", "self", "cls", "pass", "break", "continue", "raise",
            "yield", "async", "await", "lambda", "and", "or", "not", "in",
            "is", "as", "print"}
    return [t for t in tokens if t not in stop][:4]


# --------------------------------------------------------------------------- #
# Public API                                                                   #
# --------------------------------------------------------------------------- #

def get_importance_lines(
    code: str,
    file_path: str = "",
    use_llm: bool = False,
    llm_cache_dir: str = ".importance_cache",
) -> list[LINE_META]:
    """
    Analyse every line and return a list of metadata dicts.

    Parameters
    ----------
    code         : Raw source code string.
    file_path    : Optional path — used to key the LLM cache.
    use_llm      : If True, attempt an LLM-powered second pass for MEDIUM lines.
    llm_cache_dir: Where to cache LLM results (avoids re-calling on same file).

    Returns
    -------
    List of dicts:
        {
            "line":    str,         # raw line text
            "level":   Level,       # CRITICAL / HIGH / MEDIUM / LOW
            "tokens":  list[str],   # notable identifiers (for tooltips)
            "lineno":  int,         # 1-based line number
        }
    """
    raw_lines = code.split("\n")
    result: list[LINE_META] = []

    for i, line in enumerate(raw_lines, start=1):
        level = _heuristic_level(line)
        result.append({
            "line":   line,
            "level":  level,
            "tokens": _extract_tokens(line),
            "lineno": i,
        })

    if use_llm:
        result = _llm_second_pass(result, code, file_path, llm_cache_dir)

    return result


# --------------------------------------------------------------------------- #
# Optional LLM Second-Pass (upgrades ambiguous MEDIUM lines)                   #
# --------------------------------------------------------------------------- #

def _llm_second_pass(
    lines: list[LINE_META],
    code: str,
    file_path: str,
    cache_dir: str,
) -> list[LINE_META]:
    """
    Ask the LLM to re-score lines the heuristic marked MEDIUM.
    Results are cached by (file_path, sha256(code)) so repeated
    calls on unchanged files are free.
    """
    try:
        from groq import Groq  # soft dependency — graceful fallback
    except ImportError:
        return lines

    # ---- cache lookup -------------------------------------------------------
    cache_key = hashlib.sha256((file_path + code).encode()).hexdigest()[:16]
    os.makedirs(cache_dir, exist_ok=True)
    cache_file = os.path.join(cache_dir, f"{cache_key}.json")

    if os.path.exists(cache_file):
        with open(cache_file) as f:
            overrides: dict[int, Level] = json.load(f)
    else:
        medium_lines = [
            f"{m['lineno']}: {m['line']}"
            for m in lines
            if m["level"] == "MEDIUM"
        ]
        if not medium_lines:
            return lines

        prompt = (
            "You are a senior code reviewer. "
            "Classify each numbered line as CRITICAL, HIGH, MEDIUM, or LOW importance.\n"
            "CRITICAL = function/class defs, key architectural decisions\n"
            "HIGH     = control flow, error handling, critical assignments\n"
            "MEDIUM   = ordinary assignments, calls\n"
            "LOW      = comments, blank, trivial\n\n"
            "Return ONLY valid JSON: {\"<lineno>\": \"<LEVEL>\", ...}\n\n"
            "Lines to classify:\n"
            + "\n".join(medium_lines[:80])   # cap to avoid token overflow
        )

        try:
            client = Groq(api_key=os.environ.get("GROQ_API_KEY", ""))
            resp = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                max_tokens=512,
            )
            raw = resp.choices[0].message.content.strip()
            # strip markdown fences if present
            raw = re.sub(r"```json|```", "", raw).strip()
            overrides = {int(k): v for k, v in json.loads(raw).items()}
            with open(cache_file, "w") as f:
                json.dump(overrides, f)
        except Exception:
            return lines   # graceful fallback

    for meta in lines:
        if meta["lineno"] in overrides:
            lvl = overrides[meta["lineno"]]
            if lvl in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
                meta["level"] = lvl

    return lines


# --------------------------------------------------------------------------- #
# Statistics helper (used by Insights Panel)                                   #
# --------------------------------------------------------------------------- #

def get_importance_stats(lines: list[LINE_META]) -> dict:
    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for m in lines:
        counts[m["level"]] += 1
    total = len(lines) or 1
    return {
        "counts": counts,
        "pct": {k: round(v / total * 100, 1) for k, v in counts.items()},
        "total": len(lines),
    }