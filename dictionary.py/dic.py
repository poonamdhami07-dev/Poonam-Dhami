#dictionary is ordered
name ={
    1: "Ananya",
    2: "Bhumi",
    3: "Chetan"
}
print(name)
print(name.keys())
print(name.values())
print("Name of roll number 2 is : ",name[2])#access single value ; it gives error if key is not present in the dictionary
print(name.get(3))#access through .get(); it returns none if key is not present in the dictionary

for keys in name:
    print(name[keys])
for values in name.values():
    print(values)

for key, value in name.items():
    print(key, ":", value)
for key, value in name.items():
    print(f"The value corresponding to the key {key} is {value}.")


#add 
name[4] = "David"
print(name)
name.update({5: "Navin"})
print(name)

#remove
name.pop(5)
print(name)
name.popitem()#popitem() removes last inserted item.
print(name)

del name[2]#del keyword removes the item with the specified key name.
print(name)

name.clear()#empties the dictionary.
print(name)

del name #del keyword can also delete the dictionary completely.
#print(name)

#methods
marks1 = {
    "Alok" : 87,
    "Shivani": 76,
    "Yash" :80
}
marks2 ={
    "Ananya": 99,
    "Bhumi" : 79,
    "Chetan": 98,
    "David": 80
}
marks1.update(marks2)
print(marks1)

#loop
for x in marks1:
    print(x)

for x, y in marks1.items():
  print(x,"got", y,"marks.")

#you cannot copy dictionary
#for copying , uou have to take new variable
marks = marks1.copy()
print(marks)

#nested dictionary = A dictionary can contain dictionaries, this is called nested dictionaries.

stu = {
    "stu1" : {
        'name' : "Arvind",
        'age' : 19
    },
     "stu2" : {
        'name' : "Bikram",
        'age' : 20
    },
     "stu3" : {
        'name' : "Manish",
        'age' : 18
    },
     "stu4" : {
        'name' : "Kapil",
        'age' : 19
    },
      "stu5" : {
        'name' : "Naman",
        'age' : 17
    }
}
print(stu)  

#OR


stu1 = {
    "name" : "Arvind",
    'age' : 19
}
stu2 = {
   'name' : "Bikram",
    'age' : 20
}
stu3 = {
    'name' : "Manish",
    'age' : 18
}
stu4 = {
    'name' : "Kapil",
    'age' : 19
}
stu5 = {
    'name' : "Naman",
    'age' : 17
}
students = {
    "student1" : stu1,
    "student2" : stu2,
    "student3" : stu3,
    "student4" : stu4,
    "student5" : stu5
}
print(students)

print(students["student2"]["name"])#access item in nested dic


#loops in nested dict
for x, obj in students.items():
    print(x)
    for y in obj:
        print(y+":",obj[y])

print(students.keys())
print(students.values())