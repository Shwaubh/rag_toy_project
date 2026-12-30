from utils import read_file, chunk_text
from embed import embed, top_k, prompt
from llm   import call_llm

file_paths = []

chunks = [
    {
        "text": "Enterprise refunds are subject to...",
        "embedding": [0.23, 0.87, 0.12, ...],
        "metadata": {
            "source": "refund_policy.txt",
            "chunk_index": 3
        }
    }
]

def create_vector_db():
    for f in file_paths:
        data = read_file(f)
        data_chunks = chunk_text(data)
        for chunk in data_chunks:
            vector = embed(chunk)
            chunks.append({
                "text": chunk,
                "embeddings": vector,
                "metadata": {
                    "source": f
                }
            })

def pipeline(query: str) -> str:
    top_k_chunks = top_k(query, chunks)
    new_prompt = prompt(query, top_k_chunks)
    return call_llm(new_prompt)

create_vector_db()