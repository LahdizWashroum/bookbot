import sys
from stats import count_words, count_char, sort_dict

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    
    return file_contents

if __name__=="__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    print("============ BOOKBOT ============")
    book_path = sys.argv[1]
    book = get_book_text(book_path)
    print("Analyzing book found at {}".format(book_path))
    print("----------- Word Count ----------")
    count = count_words(book)
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    char_count = count_char(book)
    sorted_dict = sort_dict(char_count)
    for item in sorted_dict:
        print(f"{item['char']}: {item['num']}")