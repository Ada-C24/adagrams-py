from random import randint

LETTER_POOL = {
    'A': 9, 'B': 2, 'C': 2, 'D': 4, 'E': 12, 'F': 2, 'G': 3, 'H': 2,
    'I': 9, 'J': 1, 'K': 1, 'L': 4, 'M': 2, 'N': 6, 'O': 8, 'P': 2,
    'Q': 1, 'R': 6, 'S': 4, 'T': 6, 'U': 4, 'V': 2, 'W': 2, 'X': 1,
    'Y': 2, 'Z': 1
}

def draw_letters():

    # A temporary pool built from LETTER_POOL counts
    pool = []
    for letter, quantity in LETTER_POOL.items():
        pool += [letter] * quantity
    
    hand = []
    for _ in range(10):
        idx = randint(0, len(pool) - 1)     # pick a random index
        hand.append(pool[idx])              # add the letter at that index of pool
        pool.pop(idx)                       # remove it so it can't be drawn again
    
    return hand

def uses_available_letters(word, letter_bank):
    hand = letter_bank.copy()

    for char in word.upper():
        if char in hand:
            idx = hand.index(char)
            hand.pop(idx)
        else:
            return False
    
    return True

def score_word(word):
    score_chart = {
        'A': 1, 'B': 3, 'C': 3, 'D': 2, 'E': 1, 'F': 4, 'G': 2, 'H': 4,
        'I': 1, 'J': 8, 'K': 5, 'L': 1, 'M': 3, 'N': 1, 'O': 1, 'P': 3,
        'Q': 10,'R': 1, 'S': 1, 'T': 1, 'U': 1, 'V': 4, 'W': 4, 'X': 8,
        'Y': 4, 'Z': 10
    }

    score = 0
    for char in word.upper():
        score += score_chart[char]
    
    if len(word) >= 7:
        score += 8
    
    return score

def get_highest_word_score(word_list):
    highest_score_word = ""
    highest_score = 0

    for word in word_list:
        score = score_word(word)
        print("test0: ", highest_score_word, highest_score)

        if score > highest_score :
            highest_score_word = word
            highest_score  = score
            print("test1: ", highest_score_word, highest_score)    
    
        
        
        elif score == highest_score :
            
            if len(word) < len(highest_score_word):
                highest_score_word = word
                highest_score  = score
                print("test2: ", highest_score_word, highest_score)
            
            elif len(word) == 10:
                highest_score_word = word
                highest_score  = score
                print("test3: ", highest_score_word, highest_score) 
                
            if len(word) == len(highest_score_word):
                continue
        
    return (highest_score_word, highest_score )