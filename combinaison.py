def factorial(x):
    result = 1
    i = 2
    while i <= x:
        result = result * i
        i = i + 1
    return result


def combination(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k))


n = int(input("Enter n: "))
k = int(input("Enter k: "))

if k < 0 or k > n:
    print("Error: 0 <= k <= n required")
else:
    print("C(", n, ",", k, ") =", combination(n, k))
