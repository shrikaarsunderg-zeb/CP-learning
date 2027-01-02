t = int(input())
for i in range(t):
    N = int(input())
    count = 0
    while N >= 10:
        count += 9
        N//=10
    count += N
    print(count)
        