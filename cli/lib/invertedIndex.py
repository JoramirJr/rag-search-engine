from typing import Dict, List, Set
from pathlib import Path
from cli.lib.utils import load_movies, tokenize

import pickle

BASE_DIR = Path(__file__).resolve().parent

CACHE_DIR = BASE_DIR / "../../cache"

class InvertedIndex:
    index: dict[str, Set]
    docmap: dict[int, dict]

    def __add_document(self, doc_id: int, text: str) -> None:
        tokens = tokenize(text)
        for t in tokens:
            self.index.setdefault(t, []).add(doc_id) 

    def get_documents(self, term: str) -> Set[int]:
        return sorted(self.index[term.lower()])

    def build(self) -> None:
        movies = load_movies()

        for m in movies: 
           self.__add_document(self, m.id, f"{m['title']} {m['description']}")
           self.docmap.setdefault(m.id, m)
        
    def save(self) -> None:
        Path(CACHE_DIR).mkdir(parents=True, exist_ok=True)

        with open("f{CACHE_DIR}/index.pkl", "wb") as file:
            pickle.dump(self.index, file)

        with open("f{CACHE_DIR}/docmap.pkl", "wb") as file:
            pickle.dump(self.docmap, file)
