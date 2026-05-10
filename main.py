from seed import load_authors, load_quotes
from search import search


if __name__ == "__main__":

    print("Loading data...")

    load_authors()
    load_quotes()

    print("Starting search CLI...")

    search()