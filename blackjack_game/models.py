import uuid
from django.db import models
from django.contrib.auth.models import User

class BlackJackGame(models.Model):
    gameUUID = models.UUIDField(primary_key=True, default=uuid.uuid4, editable = False, unique=True)
    shoesize = models.IntegerField(default=6) 
    shuffles = models.IntegerField(default=16)
    playertotal = models.IntegerField(default=0)
    dealertotal = models.IntegerField(default=0)
    playerhand = models.JSONField(default=list)
    dealerflipedcard = models.JSONField(default=list)
    dealerhand = models.JSONField(default=list)
    shoe = models.JSONField(default=list)
    dealerplay = models.BooleanField(default=False)
    gamepot = models.FloatField(default = 0.00)
    natural = models.BooleanField(default= False)
    gamestart = models.BooleanField(default = False)
    
class Player(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    purse = models.FloatField(default=5000.00)
    betontable = models.FloatField(default = 0.00)
    currentgame = models.CharField(default=uuid.uuid4)
    totalwinning = models.FloatField(default=0.00)
    totallosses = models.FloatField(default = 0.00)
    secretdebt = models.FloatField(default = 0.00)
