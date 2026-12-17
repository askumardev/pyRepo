# Aggregation

# Explanation:
# Aggregation is a has-a relationship where child objects can exist independently.

class Player:
    def __init__(self, name):
        self.name = name


class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players


players = [Player("Asha"), Player("Ravi")]
team = Team("Python Team", players)
print(team.name, [player.name for player in team.players])

# python3 Basics/oops/21_aggregation.py
