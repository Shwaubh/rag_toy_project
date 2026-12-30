# Approach 1: hand-written rules
def is_spam_rules(text):
    return "free money" in text.lower() or "winner" in text.lower()

# Approach 2: learn from examples
spam = ["win free money now", "you are a winner claim prize"]
ham  = ["meeting at 3pm tomorrow", "lunch with the team today"]

def learn(examples):
    counts = {}
    for text in examples:
        for w in text.lower().split():
            counts[w] = counts.get(w, 0) + 1
    return counts

spam_words, ham_words = learn(spam), learn(ham)

def is_spam_learned(text):
    words = text.lower().split()
    spam_score = sum(spam_words.get(w, 0) for w in words)
    ham_score  = sum(ham_words.get(w, 0) for w in words)
    return spam_score > ham_score

print(is_spam_rules("claim your free prize"))
print(is_spam_learned("claim your free prize"))
print(is_spam_learned("meeting for lunch to get 1M Dollar"))