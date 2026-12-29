import json
import logging
class Expense:
    def __init__(self, title: str, amount: float, category:str):
        self.title = title
        self.amount = amount
        self.category = category
    def to_dict(self) -> dict:
        return {"title" : self.title, "amount" : self.amount, "category" : self.category}

class ExpenseTracker:
    def __init__(self, filepath:str = "week1/expenses.json"):
        self.filepath = filepath
        self.expenses : list[Expense] = []
        self.load_expenses()
    def add_expense(self, title:str, amount:float, category:str) -> None:
        if amount <= 0 :
            raise ValueError("amount value must be greater than 0")
        self.expenses.append(Expense(title,amount, category))
        self.save_expenses()     
    def get_total(self) ->  float:
        return sum(e.amount for e in self.expenses)
    def get_by_category(self) -> dict[str, float]:
        tot : dict[str, float] ={}
        for e in self.expenses:
            tot[e.category] = tot.get(e.category, 0.0) + e.amount
        return tot    
    def save_expenses(self) -> None:
        with open(self.filepath, mode="w", encoding="utf -8 ") as f:
            json.dump([e.to_dict() for e in self.expenses], f, indent=4)
    def load_expenses(self) -> None:
       
        try:
            with open(self.filepath, mode="r", encoding="utf-8") as f:
                raw_list = json.load(f)
                self.expenses = [
                    Expense(item["title"], item["amount"], item["category"])
                    for item in raw_list
                ]
        except FileNotFoundError:
            logging.warning("expenses.json not found; starting with empty list.")
def main() -> None:
    tracker = ExpenseTracker()
    while True:
        print("\n1. Add Expense | 2. View Summary | 3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                title = input("Title: ").strip()
                amount = float(input("Amount: "))
                category = input("Category: ").strip()
                tracker.add_expense(title, amount, category)
                print("Expense saved!")
            except ValueError as e:
                print(f"Invalid input: {e}")
        elif choice == "2":
            print(f"Total Spending: {tracker.get_total():.2f}")
            print("By Category:", tracker.get_by_category())
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")

if __name__ == "__main__":
    main()






        


        
        
