from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

refund_text   = "Customers can request a full refund within 30 days of purchase. To initiate a refund, contact support with your order number. Refunds are processed within 5-7 business days."
shipping_text = "Orders are shipped within 2 business days of placement. International delivery takes 7 to 14 business days. Customs fees are the responsibility of the customer."
support_text  = "Our support team is available Monday through Friday, 9am to 6pm IST. Contact us at support@example.com or via live chat. We respond within 24 hours."

whole_document = refund_text + " " + shipping_text + " " + support_text

whole_doc_vector = model.encode(whole_document)

query = "How long does a refund take to process?"
query_vector = model.encode(query)

score_whole_doc = util.cos_sim(query_vector, whole_doc_vector).item()

print(f"\nSimilarity (query vs whole document): {score_whole_doc:.4f}")

chunks = [refund_text, shipping_text, support_text]
chunk_labels = ["refund", "shipping", "support"]

chunk_vectors = model.encode(chunks)

scores = util.cos_sim(query_vector, chunk_vectors)[0]

for i, (label, score) in enumerate(zip(chunk_labels, scores)):
    marker = " ← RETRIEVED" if score == scores.max() else ""
    print(f"  Chunk [{label}]: similarity = {score:.4f}{marker}")