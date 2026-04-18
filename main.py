from dotenv import load_dotenv
load_dotenv()

from services.repo_loader import clone_repo, get_code_files, read_files
from services.chunking import chunk_documents
from services.embeddings import generate_embeddings, model
from services.retrieval import build_faiss_index, search_faiss
from util.prompt_builder import build_context, build_prompt
from services.llm import ask_llm

repo_url = "https://github.com/Thanishalva/travelease"

# Load repo
path = clone_repo(repo_url)
files = get_code_files(path)
docs = read_files(files)

# Chunking
chunks = chunk_documents(docs)

# Embeddings
data = generate_embeddings(chunks)

# FAISS
index = build_faiss_index(data)

# Query
query = "whats happening in international.php? what is this file for?"

# Retrieval
results = search_faiss(query, model, index, data, top_k=10)

# Build context
context = build_context(results)
print(context)
# Build prompt
prompt = build_prompt(query, context)
print(prompt)

# LLM answer
answer = ask_llm(prompt)

print("\nFINAL ANSWER:\n")
print(answer)