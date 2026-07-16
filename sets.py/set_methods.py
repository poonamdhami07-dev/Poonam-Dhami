name = {'Subhash', 'Poonam', 'Manisha', 'Swastika'}
print(name)
print(name.add("Navina"))#does not return updated value but NONe
name.add("Navina")
print(name)

for x in name:#loop
    print(x)

#check if name exists
if "Poonam" in name:
    print("Poonam is present.")
else:
    print("Poonam is absent.")

name.remove('Navina')
print(name)

name.discard('Swastika')
print(name)

name.pop()
print(name)

name.clear()
print(name)

del name
#print(name)


s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8,9,10}
print(s1.union(s2))# merge s1 and s2
print(s1 | s2)#same as union
s3= s1.symmetric_difference(s2)#return new set
print(s3)
s1.symmetric_difference_update(s2)#update the set
print(s1)

cities1 ={"Mumbai","Delhi", "Bengaluru",  "Hyderabad", "Chennai"}
cities2 = {"Indore", "Bhopal", "Surat", "Nagpur", "Patna", "Goa"}
print(cities1.isdisjoint(cities2))#isdisjoint checks where all the value is present in the set or not, if present then return TRUE otherwise FALSE
print(cities1.issuperset(cities2))#checks If all the elements of the second set are present in the first set, it returns True. Otherwise, it returns False.
print(cities1.issubset(cities2))#checks f every element of the first set exists in the second set, it returns True. Otherwise, it returns False.

#frozenset methods means you cannot add or remove elements.
sett = frozenset({'hi','hello'})
print(sett)
print(type(sett))#<class 'frozenset'>