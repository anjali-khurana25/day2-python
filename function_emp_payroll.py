def get_employee_details():
    emp_id = int(input("Enter Employee ID: "))
    emp_name = input("Enter Employee Name: ")
    basic_salary = float(input("Enter Basic Salary: "))
    overtime_hours = float(input("Enter Overtime Hours: "))
    leaves = int(input("Enter Number of Leaves: "))
    return emp_id, emp_name, basic_salary, overtime_hours, leaves

def calculate_hra(basic_salary):
    hra = 0.2 * basic_salary
    return hra

def calculate_da(basic_salary):
    da = 0.1 * basic_salary
    return da

def overtime_payment(overtime_hours):
    over_payment = overtime_hours * 100
    return over_payment

def calculate_leave_deduction(leave_days):
    if leave_days > 2:
        leave_deduction = (leave_days - 2) * 1000
    else:
        leave_deduction = 0
    return leave_deduction

def calculate_pf(basic_salary):
    pf = 0.12 * basic_salary
    return pf

def calculate_gross_salary(basic_salary, hra, da, overtime_payment, leave_deduction):
    gross_salary = basic_salary + hra + da + overtime_payment - leave_deduction
    return gross_salary

def calculate_total_deductions(pf, professional_tax, leave_deduction):
    total_deductions = pf + professional_tax + leave_deduction
    return total_deductions

def calculate_professional_tax(gross_salary):
    if gross_salary <= 30000:
        professional_tax = 200
    elif gross_salary > 30000 and gross_salary <= 60000:
        professional_tax = 500
    else:
        professional_tax = 1000
    return professional_tax

def calculate_net_salary(gross_salary, total_deductions):
    net_salary = gross_salary - total_deductions
    return net_salary

def calculate_payroll():
    emp_id, emp_name, basic_salary, overtime_hours, leaves = get_employee_details()
    hra = calculate_hra(basic_salary)
    da = calculate_da(basic_salary)
    overtime_payment_amount = overtime_payment(overtime_hours)
    leave_deduction = calculate_leave_deduction(leaves)
    pf = calculate_pf(basic_salary)
    gross_salary = calculate_gross_salary(basic_salary, hra, da, overtime_payment_amount, leave_deduction)
    professional_tax = calculate_professional_tax(gross_salary)
    total_deductions = calculate_total_deductions(pf, professional_tax, leave_deduction)
    net_salary = calculate_net_salary(gross_salary, total_deductions)
    display_salary_slip(emp_id, emp_name, basic_salary, hra, da, overtime_payment_amount, leave_deduction, pf, professional_tax, gross_salary, total_deductions, net_salary)

def display_salary_slip(emp_id, emp_name, basic_salary, hra, da, overtime_payment_amount, leave_deduction, pf, professional_tax, gross_salary, total_deductions, net_salary):
    print(f"\nEmployee ID: {emp_id}")
    print(f"Employee Name: {emp_name}")
    print(f"Basic Salary: {basic_salary}")
    print(f"HRA: {hra}")
    print(f"DA: {da}")
    print(f"Overtime Payment: {overtime_payment_amount}")
    print(f"Leave Deduction: {leave_deduction}")
    print(f"PF: {pf}")
    print(f"Professional Tax: {professional_tax}")
    print(f"Gross Salary: {gross_salary}")
    print(f"Total Deductions: {total_deductions}")
    print(f"Net Salary: {net_salary}")

calculate_payroll()

