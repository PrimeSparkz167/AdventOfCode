import sys
import math
file_name_given="10.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n")
class Foo:
    def __init__(self, graph):
        self.graph = graph

    def check_distance(self, t: tuple[int,int])->int:
        start,end=t
        queue = [(start, 0)]
        seen = set()
        for q in queue:
            node, distance = q
            if node in seen:
                continue
            seen.add(node)
            if node == end:
                return distance
            for adjacent in self.graph[node]:
                queue.append((adjacent, distance + 1))
def make_maze(inp:list[str])->tuple[list[list[int]],list[tuple[int]]]:
    h=len(inp)
    graph=[[] for _ in range(10000)]
    starts=[]
    ends=[]
    for i,line in enumerate(inp[1:-1]):
        for j,char in enumerate(line[1:-1]):
            if(char=="@"):
                starts.append(i+j*100)
            if(char in ".@S"):
                if(inp[i][j+1]!="#"):
                    graph[i+j*100].append(i-1+j*100)
                if(inp[i+1][j]!="#"):
                    graph[i+j*100].append(i+j*100-100)
                if(inp[i+1][j+2]!="#"):
                    graph[i+j*100].append(i+j*100+100)
                if(inp[i+2][j+1]!="#"):
                    graph[i+j*100].append(i+1+j*100)
            if char=="S":
                ends.append(i+j*100)
    return (graph,zip(starts,ends))
def solve_maze(maze:Foo,pairs: list[tuple[int]]):
    return sum([maze.check_distance(pair) for pair in pairs])
def main():
    ma=[]
    ans=[]
    maze=[]
    for line in inputs:
        if len(line)==0:
            graph,pairs=make_maze(ma)
            maze=Foo(graph)
            ans.append(solve_maze(maze,pairs))
            ma=[]
        else:
            ma.append(line)
    print(ans)
    print(math.prod(ans))
if __name__ == "__main__":
    main()
