#================================
#---- LEVERAGE CALCULATOR -------
#================================

#-----------INPUTS---------------

monthly_income=float(input("Enter your monthly income(KSH):"))
savings_percents=float(input("Enter the % you want ts save:"))

#-------- CONSTANTS -------------
laptop_cost=25000
first_code_project_value=2760
total_work_hours_in_month=8*30

#--------CALCULATIONS------------
monthly_savings=monthly_income*(savings_percents/100)
months_to_laptop=laptop_cost/monthly_savings
months_to_first_project=first_code_project_value/monthly_savings
#time value of work
hourly_rate = monthly_income / total_work_hours_in_month

# --------- OUTPUT ---------
print("\n=== LEVERAGE CALCULATOR ===")
print(f"Monthly savings: KSH {monthly_savings:.2f}")
print(f"Months to reach laptop goal: {months_to_laptop:.1f}")
print(f"Months to reach first project goal: {months_to_first_project:.1f}")
print(f"Approximate hourly rate: KSH {hourly_rate:.2f}")
print("="*30)

# MORE-TIVATION

if months_to_laptop < 2:
    print("🔥 Almost there! Keep stacking leverage!")
elif months_to_laptop < 6:
    print("💪 Nice progress! Stay consistent.")
else:
    print("⚡ Patience! Every month counts toward your laptop.")