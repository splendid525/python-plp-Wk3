def calculate_discount(price, discount_percentage):
    if discount_percentage>=20:
        discount_amount = (discount_percentage / 100) * price
        final_price = price - discount_amount
        print("The final price after applying discount is: ", final_price)
    else:
        final_price = price
        print("No discount applied, final price is: ", final_price)



price = float(input("Enter the price of the item: "))
discount_percentage = float(input("Enter the discount percentage: "))
calculate_discount(price, discount_percentage)