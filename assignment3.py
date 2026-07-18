# Section 1: CLI-Based Projects
# Project 1: To-Do List Manager
# Code:

# import os

# TASKS_FILE = "todo_list.txt"

# def load_tasks():
#     """Loads tasks from a text file into a list."""
#     tasks = []
#     if os.path.exists(TASKS_FILE):
#         try:
#             with open(TASKS_FILE, "r") as file:
#                 tasks = [line.strip() for line in file.readlines() if line.strip()]
#         except IOError:
#             print("⚠️ Error reading the tasks file. Starting with an empty list.")
#     return tasks

# def save_tasks(tasks):
#     """Saves the current tasks list to a text file."""
#     try:
#         with open(TASKS_FILE, "w") as file:
#             for task in tasks:
#                 file.write(f"{task}\n")
#     except IOError:
#         print("⚠️ Error saving tasks to the file.")

# def display_tasks(tasks):
#     """Prints out all current tasks."""
#     if not tasks:
#         print("\n📝 Your to-do list is currently empty!")
#         return
#     print("\n--- Current Tasks ---")
#     for index, task in enumerate(tasks, start=1):
#         print(f"{index}. {task}")

# def main():
#     tasks = load_tasks()
    
#     while True:
#         print("\n=====================")
#         print("  TO-DO LIST MANAGER ")
#         print("=====================")
#         print("1. View Tasks")
#         print("2. Add Task")
#         print("3. Delete Task")
#         print("4. Save and Exit")
        
#         choice = input("Select an option (1-4): ").strip()
        
#         if choice == "1":
#             display_tasks(tasks)
#         elif choice == "2":
#             new_task = input("Enter the task description: ").strip()
#             if new_task:
#                 tasks.append(new_task)
#                 print(f"✅ Added: '{new_task}'")
#             else:
#                 print("⚠️ Task cannot be empty.")
#         elif choice == "3":
#             display_tasks(tasks)
#             if not tasks:
#                 continue
#             try:
#                 task_num = int(input("Enter the task number to delete: "))
#                 if 1 <= task_num <= len(tasks):
#                     removed = tasks.pop(task_num - 1)
#                     print(f"❌ Removed: '{removed}'")
#                 else:
#                     print("⚠️ Invalid task number.")
#             except ValueError:
#                 print("⚠️ Please enter a valid integer number.")
#         elif choice == "4":
#             save_tasks(tasks)
#             print("💾 Tasks saved successfully. Goodbye!")
#             break
#         else:
#             print("⚠️ Invalid choice. Please select from 1 to 4.")

# if __name__ == "__main__":
#     main()
    
    
# Logic Explanation
# Persistence Handling: Uses the os.path.exists check to determine if a local task file exists. It reads tasks line by line, cleanly stripping away extra newlines (\n).

# Dynamic Indexing: Employs enumerate(tasks, start=1) to present clean, user-friendly 1-based index numbering while keeping the underlying Python array elements 0-indexed.

# Error Containment: Wraps terminal structural operations in robust error capturing blocks to ensure that improper index values or arbitrary keyboard string entries do not halt program flow.








# # Project 3: Calculator
# # Code:
# import math

# def display_menu():
#     print("\n=====================")
#     print("  SMART CALCULATOR   ")
#     print("=====================")
#     print("1. Addition (+)")
#     print("2. Subtraction (-)")
#     print("3. Multiplication (*)")
#     print("4. Division (/)")
#     print("5. Power ($x^y$)")
#     print("6. Square Root ($\sqrt{x}$)")
#     print("7. Exit")

# def get_number(prompt):
#     """Safely retrieves a floating-point number from user input."""
#     while True:
#         try:
#             return float(input(prompt))
#         except ValueError:
#             print("⚠️ Invalid input! Please enter a numerical value.")

# def main():
#     while True:
#         display_menu()
#         choice = input("Select an operation (1-7): ").strip()
        
#         if choice == "7":
#             print("Exiting Calculator. Goodbye!")
#             break
            
#         if choice in ["1", "2", "3", "4", "5"]:
#             num1 = get_number("Enter the first number: ")
#             num2 = get_number("Enter the second number: ")
            
#             if choice == "1":
#                 print(f"📊 Result: {num1} + {num2} = {num1 + num2}")
#             elif choice == "2":
#                 print(f"📊 Result: {num1} - {num2} = {num1 - num2}")
#             elif choice == "3":
#                 print(f"📊 Result: {num1} * {num2} = {num1 * num2}")
#             elif choice == "4":
#                 if num2 == 0:
#                     print("❌ Error: Division by zero is mathematically undefined.")
#                 else:
#                     print(f"📊 Result: {num1} / {num2} = {num1 / num2}")
#             elif choice == "5":
#                 print(f"📊 Result: {num1} ^ {num2} = {math.pow(num1, num2)}")
                
