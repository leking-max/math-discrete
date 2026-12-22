def gen(s, k, cur, out):
    if len(cur) == k:
        out.append(cur)
        return
    for c in s:
        if c not in cur:
            gen(s, k, cur + c, out)


s = input("letters = ")
s = "".join(dict.fromkeys(s))
k = int(input("k = "))
idx = int(input("index = "))
out = []
gen(s, k, "", out)
print(out)
print(out[idx - 1])
