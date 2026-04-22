meanings = {
    "bat" : "used to hit the ball",
    "ball": "this gets hit by the bat",
   

}

print(meanings.keys())
print(meanings.values())
print(meanings.items())

new_meanings = {
    "cat" : "a small domesticated carnivorous mammal",
    "dog" : "a domesticated carnivorous mammal.",
  "tiger" : "a large carnivorous feline s."   
}

meanings.update(new_meanings)
print(meanings) 

items = ["milk 1L", "bread 2p", "eggs 12p"]

item_1 = {
    "name" : "milk",
    "quantity" : 1,
    "unit" : "L"
}

item_2 = {
    "name" : "bread",
    "quantity" : 2,
    "unit" : "p"
}

item_3 = {
    "name" : "eggs",
    "quantity" : 12,
    "unit" : "p"
}

print(item_1)
print(item_2)       
print(item_3)   
print(f"total quantity: {item_1['quantity'] + item_2['quantity'] + item_3['quantity']}")