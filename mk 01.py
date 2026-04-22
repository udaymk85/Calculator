boy_name = input("boy name: ")
boy_age = int(input("boy age: "))
girl_name = input("girl name: ")
girl_age = int(input("girl age: "))  

age_diff = boy_age  - girl_age

print (boy_name + " loves " + girl_name+".age difference is "+str(age_diff))

# f is used as main format for this line
"""you can use hash for comments which have 1 line and triple quotes 
for multiple lines comments"""   
print(f"{boy_name} loves {girl_name}. Age difference is {age_diff}")