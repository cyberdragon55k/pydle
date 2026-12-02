
g = ['rrrrr', 'rgygr', 'wooow', 'wwoww', 'wowow']

c = {'r':'red', 'g':'gray', 'y':'yellow', 'o':'orange', 'w':'white'}

for x in range(5):
    for y in range(5):
        t = '|' if y == 1 and x in (1, 3) else '^^' if x == 2 and y == 1 else ''
        pydle(x, y, t, c[g[y][x]])
