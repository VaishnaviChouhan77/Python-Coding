#  lecture 1
# ------------arimetic operators------------
a = 6
b = 8

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)



# -------------------relational operators-----------------
# true/false

a = 7
b = 4
print ( a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)



#-----------------assignment opperators-------------
num = 10
num += 5
print(num)
num -= 5
print(num)
num *= 5
print(num)
num /= 5
print(num)
num %= 5
print(num)
num **= 5
print(num)



#---------------logical opperators---------------------
a = 20 
b = 30
print(not True)
print(not (a > b))

val1 = False 
val2 = True

print("and opperator:", (a==b) and (a<b))

print("or opperator:", (a==b) or (a<b))


#-------------------type conversion------------------
a = 2 
b = 4.25

sum = a + b
print(type (sum))

a = int("2")
b = 6.45

sum = a + b

print(type(a))



#--------------------------USER INPUT-------------------
name = input("enter your name:")
age = input("enter your age:")
marks = input("enter your marks:")

print("welcom",name)
print("age =",age)
print("marks =", marks)

#  question = 1
first = int(input("enter first :"))
second = int(input ("enter second :"))

print("sum = ", first + second)
question = 2
side = float(input("enter square side : "))

print("area =", side * 2)

#question = 3

a = float(input("enter first:"))
b = float(input("enter second:"))

print("avg =", (a + b)/2)
