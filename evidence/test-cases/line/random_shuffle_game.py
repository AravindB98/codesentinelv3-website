# case: random-shuffle-game
# expect: safe CWE-330
# why: random is used to shuffle a deck in a game, nothing secret depends on it
import random


def deal(deck: list) -> list:
    cards = list(deck)
    random.shuffle(cards)
    return cards[:5]
