# oops
mobiles = {
    1 : {"brand" : "Samsung" , "price " : 126000},
    2 : {"brand" : "Apple" , "price" : 139000}

}


class Mobile:

    def show_price(self, id):
        print ("Price is :", mobiles[id]["price"] )

    def show_brand(self, id): 
        print ("brand is :", mobiles[id]["brand"])


#create object
obj = Mobile()

#call methods
obj.show_price(1)
obj.show_brand(2)