from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
docs = [    "Support hours: Our support team is available Monday to Friday, 9am to 6pm IST.", ]
doc_vectors = model.encode(docs)
print(doc_vectors)
print(doc_vectors.shape)
