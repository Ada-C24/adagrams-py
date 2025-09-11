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
    
    pool_word = []
    hand = []
    for char,quant in LETTER_POOL.items():
        
        pool_word.extend([char] * quant)
        
    
    for i in range(10):
        ind = randint(0,len(pool_word)-1)
        hand.append(pool_word[ind])
        pool_word.pop(ind)
        
    return hand



def uses_available_letters(word, letter_bank):
    freq = {}
    for char in letter_bank:
        freq[char] = freq.get(char,0) + 1
    
    for singe_char in word:
        if str(singe_char).capitalize() not in letter_bank:
            return False
        
        
        freq[singe_char.capitalize()] -= 1
        if freq[singe_char.capitalize()] < 0:
            return False
    
    return True
        
            
            
        

def score_word(word):
    SCORE_CHART = {
        1: ["A", "E", "I", "O", "U", "L", "N", "R", "S", "T"],
        2: ["D", "G"],
        3: ["B", "C", "M", "P"],
        4: ["F", "H", "V", "W", "Y"],
        5: ["K"],
        8: ["J", "X"],
        10: ["Q", "Z"],
    }
    
    letter_score ={}
    for score, letterseq in SCORE_CHART.items():
        for letter in letterseq:
            letter_score[letter] = score
    
    total = 0
    for char in word:
        total += letter_score.get(char.capitalize(),0)
        
    if len(word) >6 and len(word) < 11:
        total += 8
    
    return total 


def get_highest_word_score(word_list):
    temp = -1
    best = word_list[0]
    for word in word_list:
        total_score = score_word(word)
        
        if total_score > temp:
            temp = total_score
            best = word 
        
        elif total_score == temp:  # tie situation
            if len(best) == 10:
                continue 
            
            elif len(word) == 10:
                best = word
                
            elif len(word) < len( best):
                
                best =word
    
    
    return (best,temp)