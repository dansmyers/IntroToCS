"""
Class representing a playing card with suit and rank attributes
"""

# Create enumerated types for Suit and Rank

# Python has a built-in Enum class that represents a general enumerated type
from enum import Enum

# This block declares that class Suit is a type of Enum - Suit "inherits from" Enum
class Suit(Enum):
    CLUBS = 1
    DIAMONDS = 2
    HEARTS = 3
    SPADES = 4

class Rank(Enum):
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13


class Card:

    def __init__(self, new_suit, new_rank):
        self.suit = new_suit
        self.rank = new_rank

    def __str__(self):
        return f'{self.rank.name} of {self.suit.name}'

### Main

# __name__ is an internal variables that describes how we go into this script
# if __name__ is '__main__' then this program is being run from the command line
#
# This block is commonly used to implement test code that runs only if the program is
# being invoked from the command line, but not if it's being imported into another
# class, as we do in deck.py
if __name__ == '__main__':
    ace_of_spades = Card(Suit.SPADES, Rank.ACE)
    print(ace_of_spades)

    queen_of_hearts = Card(Suit.HEARTS, Rank.QUEEN)
    print(queen_of_hearts)
