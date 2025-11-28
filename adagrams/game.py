from random import sample

LETTER_POOL = {
    "A": 9,
    "B": 2,
    "C": 2,
    "D": 4,
    "E": 12,
    "F": 2,
    "G": 3,
    "H": 2,
    "I": 9,
    "J": 1,
    "K": 1,
    "L": 4,
    "M": 2,
    "N": 6,
    "O": 8,
    "P": 2,
    "Q": 1,
    "R": 6,
    "S": 4,
    "T": 6,
    "U": 4,
    "V": 2,
    "W": 2,
    "X": 1,
    "Y": 2,
    "Z": 1,
}

LETTER_SCORES = {
    "A": 1, "E": 1, "I": 1, "O": 1, "U": 1,
    "L": 1, "N": 1, "R": 1, "S": 1, "T": 1,
    "D": 2, "G": 2,
    "B": 3, "C": 3, "M": 3, "P": 3,
    "F": 4, "H": 4, "V": 4, "W": 4, "Y": 4,
    "K": 5,
    "J": 8, "X": 8,
    "Q": 10, "Z": 10,
}

def build_letter_pool():
    """Equivalente ao buildLetterPool do JS."""
    pool = []
    for letter, qty in LETTER_POOL.items():
        pool.extend([letter] * qty)
    return pool


def create_freq_map(iterable):
    """Equivalente ao createFreqMap do JS."""
    freq_map = {}
    for item in iterable:
        item = item.upper()
        if item in freq_map:
            freq_map[item] += 1
        else:
            freq_map[item] = 1
    return freq_map


def create_word_score_objects(words):
    return [{"word": word, "score": score_word(word)} for word in words]

def get_max_score(word_score_objects):
    if not word_score_objects:
        return 0
    return max(obj["score"] for obj in word_score_objects)


def get_tied_words(words):

    word_score_objects = create_word_score_objects(words)
    high_score = get_max_score(word_score_objects)
    tied_words = [
        obj for obj in word_score_objects
        if obj["score"] == high_score
    ]
    return tied_words


def draw_letters():
    pool_list = build_letter_pool()
    return sample(pool_list, 10)


def uses_available_letters(word, letter_bank):
    word_freq_map = create_freq_map(word)
    hand_freq_map = create_freq_map(letter_bank)

    for letter, count in word_freq_map.items():
        if letter not in hand_freq_map or count > hand_freq_map[letter]:
            return False
    return True


def score_word(word):
    if not word:
        return 0

    total = 0
    for ch in word.upper():
        total += LETTER_SCORES.get(ch, 0)

    if len(word) >= 7:
        total += 8

    return total


def get_highest_word_score(word_list):
    if not word_list:
        return ("", 0)

    tied_words = get_tied_words(word_list)

    if len(tied_words) == 1:
        best = tied_words[0]
        return (best["word"], best["score"])

    best = tied_words[0]
    for candidate in tied_words:
        word_len = len(candidate["word"])
        best_len = len(best["word"])

        if word_len == 10 and best_len != 10:
            best = candidate
        elif best_len != 10 and word_len < best_len:
            best = candidate

    return (best["word"], best["score"])
