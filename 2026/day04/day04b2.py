import sys
import numpy as np
import time
file_name_given="04.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def main():
    t0=time.time()
    sum=0
    code="".join(inputs)
    min=16
    n=len(code)
    hits=np.array([0 for _ in range(n)])
    def check(c:int)-> bool:
        li=np.array(list(code[:c]))
        for i, ch in enumerate(code):
            if(li[i%c]=="?"):
                li[i%c]=ch
            elif(not ch==li[i%c] and not ch=="?"):
                    return False
        return True
    en=enumerate(code)
    for j in range(min,n):
        for i,ch in en:
            if(ch=="?"or code[i%j]=="?" or ch==code[i%j]):
                hits[j]+=1
            else:
                break
        else:
            if(check(j)):
                sum=j
                break
    #print(hits)
    print(sum)
    print(time.time()-t0)
if __name__ == "__main__":
    main()
