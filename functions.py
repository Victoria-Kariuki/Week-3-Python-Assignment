def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

price = float(input("Enter the price: "))
discount_percent = float(input("Enter the percentage discount: "))
final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print("Discount has been applied! Final_price: ", final_price)
else:
    print("Retained price: ", price)