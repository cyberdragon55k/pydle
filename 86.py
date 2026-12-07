grid=['wbbbw','wbwbw','wwbww','wbwrw','bwwwr']
colors={'b':'brown','r':'red','w':'white'}
for x in range(5):
    for y in range(5):
        pydle(x,y,'',colors[grid[y][x]])
