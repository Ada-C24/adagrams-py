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
    uppercase_word = word.upper()
    if not set(uppercase_word).issubset(letter_bank):
        return False
    
    copy_letter_bank = letter_bank.copy()
    for letter in uppercase_word:
        if letter in copy_letter_bank:
            copy_letter_bank.remove(letter)
        else:
            return False
    return True

def score_word(word):
    if not word:
        return 0
    score_total = 0
    if len(word) > 6:
        score_total = 8
    SCORE_LIST = {
        ("A", "E", "I", "O", "U", "L", "N", "R", "S", "T"): 1,
        ("D", "G"): 2,
        ("B", "C", "M", "P"): 3,
        ("F", "H", "V", "W", "Y"): 4,
        ("K"): 5,
        ("J", "X"): 8,
        ("Q", "Z"): 10,
        }
    uppercase_word = word.upper()
    for score_letter, points in SCORE_LIST.items():
        scoreable_letters = set(uppercase_word) & set(score_letter)
        if scoreable_letters:
            for each in scoreable_letters:
                num_found = uppercase_word.count(each)
                score_total += points * num_found
    return score_total

def get_highest_word_score(word_list):
    
    winner_score = get_winners_list(word_list)
    winners_list = winner_score[0]
    top_score = winner_score[1]
    winner = winners_list[0]

    if len(winners_list) > 1:
        winner = do_tiebreak(winners_list)

    return winner, top_score

def do_tiebreak(tied_words):
    longest = []
    shortest = tied_words[0]
    for each in tied_words:
        length = len(each)
        if length == 10:
            longest.append(each)
        if length < len(shortest):
            shortest = each
    if longest:
        return longest[0]
    else:
        return shortest

def get_winners_list(words):
    scoreboard = {}
    high_score = 0
    for each in words:
        score = score_word(each)
        if not scoreboard.get(score):
            scoreboard[score] = [each]
        else:
            scoreboard[score].append(each)
        if score > high_score:
            high_score = score

    return scoreboard[high_score], high_score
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
