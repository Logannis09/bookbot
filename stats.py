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
    
    lower_string = string.lower()

    for char in lower_string :
        if char in letter :
            letter[char] += 1
        else :
            letter[char] = 1
    return letter
    


        
  
    
