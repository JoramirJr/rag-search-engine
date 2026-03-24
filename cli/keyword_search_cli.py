#!/usr/bin/env python3

import argparse
import json

from lib.invertedIndex import InvertedIndex
from lib.utils import clean_text, has_matching_token, load_movies, load_stopwords, remove_stopwords
from nltk.stem import PorterStemmer

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    stemmer = PorterStemmer()

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            movies = load_movies()
            stopwords_list = load_stopwords()
            results = []
            query_tokens = remove_stopwords(clean_text(args.query), stopwords_list)
            for movie in movies:
                movie_tokens = remove_stopwords(clean_text(movie["title"]), stopwords_list)
                has_matching_t = has_matching_token(query_tokens, movie_tokens, stemmer)
                if has_matching_t:
                    results.append(movie)
                             
                if len(results) >= 5:
                    break
            print(f"Searching for: {args.query}")
            for i, result in enumerate(results):
                print(f"{i + 1}. {result['title']}")
            pass
        case "build":
            inverted_index = InvertedIndex()
            inverted_index.build()
            docs = inverted_index.get_documents("merida")
            print(f"First document for token 'merida' = {docs[0]}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()