import random

def create_deck():
    SUITS = ["Hearts", "Diamonds", "Spades", "Clubs"]
    FACES = [
    ('A', 'Ace', 11),
    ('2', 'Two', 2),
    ('3', 'Three', 3),
    ('4', 'Four', 4),
    ('5', 'Five', 5),
    ('6', 'Six', 6),
    ('7', 'Seven', 7),
    ('8', 'Eight', 8),
    ('9', 'Nine', 9),
    ('10', 'Ten', 10),
    ('J', 'Jack', 10),
    ('Q', 'Queen', 10),
    ('K', 'King', 10),
    ]
    
    deck = [{"suit": suit, "face": face, "name": name, "value": value}
            for suit in SUITS
            for face, name, value in FACES]
    return deck

def create_shoe(size):
    shoe = []
    i = 0
    while (i <= size - 1):
        for card in create_deck():
            shoe.append(card)
        i = i + 1
    return shoe

def shuffle_shoe(shoes, shuffles):
    shoe = create_shoe(shoes)
    i = 0
    while (i <= shuffles -1):
        random.shuffle(shoe)
        i = i + 1
    return shoe

# this is to special edge cases, otherwise it returns a normal shoe
def shoe(shoes,shuffles,test = None):
    if test == "Player Natural":
        shoe = shuffle_shoe(shoes, shuffles)
        load = [{'suit': 'Diamonds', 'face': '8', 'name': 'Eight', 'value': 8},
                {'suit': 'Diamonds', 'face': 'A', 'name': 'Ace', 'value': 11},
                {'suit': 'Diamonds', 'face': 'K', 'name': 'King', 'value': 10},
                {'suit': 'Spades', 'face': 'K', 'name': 'King', 'value': 10},
                ]
        shoe.reverse()
        for card in load:
            shoe.append(card)
    elif test == "Dealer Natural":
        shoe = shuffle_shoe(shoes, shuffles)
        load = [{'suit': 'Diamonds', 'face': '8', 'name': 'Eight', 'value': 8},
                {'suit': 'Diamonds', 'face': 'A', 'name': 'Ace', 'value': 11},
                {'suit': 'Diamonds', 'face': 'K', 'name': 'King', 'value': 10},
                {'suit': 'Spades', 'face': 'K', 'name': 'King', 'value': 10},
                ]
        for card in load:
            shoe.append(card)
    elif test == "Natural Push":
        shoe = shuffle_shoe(shoes, shuffles)
        load = [{'suit': 'Diamonds', 'face': 'A', 'name': 'Ace', 'value': 11},
                {'suit': 'Diamonds', 'face': 'A', 'name': 'Ace', 'value': 11},
                {'suit': 'Diamonds', 'face': 'K', 'name': 'King', 'value': 10},
                {'suit': 'Spades', 'face': 'K', 'name': 'King', 'value': 10},
                ]
        for card in load:
            shoe.append(card)
    else:
        shoe = shuffle_shoe(shoes, shuffles)

    return shoe

    
def processhand(game, player):
    '''we start of at zero and recount the cards each time'''
    playertotal = 0
    dealertotal = 0
    for card in game.playerhand:
        playertotal = playertotal + card['value']
    for card in game.dealerhand:
        dealertotal = dealertotal + card['value']
    playertotal = handleAce(game.playerhand, playertotal)
    dealertotal = handleAce(game.dealerhand, dealertotal)
    game.playertotal = playertotal
    game.dealertotal = dealertotal
    gamestate = determingamestate(game)
    jsonreturn = {"playerhand" : game.playerhand,
                  "dealerhand" : game.dealerhand,
                  "playertotal" : game.playertotal,
                  "dealertotal" : game.dealertotal,
                  "pot" : game.gamepot,
                  "gamestate" : gamestate,
                  "purse" : player.purse,
                  }
    return jsonreturn

def handleAce(hand, value):
    ace = 0
    for card in hand:
        if str(card['face']) == 'A':
            ace = ace + 1
    while (value > 21) and (ace > 0):
        value = value - 10
        ace = ace - 1
    return value

def determingamestate(game):
    #player goes over 21
    if (game.playertotal > 21):
        gamestate = "bust"
    #player is beat by the dealer when its the dealers turn
    elif ((game.playertotal < game.dealertotal) and (game.dealerplay == True) and (game.dealertotal <=21)):
        gamestate = "bust"
    #player gets a natural 21 on the first hand
    elif ((game.playertotal == 21) and (len(game.playerhand) == 2) and (game.natural == False)):
        gamestate = "natural"
    #final confirmation of natrual
    elif ((game.playertotal == 21) and (len(game.playerhand) == 2) and (game.dealertotal < 21) and (game.natural == True)):
        gamestate = "natural win"
    #dealer goes bust
    elif ((game.playertotal <= 21) and (game.dealertotal > 21) and (game.dealerplay == True)):
        gamestate = "win"
    #Player beats dealer after dealer can play
    elif ((game.playertotal > game.dealertotal) and (game.dealertotal >= 17) and (game.dealerplay == True)):
        gamestate = "win"
    #dealer and player are equal
    elif (game.playertotal <= 21) and (game.dealertotal <= 21) and (game.playertotal == game.dealertotal) and (game.dealerplay == True):
        gamestate = "push"
    else:
        gamestate = "continue"
    return gamestate
