from backend.ingestion.zip_handler import extract_zip
from backend.ingestion.github_handler import clone_repo

def handle_input(input_type, input_data):
    if not input_data:
        return None
        
    if input_type == "ZIP Upload":
        if input_data.get("file"):
            return extract_zip(input_data["file"])

    elif input_type == "GitHub Link":
        if input_data.get("url"):
            token = input_data.get("token") if input_data.get("is_private") else None
            return clone_repo(input_data["url"], token=token)

    return None