#we are making tale of cards
import random
#♥️ ♣️ ♠️ ♦️
#
colors = ["♥️", "♦️", "♣️", "♠️"]
# values = {"2": 2, "3": 3,"4": 4,"5": 5,"6": 6,"7": 7,"8": 8,"9": 9,"10": 10,"W": 10, "Q": 10,"K": 10,"A": 11}
values = ["2","3","4","5","6","7","8","9","10","W","Q","K", "A"]

# player_first_card = None
# player_second_card = None
# croupier_first_card = None
# croupier_second_card = None
player_score = 0
croupier_score = 0

def create_deck(colors, values):
    deck = []
    for value in values:
        for color in colors:
            card = f"{value}{color}"
            deck.append(card)
    return deck


def shuffle_deck(deck):
    random.shuffle(deck)
    return deck

def draw_card(deck):
    next_card = deck.pop(len(deck)-1)
    return next_card

def card_reveal(deck, player_score, croupier_score):
    player_first_card = draw_card(deck)
    croupier_first_card = draw_card(deck)
    player_second_card = draw_card(deck)
    croupier_second_card = draw_card(deck)
    player_score = score_count(player_first_card, player_score)
    player_score = player_score + score_count(player_second_card, player_score)
    croupier_score = score_count(croupier_first_card, croupier_score)
    croupier_score = croupier_score + score_count(croupier_second_card, croupier_score)

    return player_first_card, player_second_card, croupier_first_card, croupier_second_card, player_score, croupier_score
    # return f"U have: {user_first}, {user_second} -> {player_score}; and the croupier has: {croupier_first} and _"

def card_reveal_info(player_first_card, player_second_card, croupier_first_card, player_score):

    return f"U have: {player_first_card}, {player_second_card} ({player_score}); and the croupier has: {croupier_first_card} and _"

def croupier_second_card_reveal_info(croupier_second_card, croupier_score):
    return None

def croupier_decision(croupier_score):
    decision = None
    if croupier_score >= 17:
        decision = "stay"
    else:
        decision = "draw"

    return decision


def score_count(card, value_score):
    value = 0
    if "10" in card or "W" in card or "Q" in card or "K" in card:
        value = 10
    elif "9" in card:
        value = 9
    elif "8" in card:
        value = 8
    elif "7" in card:
        value = 7
    elif "6" in card:
        value = 6
    elif "5" in card:
        value = 5
    elif "4" in card:
        value = 4
    elif "3" in card:
        value = 3
    elif "2" in card:
        value = 2
    else:
        if value_score >= 11:
            value = 1
        else:
            value = 11

    return value


deck = create_deck(colors, values)
deck = shuffle_deck(deck)

# 

print("Let's play Blackjack! 🎰")
if(len(deck)==52):
    print("We have correct deck containing of 52 cards of 4 colours and 13 values 🃏")
    # print(create_deck(colors, values))
else: 
    print("You have lost some cards! Check your deck once again!")

print("---")
print("Cards have been shuffled 🔀")
# print(shuffled_deck(deck))
player_first_card, player_second_card, croupier_first_card, croupier_second_card, player_score, croupier_score = card_reveal(deck, player_score, croupier_score)

print(card_reveal_info(player_first_card, player_second_card, croupier_first_card, player_score))
# print(len(deck))
print("---")
print("Stay or Draw? 🤔")
user_decision = input("Print 's' for STAY and 'd' for DRAW: ")
print(user_decision)
# if user_decision == "s":
#     return 
