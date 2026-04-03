print("hey,  this is varun future robotics enginner ")
print("this is day1 of learning python using vs code app and doing it by self learning ")



myname = "varun"
age = 17
goals = "robotics enginner"
friend = "Chatbot" 
phoneno = "98660xxxx0"
day = "day 1"

print ("name: ",myname)
print ("age: ", age)
print ("goal: ",goals)
print ("day: ", day )
print ("friend: ", friend)
print ("phoneno: ", phoneno )

name= input("enter your name : ")
goal= input("what do you want to become?: ")
print ("Your name is  :",name )
print ("you will become a : ",goal)

age= int(input("enter your age: " ))
if age>=18:
    print("congrats you can now vote ")
else:
    print("sorry man , you need  to wait a little longer ")


for i in range(1,22):
  if  i % 2 ==0:
     print(i," even  number ")
  else:
     print(i," odd number")   



marks= int(input("enter your marks :"))  
if marks>= 90:
   print( "you have topped the class" )
elif marks  >= 70 and marks <= 90:
   print( "good marks" ) 
else:
   print("you failed this class" )         