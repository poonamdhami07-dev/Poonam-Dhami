def gcd(m, n):
    fm = []
    for i in range(1, m + 1):
        if m % i == 0:
            fm.append(i)
    fn = []
    for i in range(1, n + 1):
        if n % i == 0:
            fn.append(i)

    common = []
    for i in fm:
        if i in fn:
            common.append(i)
    #return (common[-1])
    return max(common)
print(gcd(64000,6400000))