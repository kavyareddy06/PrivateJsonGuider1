from typing import List, Dict
from joblib import load
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from config import INDEX_DIR, TOP_K, MAX_CONTEXT_CHARS
class Retriever:
    def __init__(self, index_path=None):
        self.index_path = index_path or f"{INDEX_DIR}/tfidf.index"
        obj = load(self.index_path)
        self.vectorizer = obj["vectorizer"]
        self.matrix = obj["matrix"]
        self.docs = obj["docs"]
    def search(self, query: str, k: int = TOP_K) -> List[Dict]:
        q = self.vectorizer.transform([query])
        sim = cosine_similarity(q, self.matrix).ravel()
        top_idx = np.argsort(sim)[::-1][:k]
        results = []
        for idx in top_idx:
            d = self.docs[idx]
            results.append({"score": float(sim[idx]), "content": d["content"], "source": d["source"], "type": d["type"]})
        return results
    def build_context(self, query: str, k: int = TOP_K) -> str:
        hits = self.search(query, k=k)
        buff, total = [], 0
        for h in hits:
            block = f"Source: {h['source']} | Type: {h['type']} | Score: {h['score']:.3f}\n{h['content']}\n"
            if total + len(block) > MAX_CONTEXT_CHARS:
                break
            buff.append(block)
            total += len(block)
        return "\n\n".join(buff)
