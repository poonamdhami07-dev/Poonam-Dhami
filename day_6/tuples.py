t = (1,)
print(type(t))

tup = (1,2,3,4,5,6,7,8,9,10,'tuple')
print(tup)
print(type(tup), tup)
print(len(tup))
print(tup[0])
print(tup[1])
print(tup[2:5])
if 10 in tup:
    print("Yes, 10 is in the tuple")

#tuple methods

countries1 = ('USA', 'Canada', 'Germany', 'India', 'Australia', 'Japan', 'China')
print(countries1)
temp = list(countries1)
temp.append('Russia')
temp.remove('Germany')
temp[2] = 'France'
countries1 = tuple(temp)
print(countries1)

countries2 = ('UK', 'France', 'Italy', 'Spain', 'Portugal')
print(countries2)

countires = countries1 + countries2
print(countires)

tuple1 = (1, 2, 3, 4, 5, 3, 6, 2, 3)
count_3 = tuple1.count(3)
print("The number 3 appears in the tuple is", count_3, "times.") 

a = tuple1.index(3)
print("The first occurrence of 3 in the tuple is at index", a)
b = tuple1.index(3, 4, 7)#between 4 to 7 indexes, the first occurrence of 3 is at index 6
print("The first occurrence of 3 in the tuple is at index", b)

c = len(tuple1)
print("The length of the tuple is", c)

