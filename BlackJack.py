import random

listOfNumbers = ["Ace", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King"]
suits = ["hearts", "clubs", "spades", "diamonds"]


player = {
    "balance": 0,
    "cards": []
}

dealer = {
    "cards": []
}


def genDeck(amountOfCards=52):
    cards = []
    for i in range(amountOfCards):
        cards.append(i)
    #print(cards)
    random.shuffle(cards)

    return(cards)
#generer en liste med 52 verdier

def getCardName(card):
    card_number = card % 13
    card_suit = (card - 1) // 13
    #print(card_number,card_suit)
    name = listOfNumbers[card_number] + " of " + suits[card_suit]
    return name


def handValue(hand=player):
    total = 0
    ones = 0

    for card in hand["cards"]:
        cardvalue = (card) % 13
        if cardvalue == 0:  # ace
            ones += 1
            total += 1
        elif cardvalue >= 10:  # jack, queen, king
            total += 10
        else:
            total += cardvalue+1

    # regner ut verdien av essene
    while ones > 0:
        if total + 10 <= 21:
            total += 10
        ones -= 1

    return total


def cardsInHand(hand=player):
    string = "\n"
    for card in hand["cards"]:
        string += f"- {getCardName(card)}\n"
    return string


def playerDraw():
    player["cards"].append(deck[-1])
    #print(deck[-1])
    deck.pop()
    return(getCardName(player["cards"][-1]))


def dealerDraw():
    dealer["cards"].append(deck[-1])
    #print(getCardName(deck[-1]))
    deck.pop()
    return (getCardName(dealer["cards"][-1]))


def newGame():
    player["balance"] = 5
    player["cards"] = []
    dealer["cards"] = []
#Setter chips til 5 og lager to tomme lister for kort på hånd


while 1:
    startGame = input("Welcome to BlackJack 3000, are you ready to play\n1 = Yes \n2 = No\n")
    if startGame == "2":
        exit("Okay, have a nice day!")
    elif startGame == "1":
        break
    else:
        print("NOT ALLOWED")

newGame()
deck = genDeck()


while player["balance"] > 0:
    if len(deck) < 10:
        deck = genDeck()
    player["cards"] = []
    dealer["cards"] = []
    print(f"You currently have {player["balance"]} chips")
    betsize = int(input("How many do you want to bet\t"))
    if betsize > player["balance"]:
        print("You do not have enough chips for that")
        continue
    print(f"You bet {betsize} out of your stash of {player["balance"]} chips.")
    player["balance"] -= betsize
    dealerDraw()
    dealerDraw()
    print(f"You have been dealt a {playerDraw()}")
    print(f"You have been dealt a {playerDraw()}")
    print(f"The dealer has a {getCardName(dealer["cards"][0])} visible")
    print(f"Your current hand is {cardsInHand()}It holds a value of {handValue()}")
    if handValue(player) == 21:
        print(f"Blackjack!, you win double your bet of {betsize} for a prize of {betsize * 3}, your new balance is {player["balance"] + (betsize * 3)}")
        player["balance"] += betsize * 3
        continue
    while handValue(player) < 21:
        hitOrStand = input("Do you want to hit or stand?\n1 - Hit \n2 - stand\n")
        if hitOrStand == "1":
            print(f"You have ben dealt a {playerDraw()}")
            print(f"Your hand current hand is {cardsInHand()}It holds a value of {handValue()}")
        elif hitOrStand == "2":
            break
        else:
            print("NOT ALLOWED")

    if handValue(player) > 21:
        print("Your hand now has a value of over 21 and you bust")
        continue
    elif handValue(player) == 21:
        pass
    print(f"The dealer's hidden card is a {getCardName(dealer["cards"][1])}")
    #print(f"the dealer's hand has a value of {handValue(dealer)}")
    while handValue(dealer) < 17:
        print(f"the dealer draws a {dealerDraw()}")
        #print(f"the dealer's hand now has a value of {handValue(dealer)}")
    print(f"The dealers current hand is {cardsInHand(dealer)}It holds a value of {handValue(dealer)}")
    if handValue(dealer) == handValue(player):#dealer og spiller samme verdi
        print(f"the dealer has a hand of {handValue(dealer)}, you have the hand of {handValue(player)}, it is a draw. Your chips have been returned")
        player["balance"] += betsize
    elif handValue(dealer) > 21: #dealer mer en 21
        print(f"The dealer's hand has a value of {handValue(dealer)}, the dealer busts. You win {betsize * 2} chips, your new chipcount is {player["balance"] + (betsize * 2)}")
        player["balance"] += betsize * 2
    elif handValue(dealer) > handValue(player):#dealer mer enn spiller
        print(f"The dealer has a handvalue of {handValue(dealer)}, you have a handvalue of {handValue(player)}. The dealer wins, you loose the bet of {betsize}. Your new total is {player["balance"]}")
    else:
        print(f"Your hand has a value of {handValue(player)} and the dealer's handvalue is {handValue(dealer)}, your bet of {betsize} has ben doubled to {betsize *2} and has been added to your balance. The new total is {player["balance"]+(betsize * 2)}")
        player["balance"] += betsize *2
    while player["balance"] > 0:
        userInput = input(f"Do you want to play another round\n1 = yes\n2 = no\n")
        if userInput == "1":
            break
        elif userInput == "2":
            print(f"Thank you for playing BlackJack 3000")
            exit()
        else:
            print(f"NOT ALLOWED")
print(f"You are out of chips, come back when you have more money")

