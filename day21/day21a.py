import sys
from math import ceil

def grid2str(grid):
    s = ""
    for i in range(len(grid)):
        for j in grid[i]:
            s += str(j)
        if i < len(grid) - 1:
            s += '/'
    return s

def str2grid(s):
    s.split('/')
    m = []
    for i in range(len(s)):
        m.append([])
        for j in range(len(s[i])):
            m[i].append(s[i][j])
    return m

def rotate(s):
    m = s.split('/')
    n = []
    for i in range(len(m)):
        n.append([])
        for j in range(len(m[i])):
            n[i].append(m[i][j])
    n = list(zip(*reversed(n))) #rotates cw
    return grid2str(n)

def flip(s):
    m = s.split('/')
    n = []
    for i in range(len(m)):
        n.append([])
        for j in range(len(m[i])):
            n[i].append(m[i][(len(m[i]) - 1) - j])
    g = grid2str(n)
    return g

# start script
rules = dict()
with open(sys.argv[1], 'r') as f: # reading in rules and storing permutations
    for line in f:
        rule = line.strip().split(" => ")
        match = rule[0]
        rewrite = rule[1]
        for i in range(4): #save all rotations and their flipped forms
            rules[match] = rewrite # save rule
            rules[flip(match)] = rewrite
            match = rotate(match)

pic = [['.', '#', '.'], ['.', '.', '#'], ['#', '#', '#']]
#pic = ".#./..#/###"
for _ in range(5):
    print(pic)
    n = 0
    if len(pic)%2 == 0: # break up into 2x2 squares
        n = 2
    else: #break up into nxn squares
        n = 3
    sub = []
    for i in range(0, len(pic), n): # this many squares need 'enchancing'
        for j in range(0, len(pic), n):
            s = ""
            for x in range(i, i+n):
                for y in range(j, j+n):
                    s += pic[x][j]
                if x < i + 2: # could be off by 1
                    s += '/'
            sub.append(s)
    for e in range(len(sub)): # do substitutions
        print(sub)
        sub[e] = rules[sub[e]]
    s = ""
    if len(sub) == 1:
        pic = str2grid(sub[0])
        continue
    for i in range(0, len(sub), len(sub)//n): # n rows
        rows = [] # rows of matrices we are about to see
        for row in range(n): # add each row to their own array for flatterning
            for j in range(len(sub)//n): # all the parts on the row
                s += sub[i+j].split('/')[row] + '/'
    pic = str2grid(s[:-1]) # take away last /
print(grid2str(pic).count('#'))
