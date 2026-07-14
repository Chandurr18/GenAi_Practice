text = """
Machine learning is a field of AI that focuses on learning from data.

Deep learning is a subset of machine learning that uses neural networks.

Transformers are a type of model used in NLP tasks like translation and summarization.

RAG combines retrieval with generation to improve accuracy.
"""


def  slidingWindow(text, chunk_size = 20, overlap = 10):
    words = text.split(" ")
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i : i + chunk_size])
        chunks.append(chunk)

    return chunks


chunks = slidingWindow(text, chunk_size = 10, overlap = 2)

print(chunks)