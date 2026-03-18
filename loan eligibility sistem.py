salary = float (input ("Enter salary: "))
credit_score = float (input ("Enter credit score: "))
years = float (input("Enter years of employment: "))

conditions_met = 0

if salary >= 3000:
    conditions_met += 1
if credit_score >= 650:
     conditions_met += 1
if years >= 2:
     conditions_met +=1


if conditions_met ==3:
     print ("Loan Approved: ")
elif conditions_met ==2:
     print ("Conditionally Approved")
else:
     print ("Loan Rejected: ")