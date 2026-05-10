from mongoengine import connect

from config import MONGO_URI, DB_NAME
from models import Author, Quote


connect(host=MONGO_URI, db=DB_NAME)


def search():

    while True:

        command = input(">>> ").strip()

        if command.lower() == "exit":
            print("Bye!")
            break

        try:
            cmd, value = command.split(":", 1)

        except ValueError:
            print("Wrong format")
            continue

        if cmd == "name":

            authors = Author.objects(
                fullname__icontains=value
            )

            for author in authors:

                quotes = Quote.objects(author=author)

                for quote in quotes:
                    print(quote.quote)

        elif cmd == "tag":

            quotes = Quote.objects(
                tags__icontains=value
            )

            for quote in quotes:
                print(quote.quote)

        elif cmd == "tags":

            tags = [tag.strip() for tag in value.split(",")]

            quotes = Quote.objects(
                tags__in=tags
            )

            for quote in quotes:
                print(quote.quote)

        else:
            print("Unknown command")