from fastapi import FastAPI
from app.routes import employeeRoute
from app.routes import auth

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Employee managemant API",
    description="CRUD API build using fastAPI",
    version="1.0.0"
)

@app.get('/')
def home():
    return {"Message": "Employee Mangaement API running"}

origins = [
    "http://localhost:4200",
    "http://127.0.0.1:4200"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(employeeRoute.router)
app.include_router(auth.router)

