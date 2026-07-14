from FlagEmbedding import BGEM3FlagModel

model = BGEM3FlagModel('BAAI/bge-m3')

sentences = ["What is AI?", "Artificial intelligence is the simulation of human intelligence"]


embeddings = model.encode(sentences, return_dense = False, return_colbert_vecs= True, return_sparse=False)

print("Embeddings ",len(embeddings), embeddings)