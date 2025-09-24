from random import randint

#adding the letter pool to game.py for reference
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

#including score counter 
#Read Adrian's comment and will keep the dictionary simple without looping through a list for the next project
LETTER_SCORE = {
    1:['A','E','I','O','U','L','N','R','S','T'],
    2:['D','G'],
    3:['B','C','M','P'],
    4:['F','H','V','W','Y'],
    5:['K'],
    8:['J','X'],
    10:['Q','Z']
}

#function for converting the letter pool in a copied list for use
def available_letters():

    available_letters = []

    for letter, quantity in LETTER_POOL.items():
        available_letters.extend(([letter] * quantity))

    return available_letters
    

def draw_letters():


    letter_pool = available_letters()
    output_letters = []

    MAX_HAND_LENGTH = 10
    
    while len(output_letters) < MAX_HAND_LENGTH:
        index = randint(0, len(letter_pool) - 1)
        output_letters.append(letter_pool[index])
        letter_pool[index] , letter_pool[-1] = letter_pool[-1], letter_pool[index]
        letter_pool.pop()

    return output_letters

# commented out unnecessary function for personal reference

# def making_words_into_list(words):
#     usable_words = []
#     for letter in words:
#         usable_words.append(letter.upper()) #making sure everything is uppercase
#     return usable_words

def uses_available_letters(word, letter_bank):
    
    available_letters = letter_bank.copy()
    
    for letter in word.upper():
        if letter in available_letters:
            available_letters.remove(letter)
        else:
            return False

    return True

    # Also trying a frequncy dictionary method, per Adrian's comments
    # keeping it commented for personal referrence 

    # word = word.upper()
    # frequency_for_word = {}
    # for letter_in_word in word:
    #     frequency_for_word[letter_in_word] = frequency_for_word.get(letter_in_word,0) + 1

    # frequency_for_letter_bank = {}
    # for letter_in_bank in letter_bank:
    #     frequency_for_letter_bank[letter_in_bank] = frequency_for_letter_bank.get(letter_in_bank,0) + 1

    # for letter , count in frequency_for_word.items():
    #     if frequency_for_letter_bank.get(letter, 0) < count:
    #         return False

    #checking the number of time the letter appears on the bank vs in the actual word
    # for letter in split_word:
    #     if (letter not in letter_bank or 
    #         split_word.count(letter)>letter_bank.count(letter)):  
    #         return False

    

def score_word(word):
    
    # word_for_scoring = making_words_into_list(word)
    score = 0

    #checking if letter is in the score dictionary and adding it's score
    for letter in word.upper():
        for points in LETTER_SCORE.keys(): 
            if letter in LETTER_SCORE[points]: 
                score += points
    
    #if word is has 7 letters or more
    BONUS_SCORE = 8

    if len(word) >= 7:
        score += BONUS_SCORE

    return score

def get_highest_word_score(word_list):
    
    highest_word = ""
    highest_points = 0
    

    for word in word_list:
        
        points = score_word(word)
    
        #getting the score of each word
        if points > highest_points:
            highest_points = points
            highest_word = word
        elif points == highest_points:
            if len(word) == len(highest_word):
                continue
            elif len(word) == 10:
                highest_word = word
                continue
            elif len(word) < len(highest_word) and len(highest_word) != 10:
                highest_word = word

    #returning value as a tuple
    return highest_word,highest_points

