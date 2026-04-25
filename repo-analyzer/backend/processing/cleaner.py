def clean_code(text):
    # Basic cleaning (can upgrade later)
    text = text.strip()

    # Remove excessive empty lines
    lines = [line for line in text.split("\n") if line.strip() != ""]
    
    return "\n".join(lines)