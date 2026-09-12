from fastapi import FastAPI               

app = FastAPI()

all_customers = [
    {'id':101, 'name':'Ravi', 'city': 'bangaluru', 'risk':'very high'},
    {'id':102, 'name':'Adity', 'city': 'mombai', 'risk':'high'},
    {'id':103, 'name':'Neelim', 'city': 'delhi', 'risk':'medium'},
    {'id':104, 'name':'Aman', 'city': 'srinagar', 'risk':'low'},
]

@app.get('/customers')
def get_custommers(city:str, risk:str):
    filtered = [
        c for c in all_customers
        if c['city'] == city and c['risk'] == risk
        ]
    return {
        'city':city,
        'risk':risk,
        'count':len(filtered),
        'results':filtered
        
    }