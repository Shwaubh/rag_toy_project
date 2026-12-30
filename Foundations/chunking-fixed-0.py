from sentence_transformers import SentenceTransformer, util
from rag_docs.text import COMPLIANCE_DOC
from rag_utils.chunking import fixed_chunk


def demo_chunking():
    chunks = fixed_chunk(COMPLIANCE_DOC, chunk_size=100, overlap=20)

    for chunk in chunks:
        print("---")
        print(chunk)
        print("---")

def demo_retrieval():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    for chunk_size in [100, 200, 400, 800]:
        chunks = fixed_chunk(COMPLIANCE_DOC, chunk_size, chunk_size // 4)
        chunk_vectors = model.encode(chunks)

        queries = [
            "When must suspicious activity reports be filed?",
            "How often do employees need AML training?",
            "How long are records retained?",
        ]

        for query in queries:
            query_vector = model.encode(query)
            scores = util.cos_sim(query_vector, chunk_vectors)[0]
            
            best_idx = scores.argmax().item()
            best_score = scores.max().item()
            best_chunk = chunks[best_idx]

            print(chunk_size)
            print()
            print(query)
            print()
            print(best_score)
            print()
            print(best_chunk)
            print("----------------------------")

print(f"Document Length : {len(COMPLIANCE_DOC)}")
print("---")

demo_retrieval()

