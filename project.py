import pandas as pd
import matplotlib.pyplot as plt

class SmartBudgetAgent:
    def __init__(self, monthly_budget):
        self.budget = monthly_budget
        self.expenses = []
        self.categories = {
            'food': ['burger', 'pizza', 'coffee', 'tea', 'lunch', 'dinner', 'groceries', 'milk'],
            'transport': ['uber', 'ola', 'bus', 'train', 'fuel', 'petrol', 'taxi'],
            'entertainment': ['movie', 'netflix', 'game', 'subscription', 'party'],
            'utilities': ['bill', 'electricity', 'water', 'recharge', 'wifi'],
            'shopping': ['clothes', 'shoes', 'amazon', 'flipkart']
        }

    def categorize_expense(self, description):
        """AI Logic: Classifies the description based on keywords."""
        description = description.lower()
        for category, keywords in self.categories.items():
            for word in keywords:
                if word in description:
                    return category
        return "Miscellaneous"

    def add_expense(self, description, amount):
        """Processing Step: Adds data to the agent's memory."""
        category = self.categorize_expense(description)
        self.expenses.append({
            'Description': description,
            'Category': category,
            'Amount': amount
        })
        print(f"✅ AI Alert: I've categorized '{description}' as **{category.upper()}**.")

    def analyze_finances(self):
        """Output Step: Summarizes data and gives advice."""
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        df = pd.DataFrame(self.expenses)
        total_spent = df['Amount'].sum()
        remaining = self.budget - total_spent

        print("\n" + "="*40)
        print(f"💰 FINANCIAL REPORT")
        print("="*40)
        print(df)
        print("-" * 40)
        print(f"Total Budget: ₹{self.budget}")
        print(f"Total Spent:  ₹{total_spent}")
        print(f"Remaining:    ₹{remaining}")
        

        if remaining < 0:
            print("\n🚨 WARNING: You have exceeded your budget! Stop spending immediately.")
        elif remaining < (self.budget * 0.2):
            print("\n⚠️ CAUTION: You are running low on funds (less than 20% left).")
        else:
            print("\n✅ STATUS: You are within a safe spending limit. Good job!")


        self.visualize_spending(df)

    def visualize_spending(self, df):
        """Creates a chart for the presentation."""
        spending_by_category = df.groupby('Category')['Amount'].sum()
        spending_by_category.plot(kind='bar', color='skyblue', title='Spending by Category')
        plt.ylabel('Amount (₹)')
        plt.show()


# Main Execution (User Interactivity)
print("🤖 Hello! I am your SmartBudget AI Agent.")
budget_input = float(input("Please set your monthly budget (e.g., 5000): "))
agent = SmartBudgetAgent(budget_input)

while True:
    print("\n1. Add Expense")
    print("2. View Report & Analysis")
    print("3. Exit")
    choice = input("Choose an option (1/2/3): ")

    if choice == '1':
        desc = input("What did you buy? (e.g., 'Pizza for lunch'): ")
        try:
            amt = float(input("How much did it cost?: "))
            agent.add_expense(desc, amt)
        except ValueError:
            print("Please enter a valid number for cost.")
    elif choice == '2':
        agent.analyze_finances()
    elif choice == '3':
        print("Goodbye! Save money! 💸")
        break
    else:
        print("Invalid choice. Try again.")
