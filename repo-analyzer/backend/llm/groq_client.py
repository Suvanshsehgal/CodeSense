import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class GroqClient:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self, prompt):
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert AI code assistant and repository analyst.

Your responses must be:
- Well-structured with clear markdown formatting
- Professional and comprehensive
- Easy to scan with proper headings and sections
- Include code examples when relevant
- Use bullet points and numbered lists appropriately

Always format your responses with:
## Main Headings for major sections
### Subheadings for subsections
- Bullet points for lists
**Bold** for emphasis
`code` for inline code
```language for code blocks

Keep explanations clear, concise, and well-organized.

IMPORTANT: Provide ONE complete answer and stop. Do not continue generating after completing your response.""",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=2048,
            stream=False,  # Explicitly disable streaming
            stop=None,  # Let the model decide when to stop naturally
        )

        # Extract and return only the message content as a clean string
        if response and response.choices and len(response.choices) > 0:
            content = response.choices[0].message.content
            
            # Ensure it's a string and properly formatted
            if content:
                # Return the content with real newlines (not escaped)
                return str(content).strip()
        
        return "Error: No response generated."