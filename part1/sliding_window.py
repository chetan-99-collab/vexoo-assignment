from typing import List
from .config import CHUNK_SIZE, OVERLAP


class SlidingWindow:
    def __init__(self, chunk_size=CHUNK_SIZE, overlap=OVERLAP):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def create_windows(self, text: str) -> List[str]:
        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = start + self.chunk_size
            chunk = text[start:end]
            chunks.append(chunk)

            start += self.chunk_size - self.overlap

        return chunks