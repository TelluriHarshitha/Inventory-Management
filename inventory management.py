veg=['tomato','potato','onions','carrot']
Quantity=[55,45,60,55]
price=[20,35,50,42]

item=input("What do you want:")
if item in veg:
  qnt=float(input("How many kgs do you want"))
  i=veg.index(item)
  if qnt>Quantity[i]:
    print("Out of stock")
  else:
    amount=qt*price[i]
    print(item,"is added to cart")
else:
  print("Item is not available")
  


      
