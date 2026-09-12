from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class LoanApplication(BaseModel):
    name :str
    age :int
    income :float
    employeement_years: int
    loan_amount:float
    
@app.post('/predict')
def predict_loan(application: LoanApplication):
    #model login
    approved =(
        application.income > 50000 and
        application.employeement_years > 2 and
        application.loan_amount >50000 and
        application.age >= 21
        )
    
    return {
        'application name': application.name,
        'loan_amount': application.loan_amount,
        'decision':'approved'if approved else 'rejected',
        'reviewe_Income':application.income
    }