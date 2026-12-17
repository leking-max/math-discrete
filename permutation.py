def permutation(n):
    result = 1
    i = 2
    while i <= n:
        result = result * i
        i = i + 1
    return result


n = int(input("Enter n: "))

if n < 0:
    print("Error: n must be positive")
else:
    print("P(", n, ") =", permutation(n))
