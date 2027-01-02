N = int(input())
while True:
    N += 1
    n1 = N//1000
    n2 = (N//100)%10
    n3 = (N//10)%10
    n4 = N%10
    if n1 != n2 and n1 != n3 and n1 != n4 and n2 != n3 and n2 != n4 and n3 != n4:
        print(N)
        break