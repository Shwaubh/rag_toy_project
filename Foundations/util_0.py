def top_doc(scores, docs):
    return docs[scores.index(max(scores))]

