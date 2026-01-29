import nltk
from nltk.tokenize import sent_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")

def split_sentences(text):
    return sent_tokenize(text)
