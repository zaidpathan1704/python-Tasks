#Task 1 – Student Grade Calculator
#Create a function named calculate_grade().
#The function should accept:
#Student name
#Marks (out of 100)
#Based on the marks, return the grade.


def calculate_grade(student_name, marks):
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "Fail"

    return f"Student: {student_name}, Marks: {marks}, Grade: {grade}"

name = input("Enter student name: ")
marks = int(input("Enter marks (out of 100): "))

result = calculate_grade(name, marks)
print(result)



#Task 2 – Restaurant Bill Calculator
#Create a function named generate_bill().
#Parameters:
#Customer name
#Total bill amount
#discount percentage (default = 10)
#Calculate the final amount after discount and return it.

def generate_bill(customer_name, total_bill, discount_percentage=10):
    final_bill = total_bill - (total_bill * discount_percentage / 100)

    return (
        f"Customer : {customer_name}\n"
        f"Discount : {discount_percentage}%\n"
        f"Final Bill : ₹{final_bill:.0f}"
    )

# Example
print(generate_bill("Amit", 2500))


#Task 3 – Shopping Cart Total
#Create a function named cart_total(*prices).
#The function should accept any number of product prices and return:
#Total amount
#Number of products
#Average product price
def cart_total(*prices):
    total = sum(prices)
    print("Products :", len(prices))
    print("Total : ₹", total)
    print("Average : ₹", total / len(prices))

# Example
cart_total(1200, 450, 899, 150)


#Task 4 – Employee Information System
#Create a function named employee_details(**details).
#The function should accept employee information using keyword arguments.
#Display all the information in a neat format.

def employee_details(**details):
    print("Employee Details\n")

    for key, value in details.items():
        print(key, ":", value)

# Example
employee_details(
    name="Priya",
    age=28,
    department="HR",
    salary=55000,
    city="Pune"
)

#Task 5 – Movie Ticket Booking
#Create a function named book_ticket().

#Parameters:

#Movie name
#Number of tickets
#Ticket price (default = ₹250)
#Snack items (*args)
#Customer details (**kwargs)
#Display:

#Movie name
#Total ticket amount
#Snack items ordered
#Customer details

def book_ticket(movie, tickets, price=250, *snacks, **details):
    print("Movie :", movie)
    print("Tickets :", tickets)
    print("Ticket Price : ₹", price)
    print("Total : ₹", tickets * price)

    print("\nSnacks")
    for item in snacks:
        print("-", item)

    print("\nCustomer Details")
    for key, value in details.items():
        print(key, ":", value)

# Example
book_ticket(
    "Avengers",
    3,
    300,
    "Popcorn",
    "Cold Drink",
    name="Rahul",
    city="Nashik"
)


#Bonus Task – Online Food Ordering Syste
#create a function mande place_order
#Requirements:
#Restaurant name (positional argument)
#Customer name (keyword argument)
#Delivery charge (default = ₹40)
#Unlimited food items (*args)
#Additional order details (**kwargs) such as address, phone number, payment mode, landmark, etc.
#The program should display a complete order summary including:

#Restaurant name

#Customer name
#Ordered food items
#Number of items
#Delivery charge
#Additional customer details

def place_order(restaurant, *items, delivery_charge=40, customer="", **details):
    print("========== ORDER RECEIPT ==========")
    print("Restaurant :", restaurant)
    print("Customer   :", customer)

    print("\nOrdered Items:")
    for item in items:
        print("-", item)

    print("\nNumber of Items :", len(items))
    print("Delivery Charge : ₹", delivery_charge)

    print("\nCustomer Details:")
    for key, value in details.items():
        print(key, ":", value)

    print("\nThank You! Visit Again 😊")
    print("===================================")


# Example
place_order(
    "Domino's",
    "Pizza",
    "Garlic Bread",
    "Coke",
    customer="Rahul",
    address="Pune",
    phone="9876543210",
    payment="UPI"
)




