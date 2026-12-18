def pause():
    input("\nEnter to return...")

def definition(text):
    print("\n=== Definition ===")
    print(text)
    pause()

def print_statements_submenu():
    while True:
        print("\n== Print Statements ==")
        print("1. Definition ")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("\nPrint Statements print() A print statement is used to display or show information, such as text, numbers, or the result of a calculation, on the screen.")
        elif choose == "2":
            print("\nRunning Print Statement Examples...")
            print("\n--- Print Statements Demo: Output & Formatting ---")
            print("\nDescription: Displays text, math results, and f-string values on the screen.")
            print("\nHow it works:")
            print("  1. Pass text or expressions inside print().")
            print("  2. Store a name in a variable and format it with an f-string.")
            print("  3. Print each output line to the terminal.")
            print("\nCode example:")
            print("Hello, Python!")
            print("Sum of 2 + 3 is:", 2 + 3)
            name = "Zedrick"
            print(f"Welcome, {name}!")
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def variables_submenu():
    while True:
        print("\n== Variables ==")
        print("1. Definition ")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("Variables are used to store data or information that can be used later in a program.")
        elif choose == "2":
            print("\nRunning Variables Examples...")
            print("\n--- Variables Demo: Storing & Reassigning ---")
            print("\nDescription: Saves a number in a variable, prints it, then updates its value.")
            print("\nHow it works:")
            print("  1. Assign 28 to num and print it.")
            print("  2. Reassign num to 28 + 27 (55).")
            print("  3. Print the updated value.")
            print("\nCode example:")
           
            num = 28
            print("\nNumber", num)
            num = 28 + 27
            print("So if I plus it the answer is ", num)
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def operators_submenu():
    while True:
        print("\n== Operators ==")
        print("1. Definition ")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("Operators are symbols used to perform calculations or compare values. They perform math (+, -, *, /, %), comparisons (==, !=, >, <), or logic (and, or, not).")
        elif choose == "2":
            print("\nRunning Operators Examples...")
            print("\n--- Operators Demo: Math & Comparisons ---")
            print("\nDescription: Shows addition, modulo (remainder), and greater-than comparisons.")
            print("\nHow it works:")
            print("  1. Assign 10 to a and 3 to b.")
            print("  2. Compute a + b and the remainder a % b.")
            print("  3. Evaluate the comparison a > b to True or False.")
            print("\nCode example:")
            a, b = 10, 3
            print(f"a = {a}, b = {b}")
            print("a + b =", a + b)
            print("a % b (remainder) =", a % b)
            print("Is a > b?", a > b)
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def conditionals_submenu():
    while True:
        print("\n== Conditionals ==")
        print("1. Definition")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("Conditionals (if, elif, else) run different code depending on whether a condition is True or False.")
        elif choose == "2":
            print("\nRunning Conditionals Example...")
            print("\n--- Conditionals Demo: Score Checker ---")
            print("\nDescription: Checks a test score (0-100) and shows Passed (75+) or Needs improvement.")
            print("\nHow it works:")
            print("  1. Read your input and remove extra spaces.")
            print("  2. Check that it is a whole number between 0 and 100.")
            print("  3. Compare the score against 75 using if / elif / else.")
            
            raw_score = input("\nEnter a test score (0-100): ").strip()
            if raw_score.isdigit():
                grade = int(raw_score)
                if grade < 0 or grade > 100:
                    print("Please enter a number between 0 and 100.")
                elif grade >= 75:
                    print("Result: Passed")
                else:
                    print("Result: Needs improvement")
            else:
                print("Please enter a valid whole number.")
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def loops_submenu():
    while True:
        print("\n== Loops ==")
        print("1. Definition")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("Loops repeat code multiple times using 'for' (known sequence/count) or 'while' (until a condition changes).")
        elif choose == "2":
            print("\nRunning Loops Example...")
            print("\n--- Loops Demo: Number Triangle ---")
            print("\nDescription: Prints growing rows of consecutive numbers using nested for loops.")
            print("\nHow it works:")
            print("  1. Start num at 1 and loop x from 1 to 5 for each row.")
            print("  2. Loop y x times to print num on the same line, then increment num.")
            print("  3. Print a newline after each row and finish with 'Go!'.")
            print("\nCode example:")
            print("So this is the half triangle...\n")

            num = 1
            for x in range(1, 6):
                for y in range(x):
                    print(num, end=" ")
                    num += 1
                print()
            print("\nGo!")
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def lists_submenu():
    while True:
        print("\n== Lists ==")
        print("1. Definition")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("Lists store multiple ordered items in square brackets, like ['apple', 'banana', 'mango'].")
        elif choose == "2":
            print("\nRunning Lists Example...")
            print("\n--- Lists Demo: Appending & Indexing ---")
            print("\nDescription: Creates a list of supplies, adds one item, and reads the first item.")
            print("\nHow it works:")
            print("  1. Create items with ['notebook', 'pen', 'ruler'].")
            print("  2. Use .append('eraser') to add a fourth item at the end.")
            print("  3. Print the full list and access index 0 for the first item.")
            print("\nCode example:")
            items = ["notebook", "pen", "ruler"]
            items.append("eraser")
            print("Items list:", items)
            print("First item:", items[0])
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def functions_submenu():
    while True:
        print("\n== Functions ==")
        print("1. Definition")
        print("2. Examples")
        print("3. Return")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            definition("Functions are reusable blocks of code defined with 'def' that run when called.")
        elif choose == "2":
            print("\nRunning Functions Example...")
            print("\n--- Functions Demo: Greeting Helper ---")
            print("\nDescription: Defines a function that accepts a name and returns a greeting.")
            print("\nHow it works:")
            print("  1. Define greet_user(user_name) with def.")
            print("  2. Return a formatted welcome string using user_name.")
            print("  3. Call greet_user('Student') and print the returned text.")
            print("\nCode example:")

            def greet_user(user_name):
                return f"\nHi {user_name}, welcome to Python!"

            print(greet_user("Student"))
            pause()
        elif choose == "3":
            break
        else:
            print("Invalid choose. Please enter 1, 2, or 3.")

def main_menu():
    while True:
        print("\n=== PYTHON FUNDAMENTALS MENU ===\n")
        print("1. Print statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            print_statements_submenu()
        elif choose == "2":
            variables_submenu()
        elif choose == "3":
            operators_submenu()
        elif choose == "4":
            conditionals_submenu()
        elif choose == "5":
            loops_submenu()
        elif choose == "6":
            lists_submenu()
        elif choose == "7":
            functions_submenu()
        elif choose == "8":
            print("\nExiting menu. Goodbye and Thank you!")
            break
        else:
            print("\nInvalid choose. Please enter a number from 1 to 8.")

def start_screen():
    while True:
        print("\n====== Welcome ======")
        print("\n1. MENU")
        print("2. EXIT")
        choose = input("\nSelect Your Preferred Option: ").strip()

        if choose == "1":
            main_menu()
        elif choose == "2":
            print("\nGoodbye, and Thank you!")
            break
        else:
            print("\nInvalid choose. Please enter 1 or 2.")

if __name__ == "__main__":
    start_screen()