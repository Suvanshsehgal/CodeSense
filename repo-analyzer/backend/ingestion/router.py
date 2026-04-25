from backend.ingestion.zip_handler import extract_zip
from backend.ingestion.github_handler import clone_repo

def handle_input(input_type, input_value):
    if input_type == "ZIP Upload" and input_value:
        return extract_zip(input_value)

    elif input_type == "GitHub Link" and input_value:
        return clone_repo(input_value)

    return None