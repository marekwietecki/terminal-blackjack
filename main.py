#we are making tale of cards
import random
import re
# ♥️ ♣️ ♠️ ♦️  
# ♦︎ ♥︎ ♠ ♣
colors = [" ♥︎", " ♦︎", " ♣", " ♠"]
# values = {"2": 2, "3": 3,"4": 4,"5": 5,"6": 6,"7": 7,"8": 8,"9": 9,"10": 10,"W": 10, "Q": 10,"K": 10,"A": 11}
values = ["2","3","4","5","6","7","8","9","10","W","Q","K", "A"]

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

def card_reveal(deck):
    player_first_card = draw_card(deck)
    croupier_first_card = draw_card(deck)
    player_second_card = draw_card(deck)
    croupier_second_card = draw_card(deck)
    player_cards = [player_first_card, player_second_card]
    croupier_cards = [croupier_first_card, croupier_second_card]

    
    player_score = score_count(player_cards)
    croupier_score = score_count(croupier_cards)

    return player_cards, croupier_cards, player_score, croupier_score

def card_reveal_info(player_cards, croupier_cards, player_score):

    return f"U have: {player_cards[0]}, {player_cards[1]} ({player_score}); and the croupier has: {croupier_cards[0]} and _"

def croupier_second_card_reveal_info(croupier_second_card, croupier_score):
    if croupier_score < 17:
        return f"Second croupier card is {croupier_second_card} and his score is {croupier_score} and he is getting another card"
    else:
        return f"Second croupier card is {croupier_second_card} and his score is {croupier_score} and he is staying"


def croupier_decision(croupier_score):
    decision = None
    if croupier_score >= 17:
        decision = "stay"
    else:
        decision = "draw"

    return decision


def card_recognition(x, card):
    return re.search(x, card)

def list_sorting(cards):
    sorted_cards = []
    aces = []
    for card in cards:
        if card_recognition("A", card):
            aces.append(card)
        else:
            sorted_cards.append(card)
    sorted_cards.extend(aces)
    return sorted_cards

def score_count(cards):
    hand_value = 0
    cards = list_sorting(cards)
    # while hand_value <= 21:
    cards_length = len(cards)
    for card in cards:
        if card_recognition("A", card) and cards_length > 1:
            hand_value = hand_value + 1
        elif hand_value >= 11 and card_recognition("A", card):
            hand_value = hand_value + 1
        elif card_recognition("A", card):
            hand_value = hand_value + 11
        elif card_recognition("10", card) or card_recognition("W", card) or card_recognition("Q", card) or card_recognition("K", card):
            hand_value = hand_value + 10
        elif card_recognition("9", card):
            hand_value = hand_value + 9
        elif card_recognition("8", card):
            hand_value = hand_value + 8
        elif card_recognition("7", card):
            hand_value = hand_value + 7
        elif card_recognition("6", card):
            hand_value = hand_value + 6
        elif card_recognition("5", card):
            hand_value = hand_value + 5
        elif card_recognition("4", card):
            hand_value = hand_value + 4
        elif card_recognition("3", card):
            hand_value = hand_value + 3
        else:
            hand_value = hand_value + 2
        cards_length = cards_length - 1

    return hand_value



def extra_draw(deck):
    extra_card = draw_card(deck)
    return extra_card

# def summary_count(player_score, extra_card):
#     extra_list = []
#     extra_list.append(extra_card)
#     player_score = player_score + score_count(extra_list)
#     return player_score

def result(player_final_score, croupier_final_score):
    if player_final_score > 21:
        return (f"Your score: {player_final_score} --> Croupier Won!")
    elif player_final_score == 21 == croupier_final_score:
        return (f"Your score: {player_final_score} | Croupier score: {croupier_final_score} --> Blackjack! You Won! .. But Croupier also has blackjack -> No money for noone.")
    elif player_final_score == 21:
            return (f"Your score: {player_final_score} --> Blackjack! You Won!")
    elif player_final_score > croupier_final_score:
        return (f"Your score: {player_final_score} | Croupier score: {croupier_final_score} --> You Won!")
    elif croupier_final_score > player_final_score and croupier_final_score <= 21:
        return (f"Your score: {player_final_score} | Croupier score: {croupier_final_score} --> Croupier Won!")
    elif player_final_score < croupier_final_score and croupier_final_score > 21:
        return (f"Your score: {player_final_score} | Croupier score: {croupier_final_score} --> You Won!")
    elif player_final_score == croupier_final_score and player_final_score <= 21:
        return (f"Your score: {player_final_score} | Croupier score: {croupier_final_score} --> It's a draw!")


play_again = "yes"
while play_again == "yes" or play_again == "y" or play_again == "Yes" or play_again == "YES":
    deck = create_deck(colors, values)
    deck = shuffle_deck(deck)

    print("Let's play Blackjack! 🎰")
    if(len(deck)==52):
        print("We have correct deck containing of 52 cards of 4 colours and 13 values 🃏")
        # print(create_deck(colors, values))
    else: 
        print("You have lost some cards! Check your deck once again!")

    print("---")
    print("Cards have been shuffled 🔀")
    # print(shuffled_deck(deck))
    player_cards, croupier_cards, player_score, croupier_score = card_reveal(deck)


    print(card_reveal_info(player_cards, croupier_cards, player_score))
    print("---")
    print("Stay or Draw? 🤔")
    player_decision = ""
    while player_score < 21 and player_decision != "s":
        player_decision = input("Type s to STAY and d to DRAW: ")
        # print(player_decision)
        if player_decision == "s":
            print_string = f"Your final score is {player_score}"
            print(print_string)
        elif player_decision == "d":
            new_card = extra_draw(deck)
            player_cards.append(new_card)
            player_score = score_count(player_cards)
            print_string = f"You got {new_card} and now have {player_cards} with score: {player_score}"
            print(print_string)
        else:
            print("Invalid input. Try again.")

    print(croupier_second_card_reveal_info(croupier_cards[1], croupier_score))

    while croupier_score < 17:
        croupier_decision_data = croupier_decision(croupier_score)
        if croupier_decision_data == "draw":
            croupier_extra_card = draw_card(deck)
            croupier_cards.append(croupier_extra_card)
            croupier_score = score_count(croupier_cards)
        print(f"His cards are now: {croupier_cards}")
        print(f"Now croupier score is: {croupier_score}")

    # print(player_score)
    # print(croupier_score)
    print(result(player_score, croupier_score))

    play_again = input("Are we playing one more time? Type yes or no: ")
    if play_again == "yes" or play_again == "y" or play_again == "Yes" or play_again == "YES":
        print("Shuffling the deck for the next round")
    else:
        print("See you again my friend!")
        print(f"Your balance is x. Go back tommorow for a fresh free bet!")
