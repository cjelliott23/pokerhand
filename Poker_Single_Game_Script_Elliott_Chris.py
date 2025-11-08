# -*- coding: utf-8 -*-
"""
Created on Fri Apr  4 15:54:55 2025

@author: cjell
"""
import random
from collections import Counter

# Define card ranks and suits
RANKS = "2 3 4 5 6 7 8 9 10 J Q K A".split()
SUITS = "Hearts Diamonds Clubs Spades".split()

RANK_VALUES = {rank: i for i, rank in enumerate(RANKS, start=2)}

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        return f"{self.rank} of {self.suit}"

    def value(self):
        return RANK_VALUES[self.rank]

class DeckOfCards:
    def __init__(self):
        self.cards = [Card(rank, suit) for rank in RANKS for suit in SUITS]
        random.shuffle(self.cards)

    def deal_hand(self, num_cards=5):
        return [self.cards.pop() for _ in range(num_cards)]

class Hand:
    HAND_NAMES = {
        0: "High Card",
        1: "One Pair",
        2: "Two Pair",
        3: "Three of a Kind",
        4: "Straight",
        5: "Flush",
        6: "Full House",
        7: "Four of a Kind",
        8: "Straight Flush",
    }

    def __init__(self, cards):
        if len(cards) != 5:
            raise ValueError("A poker hand must have exactly 5 cards.")
        self.cards = sorted(cards, key=lambda c: c.value())
        self.ranks = [card.rank for card in self.cards]
        self.suits = [card.suit for card in self.cards]
        self.rank_counts = Counter(self.ranks)
        self.rank_values = sorted([RANK_VALUES[rank] for rank in self.ranks], reverse=True)
        self.hand_rank, self.tie_breaker = self.evaluate_hand()

    def is_straight(self):
        values = sorted(set(RANK_VALUES[r] for r in self.ranks))
        return len(values) == 5 and (values[-1] - values[0] == 4)

    def is_flush(self):
        return len(set(self.suits)) == 1

    def evaluate_hand(self):
        is_flush = self.is_flush()
        is_straight = self.is_straight()
        counts = self.rank_counts
        values_by_count = sorted(counts.items(), key=lambda x: (-x[1], -RANK_VALUES[x[0]]))
        values = [RANK_VALUES[val[0]] for val in values_by_count]

        if is_straight and is_flush:
            return (8, self.rank_values)  # Straight flush
        elif 4 in counts.values():
            return (7, values)  # Four of a kind
        elif sorted(counts.values()) == [2, 3]:
            return (6, values)  # Full house
        elif is_flush:
            return (5, self.rank_values)  # Flush
        elif is_straight:
            return (4, self.rank_values)  # Straight
        elif 3 in counts.values():
            return (3, values)  # Three of a kind
        elif list(counts.values()).count(2) == 2:
            return (2, values)  # Two pair
        elif 2 in counts.values():
            return (1, values)  # One pair
        else:
            return (0, self.rank_values)  # High card

    def describe(self):
        return self.HAND_NAMES[self.hand_rank]

    def __lt__(self, other):
        return (self.hand_rank, self.tie_breaker) < (other.hand_rank, other.tie_breaker)

    def __eq__(self, other):
        return (self.hand_rank, self.tie_breaker) == (other.hand_rank, other.tie_breaker)

    def __gt__(self, other):
        return (self.hand_rank, self.tie_breaker) > (other.hand_rank, other.tie_breaker)

    def __repr__(self):
        return f"Hand({self.cards})"

# ===== Run the simulation =====

deck = DeckOfCards()
hand1 = Hand(deck.deal_hand())
hand2 = Hand(deck.deal_hand())

print("Hand 1:", hand1.cards)
print("Type:", hand1.describe())
print()
print("Hand 2:", hand2.cards)
print("Type:", hand2.describe())
print()

if hand1 > hand2:
    print("Hand 1 wins!")
elif hand1 < hand2:
    print("Hand 2 wins!")
else:
    print("It's a tie!")


