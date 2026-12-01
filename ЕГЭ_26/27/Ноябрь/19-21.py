'''
def hod(x):
    return (x+1, x+3, x*2)

game = set(range(1, 67))
win1 = set([x for x in game if any(el > 66 for el in hod(x))])

game -= win1

los1 = set([x for x in game if all(el in win1 for el in hod(x))])
print('#19:', los1)

game -= los1

win2 = set([x for x in game if any(el in los1 for el in hod(x))])
print('#20:', win2)

game -= win2

win_12 = win1 | win2

los2 = set([ x for x in game if all(el in win_12 for el in hod(x))])
print('#21:', los2)
'''
'''
#17638
def hod(x):
    return (x+1, x+3, x*2)

game = set(range(1, 39))
win1 = set([x for x in game if any(el > 38 for el in hod(x))])

game -= win1

los1 = set([x for x in game if all(el in win1 for el in hod(x))])
print('#19:', los1)

game -= los1

win2 = set([x for x in game if any(el in los1 for el in hod(x))])
print('#20:', win2)

game -= win2

win_12 = win1 | win2

los2 = set([x for x in game if all(el in win_12 for el in hod(x))])
print('#21:', min(los2))
'''
'''
#17560
def hod(x):
    return (x+1, x+4, x*2)

game = set(range(1, 58))
win1 = set([x for x in game if any(el > 57 for el in hod(x))])

game -= win1

los1 = set([x for x in game if all(el in win1 for el in hod(x))])
print('#19:', los1)

game -= los1

win2 = set([x for x in game if any(el in los1 for el in hod(x))])
print('#20:', sorted(win2)[:2])

game -= win2

win_12 = win1 | win2

los2 = set([x for x in game if all(el in win_12 for el in hod(x))])
print('#21:', min(los2))
'''
'''
#13966
def hod(x):
    return [m for m in (x+1, x+2, x*2) if m % 2 == 0]

game = set(range(1, 112))
win1 = set([x for x in game if any(el >= 112 for el in hod(x))])

game -= win1

los1 = set([x for x in game if all(el in win1 for el in hod(x))])
los1_1 = set([x for x in game if any(el in win1 for el in hod(x))])
print('#19:', min(los1_1))

win2 = set([x for x in game if any(el in los1 for el in hod(x))])
print('#20:', sorted(win2)[:2])

win_12 = win1 | win2

los2 = set([x for x in game if all(el in win_12 for el in hod(x))])
print('#21:', min(los2 - los1))
'''
'''
#23336 
def hod(x):
    return(x+3,x+1,x*2)
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

game = set(range(1, 1001))

win1 = set([x for x in game if any(is_prime(el) for el in hod(x))])

game1 = game - win1
lost1 = set([x for x in game1 if all(el in win1 for el in hod(x))])

game2 = game1 - lost1
win2 = set([x for x in game2 if any(el in lost1 for el in hod(x))]) 

lost2 = set([x for x in game if x not in win1 and x not in lost1 and x not in win2 and all(el in win1 or el in win2 for el in hod(x))])

S_valid = set([x for x in range(1, 101) if not is_prime(x)])

print('#19', min([x for x in S_valid if x in lost1]))
print('#20', sorted([x for x in S_valid if x in win2])[-2:])
print('#21', max([x for x in S_valid if x in lost2]))
'''
'''
#23203
def hod(x):
    return (x-3,x-7,x//3)

game = set(range(1, 10001))

win1 = set([x for x in game if any(el <= 11 for el in hod(x))])

game -= win1 
los1 = set([x for x in game if all(el in win1 for el in hod(x))])
print('#19', min(los1))

game -= los1
win2 = set([x for x in game if any(el in los1 for el in hod(x))])
print('#20', (sorted(win2))[:2])

game -= win2 

win_12 = win1 | win2
los2 = set([x for x in game if all(el in win_12 for el in hod(x))])
print('#21', min(los2))
'''
'''
# без номера
from functools import lru_cache
@lru_cache(500000)

def f(a, h):
    if (h == 2 or h == 4) and a >= 52:
        return 1
    elif h == 4 and a <= 52: 
        return 0
    elif h < 4 and a >= 52:
        return 0
    else:
        if h % 2 != 0:
            return f(a+1, h+1) or f(a+4, h+1) or f(a*2, h+1)
        else:
            return f(a+1, h+1) and f(a+4, h+1) and f(a*2, h+1)

def f1(a, h):
    if h == 2 and a >= 52:
        return 1
    elif h == 2 and a < 52: 
        return 0
    elif h < 2 and a >= 52:
        return 0
    else:
        if h % 2 != 0:
            return f(a+1, h+1) or f(a+4, h+1) or f(a*2, h+1)
        else:
            return f(a+1, h+1) and f(a+4, h+1) and f(a*2, h+1)

for i in range(100000):
    f(i, 0)
    f1(i, 0)
        
for x in range(1, 52):
    if f(x,0) == 1:
        print(x)

for x in range(1, 52):
    if f1(x, 0) == 1:
        print(x)
'''