# -*- coding: utf-8 -*-
"""
Created on Fri Apr  4 15:54:55 2025

@author: cjell
"""
import random
from collections import Counter
from collections import defaultdict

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

# ===== Simulate Multiple Games =====

def simulate_games(num_games=1000):
    hand1_wins = 0
    hand2_wins = 0
    ties = 0
    all_hand_types = defaultdict(int)
    winning_hand_types = defaultdict(int)

    for _ in range(num_games):
        deck = DeckOfCards()
        hand1 = Hand(deck.deal_hand())
        hand2 = Hand(deck.deal_hand())

        # Count all hands
        desc1 = hand1.describe()
        desc2 = hand2.describe()
        all_hand_types[desc1] += 1
        all_hand_types[desc2] += 1

        # Compare and count wins
        if hand1 > hand2:
            hand1_wins += 1
            winning_hand_types[desc1] += 1
        elif hand2 > hand1:
            hand2_wins += 1
            winning_hand_types[desc2] += 1
        else:
            ties += 1

    # Calculate percentages
    hand1_pct = (hand1_wins / num_games) * 100
    hand2_pct = (hand2_wins / num_games) * 100
    tie_pct = (ties / num_games) * 100

    # Most common winning hand
    most_common_winning = max(winning_hand_types.items(), key=lambda x: x[1])
    winning_pct = (most_common_winning[1] / (hand1_wins + hand2_wins)) * 100

    total_hands = num_games * 2  # 2 hands per game
    total_wins = hand1_wins + hand2_wins  # excluding ties

    print(f"\n=== Simulation Results after {num_games} games ===")
    print(f"Hand 1 Wins: {hand1_wins} ({hand1_pct:.2f}%)")
    print(f"Hand 2 Wins: {hand2_wins} ({hand2_pct:.2f}%)")
    print(f"Ties       : {ties} ({tie_pct:.2f}%)")

    print(f"\n--- All Hand Types (Occurrences and Percentages) ---")
    sorted_all = sorted(all_hand_types.items(), key=lambda x: -x[1])
    for hand_type, count in sorted_all:
        pct = (count / total_hands) * 100
        print(f"{hand_type:18}: {count:5d} ({pct:.2f}%)")

    # Most common winning hand
    most_common_winning = max(winning_hand_types.items(), key=lambda x: x[1])
    winning_pct = (most_common_winning[1] / total_wins) * 100
    print(f"\nMost Common Winning Hand: {most_common_winning[0]} ({most_common_winning[1]} wins, {winning_pct:.2f}% of all wins)")

# Run simulation with desired number of games
simulate_games(10000)


