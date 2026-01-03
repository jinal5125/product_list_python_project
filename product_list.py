products = {}     #main dictionary

menu = """
    1)product manager
    2)customer
    3)exit
"""
main_status = True
while main_status:
    print(menu)
    choice = int(input("Enter ypur choice:"))

    if choice == 1:
        status = True
        while status:
            sub_dic = {}
            product_name = input("Enter product name:")
            product_qty = int(input("Enter product qty:"))
            product_price = input("Enter product price:")

            sub_dic["qty"] = product_qty
            sub_dic["price"] = product_price

            products[product_name] = sub_dic

            print(products)

    elif choice == 2:
        status = True
        while status:
            sub_dic1={}
            customer_product=input("Enter Your Product:")
            customer_qty=int(input("Enter product qty:"))

            sub_dic1["product"] = customer_product
            sub_dic1["qty"] = customer_qty
    else:
        main_status = False