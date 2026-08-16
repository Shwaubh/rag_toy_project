from sentence_transformers import SentenceTransformer
from utils import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


def embed(text: str) -> list[float]:
    return list(model.encode(text))

def top_k(query: str, chunks: str, k = 3) -> list[dict]:
    vector = embed(query)
    cos = [ ]
    for idx, chunk in enumerate(chunks):
        cos.append( (idx, cosine_similarity(chunk['embedding'], vector)) )
    cos.sort(key=lambda x : x[1])
    data = []
    for idx in cos[:k]:
        data.append(chunks[idx[0]])

    return data

def prompt(query: str, top_k_chunks: list) -> str:
    template = ['Answer the question based on the following context.']
    template.append('\n')
    template.append('Context:')
    for chunk in top_k_chunks:
        template.append(chunk['text'])
        template.append('\n')
    template.append('Answer:')
    return ''.join(template)

