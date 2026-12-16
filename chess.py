import clear as c
import functions as func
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
c.block()
M = header.index("moves")
firsts = {}
for game in games:
    first = game[M].split()[0]
    if first in firsts:
        firsts[first] = firsts[first] + 1
    else:
        firsts[first] = 1

print(len(firsts))
c.block()
pairs_first = []
for move in firsts:
    pairs_first.append((firsts[move], move))

pairs_first.sort(reverse=True)

for i in range(3):
    count, move = pairs_first[i]
    print(f"{i + 1}, {move:<4} {count:>6}")

c.block()

pairs_rare = []
for move in firsts:
    pairs_rare.append((firsts[move], move))

pairs_rare.sort(reverse=False)

for i in range(3):
    count, move = pairs_rare[i]
    print(f"{i + 1}, {move:<4} {count:>6}")

c.block()

O = header.index("opening_name")

white_wins = {}
black_wins = {}
for game in games:
    opening = game[O]
    if game[W] == "white":
        if opening in white_wins:
            white_wins[opening] += 1
        else:
            white_wins[opening] = 1
    if game[W] == "black":
        if opening in black_wins:
            black_wins[opening] += 1
        else:
            black_wins[opening] = 1

print("WHITE")
func.top(white_wins,3)
print("BLACK")
func.top(black_wins,3)
c.block()

WI = header.index("white_id")
BI = header.index("black_id")

players = {}
for game in games:
    for name in (game[WI], game[BI]):
        if name in players:
            players[name] += 1
        else:
            players[name] = 1

print(len(players))
func.top(players,5)
c.block()
once = 0
for name in players:
    if players[name] == 1:
        once += 1

percent_once = once / len(players) * 100
print(f"Players: {len(players):,}")
print(f"Once: {once:,}")
print(f"Percent Once: {percent_once:.1f}%")
c.block()
WR = header.index("white_rating")
BR = header.index("black_rating")

decisive = 0
upsets = 0
for game in games:
    winner = game[W]
    white = int(game[WR])
    black = int(game[BR])
    if winner != "draw":
        decisive += 1
        if  (winner == "white" and white < black) or \
            (winner == "black" and black < white):
            upsets += 1

print(f"{upsets:,} of {decisive:,}")
print(f"{upsets / decisive * 100:.1f}%")
c.block()
greater = 0
greater_upset = 0
for game in games:
    winner = game[W]
    gap = int(game[WR]) - int(game[BR])
    if winner != "draw" and (gap >= 300 or gap <= -300):
        greater += 1
        if winner == "white" and gap <= -300:
            greater_upset += 1
        if winner == "black" and gap >= 300:
            greater_upset += 1

print(f"Big gap games : {greater:,}")
print(f"Big upset games : {greater_upset:,}")
print(f"Percent :  {greater_upset/greater*100:.1f}%")
c.block()

top_move = ""
for move in firsts:
    if top_move == "" or firsts[move] > firsts[top_move]:
        top_move = move

n = len(games)
print("=" * 34)
print(f"{'LICHESS REPORT':^34}")
print("=" * 34)
print(f"{'Games':<20}{n:>14,}")
print(f"{'Players':<20}{len(players):>14,}")
print("-" * 34)
print(f"{'White wins':<20}{wins['white'] / n * 100:>13.1f}%")
print(f"{'Black wins':<20}{wins['black'] / n * 100:>13.1f}%")
print(f"{'Draws':<20}{wins['draw'] / n * 100:>13.1f}%")
print("-" * 34)
print(f"{'Ends by resign':<20}{ends['resign'] / n * 100:>13.1f}%")
print(f"{'Average Turns':<20}{total / n:14.1f}%")
print(f"{'Top first move':<20}{top_move:>14}")
print(f"{'Played Once':<20}{once / len(players)* 100:>13.1f}%")
print(f"{'Upsets':<20}{upsets / decisive * 100:>13.1f}%")
print("=" * 34)