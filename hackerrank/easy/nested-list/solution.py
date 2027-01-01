if __name__ == '__main__':
    l=[]
    for _ in range(int(input())):
        name = input()
        score = float(input())
        l.append([name,score])
    sl = sorted(set(x[1] for x in l))[1]
    names = [x[0] for x in l if x[1]==sl]
    for name in sorted(names):
        print(name)
