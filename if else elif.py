
#Traffic Light
traffic_color = input("Enter the Traffic Light Color: ")

if traffic_color == "red":
    print("Stop")
elif traffic_color == "yellow":
    print("Get Ready")      
elif traffic_color == "green":
    print("Go") 
else:
    print("Invalid Traffic Light Color")
    

#Attendance
attendance = input("enter your attendance percentage: ")
is_teacher_friend = input("is the teacher your friend? (yes/no): ")

if attendance >="75" or is_teacher_friend == "yes":
    print("You are eligible to sit for the exam.")
else:
    print("You are not eligible to sit for the exam.")


#Bus ticket

bangalore = "500 rupees"
mumbai = "1000 rupees"
hyderabad = "700 rupees"

gender = input("Enter your gender: ")
Age = input("Enter your age: ")
destination = input("Enter your destination: ")


if gender == "female" and Age <= "18":
    print("You are eligible for a 50% discount on the bus ticket.")

elif destination == "bangalore":
    print (f"the ticket price for {destination} is {bangalore}")

elif destination == "mumbai":
    
    print (f"the ticket price for {destination} is {mumbai}")
elif destination == "hyderabad":
    
    print (f"the ticket price for {destination} is {hyderabad}")
else:
    print("Invalid destination")

    