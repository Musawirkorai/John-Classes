#While Loop
# count = 0

# while count <=20:
#    print("Count : ",count)
#    count += 2

# For Loop:
# for i in range (0 , 20):
#    print("Number : ",i)

#Nested Loop :
# for i in range (1,4):
#    for j in range(2,5):
#       print(i,j)


#Break Statement to stop the loop

# for i in range(1,1000):
#    if i == 4 :
#       continue
#    #useless condition
      
#    if i ==100:
#       break
#    print(i)

 

while True: 
   num = int(input("Enter the Number (0to Exit)"))

   if num ==0:
      break
   for i in range(1,11):
      print(num , "x", i , "=" , num*i)

   print()


correct_password = "1234"
entered_password = ""

while entered_password != correct_password:
    entered_password = input("Enter password: ")
    
    if entered_password != correct_password:
        print("Wrong password, try again!")

print("Access Granted")