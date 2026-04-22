
# # def celsuis_to_fahrenheit(celsius):
# #     return (9/5)*celsius + 32
# # def fahrenheit_to_celsius(fahrenheit):
# #     return (5/9)*fahrenheit - 32

# # print ("choose conversion: ")
# # print ("1. celsius_to fshrenheit ")
# # print ("2. fahrenheit_to_celsius ")

# # choice = int(input ("Enter 1 or 2:"))


# # if choice == 1:
# #     c = float(input("Enter a temp: "))
# #     print ("result", celsuis_to_fahrenheit(c), "F")
# # elif choice ==2:
# #     f = float(input("Enter a temp: "))
# #     print("Result",fahrenheit_to_celsius(f),"C") 

# # else: 
# #     print ("Invalid bitch")
    

# # a = input ("enter a sentence: ")
# # words = a.split()
# # print (words)
# # print(len(words))

# # num = int(input("Enter a number: "))

# # if num % 2==0:
# #     print (f"{num}" " is even")
# # else:
# #     print (f"{num}" " is odd")
    
               
# # a = input("Enter a word: ") 
# # print (a[::-1])


# # n = int(input("Enter a Number"))
# # print (n)

# # if n %2==0 and range(2,6):
# #     print("Not Weird")
    
# # elif n in range(6,21):
# #     print("Weird")
    
# # elif n>20:
# #     print("Not Weird")
# # else:
# #     print("Weird")


# # a = int(input("Enter the first number: "))
# # b = int(input("Enter the second number: "))
# # c = int(input("Enter the third number: "))


# # largest = a 
# # if b > largest:
# #     largest = b 
# # if c > largest:
# #     largest = c
# # print ("the largest is : " , largest)

# # a = int(input("Enter a number : "))

# # if a < 0:
# #     print ("no factorial for negative numbers")
# # else:
# #     fact = 1
# #     for i in range (1, a + 1 ):
# #         fact = fact * 1

# # print ("Factorial is : " , fact)

# # n = list(input("Enter a number : "))
# # n.reverse()
# # rev_num = "".join(n)

# # print (rev_num)

# # n = int(input("Enter a number : "))
# # result = n**2
# # print (result)

# # num = int(input("Enter a numnber : "))
# # for i in range (1,11):
# #     print(f"{num}x{i}={num*i}")


# # #object oriented programming = a programming paradigm that uses objects and classes to structure code in a way that is easy to understand and maintain.
# # class book:
# #     def __init__(self, title, author = "unknown"):
# #         self.title = title
# #         self.author = author


# #     def show_book(self):
# #         print (f"title: {self.title} , author {self.author}")

# # book1 = book("The Hunt Of DR.Doom")
# # book2 = book("The invincible Iron man", "Stark")

# # book1.show_book()
# # book2.show_book()


# # class bike:
# #     def __init__(self, bike, brand):
# #         self.bike = bike
# #         self.brand = brand
        

# #     def bike_docs (self):
# #         print (f"bike: {self.bike}, brand: {self.brand}")

# # bike1 = bike("interceptor 650", "Royal Enfield")
# # bike2 = bike ("DUke 390", "KTM")
# # bike3 = bike ("Bonoville T100", "Triumph")
# # bike4 = bike ("RX 100", "Yamaha")
# # bike5 = bike ("RR 310", "Apache")
# # bike6 = bike ("G310rr", "BMW")



# # bike1.bike_docs()


# # class car:
# #     def __init__(self, car_name, brand, model="Unknown" ):
# #         self.car_name = car_name
# #         self.brand = brand
# #         self.model = model

# #     def car_docs(self):
# #         print (f"car name {self.car_name}, brand {self.brand}, model {self.model}")

# # car1 = car("M4", "BMW")
# # car2 = car("Slavia", "Skoda", "Monte carlo")
# # car3 = car("Virtus", "Volkswagon", "GT")
# # car4 = car("i 20", "Hyundai", "Asta")
# # car5 = car("Fortuner", "Toyota", "Hybrid")
# # car6 = car("GT3rs", "Porshe")         


# # car1.car_docs()
# # car2.car_docs()
# # car3.car_docs()
# # car6.car_docs()


# # #Inheritance = the ability of a class to inherit properties and methods from another class.
# # class User:
# #     def __init__(self,name,password):
        
# #         self.name = name
# #         self.password = password

# #     def login(self):
# #         print (f"Welcome {self.name}, you have successfully logged in.")    

# #     def User(self):
# #         print (f"Name: {self.name}, Password: {self.password}")    

# # class admin(User):
# #     def admin_panel(self):
# #         print (f"Welcome {self.name}, you have access to the admin panel.")

# # U = User("Stark", "ironman123")
# # a = admin("Tony", "stark123")


# # U.login()
# # a.login()
# # a.admin_panel()


# # #polymorphism = the ability to take  object from different classes and call the same method on each of them.
# # class animal:
# #     def make_sound(self):
# #         print ("Animal makes a sound")

# # class dog(animal):
# #     def make_sound(self):
# #         print ("Woof!")

# # class lion(animal):
# #     def make_sound(self):
# #         print ("roars!")

# # animals = [dog(), lion()]
# # for animal in animals:
# #     animal.make_sound()



# #Bank Account

# class BankAccount:
#     def __init__(self,acc_no,deposits,balance):
#         self.acc_no = acc_no
#         self.deposits = deposits
#         self.balance = balance

#     def check_balance(self):
#         print(f"Account number: {self.acc_no} , deposits: {self.deposits} , balance: {self.balance}")

#     def password(self):
#         password = input("Enter your password: ")
#         if password == "4316":
#             print(f"Access granted. , balance: {self.balance}")
#         else:
#             print("Access denied.")


# account1 = BankAccount ("8693101160708" , "4316" , "10316")     


# account1.password()


class male:
    def __init__(self, name, type):
        self.__name = name
        self.__type = type

    def show_details(self):
        print(f"Name: {self.__name}, Type: {self.__type}")


u = male("Stark", "sigma")

u.show_details()



#Calculator
class calculator:
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        return self.num1 + self.num2

    def subtract(self):
        return self.num1 - self.num2
    
    def multiply(self):
        return self.num1 * self.num2
    
    def divide(self, /):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Error: Division by zero is not allowed."
        
calc1 = float(input("Enter the first number: "))
sum =(input("enter the attribute: "))
calc2 = float(input("Enter the second number: "))



if sum == "+":
    print(calculator(calc1,calc2).add())
elif sum == "-":
    print(calculator(calc1,calc2).subtract())   
elif sum == "*":
    print(calculator(calc1,calc2).multiply())
elif sum == "/":
    print(calculator(calc1,calc2).divide())
else:
    print("Invalid attribute")