#         elif choice == "6":
#             num = get_number("Enter the number: ")
#             if num < 0:
#                 print("❌ Error: Cannot calculate the square root of a negative number in real numbers.")
#             else:
#                 print(f"📊 Result: √{num} = {math.sqrt(num)}")
#         else:
#             print("⚠️ Invalid option. Please pick a number from 1 to 7.")

# if __name__ == "__main__":
#     main()


# Logic Explanation
# Input Isolation: The system isolates numerical scanning to a standalone utility function get_number(), removing repeating try-except boilerplate logic out of the core calculator menu structure.

# Domain Guarding: Integrates rigorous defensive rules checking for edge cases before applying calculations—such as capturing division-by-zero scenarios and filtering real-number square roots for negative numbers.

# Mathematical Precision: Pulls the native math library to confidently process exponents and square roots cleanly without string rounding bugs.






# # Section 2: File-Based / Creative Projects
# # Project 4: Expense Tracker

# import os
# import matplotlib.pyplot as plt

# EXPENSES_FILE = "expenses.txt"

# def add_expense():
#     """Prompts for expense details and logs them straight to a text file."""
#     category = input("Enter expense category (e.g., Food, Rent, Transport): ").strip().capitalize()
#     if not category:
#         print("⚠️ Category cannot be blank.")
#         return
        
#     while True:
#         try:
#             amount = float(input(input_prompt := f"Enter amount spent on {category}: "))
#             if amount <= 0:
#                 print("⚠️ Amount must be greater than zero.")
#                 continue
#             break
#         except ValueError:
#             print("⚠️ Invalid numerical value.")
            
#     try:
#         with open(EXPENSES_FILE, "a") as file:
#             file.write(f"{category},{amount}\n")
#         print("✅ Expense logged successfully!")
#     except IOError:
#         print("⚠️ Failed to write expense data to disk.")

# def read_expenses():
#     """Reads file and returns a structured dictionary of consolidated categories."""
#     expenses = {}
#     if not os.path.exists(EXPENSES_FILE):
#         return expenses
        
#     try:
#         with open(EXPENSES_FILE, "r") as file:
#             for line in file:
#                 if line.strip():
#                     category, amount_str = line.strip().split(",")
#                     amount = float(amount_str)
#                     expenses[category] = expenses.get(category, 0.0) + amount
#     except (IOError, ValueError):
#         print("⚠️ Encountered issues processing the expense ledger file data.")
        
#     return expenses

# def show_summary():
#     """Prints a categorized terminal breakdown of all logged entries."""
#     data = read_expenses()
#     if not data:
#         print("\n📉 No expense records found yet.")
#         return
        
#     print("\n--- Expense Summary Breakdown ---")
#     total = 0
#     for category, amount in data.items():
#         print(f"• {category}: ${amount:.2f}")
#         total += amount
#     print(f"Total Expenditure: ${total:.2f}")

# def generate_chart():
#     """Bonus feature: Draws a comprehensive pie visual charts tracking outlays."""
#     data = read_expenses()
#     if not data:
#         print("\n⚠️ No data available to display graphical charts.")
#         return
        
#     categories = list(data.keys())
#     amounts = list(data.values())
    
#     plt.figure(figsize=(7, 7))
#     plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#6bbf75','#66b3ff','#99ff99','#ffcc99'])
#     plt.title("Expense Distribution Profile By Category")
#     plt.tight_layout()
#     plt.show()

# def main():
#     while True:
#         print("\n=====================")
#         print("   EXPENSE TRACKER   ")
#         print("=====================")
#         print("1. Log New Expense")
#         print("2. View Expense Summary")
#         print("3. Generate Analytical Graph")
#         print("4. Exit Application")
        
#         choice = input("Select choice (1-4): ").strip()
        
#         if choice == "1":
#             add_expense()
#         elif choice == "2":
#             show_summary()
#         elif choice == "3":
#             generate_chart()
#         elif choice == "4":
#             print("Closing the Expense System tracking engine. Have a great day!")
#             break
#         else:
#             print("⚠️ Selection option out of valid boundaries (1-4).")

# if __name__ == "__main__":
#     main()
    
#     Logic Explanation
# Incremental Appending: Opens the document log stream via the append instruction parameter "a", protecting prior rows from getting erased during consecutive runtime save transactions.

# Map Consolidation Structure: When loading historical log data, the script aggregates transactions by matching keys inside a standard dictionary (expenses[category] = expenses.get(...) + amount) instead of rendering duplicate category blocks.

# Data Visualization Integration: Converts dictionary keys and floating aggregate balances directly into iterable tracking configurations, leveraging plt.pie() to illustrate relative categorical expenses.








# # Project 5: Contact Book
# # code:
# import os

# CONTACTS_FILE = "contacts.txt"

