'''         Part B
Name: B.Avinash
app no: CDS/2025/1393
prn no: 250200410
'''

starting_salary = float(input("Enter your starting annual salary: "))
save_rate = float(input("Enter the percent of your salary to save, as a decimal: "))
dream_home_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

annual_return = 0.04
down_payment = 0.25 * dream_home_cost

current_savings = 0
monthly_salary = starting_salary / 12
months = 0

while current_savings < down_payment:
    # Add interest on current savings
    current_savings += current_savings * (annual_return / 12)
    
    # Add monthly savings from salary
    current_savings += monthly_salary * save_rate
    months += 1

    # Apply raise every 6 months
    if months % 6 == 0:
        monthly_salary *= (1 + semi_annual_raise)

print(f"Number of months: {months}")