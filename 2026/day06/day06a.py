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
    while(len(layers[i])>1):
        #print(len(layers[i]))
        for id in layers[i]:
            for nextid in noder[id].chil:
                if(noder[nextid].num==4 and nextid not in layers[i] and nextid not in layers[i-1]):
                    layers[i+1].add(nextid)
        i+=1
    print(layers[i].pop())
if __name__ == "__main__":
    main()