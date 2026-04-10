from fuzzywuzzy import fuzz
from .config import TOP_K


class Retriever:
    def __init__(self, pyramid):
        self.pyramid = pyramid

    def score(self, query, text):
        return fuzz.partial_ratio(query.lower(), text.lower())

    def retrieve(self, query):
        results = []

        for item in self.pyramid:
            scores = {
                "raw": self.score(query, item["raw"]),
                "summary": self.score(query, item["summary"]),
                "category": self.score(query, item["category"]),
                "keywords": self.score(query, " ".join(item["keywords"]))
            }

            best_level = max(scores, key=scores.get)
            best_score = scores[best_level]

            results.append((best_score, item[best_level]))

        results.sort(reverse=True, key=lambda x: x[0])

        return results[:TOP_K]