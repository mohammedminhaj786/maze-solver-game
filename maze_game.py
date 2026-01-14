import pygame
from collections import deque
import heapq
import sys

maze = [
    ['S','0','1','0'],
    ['1','0','1','0'],
    ['0','0','0','G']
]

ROWS, COLS = len(maze), len(maze[0])
CELL = 100
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL

MOVES = [(0,1),(1,0),(0,-1),(-1,0)]

def find_pos(symbol):
    for i in range(ROWS):
        for j in range(COLS):
            if maze[i][j] == symbol:
                return i, j

def valid(x, y):
    return 0 <= x < ROWS and 0 <= y < COLS and maze[x][y] != '1'

def bfs_maze():
    start = find_pos('S')
    goal = find_pos('G')
    queue = deque([(start,[start])])
    visited = set([start])

    while queue:
        (x,y),path = queue.popleft()
        if (x,y)==goal:
            return path
        for dx,dy in MOVES:
            nx,ny = x+dx,y+dy
            if valid(nx,ny) and (nx,ny) not in visited:
                visited.add((nx,ny))
                queue.append(((nx,ny),path+[(nx,ny)]))

def manhattan(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])

def astar_maze():
    start = find_pos('S')
    goal = find_pos('G')
    pq=[]
    heapq.heappush(pq,(0,start,[start]))
    visited=set()

    while pq:
        f,current,path = heapq.heappop(pq)
        if current==goal:
            return path
        if current not in visited:
            visited.add(current)
            for dx,dy in MOVES:
                nx,ny = current[0]+dx,current[1]+dy
                if valid(nx,ny):
                    g=len(path)
                    h=manhattan((nx,ny),goal)
                    heapq.heappush(pq,(g+h,(nx,ny),path+[(nx,ny)]))

pygame.init()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Maze Solver - Press B or A")

WHITE=(255,255,255)
BLACK=(0,0,0)
GREEN=(0,255,0)
RED=(255,0,0)
YELLOW=(255,255,0)

def draw_maze(path=[]):
    screen.fill(WHITE)
    for i in range(ROWS):
        for j in range(COLS):
            rect=pygame.Rect(j*CELL,i*CELL,CELL,CELL)
            if maze[i][j]=='1':
                pygame.draw.rect(screen,BLACK,rect)
            elif maze[i][j]=='S':
                pygame.draw.rect(screen,GREEN,rect)
            elif maze[i][j]=='G':
                pygame.draw.rect(screen,RED,rect)
            else:
                pygame.draw.rect(screen,WHITE,rect)
                pygame.draw.rect(screen,BLACK,rect,1)
    for (x,y) in path:
        pygame.draw.rect(screen,YELLOW,(y*CELL,x*CELL,CELL,CELL))
    pygame.display.update()

path=[]
while True:
    draw_maze(path)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_b:
                path=bfs_maze()
            if event.key==pygame.K_a:
                path=astar_maze()
