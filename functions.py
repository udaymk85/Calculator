# def greet():
#     print("Hello mr Stark, how may i help you? ")

# greet()
# def marriage(boy,girl): #parameters
#     print(f"{boy} and {girl} are getting married")

# marriage("stark","pepper") # positional arguements


# def killer (a,b):
#     print(f"{a} is killed by {b}")

# killer ("thanos","iron man")
# killer ("ultron","Stark")
# killer ("red skull","captain america")
# killer ("hela","Thor")    

# killer( a = 'obadiah', b = 'tony')


# def tables(num):
#     for i in range (1,11):
#         print (f'{num}x{i}={num*i}')

# tables(2)

# tables(5)

# def func():
#     x='stark' #local variable
#     print ("i am something that you don't know bitch")

# func()


def add(*numbers):
    return sum(numbers)


print (add(1,58,4,64))

def student_info(**details):
    print(type(details))
    for key,value in details.items():
        print(f"{key}: {value}")

student_info(name= "Stark" , age= 22 , course= "python")