# game_score.py

# Input Collection
name = input("Enter player name: ")

# Numeric Input Processing
games_played = int(input("Enter number of games played: "))

# Score Data Entry
total_score = int(input("Enter total score: "))

# Computation
if games_played != 0:
    average_score = total_score / games_played
else:
    average_score = 0

# Output Display
print("\nPlayer:", name)
print("\nGames Played:", games_played)
print("\nTotal Score:", total_score)
print("\nAverage Score:", average_score)
