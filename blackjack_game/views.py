from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from blackjack_game.gameplay import initialdeal, getplayerhit, dealerplay, returncurrentgame, dealernatural, settlecash
from blackjack_game.models import Player, BlackJackGame

@login_required
def bets(request):
    print("Bets Triggered")
    targeturl = "bet.html"
    player = Player.objects.get(user = request.user)
    result = {'purse' : player.purse,
              'message': "Place your Bet!"}
    if player.purse <= 0:
        player.purse = player.purse + 1000
        player.secrectdebt = player.secrectdebt + 1000
        result = {'purse' : player.purse,
                  'message' : "You made the Loan Sharks Happy! A Grand has been added"}
    if request.method == "POST":
        try:
            bet = float(request.POST.get("bet"))
        except ValueError:
            bet = 0.00
        if abs(bet) > player.purse:
            result = {'purse' : player.purse,
                    'message': "Insufficent Funds!"}
        else:
            player.purse = player.purse - abs(bet)
            player.betontable = abs(bet)
            player.save()
            result = {'purse' : player.purse,
                    'message': "Insufficent Funds!"}
            targeturl = "betplace.html"
    return render(request, targeturl, result)

@login_required
def blackjack(request):
    print(request)
    player = Player.objects.get(user = request.user)
    if request.method != "POST":
        if BlackJackGame.objects.filter(gameUUID = player.currentgame).exists():
            result = returncurrentgame(player)
        else:
            result = initialdeal(player)
        game = BlackJackGame.objects.get(gameUUID = player.currentgame)
        if result['gamestate'] == 'natural':
            game.natural = True
            result = dealernatural(player)
    if request.method == "POST":
        game = BlackJackGame.objects.get(gameUUID = player.currentgame)
        action = request.POST.get("action")
        if action == "hit":
            result = getplayerhit(player)
        elif action == "stay":
            result = dealerplay(player)
    if result['gamestate'] == "continue":
        targeturl = "blackjack.html"
    else:
        print("Concluded")
        settlecash(player, game, result)
        targeturl = "outcome.html"
        game.delete()
    return render(request, targeturl, result)

@login_required
def logout_view(request):
    player = Player.objects.get(user = request.user)
    if BlackJackGame.objects.filter(gameUUID = player.currentgame).exists():
        game = BlackJackGame.objects.get(gameUUID = player.currentgame)
        player.totallosses = player.totallosses + game.gamepot
        game.delete()
    result = {"winning" : player.totalwinning,
                  "losses" : player.totallosses,
                  "debt" : player.secretdebt}
    logout(request)
    return render(request, 'logout.html', result)