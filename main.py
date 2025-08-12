import sys
from stats import get_num_words
from stats import character_count
from stats import sort_chars_dict

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1] 
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    char_count = character_count(text)
    sorted_char = sort_chars_dict(char_count)
    print(f"""============ BOOKBOT ============
Analyzing book found at {book_path}... 
----------- Word Count ----------
Found {num_words} total words
--------- Character Count -------""")
    for char in sorted_char:
        print(f"{char["char"]}: {char["num"]}")
    print("============= END ===============")

   

def get_book_text(book):
    with open(book) as f:
        file_contents = f.read()
        return file_contents

main()