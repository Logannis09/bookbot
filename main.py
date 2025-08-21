from stats import word_count,char_count
import sys

def get_book_text(filepath) :
    with open(filepath) as f :
            return f.read()

def main():
    book = get_book_text()
    print(char_count(book))

if __name__ == "__main__":
    main()