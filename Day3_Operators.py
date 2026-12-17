# OPERATORS

# a = 10
# b = 2
# c = a+b
# print(c)
# print(b-a)
# print(a*b)

# print(a/b) # Division - float value - 5.0
# print(a//b) # truncate decimal value -- Floor division - 5
# print(a%b) # reminder - Modulas
# print(2**3) # exponent - 2*2*2

# Assignment operator
# x = 20
# x+=10 # x = x+10 -- 20+10
# print(x)

# x-=15
# print(x)

# x*=2
# print(x)

# ----------------------------------------------

# Calculate total and average marks
# eng = 80
# maths = 90
# sci = 95

# Total = eng + maths + sci
# print(Total)

# Average = Total/3
# print(Average)

# # Calculate the area of the rectangle
# Length = 10
# breadth = 5
# Area = Length * breadth
# print(Area)

# Find the last digit
# num = 12345
# a = num % 10
# print(a)
# # floor division - divide by 10 and remove the last digit
# b = num // 10
# print(b)

c = 4567321 % 1000
print (c)

d = 4567894567 // 10000
print(d)

# print("a:", 2**5)
# print(2**5)
# print(3**4)
# print(4**6)

# comparison operator
# -----------------------------
# a = 20
# b = 10
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

# student pass/fail
# mark = 45
# pass_mark = 40
# print("Pass/Fail",mark >= pass_mark)

# shopping discount eligibility
# purchase amount = 2500
# min purchase amt = 200
# print(2500 >= 200)

# logical operator
# -------------------------
# a = 10
# b = 20
# print(a>5 and b>15)
# print(a>15 or b>15)
# print(not(a>5))

# student is eligible for an exam if:
# attendance is 75% or abv
# mark are 40 or abv
# check whether the student is eligible
# mark = 65
# attendence = 80
# print(mark>=40 and attendence>=75)

# Membership operator
# ------------------------
# a = "Python"
# # print("p" in a) # small letter p not in Python word
# # print("P" in a)
# # print("f" in a)
# print("k" not in a)

# colors = ["red","green","blue"]
# print("red" in colors)
# print("yellow" not in colors)

# list of student names : "Anu" is present or not
# names = ["Anna", "Anu","merin"]
# print("Anu" in names)
# print("Anu" not in names)

# Identity Opertors : is, is not
# --------------------------
# a = [1,2,3]
# b = [1,2,3]
# print(a is b)
# # list same, but different object locations(memory location)
# print(id(a))
# print(id(b))

# c = a
# print(a is c)
# print(id(c))
# print(id(a))

# a = ["anna","merin"]
# b = ["anna","merin"]
# print(a is b)
# c = a
# print(a is c)
# print(10+5*2)
# print((10+5)*2)

# # Indentation (tab = 4 spaces)
# if 5>2:
#     print("correct")

# check whether a number is even or odd
# num = 25
# a = num % 2 == 0
# print("Even",a)
# print("odd", not(a))

# assign 100 to salary and update salary to 2000
# salary = 100
# salary += 1900
# print(salary)

