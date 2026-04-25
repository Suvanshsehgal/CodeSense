def build_prompt(query, documents, history=None):
    context = "\n\n".join(documents)

    history_text = ""
    if history:
        for msg in history[-5:]:  # last 5 messages
            role = "User" if msg["role"] == "user" else "Assistant"
            history_text += f"{role}: {msg['content']}\n"

    prompt = f"""
You are an AI code assistant.

Conversation History:
{history_text}

Code Context:
{context}

Current Question:
{query}

Answer clearly and helpfully.
"""

    return prompt