player_Name = input("Enter Player Name:")
_noOfGamesPlayed = int(input("Enter the Number of Games Played:"))
total_score = int(input("Enter the Total Score:"))

avg_score =  total_score / _noOfGamesPlayed

print(f"Player : {player_Name}")
print(f"Games Played: {_noOfGamesPlayed}")
print(f"Total Score: {total_score}")
print(f"Average Score: {avg_score}")