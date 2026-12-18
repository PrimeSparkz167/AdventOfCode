import sys
file_name_given="08.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split("\n")
def main():
    seed=inputs[0].split()[1]
    start=int(inputs[1].split()[2])
    l=int(inputs[2].split()[2])
    words=[list(seed)]
    fin=start+l
    n=0
    while(len(words[n])<=fin):
        s=words[n][n:(n*2)+1]
        #print(s)
        s.reverse()
        words.append(words[n]+s)
        n+=1
        #print("".join(words[n]))
    print("".join(words[n][start-1:fin-1]))
if __name__ == "__main__":
    main()