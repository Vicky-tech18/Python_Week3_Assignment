# Function to calculate the discount
def calculate_discount(price, discount_percentage):
    if discount_percentage >= 20: # Check if discount is 20% or higher
        discount_amount = price * (discount_percentage / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price # No discount if less than 20%
    
# Main program
# Get input from user
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

# Call the function
final_price = calculate_discount(price, discount_percent)

# Print the result
print("Final Price: ", final_price)