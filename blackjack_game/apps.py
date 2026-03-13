from django.apps import AppConfig


class BlackjackGameConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blackjack_game'

    def ready(self):
        import blackjack_game.signals