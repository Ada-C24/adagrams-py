from random import randint

HAND_SIZE = 10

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

def draw_letters():

    hand = []

    letter_pool_list = []

    for letter, num_available in LETTER_POOL.items():
        letter_pool_list.extend(letter * num_available)

    while len(hand) < HAND_SIZE:
        picked_letter = randint(0, len(letter_pool_list)-1)
        hand.append(letter_pool_list[picked_letter])
        letter_pool_list.pop(picked_letter)

    return hand

def uses_available_letters(word, letter_bank):
    
    word_list = list(word.upper())

    word_dict = dict.fromkeys(word_list, 0)
    letter_bank_dict = dict.fromkeys(letter_bank, 0)

    for letter in word_list:
        if letter in word_dict:
                word_dict[letter] += 1
            

    for letter in letter_bank:
        if letter in letter_bank_dict:
            letter_bank_dict[letter] += 1

    for letter in word_dict:
        if word_dict.get(letter) > letter_bank_dict.get(letter, 0):
            return False
    
    return True

def score_word(word):
    score = 0
    word_list = list(word.upper())

    letter_value_dict = {
                        "A": 1,
                        'B': 3,
                        'C': 3,
                        'D': 2,
                        'E': 1,
                        'F': 4,
                        'G': 2,
                        'H': 4,
                        'I': 1,
                        'J': 8,
                        'K': 5,
                        'L': 1,
                        'M': 3,
                        'N': 1,
                        'O': 1,
                        'P': 3,
                        'Q': 10,
                        'R': 1,
                        'S': 1,
                        'T': 1,
                        'U': 1,
                        'V': 4,
                        'W': 4,
                        'X': 8,
                        'Y': 4,
                        'Z': 10                         
    }

    if len(word) == 0:
        score = 0
    elif len(word) >= 7:
        score += 8

    for letter in word_list:
        if letter in letter_value_dict:
            score += letter_value_dict.get(letter)

    return score 

def get_highest_word_score(word_list):

    best_word = word_list[0]
    best_score = score_word(word_list[0])

    for word in word_list:
        temp_best_word = word
        temp_best_score = score_word(word)

        if temp_best_score > best_score:
            best_score = temp_best_score
            best_word = word
        #tieBreak
        elif temp_best_score == best_score:
            #checking for the smallest word 
            if len(temp_best_word) == 10 and len(best_word) != 10:
                best_word = temp_best_word
                best_score = temp_best_score
            #if len(word) == 10 then it is the best
            elif len(temp_best_word) != 10 and len(best_word) != 10:
                if len(temp_best_word) < len(best_word):
                    best_word = temp_best_word
                    best_score = temp_best_score

    return (best_word, best_score)

