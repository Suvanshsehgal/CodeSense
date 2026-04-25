import zipfile
import os

def extract_zip(uploaded_file, extract_to="data/repos/"):
    os.makedirs(extract_to, exist_ok=True)

    zip_path = os.path.join(extract_to, uploaded_file.name)

    # Save uploaded file
    with open(zip_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    extract_folder = zip_path.replace(".zip", "")

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_folder)

    return extract_folder