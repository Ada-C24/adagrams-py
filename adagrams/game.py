from random import randint

def draw_letters():
    LETTER_POOL = {
    'A': 9, 
    'B': 2, 
    'C': 2, 
    'D': 4, 
    'E': 12, 
    'F': 2, 
    'G': 3, 
    'H': 2, 
    'I': 9, 
    'J': 1, 
    'K': 1, 
    'L': 4, 
    'M': 2, 
    'N': 6, 
    'O': 8, 
    'P': 2, 
    'Q': 1, 
    'R': 6, 
    'S': 4, 
    'T': 6, 
    'U': 4, 
    'V': 2, 
    'W': 2, 
    'X': 1, 
    'Y': 2, 
    'Z': 1
    }
    #make a new list named pool_list
    pool_list = []
    for letter, frequency in LETTER_POOL.items():
        pool_list.extend(letter * frequency)
    

    #draw ten times from pool_list randomly and remove the tile from
    #the pool_list
    drawn_list = []
    
    draw_count = 10
    for i in range(0, draw_count):
        index = randint(0, len(pool_list) - 1)
        element = pool_list.pop(index)
        drawn_list.append(element)


    return drawn_list    

def uses_available_letters(word, letter_bank):
    # is_valid = False
    # letters_copy = letter_bank[:]
    
    # for letter in word.upper():
    #     if letter in letters_copy :
    #         is_valid  = True
    #         letters_copy.remove(letter)
    #     else:
    #         return False
    # return is_valid 
    # Create a dictionary where keys are the letters in `letter_bank` 
    # and the values are the count for that letter
    letter_bank_counts = {}
    for letter in letter_bank:
        if letter in letter_bank_counts:
            letter_bank_counts[letter] += 1
        else:
            letter_bank_counts[letter] = 1

# Loop over the uppercased version of `word` and check if each letter exists in `letter_bank_counts`
# if the letter is found and its value is greater than 0, reduce the count in `letter_bank_counts` by one
# if the letter is not found or the count is 0, return false
    for letter in word.upper():
        if letter in letter_bank_counts and letter_bank_counts[letter] > 0:
            letter_bank_counts[letter] -= 1
        else:
            return False

    return True

def score_word(word):
    if word == "":
        return 0
    
    score = 0
    for letter in word.upper():
        if letter in ["A","E", "I", "O", "U", "L", "N", "R", "S", "T"]:
            score += 1
        elif letter in ["D", "G"]:
            score += 2
        elif letter in ["B", "C", "M", "P"]:
            score += 3
        elif letter in ["F", "H", "V", "W", "Y"]:
            score += 4
        elif letter in ["K"]:
            score += 5
        elif letter in ["J", "X"]:
            score += 8
        elif letter in ["Q", "Z"]:
            score += 10
    if len(word) >= 7:
            score += 8
       

    return score


def get_highest_word_score(word_list):
    
    highest_score = 0
    for word in word_list:
        score = score_word(word)
        if score > highest_score:
            highest_score = score
            best_word = word
        elif score == highest_score and (len(best_word) == 10):
            continue
        elif score == highest_score and (len(word) == 10 or len(word) < len(best_word)):
            best_word = word

    return (best_word, highest_score)


















# def get_highest_word_score(word_list):
    
#     dict_score = {}
#     highest_score=0
    
#     for word in word_list:
#         score=score_word(word)
#         dict_score[word] = score
#     for key,value in dict_score.items:
#         if dict_score.value >highest_score:
#             hightest_score =dict_score.value
#             final_word = key
#         elif dict_score.value == highest_score:


    
        

   

   