import json
import os

from mongoengine import connect

from config import MONGO_URI, DB_NAME
from models import Author, Quote


connect(host=MONGO_URI, db=DB_NAME)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

AUTHORS_FILE = os.path.join(BASE_DIR, "authors.json")
QUOTES_FILE = os.path.join(BASE_DIR, "quotes.json")

def load_authors():
    with open(AUTHORS_FILE, "r", encoding="utf-8") as f:
        authors = json.load(f)

    for item in authors:

        existing_author = Author.objects(
            fullname=item["fullname"]
        ).first()

        if not existing_author:
            Author(
                fullname=item["fullname"],
                born_date=item["born_date"],
                born_location=item["born_location"],
                description=item["description"]
            ).save()

    print("Authors loaded")


def load_quotes():
    with open(QUOTES_FILE, "r", encoding="utf-8") as f:
        quotes = json.load(f)

    for item in quotes:

        author = Author.objects(
            fullname=item["author"]
        ).first()

        existing_quote = Quote.objects(
            quote=item["quote"]
        ).first()

        if author and not existing_quote:
            Quote(
                tags=item["tags"],
                quote=item["quote"],
                author=author
            ).save()

    print("Quotes loaded")