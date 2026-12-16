import clear as c

games = []
with open("lichess_games.csv", "r") as f:
    for line in f:
        games.append(line.strip().split(","))

header = games.pop(0)
print(len(games))
print(header)
c.block()
W = header.index("winner")
T = header.index("turns")
first = games[0]
print(first[W], first[T])
c.block()
wins = {}
for game in games:
    side = game[W]
    if side in wins:
        wins[side] = wins[side] + 1
    else:
        wins[side] = 1
print(wins)

for side in wins:
    percent = wins[side] / len(games) * 100
print(f"{side:<6} {wins[side]:>7,} {percent:5.1f}%")
