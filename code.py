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
#(You can take help of built-in data types)
value={9,"9.0"}
print(value)
number={
    ("float",9.0),
    ("int",9)
}
print(number)