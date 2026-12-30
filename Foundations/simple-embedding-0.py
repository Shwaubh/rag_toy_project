import math

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    return dot / (norm_a * norm_b)

# Axis 1 = "about money/returns", Axis 2 = "about people/time"
refund  = [0.9, 0.1]
support = [0.1, 0.9]
query   = [0.1, 0.8]   # "when is your team available?"

print("query vs refund :", cosine(query, refund))
print("query vs support:", cosine(query, support))
