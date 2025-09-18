# do not alter this line
from random import randint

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

SCORE_CHART = {
    'A': 1, 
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



def draw_letters():
    # first have to make list showing every letters
    # V:2 is VV    T:6 is TTTTTT
    # this is the opposite of the DNA Activity
    # from the Debugging Continued on Learn

    #create a list of all letters
    # create an empty list
    letter_list = []
    # for each letter inside the pool
    for letter in LETTER_POOL:
        # for each time the letter shows up how many times
        # use range to make the a apperas 9 times, etc
        for i in range(LETTER_POOL[letter]):
            letter_list.append(letter)
    # print (letter_list)



# def get_song_list(karaoke_queue):
#     song_list = []
#     for song_dic in karaoke_queue.values():
#         for key in song_dic:
#             song_list.append(key)
#     return song_list



    # draw 10 random letters
    # creates an empty list to store the 10 randow letters
    hand_of_ten_letters = []
    # will draw 10 letters
    for i in range(10):
        # create a variable to store the values
        # it will be chose by the randint function, 
        # which is imported above
        # use len()-1 to go through the letter list that we created above
        # -1 because index starts at 0, and the last letter needs to -1
        index = randint(0, len(letter_list)-1)
        # append the letters to the 10 letters list
        # and take it off the list
        hand_of_ten_letters.append(letter_list.pop(index))
        
    return hand_of_ten_letters


        # example for DNA activity with Degugger Continued on Learn
        # for index in range(1, len(strand)):
        #     new_entry = strand[index - 1] + count
        #     encoding.append(new_entry)
        #     count = 1



# word is user input, is a string
# the letter_bank is what we created in wave 1
# compare the two 
def uses_available_letters(word, letter_bank):
    word = word.upper()
    letter_bank_copy = letter_bank.copy()


    for letter in word:
        # if the word use a letter in the 10 letters
        # we take it off the letter bank copy
        if letter in letter_bank_copy:
            letter_bank_copy.remove(letter)
        # if the letter is used up
        else: 
            return False
    # if the letter is there, we use it, took it off the list
    # if the letter is not there, means we used it already, not on the list
    # then we continue to loop through the 10 letters 
    return True

def score_word(word):
    # make sure letters are uppercase 
    word = word.upper()
    # create an empty list to store variables
    add_score = 0

    # for i in user input word
    for letter in word:
        # if the i is inside the our dic with the points
        if letter in SCORE_CHART:
            # we will add the value, which is the points together
            add_score += SCORE_CHART[letter]
    # if the word length is 7, 8, 9, 10
    # we give additional 8 points 
    if 7 <= len(word) <= 10:
        add_score += 8
    return add_score

def get_highest_word_score(word_list):
    # a string of word
    highest_score_word = ""
    # the score of that word
    highest_score = 0

    for word in word_list:
        score = score_word(word)
    
        if score > highest_score:
            highest_score = score
            highest_score_word = word
        elif score == highest_score:
            # if the highest score word does not have 10 letter
            # the wold that has 10 letter will become the highest_score_word
            # and all these based on the elif statement that the score has to be equal 
            if len(highest_score_word) != 10 and len(word) == 10:
                highest_score_word = word
            
            # this is again based on the elif statement on line 176, the score is the same
            # if both words are not 10 letters, the shorter one wins
            elif len(highest_score_word) != 10 and len(word) != 10:
                if len(word) < len(highest_score_word):
                    # if there is a new word that is shorter than the highest_score_word
                    # we set it the new highest_score_word
                    highest_score_word = word
    # this will return the first one in the list, if everything is the same
    # as it loop through the list 
    return (highest_score_word, highest_score)