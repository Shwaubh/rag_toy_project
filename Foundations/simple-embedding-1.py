from sentence_transformers import SentenceTransformer, util
import torch

model = SentenceTransformer("all-MiniLM-L6-v2")

docs = [
    "Refund policy: Customers can request a full refund within 30 days of purchase.",
    "Shipping: Orders ship within 2 business days. International delivery takes 7-14 days.",
    "Support hours: Our support team is available Monday to Friday, 9am to 6pm IST.",
]

doc_vectors = model.encode(docs)
question = input("Enter the query : ")

query_vector = model.encode(question)

scores = util.cos_sim(query_vector, doc_vectors)[0]
print(scores)
print(scores.argmax())
print(scores.argmax().item())
print("Best Doc : ", docs[scores.argmax().item()])

## top k ( k = 2)

print("### Top K Example ###")

k = 2
top_k = torch.topk(scores, k=k)[1]
for i in range(k):
    print(f"Top {i+1} doc :: ", docs[top_k[i].item()]) 



