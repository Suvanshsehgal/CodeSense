import os
import git

def clone_repo(repo_url, base_path="data/repos/", token=None):
    os.makedirs(base_path, exist_ok=True)

    repo_name = repo_url.split("/")[-1].replace(".git", "")
    repo_path = os.path.join(base_path, repo_name)

    if not os.path.exists(repo_path):
        # If token is provided, inject it into the URL for private repos
        if token:
            # Convert https://github.com/user/repo to https://token@github.com/user/repo
            if repo_url.startswith("https://github.com/"):
                auth_url = repo_url.replace("https://", f"https://{token}@")
            else:
                auth_url = repo_url
            git.Repo.clone_from(auth_url, repo_path)
        else:
            git.Repo.clone_from(repo_url, repo_path)

    return repo_path