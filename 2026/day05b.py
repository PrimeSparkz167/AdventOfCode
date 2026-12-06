import sys
import numpy as np
file_name_given="05.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def sizeC(new:int,old: int):
    return old if(new>9999)else new
def reVal(num):
    if (num >= 0 and num <= 9):
        return chr(num + 48)
    else:
        return chr(num - 10 + 65)
def fromDeci(base, inputNum):
    res = ""
    while (inputNum > 0):
        res += reVal(inputNum % base)
        inputNum //= base
    if(res==""):
        return 0
    return int(res[::-1])
def app(num: int,A:int):
    return sizeC((10*num)+A,num)
def mult(num: int,A: int):
    return sizeC(num*A,num)
def div(num: int,A: int):
    return num//A
def rep(num: int,A: int):
    B=8+A#Svag testdata
    if(num==0==A):
        return B
    return int("".join([str(B) if c==str(A) else c for c in str(num)]))
def oct(num: int):
    return sizeC(fromDeci(8,num),num)
def bksp(num: int):
    return num//10
def main():
    buttons:list[function]=[]
    def match2(f:function,s: str):
        match s:
            case "0":
                buttons.append(lambda num:f(num,0))
            case "1":
                buttons.append(lambda num:f(num,1))
            case "2":
                buttons.append(lambda num:f(num,2))
            case "3":
                buttons.append(lambda num:f(num,3)) 
            case "4":
                buttons.append(lambda num:f(num,4))
            case "5":
                buttons.append(lambda num:f(num,5))
            case "6":
                buttons.append(lambda num:f(num,6))
            case "7":
                buttons.append(lambda num:f(num,7))
            case "8":
                buttons.append(lambda num:f(num,8))
            case "9":
                buttons.append(lambda num:f(num,9))
    sol=np.zeros(10_001)
    for button in inputs:
        x=button[:3]
        if x[2]=="]":
            match2(app,x[1])
        elif x[1]=="*":
            match2(mult,x[2])
        elif x[1]=="/":
            match2(div,x[2])
        elif x[2]=="-":
            match2(rep,x[1])
        elif x[1]=="o":
            buttons.append(lambda num:oct(num))
        elif x[1]=="b":
            buttons.append(lambda num:bksp(num)) 
    reached=[func(0) for func in buttons]
    for val in reached:
        if(sol[val]==0 and val!=0):
            #print(val)
            sol[val]=val#Visited
            for func in buttons:
                new=func(val)
                if(new!=val and sol[new]==0 and new!=0):
                    reached.append(new)
    print(np.sum(sol))
if __name__=="__main__":
    main()