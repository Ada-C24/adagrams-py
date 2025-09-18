import pytest

from adagrams.game import score_word

def test_score_word_accurate():
    # Assert
    assert score_word("A") == 1 # 1 = 1  (score starts from 1)
    assert score_word("ODG") == 5
    assert score_word("WHIMSY") == 17

def test_score_word_accurate_ignores_case():
    # Assert
    assert score_word("a") == 1
    assert score_word("dog") == 5
    assert score_word("wHiMsY") == 17

def test_score_zero_for_empty():
    # Assert
    assert score_word("") == 0

def test_score_extra_points_for_seven_or_longer():
    # Assert
    assert score_word("XXXXXXX") == 64   # 56+8 = 64
    assert score_word("XXXXXXXX") == 72 # 8 = 72
    assert score_word("XXXXXXXXX") == 80 # 9 =80 (when len > = 7 , score+=64+((l-7)*8)


# (len=1, s=1)  len1      = 1
# (len=3, s=5)  len2+len3 = 4  (1+3+x, 2+2+x) pattern posibility
# (len=6, s=17) len4+len5+len6 = 12 !=(5+7+9=21) !=(4+6+8=18) ==(3+4+5=12)
# (len=7, s=64) len7-len6 = 47
# when len < 7,
# s=1
# i=1
# for i in len(l) :
#     if len(l) < 7 :
#     s += i-1
#     if len(l) >= 7 :
#         s = 64 + ((l-7)*8)
