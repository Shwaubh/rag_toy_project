import math

def cosine_similarity(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must have the same dimensions")

    dot_product = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(x * x for x in b))

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")

    return dot_product / (magnitude_a * magnitude_b)


query = [0.1, 0.8]
support = [0.1, 0.9]
refund = [0.9, 0.1]

print("Query vs Support:", cosine_similarity(query, support))
print("Query vs Refund:", cosine_similarity(query, refund))