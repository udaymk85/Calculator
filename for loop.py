# step up code
range (4,25,2)
for i in range(4,25,2):
    print(i)

#for loop with list
cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai"]
for city in cities:
    print(city)

#for loop with string indexing 
name = ("Stark")
for index,letter in enumerate(name):
    print(letter*(index+1))

#finding index of a number in a list
s = [12,64,46,468,48,15,15,2,15]

for index,num in enumerate(s):
    print(f"{num} is in {index}th index")

#for loop with dictionary
c = {"Name": "Stark", "Age": 30, "City": "New York"}

for key,value in c.items():
    print(key,value)

# TABLES CODE
for i in range(2,11):
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")


s = [15,454,44,69,98,87,89,9,69,4,9,58,54]
x =[]

for num in s:
    x.append(num*2)

print(x)
  
data = {"stark": 30, "steve": 100, "bruce": 35}

for key,value in data.items():
    print(f'{key}: {value}') 


l = [x for x in range(1,11)]
dl = [num*2 for num in l]

print(dl)


print ('Code formation')

l = [int(num) for num in input("Enter the codes: ").split()]

print (l)