def arrangement(n, k):
    result = 1
    i = 0
    while i < k:
        result = result * (n - i)
        i = i + 1
    return result


n = int(input("Enter n: "))
k = int(input("Enter k: "))

if k < 0 or k > n:
    print("Error: 0 <= k <= n required")
else:
    print("A(", n, ",", k, ") =", arrangement(n, k))
