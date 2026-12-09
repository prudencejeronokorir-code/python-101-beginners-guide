"""
Python 101: Your Complete Beginner's Guide from Setup to Running Programs
Repository: https://github.com/prudencejeronokorir-code/python-101-beginners-guide
Description: Complete, runnable script covering all 7 sections of the tutorial:
             printing, variables/swapping, data types, string formatting,
             arithmetic operators, user input/typecasting, and a mini receipt
             generator project.
"""

# ==============================================================================
# SECTION 1: WRITING AND RUNNING YOUR FIRST PROGRAM
# ==============================================================================
# The print() function outputs text or values directly to the console.
print("--- SECTION 1: FIRST PROGRAM ---")
print("Habari! Welcome to Python programming.\n")


# ==============================================================================
# SECTION 2: VARIABLES, REASSIGNING, AND SWAPPING VALUES
# ==============================================================================
# Variables store values in memory using valid identifiers (letters, numbers, _).
print("--- SECTION 2: VARIABLES & SWAPPING ---")

# Assigning and reassigning a variable
stock = 120
stock = stock - 15  # Evaluates 120 - 15, then updates stock to 105
print("Remaining stock:", stock)

# Swapping values between two variables in a single line (tuple unpacking)
morning_shift = "Amina"
evening_shift = "Kamau"
morning_shift, evening_shift = evening_shift, morning_shift

print("Morning shift:", morning_shift)  # Outputs: Kamau
print("Evening shift:", evening_shift)  # Outputs: Amina
print()


# ==============================================================================
# SECTION 3: CORE DATA TYPES AND TYPE CHECKING
# ==============================================================================
# Every value in Python has a specific data type, checked using type().
print("--- SECTION 3: DATA TYPES ---")

age = 23                  # int (whole number)
gpa = 3.85                # float (decimal number)
city = "Nairobi"          # str (text string)
is_graduated = True       # bool (True or False - must be capitalized)
middle_name = None        # NoneType (intentional absence of a value)

print("age:", type(age))
print("gpa:", type(gpa))
print("city:", type(city))
print("is_graduated:", type(is_graduated))
print("middle_name:", type(middle_name))
print()


# ==============================================================================
# SECTION 4: FORMATTING OUTPUT (CONCATENATION VS. F-STRINGS)
# ==============================================================================
print("--- SECTION 4: STRING FORMATTING ---")

town = "Eldoret"
distance_km = 312

# Method 1: String concatenation (+) requires explicit str() conversion for numbers
message = "The distance to " + town + " is " + str(distance_km) + " km."
print(message)

# Method 2: F-strings (f"...") automatically convert data types inside {}
print(f"The distance to {town} is {distance_km} km.")
print(f"A round trip is {distance_km * 2} km.\n")


# ==============================================================================
# SECTION 5: ESSENTIAL ARITHMETIC OPERATORS
# ==============================================================================
print("--- SECTION 5: ARITHMETIC OPERATORS ---")

# Converting 135 minutes into hours and remaining minutes
total_minutes = 135
hours = total_minutes // 60      # Floor division (//) returns whole hours (2)
minutes = total_minutes % 60     # Modulus (%) returns the remainder (15)
squared_example = 4 ** 2         # Exponentiation (**) raises 4 to power 2 (16)

print(f"{total_minutes} minutes equals {hours} hours and {minutes} minutes.")
print(f"4 squared is {squared_example}.\n")


# ==============================================================================
# SECTION 6: USER INPUT AND TYPECASTING
# ==============================================================================
print("--- SECTION 6: USER INPUT & TYPECASTING ---")

# input() always returns a string (str), so numeric values must be typecast
customer_name = input("Enter your name: ")
unit_price = float(input("Enter item price (KES): "))
quantity = int(input("Enter quantity: "))

total_cost = unit_price * quantity
print("Thank you,", customer_name)
print(f"Total amount due: KES {total_cost:,.2f}\n")


# ==============================================================================
# SECTION 7: CAPSTONE MINI-PROJECT — FRESH MARKET RECEIPT GENERATOR
# ==============================================================================
print("=== FRESH MARKET CHECKOUT ===")

# .strip() removes extra spaces; .title() and .capitalize() clean casing
customer = input("Customer name: ").strip().title()
item_name = input("Item purchased: ").strip().capitalize()
price_per_unit = float(input("Price per item (KES): "))
units_bought = int(input("Quantity: "))

# Calculate subtotal, 16% VAT, and grand total
subtotal = price_per_unit * units_bought
vat = subtotal * 0.16
grand_total = subtotal + vat

# Display formatted receipt using f-strings and comma/decimal specifiers (,.2f)
print("\n--- OFFICIAL RECEIPT ---")
print(f"Customer:  {customer}")
print(f"Item:      {item_name} (x{units_bought})")
print(f"Subtotal:  KES {subtotal:,.2f}")
print(f"VAT (16%): KES {vat:,.2f}")
print(f"Total:     KES {grand_total:,.2f}")
print("------------------------")
