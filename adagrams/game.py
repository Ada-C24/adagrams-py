from random import randint
# from tests.test_wave_01 import LETTER_POOL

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
    letter_pool_list = []
    for letter, count in LETTER_POOL.items():
        letter_pool_list.extend([letter] * count)
    # transfer the dictionary to a 98 letters list to use random.randint
    draw_letter_pool = letter_pool_list.copy()
    # make a copy list for poping letter to avoid draw a letter too many times
    # use index / .pop() use index

    draw_hand = []

    while len(draw_hand) < 10 :
        random_index = randint(0 ,len(letter_pool_list.copy())-1)
        draw_letter = letter_pool_list.copy()[random_index]
        draw_hand.append(letter_pool_list.pop(random_index))

    return draw_hand

# def draw_letters():

#     copied_dictionary = LETTER_POOL.copy()

#     number_of_letter_in_pool = 0

#     for letter, count in copied_dictionary.items():
#         number_of_letter_in_pool += count

#     drawed_letters = []

#     ## draw 10 times
#     for _ in range(10):
#         random_integer = randint(1, number_of_letter_in_pool)

#         # find the drawed letter
#         for letter, count in copied_dictionary.items():
#             if count < random_integer:
#                 random_integer -= count
#             else:
#                 drawed_letters.append(letter)
#                 copied_dictionary[letter] = count - 1
#                 number_of_letter_in_pool -= 1
#                 break

#     return drawed_letters

# letters = ["D", "O", "G", "X", "X", "X", "X", "X", "X", "X"]
#     word = "DOG"
def uses_available_letters(word, letter_bank):
    uppercase_word = word.upper()
    check_word = {}
    for letter in uppercase_word:
        if letter in check_word:
            check_word[letter] += 1
        else:
            check_word[letter] = 1

    letter_freq = {}
    for letter in letter_bank:
        if letter in letter_freq:
            letter_freq[letter] += 1
        else:
            letter_freq[letter] = 1

    for letter, freq in check_word.items():
        if letter not in letter_freq or freq > letter_freq[letter]:
            return False

    return True

def score_word(word):
    if len(word) == 0 :
        return 0

    score = 0

    score_chart = {
        "A" : 1,
        "B" : 3,
        "C" : 3,
        "D" : 2,
        "E" : 1,
        "F" : 4,
        "G" : 2,
        "H" : 4,
        "I" : 1,
        "J" : 8,
        "K" : 5,
        "L" : 1,
        "M" : 3,
        "N" : 1,
        "O" : 1,
        "P" : 3,
        "Q" : 10,
        "R" : 1,
        "S" : 1,
        "T" : 1,
        "U" : 1,
        "V" : 4,
        "W" : 4,
        "X" : 8,
        "Y" : 4,
        "Z" : 10
    }

    for letter in word:
        upper_case = letter.upper()
        if upper_case in score_chart:
            score += score_chart[upper_case]

    if len(word) >= 7:
        score += 8

    return score

def get_highest_word_score(word_list):

    highest_scored_word = ("",0)

    for word in word_list :
        score = score_word(word)

        if score > highest_scored_word[1]:
            highest_scored_word = (word, score)
        elif score == highest_scored_word[1]:
            if len(word) < 10 and len(highest_scored_word[0]) < 10 and len(word) < len(highest_scored_word[0]):
                highest_scored_word = (word, score)
            elif len(word) >= 10 and len(highest_scored_word[0]) < 10:
                highest_scored_word = (word, score)

    return highest_scored_word