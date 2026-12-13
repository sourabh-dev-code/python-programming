names=["ram", "mohan", 20, 50]
print(names)

names.append(100)
print(names)

names.extend([1000,200])
print(names)

names.pop(1)
print(names)

names.reverse()
print(names)
a =[10,20]
b =[50,60]
print(a+b)

print(20 not in names)

import copy
n1=[[10,20],[30,40]]
n2 = copy.copy(n1)
#n2 = copy.deepcopy(n1)
n2[0][0]=500
print(n2)
print(n1)


