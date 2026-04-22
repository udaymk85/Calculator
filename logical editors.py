name = input("enter your name: ")
test_score_1 = input("enter your science score: ")
test_score_2 = input("enter your maths score: ")
test_score_3 = input("enter your business score: ")
total_score = int(test_score_1) + int(test_score_2) + int(test_score_3)
print(f"hello {name}, your total score is {total_score}.")

import time 
from itertools import cycle 
lights = [
    ("green", 2),
    ("yellow", 0.5),
    ("red", 2)
]
colors = cycle(lights)
try:
 while True :
    c,s = next(colors)
    print(c)
    time.sleep(1)
except KeyboardInterrupt:
    print("\nTraffic light simulation stopped.")    


q1 = {1,2,3}
q2 = {3,4,5}
print(q1 | q2) #union
print (q1 & q2) #intersection
print(q1 - q2) #difference


S = {1,2,3,4,5}
S.add(6)
print(S)
S.remove(4)
print(S)
S.discard(10) #does not raise error if element is not present
print(S)
a = S.pop()
print(a)
S.clear()
print(S)