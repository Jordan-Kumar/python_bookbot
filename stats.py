def get_num_words(text):
    words = text.split()
    num_words = len(words)
    return num_words

def character_count(text):
    lowered_text = text.lower()
    char_count = {}
    for char in lowered_text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1                
    return char_count

def sort_chars_dict(char_dict):
    def sort_on(items):
        return items["num"]
    sorted_list = []
    for char, num in char_dict.items():
            if char.isalpha() == True:
                sorted_list.append({"char": char, "num": num})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list    
