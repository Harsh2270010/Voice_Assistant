from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


embed_model = SentenceTransformer('all-MiniLM-L6-v2')


class Retriever:
    def __init__(self, dim=384):
        self.index = faiss.IndexHNSWFlat(dim, 32)
        self.docs = []


def add(self, texts):
    vecs = embed_model.encode(texts, convert_to_numpy=True)
    self.index.add(vecs)
    self.docs.extend(texts)


def query(self, text, top_k=5):
    q = embed_model.encode([text], convert_to_numpy=True)
    D, I = self.index.search(q, top_k)
    return [self.docs[i] for i in I[0] if i != -1]




def fuse_with_template(query, contexts):
    if not contexts:
        return "I don't have enough info to answer that right now."
# simple fusion: first sentence from top context
    return f"Answer (short): {contexts[0][:200]}"