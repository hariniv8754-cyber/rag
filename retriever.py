from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:

    def __init__(self):
        self.chunks = []
        self.vectorizer = None
        self.matrix = None

    def load_documents(self):

        folder = Path("documents")

        for file_path in folder.iterdir():

            if file_path.suffix.lower() not in [".txt", ".md"]:
                continue

            text = file_path.read_text(
                encoding="utf-8",
                errors="ignore"
            )

            words = text.split()

            for start in range(0, len(words), 100):

                chunk = " ".join(words[start:start + 100])

                if chunk.strip():
                    self.chunks.append({
                        "source": file_path.name,
                        "text": chunk
                    })

        if not self.chunks:
            raise ValueError("No documents found.")

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        texts = [
            item["text"] for item in self.chunks
        ]

        self.matrix = self.vectorizer.fit_transform(texts)

    def retrieve(self, question, top_k=3):

        question_vector = self.vectorizer.transform(
            [question]
        )

        scores = cosine_similarity(
            question_vector,
            self.matrix
        ).flatten()

        indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in indices:

            if scores[index] > 0:
                results.append({
                    "source": self.chunks[index]["source"],
                    "text": self.chunks[index]["text"],
                    "score": float(scores[index])
                })

        return results