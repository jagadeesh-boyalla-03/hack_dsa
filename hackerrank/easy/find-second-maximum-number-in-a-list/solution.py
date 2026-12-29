if __name__ == '__main__':
    n = int(input())
    l = list(map(int, input().split()))
    l = sorted(set(l), reverse=True)
    print(l[1])
