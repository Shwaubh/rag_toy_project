import re

docs = [
    "Refund policy: Customers can request a full refund within 30 days of purchase.",
    "Shipping: Orders ship within 2 business days. International delivery takes 7-14 days.",
    "Support hours: Our support team is available Monday to Friday, 9am to 6pm IST.",
]

def words(text):
    return set( re.findall( r"[a-z0-9]+", text.lower() ) )

question = input("Enter the query : ")

scores = [ ( len(words(question) & words(d) ), d ) for d in docs ]
best_doc = max(scores)[1]

prompt = f"""
    Answer using ONLY the below context

    Context : {best_doc}

    Question : {question}
"""

print(prompt)