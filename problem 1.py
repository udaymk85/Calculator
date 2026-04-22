# my first own python program
user_name = input("enter your name: ")
Birth_year = int(input("Enter your Birth year: "))
current_year = 2026

Age = current_year - Birth_year

# leave a 4 spaces gap while using if and else statements or else it will give indentation error
if Birth_year > current_year:
    print (f"wait! you were not born yet")

else:
    print(f"hello {user_name} your age is {Age}.")
