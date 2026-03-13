from blackjack_game.models import BlackJackGame
from blackjack_game.utils import shoe, processhand

def initialdeal(player):
    game = BlackJackGame.objects.create()
    game.gamestart = True
    game.gamepot = player.betontable
    player.betontable = 0.00
    game.shoe = shoe(game.shoesize, game.shuffles)
    game.dealerhand.append(game.shoe.pop())
    game.playerhand.append(game.shoe.pop())
    game.dealerflipedcard.append(game.shoe.pop())
    game.playerhand.append(game.shoe.pop())
    game.save()
    player.currentgame = game.gameUUID
    player.save()
    result = processhand(game, player)
    game.save()
    logentry = ("Initial Game Run, Game Results ", result)
    print(logentry)
    return result

def getplayerhit(player):
    game = BlackJackGame.objects.get(gameUUID = player.currentgame)
    game.playerhand.append(game.shoe.pop())
    result = processhand(game, player)
    game.save()
    return result

def dealerplay(player):
    game = BlackJackGame.objects.get(gameUUID = player.currentgame)
    game.dealerplay = True
    game.dealerhand.append(game.dealerflipedcard.pop())
    result = processhand(game, player)
    if game.dealertotal < 17:
        while game.dealertotal < 17:
            game.dealerhand.append(game.shoe.pop())
            result = processhand(game, player)
            if result["gamestate"] != 'continue':
                break
    else:
        result = processhand(game, player)
    game.save()
    return result

def dealernatural(player):
    game = BlackJackGame.objects.get(gameUUID = player.currentgame)
    game.natural = True
    game.dealerplay = True
    game.dealerhand.append(game.dealerflipedcard.pop())
    result = processhand(game, player)
    game.save()
    return result

def returncurrentgame(player):
    game = BlackJackGame.objects.get(gameUUID = player.currentgame)
    json = processhand(game, player)
    game.save()
    return json

def settlecash(player,game,result):
    if result['gamestate'] == "bust":
        player.totallosses = player.totallosses + (game.gamepot)
    if result['gamestate'] == "win":
        player.totalwinning = player.totalwinning + (game.gamepot)
        player.purse = player.purse + (game.gamepot * 2)
    if result['gamestate'] == "natural win":
        player.totalwinning = player.totalwinning + (game.gamepot * 1.5)
        player.purse = player.purse + (game.gamepot * 1.5) + (game.gamepot)
    if result['gamestate'] == 'push':
        player.purse = player.purse + (game.gamepot)
    player.save()