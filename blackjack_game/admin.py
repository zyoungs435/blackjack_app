from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from blackjack_game.models import BlackJackGame, Player

# Register your models here.

class PlayerInline(admin.StackedInline):
    model = Player
    purse = 500.00

class UserAdmin(BaseUserAdmin):
    inlines = [PlayerInline]

admin.site.register(Player)
admin.site.register(BlackJackGame)
admin.site.unregister(User)
admin.site.register(User,UserAdmin)

