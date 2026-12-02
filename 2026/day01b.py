import sys
from collections import Counter
file_name_given="01a.in"
if file_name_given:
    inf = open(file_name_given)
else:
    inf = sys.stdin
inputs=inf.read().split()
def main():
    c=Counter(inputs)
    top=c.most_common(None)#all
    top.sort(key=lambda x:x[1])
    print(int(top[0][0])*int(top[1][0])*int(top[2][0]))
if __name__=="__main__":
    main()