import random
from collections import Counter, defaultdict

text = """the refund policy allows a refund within 30 days
the shipping policy allows delivery within 7 days
the support team is available on weekdays"""

words = text.split()
print(words)

next_words = defaultdict(Counter)

for current, nxt in zip(words, words[1:]):
    next_words[current][nxt] += 1

def predict(word):
    options = next_words[word]
    if not options:
        return None

    candidates = list(options.keys())
    weights = list(options.values())

    return random.choices(candidates, weights=weights)[0]

def generate(start, length=8):
    out = [start]
    for _ in range(length):
        nxt = predict(out[-1])
        if nxt is None:
            break
        out.append(nxt)

    return " ".join(out)

print(next_words["policy"])
print(next_words["days"])
print(generate("the"))
print(generate("the"))
print(generate("the"))
print(generate("the"))
print(generate("the"))