import json

class Expense:
    
    def __init__(self, amount, category, description, date):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date
    
class ExpenseTracker:
    
    def __init__(self):
        self.expense = []
        
    def add_expense(self, expense):
        self.expense.append(expense)
        
    def view_expense(self):
        for expense in self.expense:
            print(f"{expense.amount} is spent on {expense.category}, Date: {expense.date}")
            
    def view_total(self):
        total = 0
        for expense in self.expense:
            total += expense.amount 
        print(f"Total amount spent: {total}")
        
    def view_by_category(self, category):
        for expense in self.expense:
            if expense.category == category:
                print(f"Expense: {expense.amount}, For category: {expense.category},Description: {expense.description}")
                
    def save_to_file(self):
        expense_list = []
        for expense in self.expense:
            expense_list.append({"amount": expense.amount,"category": expense.category,"description": expense.description,"date": expense.date})
        
        with open("Expense.json", "w") as f:
            json.dump(expense_list, f, indent = 4)
            
    def load_from_file(self):
        
        with open("Expense.json", "r") as f:
            data = json.load(f)
            
            for expense in data:
                self.expense.append(Expense(expense["amount"], expense["category"], expense["description"], expense["date"]))
                

expense1 = Expense(500, "Food", "Breakfast", "2026-04-25")
expense2 = Expense(700, "Shopping", "Nike", "2026-04-25")
expense3 = Expense(1000, "Food", "Dinner", "2026-04-25")
expense = ExpenseTracker()
expense.add_expense(expense1)
expense.add_expense(expense2)
expense.add_expense(expense3)
expense.view_expense() 
expense.view_total()
expense.view_by_category("Food")
expense.save_to_file()
expense.load_from_file()
