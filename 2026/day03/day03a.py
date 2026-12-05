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
        for d in range(1,min(h-x,w-y)):
            r=x+d
            c=y+d
            if((r,c) in seta):
                sum+=1 if((x,c) in seta and (r,y) in seta) else 0
    print(sum)
if __name__ == "__main__":
    main()
