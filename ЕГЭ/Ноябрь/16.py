'''
#19597
def f(n):
    if n < 15:
        return 4
    if n >= 15:
        if n % 3 == 0:
            return f(2*n/3) + n - 1
        else:
            return f(n-1) + 3
for n in range(10000):
    if f(n) == 251:
        print(n)
'''
'''
#18490 
f = [0] * 3005

for n in range(3004, 0, -1):
    if n > 3000:
        f[n] = n
    else:
        f[n] = (2 * n + 4) * f[n + 2]
print(sum(map(int, str(f[20]//f[28]))))
'''