# def read_all_contacts():
#     """Reads contacts from a file and structures them neatly into a dictionary."""
#     contacts = {}
#     if not os.path.exists(CONTACTS_FILE):
#         return contacts
        
#     try:
#         with open(CONTACTS_FILE, "r") as file:
#             for line in file:
#                 if line.strip():
#                     parts = line.strip().split(",")
#                     if len(parts) == 2:
#                         name, phone = parts
#                         contacts[name.lower()] = {"display_name": name, "phone": phone}
#     except IOError:
#         print("⚠️ Error reading from database backend storage.")
#     return contacts

# def write_all_contacts(contacts):
#     """Saves the system state back to the text file database storage."""
#     try:
#         with open(CONTACTS_FILE, "w") as file:
#             for info in contacts.values():
#                 file.write(f"{info['display_name']},{info['phone']}\n")
#     except IOError:
#         print("⚠️ Failed writing contact records onto structural data disk.")

# def add_contact(contacts):
#     name = input("Enter contact name: ").strip()
#     if not name:
#         print("⚠️ Name cannot be blank.")
#         return
#     if name.lower() in contacts:
#         print("⚠️ A contact with that name already exists. Try using the edit function instead.")
#         return
        
#     phone = input("Enter phone number string details: ").strip()
#     contacts[name.lower()] = {"display_name": name, "phone": phone}
#     write_all_contacts(contacts)
#     print(f"✅ Contact for '{name}' safely committed to files.")

# def search_contact(contacts):
#     query = input("Enter name query pattern to search: ").strip().lower()
#     if query in contacts:
#         record = contacts[query]
#         print(f"\n🔍 Found: Name: {record['display_name']} | Phone: {record['phone']}")
#     else:
#         print("❌ No matches located matching that name string criteria.")

# def view_contacts(contacts):
#     if not contacts:
#         print("\n📖 Your Contact Book directory is empty.")
#         return
#     print("\n--- Contact Directory Listings ---")
#     for record in contacts.values():
#         print(f"👤 Name: {record['display_name']:18} | 📞 Phone: {record['phone']}")

# def modify_contact(contacts):
#     """Bonus function: Modifies or deletes existing contact items dynamically."""
#     name_to_find = input("Enter the exact name of target contact to alter/delete: ").strip().lower()
    
#     if name_to_find not in contacts:
#         print("❌ Contact target not found in records directory profiles.")
#         return
        
#     print(f"\nTarget Match Found: {contacts[name_to_find]['display_name']} ({contacts[name_to_find]['phone']})")
#     print("1. Edit Phone Information")
#     print("2. Delete Contact Completely")
    
#     action = input("Select path action (1-2): ").strip()
#     if action == "1":
#         new_phone = input("Provide replacement entry number: ").strip()
#         contacts[name_to_find]["phone"] = new_phone
#         write_all_contacts(contacts)
#         print("📝 Contact record phone tracking mapping updated successfully.")
#     elif action == "2":
#         removed_entry = contacts.pop(name_to_find)
#         write_all_contacts(contacts)
#         print(f"🗑️ Successfully wiped tracking profile data for {removed_entry['display_name']}.")
#     else:
#         print("⚠️ Operation aborted due to invalid menu selection input.")

# def main():
#     print("Initializing Contact Book Database Systems...")
    
#     while True:
#         contacts = read_all_contacts()
#         print("\n=====================")
#         print("    CONTACT BOOK     ")
#         print("=====================")
#         print("1. Add New Contact")
#         print("2. Search Contact Info")
#         print("3. View Entire Directory")
#         print("4. Edit / Delete Contact")
#         print("5. Quit System Operations")
        
#         choice = input("Select options (1-5): ").strip()
        
#         if choice == "1":
#             add_contact(contacts)
#         elif choice == "2":
#             search_contact(contacts)
#         elif choice == "3":
#             view_contacts(contacts)
#         elif choice == "4":
#             modify_contact(contacts)
#         elif choice == "5":
#             print("Closing Contact Directory Interface Hub. Goodbye!")
#             break
#         else:
#             print("⚠️ Choice entry outside range execution matrix boundaries.")

# if __name__ == "__main__":
#     main()
    
    


# Logic Explanation
# Case-Insensitive Indexing Matrix: Reconciles internal dictionary key operations strictly in lower-case format strings while storing an independent matching display_name variable property to preserve the original visual text casing.

# Database State Serialization: Rather than modifying independent lines inside standard local file rows directly (which is slow and highly prone to corrupted lines), the system updates the centralized dictionary memory space and dumps the updated contents clean onto the document via write_all_contacts.

# Dynamic String Formatting Mapping: Leverages modern Python literal typography expressions (f"{value:18}") to establish uniform tabular column boundaries within terminal display screens regardless of differences in the lengths of names