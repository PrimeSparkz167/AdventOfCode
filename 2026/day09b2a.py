import sys
from pathlib import Path
CONNECTIONS= {
        "|": ((-1, 0), (1, 0)),
        "-": ((0, -1), (0, 1)),
        "F": ((1, 0), (0, 1)),
        "7": ((1, 0), (0, -1)),
        "L": ((-1, 0), (0, 1)),
        "J": ((-1, 0), (0, -1)),
    }
CELL_COST={"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS:list[tuple]=[(-1,0),(1,0),(0,1),(0,-1)]
def read_grid(filename:str)->tuple[list[list[str]],str]:
    sys.stdin = open(Path(__file__).with_name(filename))
    raw_text = sys.stdin.read().strip()
    lines = raw_text.splitlines()
    for index, line in enumerate(lines):
        lines[index] = list(line)
    return (lines,raw_text)
def main ():
    grid,raw_text=read_grid("09.in")
    n_row=len(grid)
    n_col=len(grid[0])
    n_cells = n_row * n_col - raw_text.count("#")
    grid=solve(grid,n_cells)
    print(score(grid))
def solve(grid:list[list[str]],n_cells:int)->list[list[str]]:
    def opposite(t:tuple[int,int])-> tuple[int,int]:
        return (-t[0],-t[1])
    def cell_at(r:int,c:int)->str:
        if(r<0 or c<0 or r>=len(grid) or c>=len(grid[0])):
            return "#"
        else:
            return grid[r][c]
    def candidates_for(r:int,c: int,check_loops: bool)->set[str]:
        possible=set(CONNECTIONS)
        for direction in DIRECTIONS:
            neighbour = cell_at(r+direction[0], c+direction[1])
            if neighbour != ".":
                possible = {candidate for candidate in possible if (direction in CONNECTIONS[candidate]) ==(opposite(direction) in CONNECTIONS.get(neighbour, ()))}
        if check_loops and len(possible)==2:
            return narrow_by_loop(r,c,possible)
        else: return possible
    def narrow_by_loop(r:int,c:int,possible: set[str])-> set[str]:
        first, second = possible
        shared= set(CONNECTIONS[first]) & set(CONNECTIONS[second])
        if (len(shared)==1):
            dr,dc=shared.pop()
            cr,cc=r+dr,c+dc
            walked=0
            while cell_at(cr,cc) in CONNECTIONS:
                walked+=1
                dir1,dir2=CONNECTIONS[cell_at(cr,cc)]
                dr,dc=(dir1[0]+dir2[0]+dr,dir1[1]+dir2[1]+dc)
                cr+=dr
                cc+=dc
            if walked+2<n_cells:
                return {candidate for candidate in possible if (cr-r,cc-c) not in CONNECTIONS[candidate]}
        return possible
    checkLoops=False
    change=True
    while True:
        change:bool = False
        for r,row in enumerate(grid):
            for c,tile in enumerate(row):
                if tile == ".":
                    possible = candidates_for(r,c,checkLoops)
                    if len(possible) == 1:
                        grid[r][c] = possible.pop()
                        change = True
        if checkLoops and not change:
            return grid
        checkLoops = not change
def score(grid:list[list[str]])->int:
    return sum(
        (1 + r + c*1000) * CELL_COST.get(tile, 0)
        for r, row in enumerate(grid)
        for c, tile in enumerate(row)
    )
if __name__ =="__main__":
    main()