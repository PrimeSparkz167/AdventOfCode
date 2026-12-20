import sys
from collections import deque
from heapq import heappush,heappop
import math
file_name_given="10.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
regions = inf.read().strip().split('\n\n')
print(regions)
def make_maze(inp:list[str])->tuple[list[list[int]],list[tuple[int]]]:
    graph=[[] for _ in range(10000)]
    starts=[]
    ends=[]
    inp=inp.split("\n")
    for i,line in enumerate(inp[1:-1]):
        for j,char in enumerate(line[1:-1]):
            coor=i+j*100
            if(char=="@"):
                starts.append(coor)
            if(char in ".@S"):
                if(inp[i][j+1]!="#"):
                    graph[coor].append(coor-1)
                else:
                    graph[coor].append(coor)
                if(inp[i+1][j]!="#"):
                    graph[coor].append(coor-100)
                else:
                    graph[coor].append(coor)
                if(inp[i+1][j+2]!="#"):
                    graph[coor].append(coor+100)
                else:
                    graph[coor].append(coor)
                if(inp[i+2][j+1]!="#"):
                    graph[coor].append(coor+1)
                else:
                    graph[coor].append(coor)
            if char=="S":
                ends.append(i+j*100)
    return (graph,list(zip(starts,ends)))
def solve_maze(maze:list[list[int]],pairs: list[tuple[int]])->int:
    dists=[-1]*10000
    starts=tuple([pair[0] for pair in pairs])
    ends=tuple([pair[1] for pair in pairs])
    queue:deque[int]=deque(list(ends))
    for s in ends:
        dists[s]=0
    while queue:
        p=queue.popleft()
        for move in maze[p]:
            q=move
            if dists[q]==-1:
                dists[q]=1+dists[p]
                queue.append(q)
    def heuristic(state: list[int])->int:
        return max([dists[p] for p in state])
    sh=heuristic(starts)
    queue2:list[tuple[int,int,int,tuple[int]]]=[(sh,sh,0,starts)]
    best={starts:0}
    while queue2:
        f,h,g,state=heappop(queue2)
        if(g!=best[state]):
            continue
        if h==0:
            return g
        ng=g+1
        for i in range(4):
            succ=tuple(maze[p][i] for p in state)
            if succ==state:
                continue
            if ng>=best.get(succ,float("inf")):
                continue
            best[succ]=ng
            nh=heuristic(succ)
            heappush(queue2,(ng+nh,nh,ng,succ))
def main():
    ans=[]
    for region in regions:
        maze,pairs=make_maze(region)
        #print(maze)
        ans.append(solve_maze(maze,pairs))
    print(math.prod(ans))
if __name__ == "__main__":
    main()
