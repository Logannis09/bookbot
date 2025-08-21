from stats import (word_count,
    sort_dict,
    char_count)
import sys


def main():

    #Param check
    if len(sys.argv) !=2 :
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = f"{sys.argv[1]}"
    book = get_book_text(filepath)
    c_list = char_count(book)
    sorted_list = sort_dict(c_list)
    words = word_count(book)   
    print_report(filepath,words,sorted_list)
    
def get_book_text(filepath) :
    with open(filepath) as f :
            return f.read()

def print_report(filepath,words,sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for c in sorted_list :
        if not c["char"].isalpha():
            continue
        print(f"{c["char"]}: {c["num"]} ")
    print("============= END ===============")
main()