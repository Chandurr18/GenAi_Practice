from langchain_text_splitters import RecursiveCharacterTextSplitter


text = """
Machine learning is a field of AI that focuses on learning from data.

Deep learning is a subset of machine learning that uses neural networks.

Transformers are a type of model used in NLP tasks like translation and summarization.

RAG combines retrieval with generation to improve accuracy.
"""


splitter = RecursiveCharacterTextSplitter(
    chunk_size = 50,
    chunk_overlap = 2,
    separators=["\n\n", "\n", ".", " ", ""]
)

chunks = splitter.split_text(text)
print(chunks)