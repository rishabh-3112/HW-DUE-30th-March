def calculate_due_amount():
    try:
    
        bill_amount = float(input("Enter the total bill amount: "))

        paid_amount = float(input("Enter the amount paid by the customer: "))
       
        due_amount = bill_amount - paid_amount
        
        if due_amount > 0:
            print(f"\nThe customer still owes: ${due_amount:.2f}")
        elif due_amount < 0:
            print(f"\nThe customer is overpaid. Change due: ${abs(due_amount):.2f}")
        else:
            print("\nThe bill is paid in full. Balance: $0.00")
            
    except ValueError:
        print("Invalid input! Please enter numerical values for the amounts.")

if __name__ == "__main__":
    calculate_due_amount()
