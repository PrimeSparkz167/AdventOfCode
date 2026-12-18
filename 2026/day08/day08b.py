import sys
from functools import cache
import numpy as np
file_name_given="08.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n")
def main():
    seed=inputs[0].split()[1]
    start=int(inputs[1].split()[2])+100000000000000
    l=int(inputs[2].split()[2])
    fin=start+l
    p=len(seed)
    def T(k:int):
        return (k*(k+1))>>1
    @cache
    def find(i: int)-> str:
        if(i<p):
            return seed[i]
        else:
            t=i-p#How much has been added
            k=int((np.sqrt((t<<3)+1)-1)//2) #It rook this many steps to add less than that, 
            #so step k adds this item
            d=t-T(k)#how many
            h=k+k-d#Index before flip
            return find(h)
    print("".join([find(i) for i in range(start-1,fin-1)]))
if __name__ == "__main__":
    main()