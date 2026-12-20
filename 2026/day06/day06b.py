import sys
import numpy as np
#import z3

file_name_given="06.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
class Node:
    def __init__(self,id:int):
        self.id=id
        self.num=0
        self.chil=set()
        self.layer=0
    def lay(self,l):
        self.layer=l
    def add(self,id: int):
        self.chil.add(id)
        self.num=len(self.chil)
    def __str__(self):
        return f"{self.id=},{self.num=}"
def main():
    nodes:list[Node]=[Node(i) for i in range(len(inputs)<<1)]
    maxn=0
    for line in inputs:
        dash=line.split("-")
        coms=list(map(int,dash[1].split(",")))
        id=int(dash[0])
        maxn=max(max(maxn,id),max(coms))
        for c in coms:
            nodes[id].add(c)
            nodes[c].add(id)
    nodes=nodes[1:maxn+1]
    nodes.sort(key=lambda x:x.num)
    layers=[set() for _ in range(maxn+3)]
    noder=[0 for _ in range(maxn+1)]
    for node in nodes:
        if(node.num==3):
            layers[1].add(node.id)
            node.lay(1)
        elif(node.num==2):
            layers[0].add(node.id)
        noder[node.id]=node
        #print(node.__str__())
    i=1
    while(len(layers[i])>1):
        #print(len(layers[i]))
        for id in layers[i]:
            for nextid in noder[id].chil:
                if(noder[nextid].num==4 and nextid not in layers[i] and nextid not in layers[i-1]):
                    layers[i+1].add(nextid)
                    noder[nextid].lay(i+1)
        #print("layer",i,"has",len(layers[i]),"nodes" )
        i+=1
    centre_id=layers[i].pop()
    print(i)
    
    #print(np.sum([len(layers[j]) for j in range(maxn)]))
    goal_dist=[0,0,0,0]
    mid_dist=[0,0,0,0]
    for j in range(1,4):
        newt=[(j,0)]
        vis=set()
        p=False
        for id,dist in newt:
            if(id in vis):
                continue
            if(id==2026 or id==centre_id):
                if(id==2026):
                    goal_dist[j]=dist
                elif(id==centre_id):
                    mid_dist[j]=dist
                if(p):
                    break
                else:
                    p=True
            vis.add(id)
            for nextid in noder[id].chil:
                if(nextid not in vis):
                    newt.append((nextid,dist+1))
    knownlay=[noder[2026].layer]+[noder[j].layer for j in range(1,4)]+[noder[centre_id].layer]
    A=(47,30)
    B=(29,59)
    C=(56,35)
    print(knownlay)
    def adist(x,y,a,b):
        return abs(x-a)+abs(y-b)
    def laydist(x,y,a,b):#Only works between centre x,y and point a,b 
        return max(abs(x-a),abs(y-b))
    def findab_arith(t:tuple[tuple[int,int]],goal:list[int])-> set[tuple[int,int]]:
        candidates=set()
        for x in range(max(max(c for c in ty)for ty in t)<<1):
            for y in range(max(max(c for c in ty)for ty in t)<<1):
                if(all(adist(x,y,t[i][0],t[i][1])==goal[i+1] for i in range(3))):
                    candidates.add((x,y))
        return candidates
    def findab_layers(t:tuple[tuple[int,int]])-> set[tuple[int,int]]:
            candidates=set()
            for x in range(max(max(c for c in ty)for ty in t)<<1):
                for y in range(max(max(c for c in ty)for ty in t)<<1):
                    if(all(laydist(x,y,t[i][0],t[i][1])==knownlay[4]-knownlay[i+1] for i in range(3))):
                        candidates.add((x,y))
            return candidates
    #print(goal_dist)
    candidates_X=findab_arith((A,B,C),goal_dist)
    candidates_C=findab_arith((A,B,C),mid_dist)
    candidateslay_C=findab_layers((A,B,C))
    mid= (candidateslay_C & candidates_C).pop()
    #print(mid)
    #print(f"{candidates_C=},{candidates_X=},{candidateslay_C=}")
    for x,y in candidates_X:
        if laydist(x,y,mid[0],mid[1])==knownlay[4]-knownlay[0]:
            print(f"{x},{y}")
if __name__ == "__main__":
    main()