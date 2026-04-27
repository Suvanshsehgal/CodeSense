def build_prompt(query, documents, history=None):
    context = "\n\n".join(documents)

    history_text = ""
    if history:
        for msg in history[-5:]:  # last 5 messages
            role = "User" if msg["role"] == "user" else "Assistant"
            history_text += f"{role}: {msg['content']}\n"

    prompt = f"""You are an expert AI code assistant specializing in repository analysis and code explanation.

Your responses MUST be well-structured and formatted using markdown with:
- Clear headings (##) for main sections
- Subheadings (###) for subsections
- Bullet points for lists
- Code blocks with syntax highlighting for code snippets
- Bold text for emphasis on key concepts
- Numbered lists for sequential steps

FORMATTING GUIDELINES:
1. Start with a brief overview (2-3 sentences)
2. Use ## for main section headings
3. Use ### for subsections
4. Use bullet points (-) for features, components, or key points
5. Use numbered lists (1., 2., 3.) for steps or sequences
6. Wrap code in ```language blocks
7. Use **bold** for important terms
8. Keep paragraphs concise (2-4 sentences max)

IMPORTANT: Provide ONE complete, comprehensive answer to the question and then STOP. Do not repeat or continue generating.

Conversation History:
{history_text}

Code Context from Repository:
{context}

Current Question:
{query}

Provide a comprehensive, well-structured answer with proper markdown formatting. Answer the question completely and then stop."""

    return prompt