'''         Part C
Name: B.Avinash
app no: CDS/2025/1393
prn no: 250200410
'''

starting_salary = float(input("Enter the starting salary: "))

house_cost = 1000000
down_payment = 0.25 * house_cost
annual_return = 0.04
semi_annual_raise = 0.07
months = 36

low = 0
high = 1.0
epsilon = 100  
steps = 0

def savings_after_36_months(saving_rate):
    current_savings = 0
    monthly_salary = starting_salary / 12

    for month in range(1, months + 1):
        
        current_savings += current_savings * (annual_return / 12)
        
        current_savings += monthly_salary * saving_rate
        
        if month % 6 == 0:
            monthly_salary *= (1 + semi_annual_raise)

    return current_savings

if savings_after_36_months(1.0) < down_payment:
    print("It is not possible to pay the down payment in three years.")
else:
    while True:
        steps += 1
        mid = (low + high) / 2
        current_savings = savings_after_36_months(mid)

        if abs(current_savings - down_payment) <= epsilon:
            break
        elif current_savings < down_payment:
            low = mid
        else:
            high = mid

    print(f"Best savings rate: {mid:.4f}")
    print(f"Steps in bisection search: {steps}")