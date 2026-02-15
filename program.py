products = {

    'Ankara fabric': 120.50,
    'Plantain chips(pack)': 15.00,
    'Palm oil (1L)': 45.00,
    'Waakye (plate)': 25.00,
    'Fufu portion' : 35.00

}

cart = ["Ankara fabric", "Plantain chips (pack)", "Palm oil (1L)", "Fufu portion", "Fufu portion"] 

total = 0
count ={}
first = 1
#Calcukate the toal price and the number of products
for i in cart:
    if i in products:
        

        
        price = products[i]
        total += price
        if i in count:
            count[i]+= 1
        else:
            count[i] = 1

discount = 1
if total> 200:
    discount = 0.9
elif 100<total<=200:
    discount = 0.95
else:
    discount = 1

message = f"""
Items bought:{count}
Subtotal = {total}
Discount = {discount}
Amount Payable = {total*discount}
"""
print(message)
