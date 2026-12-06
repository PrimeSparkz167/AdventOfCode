import sys
import time
import numpy as np
from collections import Counter
file_name_given="04.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def solve(line):
    n=len(line)
    min:int = 16
    curr:int=min
    li:list=np.array(list(line[:min]))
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
    t0=time.time()
    print(solve("".join(inputs)))
    print(time.time()-t0)
if __name__ == "__main__":
    main()
