"""
Model Engine: Corpus-Wide Vectorization & Machine Learning Ranking
Trains a global TF-IDF model across the entire corpus of live-authentic internships.
Computes true corpus Inverse Document Frequency (IDF) weights, pre-indexes document vectors,
and performs vectorized semantic similarity projection for candidate profiles.
"""

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Any, Optional
import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "dataset" / "internships.json"
MODEL_DIR = ROOT / "backend" / "app" / "models"
MODEL_PATH = MODEL_DIR / "recommender_model.joblib"


class RecommendationModelEngine:
    def __init__(self):
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.corpus_vectors: Optional[np.ndarray] = None
        self.internship_ids: List[int] = []
        self.id_to_index: Dict[int, int] = {}
        self.trained_at: Optional[str] = None
        self.corpus_size: int = 0
        self.vocab_size: int = 0
        self.top_features: List[str] = []

    def _build_doc_text(self, item: Dict[str, Any]) -> str:
        """
        Synthesizes a rich textual document representation for an internship posting.
        """
        title = item.get("title", "")
        company = item.get("company", "")
        sector = item.get("sector", "")
        location = item.get("location", "")
        description = item.get("description", "")
        skills = " ".join(item.get("skills", []))
        degrees = " ".join(item.get("eligible_degrees", []))
        branches = " ".join(item.get("eligible_branches", []))
        return f"{title} {company} {sector} {location} {skills} {description} {degrees} {branches}"

    def _build_student_text(self, student: Any) -> str:
        """
        Synthesizes the textual document representation for a student candidate.
        """
        degree = getattr(student, "degree", "")
        branch = getattr(student, "branch", "")
        skills = " ".join(getattr(student, "skills", []))
        interests = " ".join(getattr(student, "interests", []))
        loc = getattr(student, "preferred_location", "")
        return f"{degree} {branch} {skills} {interests} {loc}"

    def train(self, dataset_path: Optional[Path] = None, internships: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        """
        Trains the TF-IDF vectorizer across the entire internship corpus.
        Learns true Inverse Document Frequency (IDF) weights across all available roles.
        Accepts either an explicit in-memory list of internships or reads from dataset_path.
        """
        if internships is None:
            path = dataset_path or DATA_FILE
            if not path.exists():
                raise FileNotFoundError(f"Internship dataset not found at {path}")

            with path.open(encoding="utf-8") as f:
                internships = json.load(f)

        if not internships:
            raise ValueError("Dataset is empty. Cannot train recommendation model.")

        documents = [self._build_doc_text(x) for x in internships]
        self.internship_ids = [x["id"] for x in internships]
        self.id_to_index = {x["id"]: idx for idx, x in enumerate(internships)}
        self.corpus_size = len(internships)

        # Train global TF-IDF with unigrams + bigrams and sublinear term frequency
        self.vectorizer = TfidfVectorizer(
            max_features=2500,
            ngram_range=(1, 2),
            sublinear_tf=True,
            stop_words="english",
            norm="l2"
        )
        self.corpus_vectors = self.vectorizer.fit_transform(documents)
        self.vocab_size = len(self.vectorizer.vocabulary_)
        self.trained_at = datetime.now(timezone.utc).isoformat()

        # Extract top discriminative features by average TF-IDF weight
        feature_names = np.array(self.vectorizer.get_feature_names_out())
        avg_tfidf = np.asarray(self.corpus_vectors.mean(axis=0)).flatten()
        top_indices = avg_tfidf.argsort()[::-1][:20]
        self.top_features = feature_names[top_indices].tolist()

        # Save model artifact to disk
        MODEL_DIR.mkdir(parents=True, exist_ok=True)
        joblib.dump({
            "vectorizer": self.vectorizer,
            "corpus_vectors": self.corpus_vectors,
            "internship_ids": self.internship_ids,
            "id_to_index": self.id_to_index,
            "trained_at": self.trained_at,
            "corpus_size": self.corpus_size,
            "vocab_size": self.vocab_size,
            "top_features": self.top_features
        }, MODEL_PATH)

        return {
            "status": "success",
            "corpus_size": self.corpus_size,
            "vocabulary_size": self.vocab_size,
            "trained_at": self.trained_at,
            "top_features": self.top_features[:10]
        }

    def load_or_train(self) -> None:
        """
        Loads the pre-trained model artifact if available, or trains it immediately.
        """
        if MODEL_PATH.exists():
            try:
                data = joblib.load(MODEL_PATH)
                self.vectorizer = data["vectorizer"]
                self.corpus_vectors = data["corpus_vectors"]
                self.internship_ids = data["internship_ids"]
                self.id_to_index = data["id_to_index"]
                self.trained_at = data.get("trained_at")
                self.corpus_size = data.get("corpus_size", len(self.internship_ids))
                self.vocab_size = data.get("vocab_size", len(self.vectorizer.vocabulary_))
                self.top_features = data.get("top_features", [])
                return
            except Exception as e:
                print(f"Warning: Failed to load pre-trained model ({e}). Retraining...")

        self.train()

    def get_text_similarity(self, student: Any, internship_id: int) -> float:
        """
        Computes cosine similarity between the candidate's profile and the specified internship
        using pre-calculated corpus vectors in the global TF-IDF feature space.
        """
        if self.vectorizer is None or self.corpus_vectors is None:
            self.load_or_train()

        idx = self.id_to_index.get(internship_id)
        if idx is None or idx >= self.corpus_vectors.shape[0]:
            return 0.0

        student_text = self._build_student_text(student)
        try:
            student_vector = self.vectorizer.transform([student_text])
            sim = cosine_similarity(student_vector, self.corpus_vectors[idx:idx+1])[0][0]
            return float(np.clip(sim, 0.0, 1.0))
        except Exception:
            return 0.0

    def get_model_status(self) -> Dict[str, Any]:
        if self.vectorizer is None:
            self.load_or_train()
        return {
            "status": "trained",
            "model_type": "Corpus-Wide TF-IDF Vectorizer with Sublinear Scaling",
            "corpus_size": self.corpus_size,
            "vocabulary_size": self.vocab_size,
            "ngram_range": [1, 2],
            "norm": "L2",
            "trained_at": self.trained_at,
            "top_discriminative_features": self.top_features[:12]
        }


# Global singleton model engine instance
model_engine = RecommendationModelEngine()
