import sys
from collections import Counter
file_name_given="04.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def solve(line):
    c=Counter(line)
    n=len(line)
    cs=c.most_common(None)
    min:int = len(cs)- (1 if not c["?"]==0 else 0)
    curr:int=min
    li:list=list(line[:min])
    if(min<=1):
        return 1
    boo=True
    while(boo and curr<n):
        pc=curr
        for i, ch in enumerate(line):
            if(li[i%curr]=="?"):
                li[i%curr]=ch
            elif(not ch==li[i%curr] and not ch=="?"):
                li=list(line[:curr+1])
                curr+=1
                if(i>curr):
                    break
        boo= not pc==curr
    return curr
def main():
    sum=0
    for line in inputs:
        s=solve(line)
        print(s)
        sum+=s
    print(sum)
if __name__ == "__main__":
    main()
