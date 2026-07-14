from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from FlagEmbedding import BGEM3FlagModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = BGEM3FlagModel("BAAI/bge-m3")


class EmbedRequest(BaseModel):
    texts: List[str]
    isDense: bool = True
    isColbert: bool = False
    isSparse: bool = False


@app.post("/embed")
def embed(req: EmbedRequest):
    embeddings = model.encode(
        req.texts,
        return_dense=req.isDense,
        return_colbert_vecs=req.isColbert,
        return_sparse=req.isSparse
    )

    result = {}

    if embeddings.get("dense_vecs") is not None:
        result["dense_vecs"] = embeddings["dense_vecs"].tolist()

    if embeddings.get("colbert_vecs") is not None:
        result["colbert_vecs"] = [
            vec.tolist() for vec in embeddings["colbert_vecs"]
        ]

    if embeddings.get("lexical_weights") is not None:
        result["lexical_weights"] = embeddings["lexical_weights"]

    return result
