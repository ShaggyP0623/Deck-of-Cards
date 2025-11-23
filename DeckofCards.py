# Almalik El-Amin
# CIS261
# Deck Of Cards

import random

class Card:
    # TODO: Create constructor (__init__) to initialize rank and suit
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    # TODO: Create string representation method if needed
    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    # TODO: Create constructor (__init__) to initialize deck property
    # Hint: deck should be a list of Card objects
    def __init__(self):
        self.deck = []
        ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

        # Create 52 card objects
        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(rank, suit))

    # TODO: Create method to shuffle the deck
    def shuffle(self):
        random.shuffle(self.deck)

    # TODO: Create method to deal cards
    def deal(self, num_cards):
        dealt_cards = []

        for _ in range(num_cards):
            if len(self.deck) > 0:
                dealt_cards.append(self.deck.pop())
            else:
                break  # No more cards to deal

        return dealt_cards

    # TODO: Create method to count remaining cards
    def count_cards(self):
        return len(self.deck)


# Test your Card and Deck classes here
def main():
    # TODO: Create a deck
    my_deck = Deck()

    # TODO: Shuffle the deck
    my_deck.shuffle()

    # TODO: Deal some cards
    print("Dealing 5 cards:\n")
    dealt = my_deck.deal(5)
    for card in dealt:
        print(card)

    # TODO: Count remaining cards
    print("\nRemaining cards in deck:", my_deck.count_cards())


if __name__ == "__main__":
    main()