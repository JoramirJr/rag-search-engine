import json
import string

from nltk.stem import PorterStemmer

def load_movies() -> list[dict]:
    with open("data/movies.json", "r") as f:
        data = json.load(f)
    return data['movies']

def load_stopwords() -> list[dict]:
    with open("data/stopwords.txt", "r") as f:
        data = f.read().splitlines()
    return data

def tokenize(text: str) -> list[str]:
    return text.split(" ")

def remove_punctuation(text: str) -> str:
    return text.translate(str.maketrans('', '', string.punctuation))

def clean_text(text: str) -> list[str]:
    without_punctuation = remove_punctuation(text).lower()
    return tokenize(without_punctuation)

def has_matching_token(query_tokens: list[str], movie_tokens: list[str], stemmer: PorterStemmer) -> bool:
    for query_token in query_tokens:
        for movie_token in movie_tokens:
            if stemmer.stem(query_token) in stemmer.stem(movie_token):
                return True
    return False

def remove_stopwords(tokens: list[str], stopwords: list[str]) -> list[str]:
    return [token for token in tokens if token not in stopwords]