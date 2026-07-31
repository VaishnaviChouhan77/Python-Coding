# .................list.....................
# list = [int , float , str ]

marks = [99.99 , 88.88 , 77.77 , 66.66 , 89.0 , 74.4 ]
print(marks)
print(len(marks))
print(type(marks))
print(marks[3])
print(marks[0])


student = [ 'vaishu' , 17 , "raghogarh" , 74.4]

print(student)
print(student[0])

student[0] = "vaanii"

print(student)

# ..........................slicing.................

marks = [99.99 , 88.88 , 77.77 , 66.66 , 89.0 , 74.4 ]
print(marks[0:4])
print(marks[:6])
print(marks[-5:-1])
print(marks[1:len(marks)])


# ....................methods...........................


list = [1,2,3]
list.append(4)
print(list)


list = [1,5,3,4,2]
list.sort()
print(list)


list = [1,5,7,8,6,4,3,2]
list.sort(reverse=True)
print(list)


list = [1,5,7,9,8,4,6,3,2]
list.reverse()
print(list)


list = [1,2,3]
list.insert(1, 6)
print(list)

list = [1,5,3,4,2]
list.remove(3)
print(list)

list = [1,5,3,4,2]
list.pop(2)
print(list)


#  ..........................python tuple...................

tup = (2,1,3,1)
print(type(tup))
print(tup[1])
print(tup[3])

tup = ()
print(type(tup))

tup = (2,)
print(type(tup))

tup = (2)
print(type(tup)) #(2,)it's tuple but (2)it's a str,int,

# slicing in tuple 

tup = (2,1,3,1)
print(tup[1:4])

tup = (2,1,3,1)
print(tup.count(1))

tup = (2,1,3,1)
print(tup.index(2))


# question 1

movies = []
mov1 = input("enter first movie:")
mov2 = input("enter second movie:")
mov3 = input("enter third movie:")

print(mov1)
print(mov2)
print(mov3)

movies.append(mov1)
movies.append(mov2)
movies.append(mov3)


print(movies)

# question 2

list1 = [1,2,3,2,1]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1.copy()):
    print("pelindrome")

else:
    print("not pelindrome")

# ..............................................

list2 = [1,2,3,4,1]

copy_list2 = list2.copy()
copy_list2.reverse()

if(copy_list2 == list2.copy()):
    print("pelindrome")

else:
    print("not pelindrome")

# question 3

tup = ["C", "D", "A", "A", "B", "B", "A"]
print(tup.count("A"))


tup = ["C", "D", "A", "A", "B", "B", "A"]
tup.sort()
print(tup)

# ...............................end........................


