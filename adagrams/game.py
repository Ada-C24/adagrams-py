from random import randint

LETTER_POOL = {
    "A":9,"B":2,"C":2,"D":4,
    "E":12,"F":2,"G":3,"H":2,
    "I":9,"J":1,"K":1,"L":4,"M":2,
    "N":6,"O":8,"P":2,"Q":1,
    "R":6,"S":4,"T":6,"U":4,
    "V":2,"W":2,"X":1,
    "Y":2,"Z":1
}

def create_pool_list():
    pool_list = []
    for letter, number_of_tiles in LETTER_POOL.items():
        for _ in range(0, number_of_tiles):
            pool_list.append(letter)
    return pool_list


def draw_letters():
    pool_list = create_pool_list()
    hand = []
    letter_freq = {}
    draw = True
    while draw:
        letter_index = randint(0, len(pool_list) - 1) #Assigns the index of the letter based on random integer
        letter = pool_list[letter_index] #Accesses the letter at index

        if letter in letter_freq and letter_freq[letter] == LETTER_POOL[letter]:
            continue
        elif letter in letter_freq and letter_freq[letter] < LETTER_POOL[letter]:
            letter_freq[letter] += 1
            hand.append(letter)
        else:
            letter_freq[letter] = 1
            hand.append(letter)
        
        #Returns the hand once it has 10 letters
        if len(hand) == 10:
            draw = False
            print(f'Hand:{hand}')
            return hand


def uses_available_letters(word, letter_bank):
    word_as_list = list(word.upper()) # Creates a list of all the letters within the word
    hand = letter_bank.copy() # Creates a copy of letter_bank so it does not get modified

    is_valid = True

    # Creating a dictionary that counts the letters in the word
    letter_freq = {}
    for letter in hand:
        letter_freq[letter] = letter_freq.get(letter, 0) + 1

    # Checks if the letters in the word are in the hand
    for letter in word_as_list:
        if letter not in letter_freq or letter_freq[letter] == 0: # If the letter is in the hand
            is_valid = False
            break
        else:
            letter_freq[letter] -= 1
    
    return is_valid


def score_word(word):
    word_list = list(word.upper()) #Creates a list of the word's letters in uppercase
    score = 0

    LETTER_POINTS = {
        'Q': 10, 'Z': 10,
        'J': 8, 'X': 8,
        'K': 5,
        'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
        'B': 3, 'C': 3, 'M': 3, 'P': 3,
        'D': 2, 'G': 2,
        'A': 1, 'E': 1, 'I': 1, 'O': 1, 'U': 1, 'L': 1, 'N': 1, 'R': 1, 'S': 1, 'T': 1
        }

    for letter in word_list:
        score += LETTER_POINTS[letter]

        #Adds bonus 8 points if length of word is 7 or higher
    if len(word_list) >= 7:
        score += 8
    
    return score

def break_tie(highest_scoring_word_list):
    highest_word = highest_scoring_word_list[0]
    for word in highest_scoring_word_list[1:]:
        if len(highest_word) == 10:
            continue
        elif len(word) == 10:
            highest_word = word
        elif len(word) < len(highest_word):
            highest_word = word
    return highest_word

def get_highest_word_score(word_list):
    highest_word = ''
    highest_score = 0
    word_list_scores = []

    # Create a list of all the words and their scores
    for word in word_list:
        score = score_word(word)
        word_list_scores.append((word, score))
    
    # Determines the highest word score

    for word, score in word_list_scores:
        if score > highest_score:
            highest_score = score
    
    # Adds all of the words with the same highest score to a list

    highest_scoring_words = []

    for word, score in word_list_scores:
        if score == highest_score:
            highest_scoring_words.append(word)

    # Checks if there's multiple words with the highest score

    if len(highest_scoring_words) > 1:
        highest_word = break_tie(highest_scoring_words)
    else:
        highest_word = highest_scoring_words[0]          
    
    return highest_word, highest_score