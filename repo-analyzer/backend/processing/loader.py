import os
from backend.processing.cleaner import clean_code
from backend.processing.chunker import chunk_text

VALID_EXTENSIONS = [".py", ".js", ".ts", ".java", ".cpp", ".html", ".css", ".md"]


def load_repo_files(repo_path):
    file_data = []

    for root, _, files in os.walk(repo_path):
        for file in files:
            if any(file.endswith(ext) for ext in VALID_EXTENSIONS):
                full_path = os.path.join(root, file)

                try:
                    with open(full_path, "r", encoding="utf-8") as f:
                        content = f.read()

                    file_data.append({
                        "path": full_path,
                        "content": content
                    })

                except:
                    continue

    return file_data


def process_repo(repo_path):
    raw_files = load_repo_files(repo_path)

    all_chunks = []

    for file in raw_files:
        cleaned = clean_code(file["content"])
        chunks = chunk_text(cleaned)

        for chunk in chunks:
            all_chunks.append({
                "file": file["path"],
                "chunk": chunk
            })

    return all_chunks