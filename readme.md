# Set Up #
The Blackjack Game Runs inside a docker container so the first step is to ensure
that docker is installed and the computer is set up to allow for dockerized containers
to run (enabling hyper V) installing the docker desktop app may be helpful.

Once the computer is set up. The Blackjack container can be initilized through the CLI.
Navigating to the projects root folder, the commands **Docker Compose build** will create
the container (this may take a few minutes initially) followed by **Docker Compose up** which
will start the container.

The container will create an initial admin account with the login credentials of *username: admin, password: admin*
this account can be used to access the administrative section as well as the blackjack gameplay section. Login is required to interact with both these systems. During this build phase errors may appear related to this account creation. While the errors are acknowledged, the results of those errors are indeterminate and the program appears to function as expected. The source is belived to be an interaction between the creation of the admin user account and a subsequent player instance associated with the account.

New accounts can be made through the administrative backend as well as interactions with ongoing games (though this is not recommended). The player object is an extension of the users and are created automatically when a new user is created, so creation of a player object is unnecessary.

# Game Features #

## Gameplay ##

Gameplay follows the casino style of blackjack where the dealer reveals only one card. Each game consists of a shoe containing six decks and a new shoe is created on each new game. The game supports standard play with win and bust rules. The game also supports naturals were the player, dealt a 21 and beats the dealer, recives one and one half times the amount bet as well as thier original bet, otherwise the player recives thier bet back and the houses match. The player may wager up to thier purse value, if thier purse is completly exhausted they will be "gifted" an additional thousand to continue play. Play is simple, the player may eaither request another card (hit) or abstain from a card (stand) once the player stands, the dealer will revealthier card then deal themselves cards until they reach at least a score of 17, at which point they stand. If a player is dealt a natural, the dealer automatically deals themselve up to a hand with a value of at least 17 before standing. If a tie (push) is the outcome. The player recives thier bet back back.

The game does not support splits, double downs and insurance. Logout will reveal player stats, these include total winnings, total losses and secret debt, debt incured when you run out of money (the thousand dollar increase when you have a zero purse). Once a bet has been placed and before a game starts it is not recommended to close the page until after the initial hand has been delt as the bet amount will be lost. Logout on the placeing bets page is safe as thier is no ongoing game. Logout during a game will also forefit the bet placed. 