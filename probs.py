#1
print ("hello,My name is Stark")

#2
a= 50
b= 25

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a==b)

a,b=b,a

print(f"a={a}, b={b}")

#3

a=input("Enter your name: ")
b=input("Enter your age: ")
print(f"Hello {a}, you are {b} years old.")


a = input("Enter A Text: ")
print(  a.upper() )
print( a.lower() )
print(a.replace(" ", "_") )
print(a.strip() )

input_string = input("Enter a string: ")
print(f"Length of the string: {len(input_string)}")

print("Hello\n\tWorld\tThis is a tabbed line.\\")

4

t= input("Enter a number: ")
v=input("Enter another number: ")
print (t>v and t>v )
print (t>v or t>v )
print (not t>v)

a=int(input("Enter Your Age: "))

if a>18:
    print("You Are An Adult")
else:
    print("You Are A Minor")


g=input("enter a string: ")
print('a' in g)

list = [1, 'hi', 3, 4]

list.append(5)
print(list)
list.insert(1, 'bye')
print(list)
list.remove(3)
print(list)

list = [1, 15, 2, 8, 9, 7, 3, 4, 6]
list.sort()
print(list)
list.reverse()
print(list)

tuple = (1, 'hi', 3, 4,'stark')
ruple = (5, 'bye', 6, 7,'lannister')

print(tuple[0:3])

t = tuple + ruple
print(t)

set1 = {'banana','guava'}
set2 = {'apple','guava'}
print (set1.union(set2))
print (set1.intersection(set2))
print (set1.difference(set2))
set1.add('orange')
print(set1)
set1.remove('banana')
print(set1)
set2.discard('guava')
print(set2)
print(set1('mango'))

tuple and set
