from gitsource import GithubRepositoryDataReader, chunk_documents
from .config import CHUNK_SIZE, CHUNK_STEP

def load_documents():
    reader = GithubRepositoryDataReader(
        repo_owner="DataTalksClub",
        repo_name="llm-zoomcamp",
        commit_id="8c1834d",
        allowed_extensions={"md"},
        filename_filter=lambda path: "/lessons/" in path,
    )
    return [file.parse() for file in reader.read()]

def chunk_docs(documents):
    return chunk_documents(documents, size=CHUNK_SIZE, step=CHUNK_STEP)
