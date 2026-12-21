def count(n):
    if n == 0:
        print(n)
        return 0
    print(n)
    count(n - 1)

count(5)
