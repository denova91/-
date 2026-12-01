
#850
'''
import itertools

def hod(x):
    a, b = x
    return [(a+1, b), (a*2, b), (a, b+1), (a, b*2)]

game = set(x for x in itertools.product(range(1, 40), repeat=2) if sum(x) < 41)

win1 = set(x for x in game if any(sum(el) >= 41 for el in hod(x)))

game -= win1 
los1 = set(x for x in game if any(el in win1 for el in hod(x)))
print('#19: ', *sorted([x for x in los1 if 9 in x]))

game -= los1

win2 = set(x for x in game if any(el in los1 for el in hod(x)))
print('#20: ', *sorted([x for x in win2 if 9 in x]))

win_12 = win1 | win2
los2 = set(x for x in game if all((el in win_12 for el in hod(x))))
print('#21: ', *sorted([x for x in los2 if 9 in x]))
'''
'''
import itertools

def hod(x):
    a, b = x
    return [(a+1, b), (a*2, b), (a, b+1), (a, b*2)]

def f(a, b, h):
    if a + b >= 41:
        return h % 2 == 0
    
    moves = hod((a, b))
    
    if h % 2 != 0:
        return any(f(x, y, h + 1) for x, y in moves)
    else:
        return all(f(x, y, h + 1) for x, y in moves)

game = set(x for x in itertools.product(range(1, 40), repeat=2) if sum(x) < 41)

win1 = set(x for x in game if any(a + b >= 41 for a, b in hod(x)))
print('#19: ', sorted([x for x in win1 if 9 in x]))

game -= win1

los1 = set(x for x in game if not f(x[0], x[1], 1) and not f(x[0], x[1], 2))

game -= los1

win2 = set(x for x in game if any(el in los1 for el in hod(x)))
print('#20: ', sorted([x for x in win2 if 9 in x]))

win_12 = win1 | win2
los2 = set(x for x in game if all(el in win_12 for el in hod(x)))
print('#21: ', *sorted([x for x in los2 if 9 in x]))
'''

from functools import *

@cache
def g(a, b):
    if (a + b) >= 41: return 'W'

    h = [(a+1, b), (a*2, b), (a, b+1), (a, b*2)]

    if any(g(*i)=='W' for i in h): return 'P1'
    if all(g(*i)=='P1' for i in h): return 'V1'
    if any(g(*i)=='V1' for i in h): return 'P2'
    if all(g(*i)=='P1' or g(*i)=='P2' for i in h): return 'V2'

for i in range(1, 32):
    print(i, g(9, i))

'''
#без номера
from functools import *

@cache
def g(a):
    if a >= 68: return 'W'
    h = [a+1, a+4, a*5]
    if any(g(i)=='W' for i in h): return 'P1'
    if all(g(i)=='P1' for i in h): return 'V1'
    if any(g(i)=='V1' for i in h): return 'P2'
    if all(g(i)=='P1' or g(i)=='P2' for i in h): return 'V2'

for i in range(1, 68):
    print(i, g(i))
'''