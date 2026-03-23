"""
ChromaDB retriever for UC policy documents.
Uses local sentence-transformers embeddings (no API key required).
"""
import chromadb
import os
from typing import List, Dict, Any
from langchain_huggingface import HuggingFaceEmbeddings


# Singleton embeddings model — loaded once, reused across calls
_embeddings_model = None


def get_embeddings():
    global _embeddings_model
    if _embeddings_model is None:
        model_name = os.getenv("EMBED_MODEL", "all-MiniLM-L6-v2")
        _embeddings_model = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )
    return _embeddings_model


class PolicyRetriever:
    def __init__(self, collection_name: str = "uc_policies", persist_dir: str = "./chroma_db"):
        """Initialize ChromaDB client with local sentence-transformer embeddings."""
        self.persist_dir = persist_dir
        self.collection_name = collection_name
        self.client = chromadb.PersistentClient(path=persist_dir)

    def get_or_create_collection(self):
        """Get or create the collection."""
        try:
            return self.client.get_collection(name=self.collection_name)
        except Exception:
            return self.client.create_collection(
                name=self.collection_name,
                metadata={"hnsw:space": "cosine"},
            )

    def add_documents(self, documents: List[Dict[str, Any]]) -> None:
        """
        Add documents to ChromaDB.

        Args:
            documents: List of dicts with keys: text, doc_name, section, policy_area
        """
        collection = self.get_or_create_collection()
        embeddings = get_embeddings()

        for i, doc in enumerate(documents):
            embedding = embeddings.embed_query(doc["text"])
            doc_id = f"{doc.get('doc_name', 'unknown')}_{i}"

            collection.add(
                ids=[doc_id],
                documents=[doc["text"]],
                metadatas=[{
                    "doc_name": doc.get("doc_name", "unknown"),
                    "section": doc.get("section", "unknown"),
                    "policy_area": doc.get("policy_area", "general"),
                }],
                embeddings=[embedding],
            )

    def search(self, query: str, k: int = 4) -> List[Dict[str, Any]]:
        """
        Search ChromaDB for relevant policy documents.

        Returns:
            List of dicts with keys: snippet, doc_name, section, policy_area
        """
        collection = self.get_or_create_collection()

        if collection.count() == 0:
            return []

        embeddings = get_embeddings()
        query_embedding = embeddings.embed_query(query)

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(k, collection.count()),
            include=["documents", "metadatas", "distances"],
        )

        formatted = []
        if results and results["documents"] and results["documents"][0]:
            for doc, metadata, distance in zip(
                results["documents"][0],
                results["metadatas"][0],
                results["distances"][0],
            ):
                formatted.append({
                    "snippet": doc,
                    "doc_name": metadata.get("doc_name", "unknown"),
                    "section": metadata.get("section", "unknown"),
                    "policy_area": metadata.get("policy_area", "general"),
                })

        return formatted

    def get_policy_summary(self, policy_area: str) -> str:
        """Return a brief summary of what's covered in a policy area."""
        summaries = {
            "FERPA": "FERPA (Family Educational Rights and Privacy Act) protects the privacy of student education records. It regulates how educational institutions handle student data, covers de-identification requirements, and governs access to records by third parties.",
            "HIPAA": "HIPAA (Health Insurance Portability and Accountability Act) protects personal health information. It covers de-identification standards for health data, PHI handling requirements, and restrictions on using health data in AI systems without proper safeguards.",
            "UC-internal": "UC's internal policies cover acceptable use of AI tools like BearcatGPT, guidelines for faculty and student usage, restrictions on certain data types, and requirements for responsible AI use in teaching and research.",
            "federal-research": "Federal research policies (NSF, NIH) cover AI usage in research projects, grant proposal guidelines, intellectual property considerations, and compliance requirements for federally-funded AI research.",
            "general": "General policy guidance covering responsible AI usage, ethical considerations, and UC's commitment to supporting AI literacy and governance.",
        }
        return summaries.get(policy_area, "No information available for this policy area.")
