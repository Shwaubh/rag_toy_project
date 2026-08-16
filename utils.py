import math

def read_file(path: str) -> str:
    try:
        with open(path, 'r') as file:
            return file.read()
    except FileNotFoundError as fileNF:
        raise Exception("File Not Found")

    
def chunk_text_helper(text: str, data = None, s = 0) -> list[str]:
    if data is None:
        data = []
    if s > 3 or len(text) < 500 :
        data.append(text)
        return data
    splitters = [ "\n\n", "\n", ".", " " ]
    text = text.split(splitters[s])
    for t in text:
        if len(t) > 500:
            data.extend(chunk_text(t, data, s+1))
        else:
            data.append(t)
    
    return data

def chunk_text(text: str, data = None, s = 0) -> list[str]:
    data = chunk_text_helper(text, [], s)
    idx = len(data)-1
    while idx > 0:
        data[idx] = data[idx-1][:50] + data[idx]
        idx -= 1

def cosine_similarity(a, b):
    dot = sum(i * j for i, j in zip(a, b))
    magnitude_a = math.sqrt(sum(i * i for i in a))
    magnitude_b = math.sqrt(sum(i * i for i in b))
    
    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")
    
    return round(dot / (magnitude_a * magnitude_b), 2)