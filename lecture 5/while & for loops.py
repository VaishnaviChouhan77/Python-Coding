# ....................... while loops...................
count = 1
while count <= 5:
    print("hello")
    count += 1

i = 1
while i <= 10:
    print("vaishu", i)
    i += 1

# # print numbers from 1 to 5 

i = 1
while i <= 5:
    print(i)
    i += 1

print("ended loop")

i = 5
while i >= 1:
    print(i)
    i -= 1

print("ended loop")

# question 1
i = 1
while i <= 100:
    print(i)
    i += 1
print("ended loop")


# question 2

i = 100
while i >= 1: #stoping condition 
    print(i)
    i -= 1

# question 3

n = int(input("enter number :"))
i = 1 
while i <= 10:
    print(n*i)
    i += 1

# question 4

nums = [1,4,9,16,25,36,49,64,81,100]

idx = 0
while idx < len(nums):
    print(nums[idx])
    idx += 1

# # like question 4 

heroes = ["ironmam", "thor", "superman", "batman",]

idx = 0
while idx < len(heroes):
    print(heroes[idx])
    idx += 1

# question 5

nums = [1,4,9,16,25,36,49,64,81,100, 36]

x = 36 

i = 0
while i < len(nums):
    if(nums[i] == x):
        print("found at idx", i)
    else:
        print("finding..")    

    i += 1    

# break & continue............
i = 1
while i <= 5:
    print(i)
    if(i == 3):
        break
    i += 1

print("ended loop")    

i = 1
while i <= 5:
    
    if(i == 3):
        i += 1
        continue # means skip
    print(i)
    i += 1



i = 1
while i <= 10:
    
    if(i%2 != 0):
        i += 1
        continue # means skip
    print(i)
    i += 1


# ..................for loops..................    

nums = [ 1, 2, 3,4, 5]
for val in nums:
    print(val)

vaggies = ["potato", "tomato", "brinjal"]

for val in vaggies:
    print(val)

#  # for loop in tuple

tup = (1, 2, 3, 4, 5, 6, 7, 8)

for num in tup:
    print(num)

str = "apnacollage"

for char in str:
    print(char)

else:
    print("end")

# # question 1
# linear search ..............................
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
 
for el in nums:
    print(el)


# # question 2

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49]

x = 49

idx = 0 
for el in nums:
    if(el == x):
        print("number found at idx", idx)
    idx += 1

# ....................range.............................


for i in range(10): # range(stop)
    print(i)

print("END.........")


for i in range(2, 10): # range(start, stop)
    print(i)

print("END........")


for i in range(2, 10, 2): # range(start, stop, step)
    print(i)

print("END........")

# # even nums print
for i in range(2, 100, 2): # range(start, stop)
    print(i)

print("END........")

# # odd nums print

for i in range(1, 100, 2): # range(start, stop)
    print(i)

print("END........")


# question 1

for i in range(1, 101): # range(start, stop)
    print(i)

print("END........")

# question 2

for i in range(100, 0, -1): # range(start, stop)
    print(i)

print("END........")

# question 3

n = int(input("ener your number :"))

for i in range(1, 11): # range(start, stop)
    print(n * i)

print("END........")

# paas statement (skip some time)

for i in range(2): # range(start, stop)
    pass

if i > 5:
    pass

print("some useful work")

# ....................................

# question 4

n = 5   # N = 1,2,3,4,5,6......

sum = 0 
for i in range(1, n+1):
    sum += i

print("total sum =", sum)    

# while rule

n = 7
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1

print("total sum =", sum)

# question 5
# while method
n = 7
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1

print("fectorial =", fact) 

#  range method

n = 7
fact = 1
for i in range(1, n+1):
    fact *= i

print("fectorial =", fact) 

# .............................end......................