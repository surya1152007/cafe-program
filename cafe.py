menu={"espresso": 8, "latte": 2.5, "cappuccino": 3.0}
cart={}
def show_menu():
    print("-------cafe menu-------")
    for items,price in menu.items():
      print(f"{items}: ${price}")
    print("------------------------")
def add_to_cart():
   show_menu()
   choice=input("enter the coffee you want:").lower()
   if choice in menu:
      qty=int(input("enter the quantity:"))
      cart[choice]=cart.get(choice,0)+qty
      print(f"{qty}x {choice} added to cart.")
   else:
      print("invalid choice")
def view_cart():
   if not cart:
      print("your cart is empty")
   else:
      print("-------your cart-------")
      for item,qty in cart.items():
         print(f"{item} x {qty} - ${menu[item]*qty:.2f}")
      print("------------------------")
def checkout():
   if not cart:
      print("your cart is empty")
      return
   total=0
   print("--------receipt--------")
   for items,qty in cart.items():
      price=menu[items]*qty
      print(f"{items} x {qty}=${price:.2f}")
      total+=price
   if total>500:
      discount=total*0.1
      total-=discount
      print("your discount is applied")
      print(f"total amount:${total:.2f}")
   print("\n -----payment options-----") 
   print("1.pay via cash")
   print("2.pay via card")
   print("3.pay via upi")
   payment_choice=int(input("enter your choice:"))
   if payment_choice==1:
      print(f"payment of ${total:.2f} successful via cash")
   elif payment_choice==2: 
      print(f"payment of ${total:.2f} successful via card")
   elif payment_choice==3:
      print(f"payment of ${total:.2f}successful via upi")
   else:
      print("invalid payment option.defaulting to cash")    
   print("thank you for visiting our cafe")
def main():
    while True:
        print("welcome to surya's cafe")
        print("1.show menu")
        print("2.add to cart")
        print("3.view cart")
        print("4.checkout")
        print("5.exit")
        choice=int(input("enter your choice:"))
        if choice==1:
           show_menu()
        elif choice==2:
           add_to_cart()
        elif choice==3:
           view_cart()
        elif choice==4:
           checkout()
           break
        elif choice==5:
           print("thank you for visiting our cafe")
        else:
           print("invalid choice")
main()