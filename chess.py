import clear as c
games = []
with open ("lichess_games.csv", "r") as f :
    for line in f :
            games . append ( line . strip () .split(","))

header = games . pop(0)
print ( len(games))
print ( header )
c.block()
W = header . index ( " winner ")
T = header . index ( " turns ")
first = games [0]
print ( first [ W], first [ T])
c.block()