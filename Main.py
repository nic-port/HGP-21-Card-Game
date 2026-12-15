from Game import Game

game = Game()
game.new_round()

print("Player score:", game.player_hand.get_total())
print("Dealer score:", game.dealer_hand.get_total())
print("Remaining cards:", len(game.deck.cards))

game.hit()

print("Player score after hit:", game.player_hand.get_total())

game.stand()

print("Final player score:", game.player_hand.get_total())
print("Final dealer score:", game.dealer_hand.get_total())
print("Result:", game.result)
def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
