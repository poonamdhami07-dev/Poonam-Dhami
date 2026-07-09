l = [1,2,3,4,5,6,7,8,9,10,'list']
print(l)
print(type(l))
print(len(l))
print(l[0])
print(l[1])
#print(max(l))
##print(sum(l))
print(l[2:5])
print(l.append(11))
print(l)
print(l.insert(0,0))
print(l)
print(len(l)-3)
print(l.pop())#remove last element
print(l)
if 9 in l:
    print("9 is present in the list")
else:
    print("9 is not present in the list")
if 12 in l:
    print("12 is present in the list")
else:
    print("12 is not present in the list")
if 'lis' in 'list':
    print("'lis' is present in the list")
else:
    print("'lis' is not present in the list")
print(l)
print(l[:])
print(l[2:])#start from index 2 to end
print(l[:2])#start from index 0 to 2
print(l[::2])#start from index 0 to end with step 2
print(l[1:10:2])#start from index 1 to 10 with step 2
print(l[::-2])#start from index 10 to 0 with step -2
print(l[::-1])#start from index 10 to 0 with step -1
print(l[0:10:-3])#start from index 0 to 10 with step -3
print(l[10:0:-3])#start from index 10 to 0 with step -3
print(l[0:10:3])#start from index 0 to 10 with step 3
print(l[10:0:3])#start from index 10 to 0 with step 3

list = [i for i in range(15)]
print(list)
list = [i for i in range(15) if i%2==0]
print(list)

a = [2,4,3,1,0,18,4,7,5,6,9,8]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
a.reverse()
print(a)
print(a.index(9))
print(a.count(4))

b = l.copy()
b[0]=100
print(b)
b.extend(a)
print(b)

c = a + b + l + list
print(c)

string = 'Learning Python is fun'
listt = string.split()
print(listt)

listt1 = ['I', 'am', 'learning', 'Python']
listt2 = '-'.join(listt1)
print(listt2)

listt1.pop()
print(listt1)

v = ['a', 'b', 'c', 'd', 'e']
v.pop(2)
print(v)

g = ['a', 'b', 'c', 'd', 'e',[1,2,3,4,5]]
g[5].append(6)
print(g)