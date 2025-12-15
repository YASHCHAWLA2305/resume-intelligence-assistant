from typing import List, Dict
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer


class ResumeEmbeddingIndex:
    """
    Handles embedding generation and semantic search
    over resume text chunks using FAISS.
    """

    def __init__(self):
        # Lightweight, fast model suitable for CPU & cloud
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.text_chunks: List[str] = []
        self.metadata: List[Dict] = []

    def build_index(self, chunks: List[str], metadata: List[Dict]) -> None:
        """
        Build FAISS index from text chunks.
        """

        if not chunks:
            raise ValueError("No text chunks provided for indexing.")

        if len(chunks) != len(metadata):
            raise ValueError("Chunks and metadata length mismatch.")

        embeddings = self.model.encode(
            chunks,
            show_progress_bar=True
        )
        embeddings = np.array(embeddings).astype("float32")

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)

        self.text_chunks = chunks
        self.metadata = metadata

    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Search the index for relevant resume chunks.
        """

        if self.index is None:
            raise RuntimeError("Index not built or loaded.")

        if not query.strip():
            return []

        top_k = min(top_k, len(self.text_chunks))

        query_embedding = self.model.encode(
            [query]
        ).astype("float32")

        _, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            results.append({
                "chunk": self.text_chunks[idx],
                "metadata": self.metadata[idx]
            })

        return results
