class Hand:
    def __init__(self):
        self.hand = []

    def add_card(self, card):
        self.hand.append(card)

    def get_total(self):
        total = 0
        has_ace = False

        for card in self.hand:
            total += card.get_value()
            if card.rank == "Ace":
                has_ace = True

        if has_ace and total + 10 <= 21:
            total += 10

        return total

    def is_bust(self):
        return self.get_total() > 21

    def clear_hand(self):
        self.hand.clear()