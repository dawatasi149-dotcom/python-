# marks =float(input("Enter a marks of students "))
# if(marks>100):
#     print("Problem in number checking")
# elif(marks >= 90 and marks < 100):
#     print("You got A+")
# elif(marks>=80 and marks<90):
#     print("You got A")
# elif(marks>=70 and marks<80):
#     print("You got B+ ")
# elif(marks>= 60 and marks<70):
#     print("You got B")
# elif(marks >=50 and marks<60):
#     print("You got C+")
# elif(marks>=40 and marks<50):
#     print("You got C")
# elif(marks>=30 and marks<40):
#     print("You got D+")
# else:
#     print("You are fail in exam ")
# print("hello world in the begining of the a")
# print("hello")
#learning list in python in day 2
# marks = [1,2,3,4,5]
# print(marks[2])
# print(marks[1:4])
#method in list in python 
# list = [1,2,4,5,6,7]
# list.append(3);
# list.sort()
# list.sort(reverse=True)
# list.insert(2,5)
# list.remove(2)
# list.pop(3)
# print(list)

#touple in python 
# tup =(1,2,3,4,5,2,6,7)
# print(type(tup))
# print(tup.index())
# print(tup.count(2))


#WAP to input the three movie form user and arrange them in a list 
# movie = str(input("enter your favurate movie "))
# movie1=str(input("enter you favurate movie "))
# movie2=str(input("enter yuour second best movie "))
# movie3=str(input("enter your third best movie "))
# list=[]
# list.append(movie1)
# list.append(movie2)
# list.append(movie3)
# print(list)

#lrarnig Dictionary and set in python 
# dict={
# "name":"dawa",
# "age": 21,
# "subject":"ICT",
# "Gender":"male",
# "marks":{
#     "math":30,
#     "che":56,
#     "phy":56
# }
# }
# print((dict).items())


# WAP i python to store following meanings in a python disctionary 
#. table :"a piece of furniture ",list of face and figure 
#. cat :"a small animal "
# disctionary ={
#     "cat":"a small animal ",
#     "table":["a piece of furniture ","list of face and figure "]
# }
# print(disctionary)

# you are a given a list of subject for student .assume one classroom is requre for 1 subject .how many 
#classrooms are needed by a student
#python java c++
# subject={"python","java","c++","python","javascript","java","python","java","c++","c"}
# print(len(subject))


#WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.
# marks ={}
# x=float(input("Enter your maths marks "))
# y=float(input("Enter your chemistry marks "))
# z=float(input("Enter your physics marks"))

# marks.update({"math":x})
# marks.update({"chemistry":y})
# marks.update({"physics":z})
# print(marks.items())

#Figure out a way to store 9 & 9.0 as separate values in the set.
# #(You can take help of built-in data types)
# value={9,"9.0"}
# print(value)
# number={
#     ("float",9.0),
#     ("int",9)
# }
# print(number)
#learning loops in python 
# i= 1
# while i<=100 :
#     print("hello world ",i)
#     i+=1

#Print numbers from 1 to 100.
# i=1
# # while i<=100:
#     print(i)
#     i+=1
    #Print the multiplication table of a number n

# n=int(input("enter the number"))
# i=1
# while i<=10:
#     print(i*n)
#     i+=1
#Print the elements of the following list using a loop:
#[1, 4, 9, 16, 25, 36, 49, 64, 81,100]
# lis=[1,4,9,16,25,36,49,64,81,100]
# i=0
# while i<len(lis):
#     print(lis[i])
    # i+=1
    #Search for a number x in this tuple using loop:
    #[1, 4, 9, 16, 25, 36, 49, 64, 81,100]

# top=(1, 4, 9, 16, 25, 36, 49, 64, 81,100)
# x=int(input("enter a number you want to search in touple "))
# i=0
# while i < len(top):
#     if(top[i]==x):
#         print("found at ",i+1)
#     i+=1

#Print the elements of the following list using a loop:
#[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# lis=[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# for num in lis:
#   print(num)

#Search for a number x in this tuple using loop:
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# top=(1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# x=25
# idx=1
# for num in top:
#     if(num==25):
#         print("found ",idx)
#     idx+=1

# for i in range(10):
#     print("hello world")

#WAP to find the sum of first n numbers. (using while)
# n=int(input("Enter a number :"))
# i=1
# sum=0
# while i<=n:
#     sum+=i
#     i+=1
# print(sum)

#WAP to find the factorial of first n numbers. (using for)
# n=int(input("Enter a number to find factorial :"))
# i=1
# for num in range(1,n+1):
#     i=i*num

# print(i)
 

#learniung function in python 

# def cal_sum(a,b):
#     sum=a+b
#     return sum
# sum=cal_sum(1,2)
# print(sum)

# def ava():
#     a=int(input("enter a number "))
#     b=int(input("Enter a number "))
#     c=int(input("enter a number "))
#     avg=(a+b+c)/3
#     return avg
# avg=ava()
# print("avarage of the number is ",avg)
#WAF to print the length of a list. (list is the parameter)
# lis=["kathmandu","charikot","makwanpur","Biratnagar"]
# def city_len(list):
#     print(len(lis)) 

# city_len(lis)
#WAF to print the elements of a list in a single line. (list is the parameter)
# city=["kathmandu","pokhara","narayani","biratnagar","bardibas"]
# def print_city(list):
#     for items in list:
#         print(items,end="")
        
# print_city(city)
#learned recursion and function in python 
# print("hello world ")
# def show(n):
#     if(n==0):
#         return 
#     print(n)
#     show(n-1)

# show(5)

# def cal_area(a,b):
#     area = a*b
#     print(area)
#     return area

# cal_area(2,3)

#learning file io in python 


# import os 
# f= open("sample.txt","w")
# data=f.write(" ")
# print(data)
# f.close()


# Create a new file "practice.txt" using python. Add the following data in it:
# Hi everyone
# we are learning File I/0
# using Java.
# I like programming in Javword ="learning"
def find_str():
 word=str(input("enter a string :"))
 with open("practice.txt","r") as f:
    data= f.read()
    if(word in data):
        print("found")
    else:
        print("not found")

find_str()

def check_line():
   word=str(input("Enter a string :"))
   data=True
   line_no=1
   with open("practice.txt","r") as f:
      while data:
         data=f.readline()
         if(word in data):
            print(line_no)
            return 
         line_no+=1

check_line()