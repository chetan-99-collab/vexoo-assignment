from .sliding_window import SlidingWindow
from .pyramid import KnowledgePyramid
from .retrieval import Retriever
from .utils import clean_text


class DocumentIngestion:
    def __init__(self):
        self.sliding_window = SlidingWindow()
        self.pyramid_builder = KnowledgePyramid()
        self.retriever = None

    def ingest(self, text):
        text = clean_text(text)

        # Step 1: Chunking
        chunks = self.sliding_window.create_windows(text)

        # Step 2: Build Pyramid
        pyramid = self.pyramid_builder.build(chunks)

        # Step 3: Initialize Retriever
        self.retriever = Retriever(pyramid)

    def query(self, query):
        if not self.retriever:
            return "No data ingested."

        results = self.retriever.retrieve(query)

        return "\n\n".join([res[1] for res in results])