scores = {}

num_teams = int(input("Enter number of teams: "))

for i in range(num_teams):
    team = input("\nEnter team name: ")

    scores[team] = {}

    num_players = int(input(f"Enter number of players in {team}: "))

    for j in range(num_players):
        player = input("Enter player name: ")
        runs = int(input("Enter runs scored: "))

        scores[team][player] = runs

print("\nIPL Scores")
print(scores)

team_name = input("\nEnter team name to search: ")
player_name = input("Enter player name: ")

if team_name in scores and player_name in scores[team_name]:
    print(player_name, "scored", scores[team_name][player_name], "runs.")
else:
    print("Player or Team not found.")