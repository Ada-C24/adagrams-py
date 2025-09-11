from random import randint

def draw_letters():
    hand_length = 10
    draw_pool = build_draw_pool()
    hand = []
    for i in range(hand_length):
        random_num = randint( 0, len(draw_pool)-1)
        hand.append(draw_pool.pop(random_num))
    return(hand)

def uses_available_letters(word, letter_bank):
    pass

def score_word(word):
    pass

def get_highest_word_score(word_list):
    pass

def build_draw_pool():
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
    draw_pool = []
    for letter, quantity in LETTER_POOL.items():
        draw_pool += [letter] * quantity
    return draw_pool
