from django.db.models.signals import post_save, post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
from blackjack_game.models import Player

@receiver(post_save, sender=User)
def create_player(sender, instance, created, **kwargs):
    if created:
        Player.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_player(sender, instance, **kwargs):
    if hasattr(instance, 'player'):
        instance.player.save()

def create_superuser(sender, **kwargs):
    User = get_user_model()
    User.objects.create_superuser(
        username='admin',
        email='admin@fake.com',
        password='admin'
    )
    print("Speruser created automatically.")

post_migrate.connect(create_superuser)