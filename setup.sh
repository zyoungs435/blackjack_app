echo "Setup Script,"
python manage.py makemigrations;
python manage.py migrate;
echo "from blackjack_game.utils import create_deck; create_deck()" | python manage.py
