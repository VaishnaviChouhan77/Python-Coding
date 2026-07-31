  #...........................strings............................#  #
# ............basic operators...........................
# .............. cods -'',"","""""",...........................
str1 = "this is aa string"
str2 = 'aapnacollage'
str3 = """this is a string"""

# .............escape cqence characters........................

str1 = "this is a string.\n we are creating it in python"
print(str1)
str2= "this is a string.\t we are creating it in python"
print(str2)

# concatenation

str1 = "apna"

str2 = "raghogarh"

final_str = str1 + str2
print(final_str)

# length of str 
str1 = "apna"
len1 = len(str1)
print(len1)

str2 = "raghogarh"
len2 = len(str2)
print(len2)


# indexing ...............

str = "apna collage"

print(str[6])

# slicing...............

str = "apna raghogarh"
print(str[1:]) #[1:len(str)]
print(str[:6]) #[0:6]

str = "apple"
print(str[-5:-1])

# string function.............

str = "i am studying python from youtube"
print(str.endswith("ube"))
print(str.endswith("spe"))

str = "i am studying python from youtube"
print(str.capitalize())
print(str)

str = "i am studying python from youtube"
print(str.replace("o","a"))

str = "i am studying python from youtube"
print(str.find("o"))

str = "i am from studying python from youtube"

print(str.count("o"))

# question 1

a = input("enter your name :")
print("length of your name is",len(a))

# question 2

str = "$ is a corruncy $ value 99.99$"
print(str.count("$"))

# ..........................conditional statements................

light = "yellow"

if(light == "green"):
    print("go")

elif(light == "red"):
    print("stop")

elif(light == "yellow"): 
    print("look")       

num = 8

if(num > 4):
    print("greater than 2")
if(num > 6):
    print("greater than 6")
if(num > 10):
    print("greater than 10")  

light = "pink"

if(light == "green"):
    print("go")

elif(light == "red"):
    print("stop")

elif(light == "yellow"): 
    print("look")       

else:
    print("light is broken")

age = 17 

if(age >= 18):
    print("can vote")
else: 
    print("cannot vote")   

marks = int(input("enter you marks :"))

if(marks >= 90):
    print("grade = 'A'")
if(marks >= 80):
    print("grade = 'B'")    
if(marks >= 70):
    print("grade = 'C'") 
else:
    print("grade = 'D'")   

age = 70

# nesting 

if(age >= 18):
    if(age >= 65):
        print("cannot drive")
    else:    
        print("can drive")

else:
    print("cannot drive")        

# quetion 3

num = int(input("enter your number :"))

rem = num % 2

if(rem == 0):
    print("even")

else:
    print("odd")

# question 4

a = 4 
b = 7 
c = 9 

if(a > b and a > c):
    print("greatest num 'a'")

elif(b > c):
    print("greatest num 'b'")

else:
    print("greatest num 'c'")

# ..........................end........................................