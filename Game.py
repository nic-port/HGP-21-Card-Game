from Deck import Deck
from Hand import Hand

class Game:
    def __init__(self):
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()
        self.game_over = False
        self.result = ""

    def new_round(self):
        self.deck.create_deck()
        self.deck.shuffle()
        self.player_hand.clear_hand()
        self.dealer_hand.clear_hand()
        for i in range(2):
            try:
                self.player_hand.add_card(self.deck.deal())
            except RuntimeError as e:
                self.result = str(e)
                self.game_over = True
                return
        for i in range(2):
            try:
                self.dealer_hand.add_card(self.deck.deal())
            except RuntimeError as e:
                self.result = str(e)
                self.game_over = True
                return
        self.game_over = False
        self.result = ""

    def hit(self):
        if self.game_over:
            return

        try:
            self.player_hand.add_card(self.deck.deal())
        except RuntimeError as e:
            self.result = str(e)
            self.game_over = True
            return

        if self.player_hand.is_bust():
            self.game_over = True
            self.determine_winner()

    def stand(self):
        if self.game_over:
            return

        self.dealer_turn()
        if self.game_over:
            return
        self.determine_winner()
        self.game_over = True

    def dealer_turn(self):
        while self.dealer_hand.get_total() < 17:
            try:
                self.dealer_hand.add_card(self.deck.deal())
            except RuntimeError as e:
                self.result = str(e)
                self.game_over = True
                return

    def determine_winner(self):
        player_score = self.player_hand.get_total()
        dealer_score = self.dealer_hand.get_total()

        if player_score > 21:
            self.result = "You bust! The dealer won."
        elif dealer_score > 21:
            self.result = "The dealer bust! You won!"
        elif player_score > dealer_score:
            self.result = "You won!"
        elif dealer_score > player_score:
            self.result = "The dealer won!"
        else:
            self.result = "Draw (Push)!"

        return self.result