import sys
from itertools import combinations
from itertools import combinations
from heapq import heappop, heappush

file_name_given="12allan.txt"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n\n\n") #First split into rooms
class Foo:#For Standard BFS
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
        return -1
class Maze:#Graph with distances for dijkstra
    def __init__(self,graph):
        self.graph:list[list[tuple[int,int]]]=graph
    def dijkstra(self, start):
        n = len(self.graph)
        dist= [float("inf")] * n
        dist[start] = 0
        queue = [(0, start)]
        while queue:
            path_len, v = heappop(queue)
            if path_len == dist[v]:
                for w, edge_len in self.graph[v]:
                    if edge_len + path_len < dist[w]:
                        dist[w]= edge_len + path_len
                        heappush(queue, (edge_len + path_len, w))
        return dist
def make_maze(grid:list[str]):#Maze construction for small nodes
    positions=dict([((r,c),i) for i ,(r,c) in enumerate((r,c) for r,row in enumerate(grid) for c,tile in enumerate(row) if tile!="#")])
    edges=[]
    graph=[[] for _ in range(len(positions))]
    for r,row in enumerate(grid):
        for c ,tile in enumerate(row):
            if(tile=="."):
                i=positions[(r,c)]
                if(r==0 or c==0 or c==len(row)-1 or r==len(grid)-1):#If at edge, take note and only one path forward
                    edges.append(i)
                    if(r==0):
                        graph[0].append(positions[(r+1,c)])
                    elif(r==len(grid)-1):
                        graph[-1].append(positions[(r-1,c)])
                    elif(c==len(row)-1):
                        graph[i].append(positions[r,c-1])
                    else:
                        graph[i].append(positions[(r,1)])
                else:#Add possible transport directions
                    if(grid[r-1][c]!="#"):
                        graph[i].append(positions[(r-1,c)])
                    if(grid[r][c+1]!="#"):
                        graph[i].append(positions[(r,c+1)])
                    if(grid[r][c-1]!="#"):
                        graph[i].append(positions[(r,c-1)])
                    if(grid[r+1][c]!="#"):
                        graph[i].append(positions[(r+1,c)])
    maze=Foo(graph)
    dists=[maze.check_distance(t) for t in combinations(edges,2)] #Top-left, Top-right,top-bot,left-right,left-bot,right-bot
    return dists
def main():
    #N=19
    #NRooms=36
    #center=N//2
    #edges=[(0,center),(center,0),(center, N-1),(N-1,center)]
    room_data = [x.split("\n\n") for x in inputs]#split into descriptor, room map, mundane map
    rooms:dict[tuple[str,int],tuple[str,list[int]]]={} #Storage
    chars=[] #Room iterator
    for room in room_data:
        dists=make_maze(room[2].split("\n"))
        chars.append(room[0][6])
        rooms[(room[0][6],0)]=(room[1],dists)
        #print(dists)
    #print(rooms)
    iters=8#8
    directions=[(-1,0,1,2),(0,-1,3,4),(1,3,-1,5),(2,4,5,-1)]#Pathlen from up, Pathlen from left, pathlen from right, pathlen from down
    for it in range(iters+1):#Testades fram till 8+1 då 8 inte funkade
        for char in chars:
            #print(char)
            room_map,dists=rooms[(char,it)]
            graph=[[] for _ in range(1600)] #Indexes are row + 20(column) + 400(dir), where dir= {up:0,left:1,right:2,down:3}
            for r,row in enumerate(room_map.split("\n")):
                for c,tile in enumerate(row):
                    _,subdists=rooms[(tile,it)]
                    i=(r+c*20)
                    for j,dir in enumerate(directions):
                        for k,p in enumerate(dir):
                            if(p!=-1 and (subdists[p]!=-1 and subdists[p]!=float("inf"))):
                                graph[i+400*j].append((i+400*k,subdists[p]))#Add internal paths
                    if(c!=0):#Add external paths
                        graph[i+400].append((i-20+800,1))
                    if(c!=18):
                        graph[i+800].append((i+20+400,1))
                    if(r!=0):
                        graph[i].append((i-1+1200,1))
                    if(r!=18):
                        graph[i+1200].append((i+1,1))
                    
            edger:list[int]=[9*20,9+400,9+18*20+800,18+9*20+1200]
            maze:Maze=Maze(graph)
            d1=maze.dijkstra(edger[0])
            d2=maze.dijkstra(edger[1])
            d3=maze.dijkstra(edger[2])
            newdists:list[int]=[d1[edger[1]],d1[edger[2]],d1[edger[3]],d2[edger[2]],d2[edger[3]],d3[edger[3]]]
            rooms[(char,it+1)]=(room_map,newdists)
    print(rooms[("T",9)][1])
if __name__=="__main__":
    main()