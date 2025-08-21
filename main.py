def get_book_text(filepath) :
    with open(filepath) as f :
            return f.read()

def count_words(book_text) :
    return len(book_text.split())
    

def main():
    book = get_book_text("books/frankenstein.txt")
    print(count_words(book))

if __name__ == "__main__":
    main()