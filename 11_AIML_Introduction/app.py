import joblib
model = joblib.load(r"D:\batches\AZA\AZA2613\br2613\11_AIML_Introduction\broadridge_loan_approval.pkl")

print("Loan Application Formj")

salary = int(input("Enter Salary"))
credit_score = int(input("Enter Credit Score"))
existing_loans = int(input("Enter existing loans"))

predict = model.predict([[salary,credit_score,existing_loans]])

if predict == 1:
    print("Loan Approved")
else:
    print("Loan Rejected")
print(predict)