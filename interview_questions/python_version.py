import sys
a = sys.version
print(type(a))
c = a.split(' ')[0]
print(type(c))
d = '.'.join((c.split('.')[0:2]))
input = float(d)

if input>3.6:
    print('yes')
else:
    print('No')    


