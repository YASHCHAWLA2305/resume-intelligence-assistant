import os
import pickle

from resume_manager import ingest_resumes
from chunker import chunk_text
from embeddings import ResumeEmbeddingIndex


# -------------------------
# Paths (cloud-safe)
# -------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
UPLOAD_DIR = os.path.join(DATA_DIR, "uploads")
INDEX_PATH = os.path.join(DATA_DIR, "index.pkl")

RESUME_FILE = os.path.join(UPLOAD_DIR, "resume.pdf")


def main():
    print("📄 Loading resume...")

    if not os.path.exists(RESUME_FILE):
        raise FileNotFoundError(
            f"Resume file not found at: {RESUME_FILE}"
        )

    files = [RESUME_FILE]
    resumes = ingest_resumes(files)

    all_chunks = []
    all_metadata = []

    print("✂️ Chunking resume...")
    for r in resumes:
        chunks = chunk_text(r["resume_text"])
        for chunk in chunks:
            all_chunks.append(chunk)
            all_metadata.append({
                "candidate_name": r["candidate_name"],
                "candidate_id": r["candidate_id"]
            })

    print("🧠 Building embedding index (this may take a minute)...")
    index = ResumeEmbeddingIndex()
    index.build_index(all_chunks, all_metadata)

    print("💾 Saving index to disk...")
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(INDEX_PATH, "wb") as f:
        pickle.dump(index, f)

    print("✅ Index built and saved successfully.")
    print(f"📦 Index location: {INDEX_PATH}")


if __name__ == "__main__":
    main()
