import os
import shutil
from git import Repo

BASE_DIR= os.path.dirname(os.path.dirname(__file__))
REPO_DIR=os.path.join(BASE_DIR,"data","repos")


def clone_repo(repo_url: str, force: bool = False):
    """Clone a repo into data/repos/<repo_name>.

    Args:
        repo_url: Full GitHub (or any git) URL.
        force:    If True, delete any existing local copy and re-clone.
                  Defaults to False (skip clone if folder already exists).
    """
    if not os.path.exists(REPO_DIR):
        os.makedirs(REPO_DIR)

    repo_name = repo_url.split("/")[-1].replace(".git", "")
    repo_path = os.path.join(REPO_DIR, repo_name)

    if os.path.exists(repo_path):
        if not force:
            print(f"Repo already exists at {repo_path}. Skipping clone.")
            return repo_path
        try:
            shutil.rmtree(repo_path)
        except PermissionError:
            print(f"Permission denied when removing {repo_path}. Skipping clone.")
            return repo_path

    Repo.clone_from(repo_url, repo_path)
    return repo_path


IGNORE_FOLDERS=["node_modules",".git","dist","build","__pycache__",".next"]


ALLOWED_EXTENSIONS=[
    ".py",".js",".ts",".jsx", ".tsx",
    ".html", ".css", ".java",".php"
]



def get_code_files(repo_path : str):
    code_files=[]
    for root , dirs, files in os.walk(repo_path):
        dirs [:]=[d for d in dirs if d not in IGNORE_FOLDERS]

        for file in files :
            if any( file.endswith(ext) for ext in ALLOWED_EXTENSIONS):
                full_path=os.path.join(root,file)
                code_files.append(full_path)

    return code_files


def read_files(file_paths):
    documents=[]
    for path in file_paths:
        try:
            with open(path,"r",encoding="utf-8")as f:
                content=f.read()
            documents.append({
                "file_path":path,
                "content":content
            })
        except Exception:
            continue
    return documents

