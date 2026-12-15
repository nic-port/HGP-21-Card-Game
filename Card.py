
class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def get_value(self):
        if self.rank == "Ace":
            return 1
        elif self.rank in ["10", "Jack", "Queen", "King"]:
            return 10
        else:
            return int(self.rank)

