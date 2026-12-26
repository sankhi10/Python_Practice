from dataclasses import dataclass
from typing import List

@dataclass
class PlayingCard:
    rank: str
    suit: str

@dataclass
class Deck:
    cards: List[PlayingCard]

queen_of_hearts = PlayingCard('Q', 'Hearts')
ace_of_spades = PlayingCard('A', 'Spades')
two_cards = Deck([queen_of_hearts, ace_of_spades])

RANKS = "2 3 4 5 6 7 8 9 10 J Q K A".split()
SUITS = "♣️ ♠️ ❤️ ♦️ ".split()
def make_french_deck():
    return [PlayingCard(rank, suit) for suit in SUITS for rank in RANKS]