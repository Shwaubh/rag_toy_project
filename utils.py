import math

def read_file(path: str) -> str:
    try:
        with open(path, 'r') as file:
            return file.read()
    except FileNotFoundError as fileNF:
        raise Exception("File Not Found")

    
def chunk_text_helper(text: str, split_by = "\n\n") -> list[str]:
    splitters = ["\n\n", "\n", ".", " "]
    parts = text.split(split_by)
    
    result = []
    for part in parts:
        if len(part) <= 500 and part.strip() and split_by == '.':
            result.append( (part.strip() + '.', '.') )
        elif len(part) <= 500 and part.strip():
            result.append( ( part.strip(), split_by ) )
        elif len(part) > 500:
            next_split_index = splitters.index(split_by) + 1
            if next_split_index < len(splitters):
                next_split_by = splitters[next_split_index]
                result.extend(chunk_text_helper(part, next_split_by))
            else:
                result.append( (part.strip(), split_by) )
    return result


def chunk_text(text: str) -> list[str]:
    data = chunk_text_helper(text)
    
    result = []
    for idx, (chunk_text_val, boundary) in enumerate(data):
        if idx == 0:
            result.append(chunk_text_val)
        else:
            prev_chunk, prev_boundary = data[idx - 1]
            curr_chunk, curr_boundary = data[idx]
            if curr_boundary == "\n\n":
                # natural paragraph boundary — no overlap
                result.append(chunk_text_val)
            else:
                # forced split — apply overlap
                result.append(prev_chunk[-50:] + chunk_text_val)
    
    return result

def cosine_similarity(a, b):
    dot = sum(i * j for i, j in zip(a, b))
    magnitude_a = math.sqrt(sum(i * i for i in a))
    magnitude_b = math.sqrt(sum(i * i for i in b))
    
    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")
    
    return round(dot / (magnitude_a * magnitude_b), 2)