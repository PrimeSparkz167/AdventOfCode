import sys
file_name_given="09.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
def main():
    inputs=inf.read().split("\n")
    grid=[]
    fixed=[]
    value={"#":0,"|":2,"-":3,"F":5,"7":7,"L":11,"J":13}
    def make_grid():
        s=0
        for i,line in enumerate(inputs):
            fixed.append([])
            for j,c in enumerate(line):
                if(c=="."):
                    fixed[-1].append(False)
                else:
                    fixed[-1].append(True)
                    s+=(1+i+j*1000)*value[c]
            grid.append(list(line))
        return s
    def inv(r:int,c:int):
        if(isfixed(r,c)):
            return 0
        else:
            u=getc(r-1,c)#Upp
            n=getc(r+1,c)#ner
            h=getc(r,c+1)#Höger
            v=getc(r,c-1)#vänster
            sadj=[1 if u !="." else 0,1 if n!="." else 0,1 if h !="." else 0,1 if v !="." else 0]
            solved_adj=sum(sadj)
            cu=u not in "#JL-"
            cn=n not in "#F7-"
            ch=h not in "#FL|"
            cv=v not in "#7J|"
            #print(f"inv{r=}   ,{c=} and {sadj=},{[1 if cu else 0,1 if cn else 0,1 if ch else 0,1 if cv else 0]}")
            cx=sum([1 if cu else 0,1 if cn else 0,1 if ch else 0,1 if cv else 0])
            if(solved_adj>=2 and 2==cx):
                return ask(cu,cn,ch,cv)
            elif(solved_adj>=3):
                cu=False if u=="." else cu
                cn=False if n=="." else cn
                ch=False if h=="." else ch
                cv=False if v=="." else cv
                return ask(cu,cn,ch,cv)
            elif(solved_adj==2):
                fcu= u in "F7|"
                fcn= n in "JL|"
                fch= h in "J7-"
                fcv= v in "FL-"
                return ask(fcu,fcn,fch,fcv)
            else:
                return 0
    def isfixed(r,c):
        if(r<0 or c<0):
            return True
        elif(r>=len(fixed) or c>=len(fixed[0])):
            return True
        else: 
            return fixed[r][c]
    def getc(r,c):
        if(r<0 or c<0):
            return "#"
        elif(r>=len(fixed) or c>=len(fixed[0])):
            return "#"
        else: 
            return grid[r][c]
    def setc(r,c,ch):
        grid[r][c]=ch
        fixed[r][c]=True
        return (1+r+c*1000)*value[ch]
    def ask(cu,cn,ch,cv)->int:
        a=0
        if cu and cn:
            a=setc(r,c,"|")
        elif cu and cv:
            a=setc(r,c,"J")
        elif cu and ch:
            a=setc(r,c,"L")
        elif cn and ch:
            a=setc(r,c,"F")
        elif cn and cv:
            a=setc(r,c,"7")
        elif ch and cv:
            a=setc(r,c,"-")
        return a
    ans=make_grid()
    psum=-1
    h=len(inputs)
    w=len(inputs[0])
    while(psum!=ans):
        psum=ans
        for r in range(h):
            #print(grid[r])
            for c in range(w):
                ans=ans+inv(r,c)
            #print(grid[r])
    #print("ans now")
    #for r in range(h):
        #print(grid[r])
    print(ans)
    def choose():
        for r in range(h):
            for c in range(w):
                if(grid[r][c]=="."):
                    u=getc(r-1,c)#Upp
                    n=getc(r+1,c)#ner
                    ha=getc(r,c+1)#Höger
                    v=getc(r,c-1)#vänster
                    
                    fcu= u in "F7|"
                    fcn= n in "JL|"
                    fch= ha in "J7-"
                    fcv= v in "FL-"
                    if(fcu):
                        pass
    copy=[list(ss) for ss in grid]
    cf=[list(ss) for ss in fixed]
    
if __name__ == "__main__":
    main()