import sys
file_name_given="02.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def main():
    orders=list(inputs[0])
    chn={"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
    #sorter={"r":0,"o":5,"y":4,"g":3,"b":2,"v":1}
    pos=0
    orders.sort(key= lambda x:abs(6-chn[x])%6)
    for c in orders:
        #print(pos)
        if chn[c]<=pos%6:
            pos+= (6+chn[c]-pos%6)
        else:
            pos+=chn[c]-pos%6
    print(pos)
if __name__=="__main__":
    main()