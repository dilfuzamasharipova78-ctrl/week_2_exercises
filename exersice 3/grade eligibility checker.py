student_name = str(input("Enter your full name: "))
gpa = float(input("Enter GPA (0.0-4.0): "))
total_credit_hours = int(input("Enter your Total Credit Hours: "))
need_points = 3.5 - gpa
need_credits = 12 - total_credit_hours
print(f"Student's full name: {student_name}")
print(f"Student's GPA: {gpa:.2f}")
print(f"Student's total credit hours: {total_credit_hours:.2f}")
print(f"Requirements: The GPA should be greater than 3.5 and Total Credit Hours should be greater than 12 hours")
print(f"Can He/She be on the dean`s list? {"Yes"if gpa >=3.5 and total_credit_hours >= 12 else "No"}" )
print(f"He/She needs: {need_points if gpa <= 3.5 else "0"} points")
print(f"He/She needs: {need_credits if total_credit_hours <= 12 else "0"} credit hours")

                     