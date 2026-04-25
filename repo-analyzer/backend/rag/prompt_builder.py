def build_prompt(query, documents):
    context = "\n\n".join(documents)

    prompt = f"""
You are an AI code assistant.

Use the following code context to answer the question.

Context:
{context}

Question:
{query}

Answer clearly and explain like a tutor.
"""

    return prompt