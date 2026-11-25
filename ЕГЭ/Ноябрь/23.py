#413
'''
a = [0]*100
a[1] = 1

for i in range(1, 16):
    a[i+1] += a[i]
    a[i+3] += a[i]
    a[i*2] += a[i]

print(a[15])
'''
'''
def f(a, b):
    if a == b:
        return 1
    if a > b:
        return 0
    return (f(a+1, b) + f(a+3, b) + f(a*2, b))
print(f(1, 15))
'''

#104
'''
a = [0]*1000
a[1] = 1

for i in range(1, 16):
    a[i+1] += a[i]
    a[i*2] += a[i]
    a[i*2+1] += a[i]
    a[i*10] += a[i]

print(a[15])
'''
''' 
def f(a, b):
    if a == b:
        return 1
    if a > b:
        return 0
    return (f(a+1, b) + f(2*a, b) + f(2*a+1, b) + f(10*a, b))
print(f(1, 15))
'''

#20
'''
a = [0]*1000
a[1] = 1

b = [0]*1000
b[10] = 1

for i in range(1, 10):
    a[i+1] += a[i]
    a[i*2] += a[i]

for i in range(10, 21):
    b[i+1] += b[i]
    b[i*2] += b[i]

print(a[10]*b[20])
'''

#65
'''
a = [0]*100
a[3] = 1

b = [0]*100
b[9] = 1

c = [0]*100
c[12] = 1

for i in range(3, 10):
    a[i+1] += a[i]
    a[i+3] += a[i]
    a[i*2] += a[i]

for i in range(9, 13):
    b[i+1] += b[i]
    b[i+3] += b[i]
    b[i*2] += b[i]
    
for i in range(12, 21):
    c[i+1] += c[i]
    c[i+3] += c[i] 
    c[i*2] += c[i]

print(a[9]*b[12]*c[20])
'''

#222
'''
a = [0]*200
a[1] = 1

b = [0]*200
b[25] = 1

for i in range(1, 26):
    a[6] = 0
    a[i+2] += a[i]
    a[i*3] += a[i]

for i in range(25, 64):
    b[i+2] += b[i]
    b[i*3] += b[i]

print(a[25]*b[63])
'''
'''
def f(a, b):
    if a == 6:
        return 0
    if a == b:
        return 1
    if a > b:
        return 0
    return (f(a+2, b) + f(a*3, b))

print(f(1, 25)*f(25, 63))
'''

#313
'''
a = [0]*100
a[22] = 1

for i in range(23, 1, -1):
    a[i-1] += a[i]
    a[i-3] += a[i]
    a[i//3] += a[i]

print(a[2])
'''

#473
'''
a = [0]*1000
a[7] = 1

for i in range(6, 65):
    x = i+1
    y = i-1
    a[43] = 0
    a[i+2] += a[i]
    a[i+y] += a[i]
    a[i+x] += a[i]

print(a[63])
'''
'''
def f(a, b):
    if a == b: return 1
    if a < b: return 0
    return (f(a-1, b) + f(a-3, b) + f(a//3, b))

print(f(22, 2))
'''

#504 решал у доски

#729
'''
a = [0]*1000
a[7] = 1

for i in range(7, 28):
    a[12] = 0
    a[i+1] += a[i]
    a[i+3] += a[i]

x = a[27] 

a = [0]*1000
a[27] = 1

for i in range(27, 51):
    a[i+1] += a[i]
    a[i+3] += a[i]

print(x*a[50])
''' 
'''
def f(a, b):
    if a == 12: return 0
    if a == b: return 1
    if a > b: return 0
    return (f(a+1, b) + f(a+3, b))

print(f(7, 27)*f(27, 50))
'''

#29977
'''
a = [0]*1000
a[19] = 1

b = [0]*1000
a[12] = 1

for i in range(20, 12, -1):
    a[i]

x = a[12]

for i in range(13, 3, -1):
    a[9] = 0
    a[i-1] += a[i]
    a[i-3] += a[i]
    a[i//2] += a[i]

print(x*a[3])
'''
'''
def f(a, b):
    if a == 9: return 0
    if a == b: return 1
    if a < b: return 0

    return (f(a-1, b) + f(a-3, b) + f(a//2, b))

print(f(19, 12)*f(12, 3))
'''
'''
#31420
def f(a, b, c):
    if a == b: return 1
    if a > b: return 0
    
    ans = 0
    if c[-1:] != 'A':
        ans += f(a+1, b, c+'A')
    if c[-1:] != 'B':
        ans += f(a+3, b, c+'B')
    if c[-1:] != 'C' and '1' in str(a):
        ans += f(int(str(a).replace('1', '3')), b, c+'C')
        
    return ans

print(f(11, 94, ''))
'''
'''
#12418
def f(a, b, c):
    if a == b: return 1
    if a > b: return 0

    ans = 0
    if c.count('A') < 2:
        ans += f(a-2, b, c +'A')
    ans += f(a*2, b, c +'B')
    ans += f(a*3, b, c +'C')

    return ans

print(f(6, 48, ''))
'''
'''
#11240
def f(a, b, c):
    if a == b: return 1
    if a > b: return 0

    ans = 0
    ans += f(a+2, b, c + 'A')
    ans += f(a*3, b, c + 'C')
    if c[-1:] != 'B':
        ans += f(a**2, b, c + 'B')

    return ans

print(f(2, 64, ''))
'''
'''
#31416
def f(a, b):
    if a == b: 
        return 1
    if a > b: 
        return 0
    
    ans = 0
    
    ans += f(a + 1, b)
    
    s = str(a)
    if len(s) > 1:
        shifted = int(s[-1] + s[:-1])
        if shifted > a:
            ans += f(shifted, b)
            
    return ans

print(f(102, 500))
'''

#31417

a = [0]*300
a[3] = 1

for i in range(3, len(a)-1):
    a[i+1] += a[i]

    x = str(sum(map(int, str(i))))
    if x < 10:
        a[i+x] += a[i]
print(a[200])