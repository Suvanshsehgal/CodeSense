import os
from backend.rag.pipeline import RAGPipeline


class ReadmeGenerator:
    def __init__(self):
        self.rag = RAGPipeline()

    def generate_readme(self, repo_path):
        """
        Generate a comprehensive README.md for the repository
        """
        repo_name = os.path.basename(repo_path)
        
        # Build a comprehensive prompt for README generation
        prompt = f"""Analyze this repository and generate a comprehensive, professional README.md file.

Repository: {repo_name}

Create a README with the following sections:

# Project Title
A clear, descriptive title

## Overview
Brief description of what this project does (2-3 sentences)

## Features
- List key features and capabilities
- Use bullet points
- Be specific and clear

## Architecture
Describe the project structure and main components

## Installation
Step-by-step installation instructions

## Usage
How to use the project with examples

## Technologies Used
List all major technologies, frameworks, and libraries

## Project Structure
```
Describe the folder/file organization
```

## Configuration
Any configuration needed (environment variables, config files)

## Contributing
Guidelines for contributing (if applicable)

## License
License information (if applicable)

Generate a complete, well-formatted README.md content. Use proper markdown formatting with headers, code blocks, and lists."""

        try:
            readme_content, _ = self.rag.ask(prompt)
            return readme_content
        except Exception as e:
            return f"Error generating README: {str(e)}"

    def save_readme(self, repo_path, content):
        """
        Save the generated README to the repository
        """
        readme_path = os.path.join(repo_path, "README.md")
        try:
            with open(readme_path, "w", encoding="utf-8") as f:
                f.write(content)
            return True, readme_path
        except Exception as e:
            return False, str(e)
