"""
Lightweight NLP similarity engine with safe fallback.

Behavior:
- If `sentence_transformers` is installed and can be loaded, we will try to use it.
  (This preserves the richer embeddings if you run the project on a machine that can host them.)
- If loading the transformer model fails (common on Windows+OneDrive), the engine falls back to a
  TF-IDF + TruncatedSVD pipeline which produces dense embeddings suitable for cosine similarity.
- The class exposes:
    - encode(sentences: List[str]) -> List[np.ndarray]
    - similarity(a: str | np.ndarray, b: str | np.ndarray) -> float
  so it can be used as a drop-in replacement for the previous engine.
- Optional: save/load vectorizer and SVD model with joblib for faster startup.
"""

from typing import List, Union, Optional
import os
import numpy as np

# Fallback ML libs (lightweight)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics.pairwise import cosine_similarity
import joblib

# Try to import sentence-transformers if available
TRANSFORMER_AVAILABLE = False
try:
    from sentence_transformers import SentenceTransformer
    TRANSFORMER_AVAILABLE = True
except Exception:
    TRANSFORMER_AVAILABLE = False


class NLPSimilarityEngine:
    def __init__(
        self,
        transformer_model_name: str = "all-MiniLM-L6-v2",
        use_transformer_when_available: bool = True,
        fallback_n_components: int = 128,
        persist_dir: Optional[str] = None,
    ):
        """
        Args:
            transformer_model_name: name of SBERT model (used only if available)
            use_transformer_when_available: whether to try the transformer first
            fallback_n_components: dimension of dense embeddings for SVD fallback
            persist_dir: optional directory to save/load TF-IDF & SVD (joblib)
        """
        self.transformer_model_name = transformer_model_name
        self.use_transformer_when_available = use_transformer_when_available
        self.fallback_n_components = fallback_n_components
        self.persist_dir = persist_dir
        self._backend = None  # "transformer" | "tfidf"
        self._transformer = None
        self._vectorizer = None
        self._svd = None

        # initialize chosen backend
        self._init_backend()

    def _init_backend(self):
        # Prefer transformer if available and desired
        if self.use_transformer_when_available and TRANSFORMER_AVAILABLE:
            try:
                # Try to instantiate transformer (may fail on Windows/OneDrive)
                self._transformer = SentenceTransformer(self.transformer_model_name)
                self._backend = "transformer"
                return
            except Exception as e:
                # Fallback to TF-IDF if model load fails
                print(f"[NLPSim] transformer load failed: {e!r}. Falling back to TF-IDF engine.")
                self._transformer = None

        # Initialize TF-IDF + SVD fallback
        if self.persist_dir:
            os.makedirs(self.persist_dir, exist_ok=True)
            vectorizer_path = os.path.join(self.persist_dir, "tfidf_vectorizer.joblib")
            svd_path = os.path.join(self.persist_dir, "tfidf_svd.joblib")
        else:
            vectorizer_path = svd_path = None

        if vectorizer_path and os.path.exists(vectorizer_path) and os.path.exists(svd_path):
            try:
                self._vectorizer = joblib.load(vectorizer_path)
                self._svd = joblib.load(svd_path)
                self._backend = "tfidf"
                print("[NLPSim] Loaded TF-IDF+SVD from cache.")
                return
            except Exception as e:
                print(f"[NLPSim] Failed to load persisted TF-IDF/SVD: {e!r}. Rebuilding.")

        self._vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            max_features=20000,
            stop_words="english",
        )
        self._svd = TruncatedSVD(n_components=self.fallback_n_components, random_state=42)
        self._backend = "tfidf"
        print("[NLPSim] Using TF-IDF + TruncatedSVD backend.")

    def encode(self, sentences: List[str]) -> List[np.ndarray]:
        """
        Encode a list of sentences into embeddings (ndarray vectors).
        Returns list of 1D numpy arrays.
        """
        if not sentences:
            return []

        # Transformer backend
        if self._backend == "transformer" and self._transformer is not None:
            # SentenceTransformer returns np.ndarray
            embeddings = self._transformer.encode(sentences, show_progress_bar=False)
            return [np.array(v, dtype=float) for v in embeddings]

        # TF-IDF + SVD backend
        # Fit or transform vectorizer & svd
        tfidf_matrix = self._vectorizer.fit_transform(sentences)
        dense = self._svd.fit_transform(tfidf_matrix)
        # Optionally persist
        if self.persist_dir:
            try:
                joblib.dump(self._vectorizer, os.path.join(self.persist_dir, "tfidf_vectorizer.joblib"))
                joblib.dump(self._svd, os.path.join(self.persist_dir, "tfidf_svd.joblib"))
            except Exception as e:
                print(f"[NLPSim] Warning: failed to persist models: {e!r}")

        # normalize vectors (L2) for cosine similarity to be stable
        norms = np.linalg.norm(dense, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        dense = dense / norms
        return [dense[i].astype(float) for i in range(dense.shape[0])]

    def similarity(self, a: Union[str, np.ndarray], b: Union[str, np.ndarray]) -> float:
        """
        Compute cosine similarity between strings or embeddings.
        If strings provided, they will be encoded with the engine.
        Returns a float in [-1, 1].
        """
        # Convert inputs to embeddings if needed
        if isinstance(a, str):
            a_vec = self.encode([a])[0]
        else:
            a_vec = np.asarray(a, dtype=float)

        if isinstance(b, str):
            b_vec = self.encode([b])[0]
        else:
            b_vec = np.asarray(b, dtype=float)

        # safe reshape
        a_vec = a_vec.reshape(1, -1)
        b_vec = b_vec.reshape(1, -1)

        sim = cosine_similarity(a_vec, b_vec)[0, 0]
        return float(sim)

    # Convenience: batch similarity matrix
    def pairwise_similarity_matrix(self, texts: List[str]) -> np.ndarray:
        """
        Return NxN cosine similarity matrix for given texts.
        """
        embeddings = np.vstack(self.encode(texts))
        return cosine_similarity(embeddings)


