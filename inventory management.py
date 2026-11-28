veg=['tomato','potato','onions','carrot']
Quantity=[55,45,60,55]
price=[20,35,50,42]
while True:
  cart_items=[]
  cart_qnty=[]
  cart_price=[]
  while True: 
    item=input("What do you want:")
    if item=='done':
      if len(cart_items)>0:
        print("Generate bill")
        for i in zip(cart_items,cart_qnty,cart_price):
          print(f'{i[0]: <10} {i[1]: <5} {i[2]: <5}')
        print('='*40)
        print('Total', ' '*10,sum(cart_price))
        break
    if item in veg:
      qnt=float(input("How many kgs do you want"))
      i=veg.index(item)
      if qnt>Quantity[i]:
        print("Out of stock")
      else:
        cart_items.append(item)
        cart_qnty.append(qnt)
        cart_price.append(amount)
        Quantity[i]=Quantity[i]-qnt
        amount=qnt*price[i]
        print(item,"is added to cart")
    else:
      print("Item is not available")
  ch=input("Do you want to close the shop(yes/no)")
  if ch=='yes':
    print("Closing the shop")
    print("Generate reports")
    break

    


  
  


      
