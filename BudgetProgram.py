print("Budgeting Program by ocul1")
print()

def percentage1():
    percentage1 = float(input("Percent of income to 'Needs': "))
    return percentage1

def percentage2():
    percentage2 = float(input("Percent of income to 'Wants': "))
    return percentage2

def percentage3():
    percentage3 = float(input("Percent of income to 'Savings': "))
    return percentage3

def info_gathering():
    total_income = float(input("What is your income (in dollars): "))
    print(f"${total_income}")
    return total_income

def equation_solving():
    income = float(info_gathering())
    percent1 = float(percentage1())
    percent2 = float(percentage2())
    percent3 = float(percentage3())
    wants_solved = float(percent1 * .01)
    needs_solved = float(percent2 * .01)
    savings_solved = float(percent3 * .01)
    print()
    print(f"Needs Budget: ${wants_solved * income:.2f}")
    print(f"Wants Budget: ${needs_solved * income:.2f}")
    print(f"Savings Budget: ${savings_solved * income:.2f}")

equation_solving()
