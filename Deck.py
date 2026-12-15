import random
from Card import Card


class Deck:

    def __init__(self):
        self.suits = ["Hearts", "Clubs", "Diamonds", "Spades"]
        self.ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
        self.cards = []
        self.create_deck()
        self.shuffle()

    def create_deck(self):
        self.cards.clear()
        for suit in self.suits:
            for rank in self.ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            raise RuntimeError('No more cards to deal')

