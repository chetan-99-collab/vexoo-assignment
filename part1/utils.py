import re

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def simple_tokenize(text):
    return text.lower().split()