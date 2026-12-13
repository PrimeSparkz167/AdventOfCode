import sys
file_name_given="07.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n")
def main():
    inp=[(len(line.split()),line.split()) for line in inputs]
    inp.sort(key=lambda x:(x[0]<<8)+ord(x[1][0][0]))
    mymap:dict[str:tuple[int,int]]={}
    unproccesed=[]
    for l,words in inp:
        if(l==4):
            mymap[words[0]]=tuple(map(int,words[3].split(",")))
        elif(l==5):
            if(words[4] in mymap):
                t=tuple(map(int,words[2].split(",")))
                mymap[words[0]]=(mymap[words[4]][0]+t[0],mymap[words[4]][1]+t[1])
            else:
                unproccesed.append((l,words))
        elif(l==6):
            if(words[3] in mymap and words[5] in mymap):
                mymap[words[0]]=((mymap[words[3]][0]+mymap[words[5]][0])/2,(mymap[words[3]][1]+mymap[words[5]][1])/2)
            else:
                unproccesed.append((l,words))
    still=[]
    while("SHOVEL" not in mymap):
        print(len(unproccesed))
        for l,words in unproccesed:
            if(l==5):
                if(words[4] in mymap):
                    t=tuple(map(int,words[2].split(",")))
                    mymap[words[0]]=(mymap[words[4]][0]+t[0],mymap[words[4]][1]+t[1])
                else:
                    still.append((l,words))
            elif(l==6):
                if(words[3] in mymap and words[5] in mymap):
                    mymap[words[0]]=((mymap[words[3]][0]+mymap[words[5]][0])/2,(mymap[words[3]][1]+mymap[words[5]][1])/2)
                else:
                    still.append((l,words))
        unproccesed=[]
        for l,words in still:
            if(l==5):
                if(words[4] in mymap):
                    t=tuple(map(int,words[2].split(",")))
                    mymap[words[0]]=(mymap[words[4]][0]+t[0],mymap[words[4]][1]+t[1])
                else:
                    unproccesed.append((l,words))
            elif(l==6):
                if(words[3] in mymap and words[5] in mymap):
                    mymap[words[0]]=((mymap[words[3]][0]+mymap[words[5]][0])/2,(mymap[words[3]][1]+mymap[words[5]][1])/2)
                else:
                    unproccesed.append((l,words))
        still=[]  
    print(mymap["SHOVEL"])
if __name__ == "__main__":
    main()