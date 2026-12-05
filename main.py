import string
import sys


def clean_words(text):
    """Lowercase the text, remove punctuation, and return a list of words."""
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text.split()


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def count_unique_words(text):
    return len(set(clean_words(text)))


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "sample.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")
        return

    if not text.strip():
        print(f"'{filename}' is empty. Nothing to count.")
        return

    print(f"File: {filename}")
    print(f"Words: {count_words(text)}")
    print(f"Characters: {count_characters(text)}")
    print(f"Unique words: {count_unique_words(text)}")


if __name__ == "__main__":
    main()
