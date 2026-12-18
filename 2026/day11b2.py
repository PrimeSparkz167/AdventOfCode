import sys
file_name_given="11.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
type TRange = tuple[int,int]
INF=2<<64
def main():
    def cond_range(cond,v)->tuple[TRange,TRange]:
        if(cond):#LT
            return (-INF,v-1),(v,INF)
        else:#GT
            return (v+1,INF),(-INF,v)
    def intersect(ranges:list[TRange],cond_range:TRange)->list[TRange]:
        lo,hi=cond_range
        return [(max(lo,mn),min(hi,mx)) for mn,mx in ranges if mn<=hi and mx>=lo]
    def compact(inters: list[tuple[int]]):
        if not inters:
            return []
        inters.sort(key=lambda x:x[0])
        merged=[inters[0]]
        for curr_start,curr_end in inters[1:]:
            last_start,last_end=merged[-1]
            if curr_start <= last_end+1:
                merged[-1]=(last_start,max(last_end,curr_end))
            else:
                merged.append((curr_start,curr_end))
        return merged
    def update(v: int,sign: bool,poss: list[tuple[int]],cond_sign: bool=None,cond_v: int=None):
        next=[]
        if sign:
            next=[(mn-v,mx-v) for mn,mx in poss]
        else:
            next=[(v-mx,v-mn) for mn,mx in poss]
        if cond_sign==None :
            return next
        else:
            pos, neg = cond_range(cond_sign,cond_v)
            return compact(intersect(next,pos)+intersect(poss,neg))
    #Main code here 
    inputs=inf.read().split("\n")
    inputs.reverse()
    poss=[(2026.0,2026.0)]
    for line in inputs:
        li=line.split()
        if(len(li)==9):
            if(li[3]=="+"):
                poss=update(int(li[4]),True,poss,cond_sign=li[7]=="<",cond_v=int(li[8]))
            else:
                poss=update(int(li[2]),False,poss,cond_sign=li[7]=="<",cond_v=int(li[8]))
        elif li[3]=="+" :
            poss=update(int(li[4]),True,poss)
        else:
            poss=update(int(li[2]),False,poss)
        #print(poss)
    print(sum([(b-a+1) for a,b in poss]))
if __name__ == "__main__":
    main()