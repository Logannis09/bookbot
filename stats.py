# Stats func

# word_count
# Input
# string : Str
# Return number of words in the string
def word_count(string) :
    return len(string.split())

# char_count
# Input
# string : Str
# Return number of characters in a given string. All lower case
def char_count(string) :
    letter = {}
    for c in string :
        lowered_c = c.lower()
        if lowered_c in letter :
            letter[lowered_c] += 1
        else :
            letter[lowered_c] = 1
    return letter

def sort_dict(dict_to_sort):
    sorted_list= []
    for c in dict_to_sort :
        sorted_list.append({"char": c,"num":dict_to_sort[c]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

def sort_on(d):
    return d["num"]

        
  
    
