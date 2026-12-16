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
c.block()
for side in wins:
    percent = wins[side] / len(games) * 100
    print(f"{side:<6} {wins[side]:>7,} {percent:5.1f}%")
c.block()
V = header.index("victory_status")
ends = {}

for game in games:
    sided = game[V]
    if sided in ends:
        ends[sided] = ends[sided] + 1
    else:
        ends[sided] = 1
print(ends)
c.block()
for sided in ends:
    percentage_ends = ends[sided] / len(games) * 100
    print(f"{sided:<10} {ends[sided]:>7,} {percentage_ends:5.1f}%")
c.block()
T = header.index("turns")
total = 0
shortest = int(games[0][T])
longest = int(games[0][T])
for game in games:
    turns = int(game[T])
    total = total + turns
    if turns < shortest:
        shortest = turns
    if turns > longest:
        longest = turns

print(f"Average: {total / len(games):.1f}")
print(f"Shortest: {shortest}")
print(f"Longest: {longest}")
c.block()
short = {}
for game in games:
    if int(game[T]) <= 5:
        sider = game[V]
        if sider in short:
            short[sider] = short[sider] + 1
        else:
            short[sider] = 1

print(short)