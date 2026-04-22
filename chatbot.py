Bot_name = 'Senorita'
print (f"Hello, I am {Bot_name}, your personal assistant. How can I help you today?")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["hi","hello","hey"]:
        print(f"{Bot_name}: Hello there! How can I assist you today?")

    elif user_input.lower() in ['+', 'add']:
        num1 = float(input("Enter the first number: "))
        
        num2 = float(input("Enter the second number: "))
        result = num1 + num2 
        print(f"{Bot_name}: The sum of {num1} and {num2} is {result}.")    
        break

    elif user_input.lower() in ["bye","goodbye","see you later"]    :
        print(f"{Bot_name}: Goodbye! Have a great day!")
        break
    else:
        print(f"{Bot_name}: I'm sorry, I didn't understand.")

