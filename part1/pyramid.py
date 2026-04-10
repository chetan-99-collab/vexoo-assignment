from .utils import simple_tokenize


class KnowledgePyramid:
    def __init__(self):
        self.pyramid = []

    def summarize(self, text):
        # Placeholder summary → first 2 sentences
        sentences = text.split(".")
        return ".".join(sentences[:2]).strip()

    def categorize(self, text):
        # Simple rule-based categorization
        text = text.lower()

        if "ai" in text or "machine learning" in text:
            return "AI"
        elif "finance" in text or "money" in text:
            return "Finance"
        elif "health" in text:
            return "Health"
        else:
            return "General"

    def extract_keywords(self, text):
        tokens = simple_tokenize(text)
        return list(set(tokens[:10]))  # mock keywords

    def build(self, chunks):
        for chunk in chunks:
            summary = self.summarize(chunk)
            category = self.categorize(chunk)
            keywords = self.extract_keywords(chunk)

            self.pyramid.append({
                "raw": chunk,
                "summary": summary,
                "category": category,
                "keywords": keywords
            })

        return self.pyramid