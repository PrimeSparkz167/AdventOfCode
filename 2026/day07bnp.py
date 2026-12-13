import sys
import numpy as np
file_name_given="07.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n")
def main():
    inp=[(len(line.split()),line.split()) for line in inputs]
    inp.sort(key=lambda x:(x[0]<<8)+ord(x[1][0][0]))
    mymap:dict[str:tuple[int,int]]={}
    keywords={}
    unproccesed=[]
    i=0
    for l,words in inp:
        match l:
            case 4:
                if(words[0] not in keywords):
                    keywords[words[0]]=i
                    i+=1
            case 5:
                if(words[0] not in keywords):
                    keywords[words[0]]=i
                    i+=1
                if(words[4] not in keywords):
                    keywords[words[4]]=i
                    i+=1
            case 6:
                if(words[0] not in keywords):
                    keywords[words[0]]=i
                    i+=1
                if(words[3] not in keywords):
                    keywords[words[3]]=i
                    i+=1
                if(words[5] not in keywords):
                    keywords[words[5]]=i
                    i+=1
    matrix=np.zeros(shape=(len(inp),len(keywords)))
    bx=np.zeros(len(inp),dtype=int)
    by=np.zeros(len(inp),dtype=int)
    for j,t in enumerate(inp):
        l=t[0]
        words=t[1]
        match l:
            case 4:
                matrix[j][keywords[words[0]]]=1
                p=tuple(map(int,words[3].split(",")))
                bx[j]=p[0]
                by[j]=p[1]
            case 5:
                matrix[j][keywords[words[0]]]=1
                matrix[j][keywords[words[4]]]=-1
                p=tuple(map(int,words[2].split(",")))
                bx[j]=p[0]
                by[j]=p[1]
            case 6:
                matrix[j][keywords[words[0]]]=1
                matrix[j][keywords[words[3]]]=-0.5
                matrix[j][keywords[words[5]]]=-0.5
    solutionx, residualsx, rankx, singular_valuesx = np.linalg.lstsq(matrix, bx, rcond=None)
    solutiony, residualsy, ranky, singular_valuesy = np.linalg.lstsq(matrix, by, rcond=None)
    print(np.rint(solutionx[keywords["X"]]),",",np.rint(solutiony[keywords["X"]]))
if __name__ == "__main__":
    main()