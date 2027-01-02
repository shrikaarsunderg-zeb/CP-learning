t = int(input())
for i in range(t):
    N = int(input())
    x = N+1
    y = N-1
    if x%3==0 or y%3==0:
        print("First")
    else:
        print("Second")