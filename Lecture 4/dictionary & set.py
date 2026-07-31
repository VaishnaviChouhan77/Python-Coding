# ...............dictinory............................

# dict = {
#     "key" : "value",
#     "name" : "apnacollage",
#     "learning" : "coding",
#     "age" : "17",
# }

# print(dict)

# dict = {
#     "name" : "vaishnavi",
#     "subjects" : ["python", "c", "java",],
#     "topics" : ("info", "set",),
#     "age" : "17",
# }
# print(dict)


# dict["name"] = "vaanii"
# dict["surname"] = "chouhan"



# print(dict["name"])
# print(dict["subjects"])
# print(dict["age"])
# print(dict["topics"])

# print(dict)

# nesting..............

# student = {
#     "name" : "vaishnavi",
#     "subjects" : {"phy": 60,
#                   "chem" : 59,
#                    "maths" : 80, 
#                    },
#     "age" : "17",
# }

# print(student)

# # ......................... dict methods..................

# student = {
#     "name" : "vaishnavi",
#     "subjects" : {"phy": 60,
#                   "chem" : 59,
#                    "maths" : 80, 
#                    },
#     "age" : "17",
# }

# # print(student.keys())
#                         #   this use or only print(len(list(student.keys()))) this same
# # print(len(student))

# print(len(list(student.keys())))

# print(student.values())

# print(student.items())

# print(student["name"])
#                         # this are same
# print(student.get("name"))

# student.update({"city" : "delhi"})

# print(student)
# dict = {} #empty dict
# ........................sets.............................

# collection = {1,2,2,3,"vaishu",4,5,"hello"}

# print(collection)
# print(len(collection))


# collection = set() #empty set:syntax

# ..................sets methods..................

# collection = set()
# collection.add(1)
# collection.add(2.3)
# collection.add("vaishu")

# collection.remove(2.3)
# collection.clear()

# print(collection)

# collection = {"hello" , "vaishu" , "vaanii" , 1 , 3}
# print(collection.pop())

# set1 = {1,3,5,7,"vaishu"}
# set2 = {4,5,7,"vaannii"}

# print(set1.union(set2))

# set1 = {1,3,5,7,"vaishu"}
# set2 = {4,5,7,"vaannii"}

# print(set1.intersection(set2))

# question 1

# dict = {
#     "cat" : "a small animal",
#     "table" : ["a piece of furniture", "list of facts & figures"]

# }

# print(dict)

# question 2

# subjects = { "python", "java", "c++", "c", "java", "javascript", 
#             "python", "c++", "java", "python",}

# print(len(subjects))

# question 3

# marks = {}

# x = int(input("enter phy : "))
# marks.update({"phy" : x})

# x = int(input("enter chem : "))
# marks.update({"chem" : x})

# x = int(input("enter maths : "))
# marks.update({"maths" : x})

# print(marks)

# question 4

values = {
    ("float", 9.0),
    ("int", 9)
}

print(values)