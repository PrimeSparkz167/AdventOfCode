import sys
file_name_given="11.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n")
def main():
    acc=2026
    for line in inputs:
        li=line.split()
        if(len(li)==9):
            if((li[7]=="<" and not acc<int(li[8])) or (li[7]==">" and not acc>int(li[8]))):
                continue #Igonre this line
        if(li[3]=="+"):
            acc+=int(li[4])
        elif li[3]=="-":
            acc=int(li[2])-acc
    print(acc)
        
        
if __name__ == "__main__":
    main()