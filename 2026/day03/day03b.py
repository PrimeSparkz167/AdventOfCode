import sys
file_name_given="03.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def main():
    h=len(inputs)
    w=len(inputs[0])
    my=[]
    for r in range(h):
        l=list(inputs[r])
        for c in range(w):
            if(l[c]=="#"):
                my.append((r,c))
    #print(my)
    seta=set(my)
    sum=0
    for (x,y) in seta:
        for d in range(1,(max(h-x,w-y)*3)>>1):
            #print(f"{d=}")
            for i in range(0,d):
                #print(f"{d=},{i=}")
                x2=x+i
                y2=y+d-i
                #print(f"{x2=},{y2=}")
                if((x2,y2) in seta):
                    x3=x+d-i
                    y3=y-i
                    x4=x3+i
                    y4=y2-i
                    #print(f"Here{x3=},{y3=}")
                    #print(f"{x4=},{y4=}")
                    sum+=1 if((x3,y3) in seta and (x4,y4) in seta) else 0
    print(sum)
if __name__ == "__main__":
    main()
