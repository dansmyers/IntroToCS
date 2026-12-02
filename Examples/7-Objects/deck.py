"""
Class that represents a deck of 52 cards by wrapping up a list
"""

from card import Suit, Rank, Card

from random import shuffle

class Deck:

    def __init__(self):

        self.cards = []

        for s in Suit:
            for r in Rank:
                self.cards.append(Card(s, r))

    def __str__(self):

        # Collect the string names of each card into a list
        # str(c) calls the __str__ function in Card to do the work
        # of turning a Card object into its string form
        card_string_names = [str(c) for c in self.cards]
        return str(card_string_names)

    def shuffle(self):
        # Do this the lay genius way: leveraging the built-in shuffle method
        # This doesn't return anything, because it's reordering the internal
        # cards list
        shuffle(self.cards)

    def deal(self):
        # use pop to remove and return the first item in the list of cards
        return self.cards.pop(0)

### Main
d = Deck()
print(d)

# Shuffle the deck
d.shuffle()
print(d)

# Deal some cards
for i in range(5):
    card = d.deal()
    print(card)

print(d)
