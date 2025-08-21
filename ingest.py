import os
from pathlib import Path
from typing import List, Dict
from joblib import dump
import fitz
from sklearn.feature_extraction.text import TfidfVectorizer
from config import KB_DIR, INDEX_DIR, PDF_CHUNK_SIZE, PDF_CHUNK_OVERLAP, JSON_RAW_CHUNK_SIZE
from json_tools import load_json_text, parse_json, to_jsonpath_lines
def chunk_text(text: str, size: int, overlap: int = 0) -> List[str]:
    chunks, n = [], len(text)
    i = 0
    while i < n:
        chunks.append(text[i:i+size])
        i += (size - overlap) if size > overlap else size
    return [c.strip() for c in chunks if c.strip()]
def pdf_to_chunks(path: str) -> List[Dict]:
    doc = fitz.open(path)
    chunks = []
    for page in doc:
        t = page.get_text("text")
        if not t.strip():
            continue
        for ch in chunk_text(t, PDF_CHUNK_SIZE, PDF_CHUNK_OVERLAP):
            chunks.append({"content": ch, "source": os.path.basename(path), "type": "pdf"})
    return chunks
def json_to_chunks(path: str) -> List[Dict]:
    raw = load_json_text(path)
    obj = parse_json(path)
    raw_chunks = [{"content": ch, "source": os.path.basename(path), "type": "json_raw"} for ch in chunk_text(raw, JSON_RAW_CHUNK_SIZE, 0)]
    lines = to_jsonpath_lines(obj)
    buff, acc, out = [], 0, []
    for line in lines:
        buff.append(line)
        acc += len(line) + 1
        if acc > 1000:
            out.append("\n".join(buff))
            buff, acc = [], 0
    if buff:
        out.append("\n".join(buff))
    path_chunks = [{"content": ch, "source": os.path.basename(path), "type": "json_pathlines"} for ch in out]
    return raw_chunks + path_chunks
def main():
    Path(INDEX_DIR).mkdir(parents=True, exist_ok=True)
    docs = []
    if not os.path.isdir(KB_DIR):
        print(f"KB directory not found: {KB_DIR}")
        return
    files = os.listdir(KB_DIR)
    pdfs = [f for f in files if f.lower().endswith(".pdf")]
    jsons = [f for f in files if f.lower().endswith(".json")]
    for f in pdfs:
        docs.extend(pdf_to_chunks(os.path.join(KB_DIR, f)))
    for f in jsons:
        docs.extend(json_to_chunks(os.path.join(KB_DIR, f)))
    if not docs:
        print("No docs to index")
        return
    corpus = [d["content"] for d in docs]
    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1,2), max_df=0.9, min_df=1, max_features=100000)
    X = vectorizer.fit_transform(corpus)
    dump({"vectorizer": vectorizer, "matrix": X, "docs": docs}, os.path.join(INDEX_DIR, "tfidf.index"))
    print(f"Index built with {len(docs)} chunks.")
if __name__=="__main__":
    main()
