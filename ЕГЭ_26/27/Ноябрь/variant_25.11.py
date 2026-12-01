'''
#19-21
def hod(x):
    return (x-2, x-5, x//3)

game = set(range(1, 10000))

win1 = set([x for x in game if any(el <= 30 for el in hod(x))])

game -= win1
los1 = set([x for x in game if all(el in win1 for el in hod(x))])
print('#19', min(los1))

game -= los1
win2 = set([x for x in game if any(el in los1 for el in hod(x))])
print('#20', sorted(win2)[:2])

game -= win2
win_12 = win1 | win2
los2 = set([x for x in game if all(el in win_12 for el in hod(x))])
print('#21', min(los2))
'''
'''
#23
def f(a, b):
    if a == 7:
        return 0
    if a == b:
        return 1
    if a > b:
        return 0

    return f(a+2, b) + f(a+3, b) + f(a*2, b)

print(f(5, 15)*f(15, 31))
'''
'''
#16
from functools import lru_cache

@lru_cache(None)
def f(n):
    if n <= 1:
        return 1
    if n > 1:
        return f(n-2)*n(+2)
    
for n in reversed(range(300000)):
    f(n)

print(f(262653)//f(262649) - 200*f(262651)//f(262649))


f = [0]*300000

for n in range(len(f)):
    if n <= 1:
        f[n] = 1
    if n > 1:
        f[n] = f[n-2]*(n+2)

print((f[262653] - 200*f[262651])/f[262649])
'''
'''
#9
cnt = 0
f = open('9_31014.csv')

for s in f:
    a = list(map(int, s.split(';')))
    x2 = [x for x in a if a.count(x) == 2]
    x1 = [x for x in a if a.count(x) == 1]
    if ((sum(x2)/2)**2 > sum(x1)):
        cnt += 1

print(cnt)
'''
"""
#2 
print('w x y z')

for w in range(0,2):
    for x in range(0,2):
        for y in range(0,2):
            for z in range(0,2):
                f = (x and not(z) and not(w)) or (x and not(z) and y)   
                if f:
                    print(w, x, y, z)
'''
w x y z
1 1 1 0
0 1 1 0
0 1 0 0
'''
"""

#5
for N in range(1, 10000):
    bN = bin(N)[2:]

    if N % 2 != 0:
        bN = bN[0]