import sys
import numpy as np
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
        self.x=0
        self.y=0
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
        noder[node.id]=node
        #print(node.__str__())
    i=1
    noder[1].x=47*3
    noder[1].y=30*3
    noder[2].x=29*3
    noder[2].y=59*3
    noder[3].x=56*3
    noder[3].y=35*3
    d=7
    while(len(layers[i])>1):
        #print(len(layers[i]))
        for id in layers[i]:
            if(id<4 or id==397 or id==2026):
                print("node",id,"is in layer",i)
            for nextid in noder[id].chil:
                if(noder[nextid].num==4 and nextid not in layers[i] and nextid not in layers[i-1]):
                    layers[i+1].add(nextid)
                    noder[nextid].lay(i+1)
        #print("layer",i,"has",len(layers[i]),"nodes" )
        i+=1
    print(np.sum([len(layers[j]) for j in range(maxn)]))
    for j in range(1,4):
        newt=[(j,0)]
        vis=set()
        for id,dist in newt:
            if(id in vis):
                continue
            vis.add(id)
            for nextid in noder[id].chil:
                if(5<=noder[nextid].layer):
                    newt.append((nextid,dist+1))
            
        print(newt)
    #print(layers[i].pop())
if __name__ == "__main__":
    main()