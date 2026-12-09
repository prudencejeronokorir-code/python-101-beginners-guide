# Python 101: Your Complete Beginner's Guide from Setup to Running Programs

![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Environment](https://img.shields.io/badge/Environment-Google%20Colab%20%7C%20VS%20Code-green)
![Status](https://img.shields.io/badge/Level-Beginner-orange)

This repository houses the complete, runnable source code, documentation, and execution screenshots for my beginner technical tutorial:

> **Read the Published Article:** (https://dev.to/prudence_korir_/python-101-your-complete-beginners-guide-from-setup-to-running-programs-20nb)

---

## Table of Contents
1. [Repository Structure](#repository-structure)
2. [Environment Setup & File Extensions](#environment-setup--file-extensions)
3. [How to Run `python_101_guide.py`](#how-to-run-python_101_guidepy)
4. [Complete Walkthrough of `python_101_guide.py`](#complete-walkthrough-of-python_101_guidepy)
   - [Section 1: Writing and Running Your First Program](#section-1-writing-and-running-your-first-program)
   - [Section 2: Variables, Reassigning, and Swapping Values](#section-2-variables-reassigning-and-swapping-values)
   - [Section 3: Core Data Types and Type Checking](#section-3-core-data-types-and-type-checking)
   - [Section 4: Formatting Output (Concatenation vs. F-Strings)](#section-4-formatting-output-concatenation-vs-f-strings)
   - [Section 5: Essential Arithmetic Operators](#section-5-essential-arithmetic-operators)
   - [Section 6: User Input and Typecasting](#section-6-user-input-and-typecasting)
   - [Section 7: Capstone Mini-Project — Fresh Market Receipt Generator](#section-7-capstone-mini-project--fresh-market-receipt-generator)
5. [Full Expected Console Output](#full-expected-console-output)
6. [Author](#author)

---

## Repository Structure

```text
python-101-beginners-guide/
├── README.md                # Complete documentation, code breakdown, and article link
├── python_101_guide.py      # All-in-one executable script covering all 7 sections
└── screenshots/             # Execution screenshots from Google Colab and VS Code
    ├── hello_output.png
    └── receipt_output.png
```

---

## Environment Setup & File Extensions

### Choosing an Environment
* **Google Colab (Zero Setup):** Runs directly in your browser at `colab.research.google.com` on Google's cloud servers. Ideal for running interactive code cells (`Shift + Enter`) without installing software locally.
* **Local Workstation (VS Code + Python):**
  1. Install Python from the **Microsoft Store** (Windows) or `python.org` (make sure to check **"Add Python to PATH"** during installation so the terminal recognizes `python` commands globally).
  2. Install **Visual Studio Code** (`code.visualstudio.com`) and add the official Microsoft **Python** extension (`Ctrl + Shift + X`).

### Python File Types
* **`.py` (Python Script):** Plain-text source code files (like `python_101_guide.py`) executed sequentially from top to bottom in a terminal or IDE.
* **`.ipynb` (Jupyter Notebook):** Interactive notebook files used in Google Colab and JupyterLab that combine executable code cells, Markdown documentation, and inline outputs.

---

## How to Run `python_101_guide.py`

### Option A: Run in Google Colab
1. Open [Google Colab](https://colab.research.google.com) and click **New notebook**.
2. Copy the entire contents of [`python_101_guide.py`](./python_101_guide.py) and paste it into a single code cell.
3. Click the **Play** button (or press `Shift + Enter`) and type your responses when prompted in Sections 6 and 7.

### Option B: Run Locally via Terminal / VS Code
1. Clone this repository to your machine:
   ```bash
   git clone [https://github.com/prudencejeronokorir-code/python-101-beginners-guide.git](https://github.com/prudencejeronokorir-code/python-101-beginners-guide.git)
   cd python-101-beginners-guide
   ```
2. Run the script using Python 3:
   ```bash
   python python_101_guide.py
   ```

---

## Complete Walkthrough of `python_101_guide.py`

Everything in `python_101_guide.py` is structured sequentially so a beginner can read the comments, inspect the code, and see immediate output. Below is a section-by-section breakdown of what the script does and why each concept matters.

---

### Section 1: Writing and Running Your First Program

```python
print("--- SECTION 1: FIRST PROGRAM ---")
print("Habari! Welcome to Python programming.\n")
```

* **What it does:** Uses Python's built-in `print()` function to display text strings in the console.
* **Key detail:** The `\n` escape character at the end inserts a blank newline so the output remains clean and separated from the next section.

---

### Section 2: Variables, Reassigning, and Swapping Values

```python
# Assigning and reassigning a variable
stock = 120
stock = stock - 15  # Evaluates 120 - 15, then updates stock to 105
print("Remaining stock:", stock)

# Swapping values between two variables in a single line
morning_shift = "Amina"
evening_shift = "Kamau"
morning_shift, evening_shift = evening_shift, morning_shift

print("Morning shift:", morning_shift)  # Outputs: Kamau
print("Evening shift:", evening_shift)  # Outputs: Amina
```

* **Identifiers vs. Variables:** An **identifier** is the label name (`stock`, `morning_shift`), while a **variable** is that name bound to a value stored in memory.
* **Naming Rules Enforced by Python:**
  * Allowed characters: letters (`a-z`, `A-Z`), digits (`0-9`), and underscores (`_`).
  * No spaces (`morning_shift`, not `morning shift`).
  * Cannot begin with a digit (`item_1` is valid; `1_item` raises a `SyntaxError`).
  * Case-sensitive (`Stock` and `stock` are distinct variables).
  * Cannot use reserved Python keywords (`if`, `for`, `True`, `None`, `print`).
* **Reassignment & Tuple Unpacking Swap:** `stock = stock - 15` reads the existing value (`120`), subtracts `15`, and overwrites `stock` with `105`. Python also swaps two variables in one line (`a, b = b, a`) without needing a temporary placeholder variable.

---

### Section 3: Core Data Types and Type Checking

```python
age = 23                  # int (whole number)
gpa = 3.85                # float (decimal number)
city = "Nairobi"          # str (text string)
is_graduated = True       # bool (True or False)
middle_name = None        # NoneType (absence of a value)

print("age:", type(age))
print("gpa:", type(gpa))
print("city:", type(city))
print("is_graduated:", type(is_graduated))
print("middle_name:", type(middle_name))
```

* **What it does:** Declares five variables representing Python's core data types and passes each into `type()` to verify how Python classifies them in memory:
  * **`int`:** Whole integers without decimal points (`23`).
  * **`float`:** Floating-point decimal numbers (`3.85`).
  * **`str`:** Text enclosed in single or double quotes (`"Nairobi"`).
  * **`bool`:** Capitalized Boolean truth values (`True` or `False`).
  * **`NoneType`:** Represented by `None` to signify an intentionally empty or unassigned value.

---

### Section 4: Formatting Output (Concatenation vs. F-Strings)

```python
town = "Eldoret"
distance_km = 312

# Method 1: String concatenation (requires manual str() conversion for numbers)
message = "The distance to " + town + " is " + str(distance_km) + " km."
print(message)

# Method 2: F-strings (modern, readable string interpolation)
print(f"The distance to {town} is {distance_km} km.")
print(f"A round trip is {distance_km * 2} km.\n")
```

* **String Concatenation (`+`):** Combines strings end-to-end. Because Python does not implicitly merge `str` and `int` types, `distance_km` must be wrapped in `str(distance_km)` to prevent a `TypeError`.
* **F-Strings (`f"..."`):** Prefixing a string with `f` allows variables and inline math expressions (`{distance_km * 2}`) to be embedded directly inside curly braces `{}` with automatic type conversion.

---

### Section 5: Essential Arithmetic Operators

```python
# Converting 135 minutes into hours and remaining minutes
total_minutes = 135
hours = total_minutes // 60      # Floor division (//) gives 2 full hours
minutes = total_minutes % 60     # Modulus (%) gives 15 remaining minutes
squared_example = 4 ** 2         # Exponentiation (**) gives 16

print(f"{total_minutes} minutes equals {hours} hours and {minutes} minutes.")
print(f"4 squared is {squared_example}.\n")
```

* **Operators Demonstrated:**
  * **`//` (Floor Division):** Divides and discards the fractional remainder (`135 // 60` evaluates to `2`).
  * **`%` (Modulus):** Returns only the remainder after integer division (`135 % 60` evaluates to `15`).
  * **`**` (Exponentiation):** Raises the left operand to the power of the right operand (`4 ** 2` evaluates to `16`).
  * *(Note: Standard true division `/` always returns a `float`, such as `10 / 4 == 2.5`.)*

---

### Section 6: User Input and Typecasting

```python
# input() always returns a string, so we wrap numeric inputs in float() and int()
customer_name = input("Enter your name: ")
unit_price = float(input("Enter item price (KES): "))
quantity = int(input("Enter quantity: "))

total_cost = unit_price * quantity
print("Thank you,", customer_name)
print(f"Total amount due: KES {total_cost:,.2f}\n")
```

* **The `input()` Rule:** `input()` pauses the program to read keyboard input and **always returns a `str`**, even when the user types numbers.
* **Typecasting:** Wrapping `input()` inside `float(...)` and `int(...)` converts the raw text into numeric values so `unit_price * quantity` performs arithmetic multiplication rather than string repetition.
* **Number Formatting (`:,.2f`):** Formats `total_cost` with comma thousand-separators and exactly two decimal places.

---

### Section 7: Capstone Mini-Project — Fresh Market Receipt Generator

```python
print("=== FRESH MARKET CHECKOUT ===")

customer = input("Customer name: ").strip().title()
item_name = input("Item purchased: ").strip().capitalize()
price_per_unit = float(input("Price per item (KES): "))
units_bought = int(input("Quantity: "))

subtotal = price_per_unit * units_bought
vat = subtotal * 0.16
grand_total = subtotal + vat

print("\n--- OFFICIAL RECEIPT ---")
print(f"Customer:  {customer}")
print(f"Item:      {item_name} (x{units_bought})")
print(f"Subtotal:  KES {subtotal:,.2f}")
print(f"VAT (16%): KES {vat:,.2f}")
print(f"Total:     KES {grand_total:,.2f}")
print("------------------------")
```

* **What it does:** Brings every concept in the guide together into a practical checkout script:
  1. **Input Sanitization:** Chains `.strip()` (removes accidental leading/trailing spaces) with `.title()` and `.capitalize()` so messy user input like `"  amina otieno  "` prints cleanly as `"Amina Otieno"`.
  2. **Financial Calculations:** Computes `subtotal`, calculates 16% VAT (`subtotal * 0.16`), and sums `grand_total`.
  3. **Aligned Receipt Output:** Uses f-strings with `,.2f` currency formatting to print a structured customer receipt.

---

## Full Expected Console Output

When running `python_101_guide.py` from start to finish with sample inputs, the console displays:

```text
--- SECTION 1: FIRST PROGRAM ---
Habari! Welcome to Python programming.

--- SECTION 2: VARIABLES & SWAPPING ---
Remaining stock: 105
Morning shift: Kamau
Evening shift: Amina

--- SECTION 3: DATA TYPES ---
age: <class 'int'>
gpa: <class 'float'>
city: <class 'str'>
is_graduated: <class 'bool'>
middle_name: <class 'NoneType'>

--- SECTION 4: STRING FORMATTING ---
The distance to Eldoret is 312 km.
The distance to Eldoret is 312 km.
A round trip is 624 km.

--- SECTION 5: ARITHMETIC OPERATORS ---
135 minutes equals 2 hours and 15 minutes.
4 squared is 16.

--- SECTION 6: USER INPUT & TYPECASTING ---
Enter your name: Amina
Enter item price (KES): 50
Enter quantity: 3
Thank you, Amina
Total amount due: KES 150.00

=== FRESH MARKET CHECKOUT ===
Customer name:   amina otieno  
Item purchased: sukuma wiki
Price per item (KES): 25
Quantity: 4

--- OFFICIAL RECEIPT ---
Customer:  Amina Otieno
Item:      Sukuma wiki (x4)
Subtotal:  KES 100.00
VAT (16%): KES 16.00
Total:     KES 116.00
------------------------
```

---

## Author

**Prudence Jerono Korir**
* **GitHub:** [@prudencejeronokorir-code](https://github.com/prudencejeronokorir-code)
* **Full Technical Article:** https://dev.to/prudence_korir_/python-101-your-complete-beginners-guide-from-setup-to-running-programs-20nb
