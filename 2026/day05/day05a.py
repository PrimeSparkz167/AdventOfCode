import sys
import numpy as np
file_name_given="05.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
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
    return (10*num)+A
def mult(num: int,A: int):
    return num*A
def div(num: int,A: int):
    return num//A
def rep(num: int,A: int):
    B=8+A#Svag testdata
    if(num==0==A):
        return B
    return int("".join([str(B) if c==str(A) else c for c in str(num)]))
def oct(num: int):
    return fromDeci(8,num)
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
    sol=np.zeros(10_000)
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
    for func in buttons:
        num=0
        new1 = func(num)
        #print(new1)
        if(new1!=num):
            if(sol[new1]==0):
                sol[new1]=new1
            for func2 in buttons:
                num=new1
                new2=func2(num)
                if(new2!=num):
                    if(sol[new2]==0):
                        sol[new2]=new2
                    for func3 in buttons:
                        num=new2
                        #print(f"{new1=}")
                        #print(f"{new2=}")
                        new3=func3(num)
                        #print(f"{new3=}")
                        if(new3!=num):
                            if(sol[new3]==0):
                                sol[new3]=new3
    print(np.sum(sol))
if __name__=="__main__":
    main()