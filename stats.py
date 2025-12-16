def count_words(content):
    new_content = content.split()
    return len(new_content)

def count_char(content):
    new_content = content.lower()
    count_dict = {}
    for letter in new_content:
        if not letter.isalpha():
            continue
        if letter in count_dict:
            count_dict[letter] += 1
        else:
            count_dict[letter] = 1
    
    return count_dict

def sort_dict(content):
    def num_key(item):
        return item["num"]

    lst = [{"char": k, "num": v} for k, v in content.items()]
    lst.sort(key=num_key, reverse=True)
    return lst
