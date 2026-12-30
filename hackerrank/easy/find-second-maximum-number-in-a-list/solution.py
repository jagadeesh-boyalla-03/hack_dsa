if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    l2 = sorted(set(arr),reverse=True)
    print(l2[1])
