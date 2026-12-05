import sys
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
    ex=[True for _ in range(n)]
    hits=[0 for _ in range(n)]
    for i, ch in enumerate(code):
        for j in range(min,n>>1):
            if(ex[j]):
                if(ch==code[i%j] or code[i%j]=="?" or code[i]=="?"):
                    hits[j]+=1
                else:
                    ex[j]=False
    #print(hits)
    def check(c:int)-> bool:
        li=list(code[:c])
        for i, ch in enumerate(code):
            if(li[i%c]=="?"):
                li[i%c]=ch
            elif(not ch==li[i%c] and not ch=="?"):
                    return False
        return True
    for j in range(min,n):
        if(hits[j]==n):
            if(check(j)):
                sum=j
                break
    print(sum)
    print(time.time()-t0)
if __name__ == "__main__":
    main()
