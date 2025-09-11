from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Float, String, Integer
import sqlalchemy
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel

app = FastAPI()
DATABASE_URL = "sqlite:///./calculator.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = sqlalchemy.orm.declarative_base()

class Calculation(Base):
     __tablename__ = "Calculator"
     id = Column(Integer, primary_key=True, index=True)
     operator = Column(String, index=True)
     number_1 = Column(Float)
     number_2 = Column(Float)
     result = Column(Float)
     message = Column(String)
Base.metadata.create_all(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ItemCreate(BaseModel):
    operator: str
    number_1: float
    number_2: float

class ItemResponse(BaseModel):
    Result: float
    Message: str

class ErrorResponse(BaseModel):
    Detail: str

@app.post("/calculate", response_model=ItemResponse)
async def calculate(operator: str, number_1: float, number_2: float, db: Session = Depends(get_db)):   
        if operator == "+":
            result = number_1 + number_2
        elif operator == "-":
            result = number_1 - number_2
        elif operator == "*":
            result = number_1 * number_2
        elif operator == "/":
            if number_2 == 0:
                raise HTTPException(status_code=400,detail="Division by zero not allowed")
            result = number_1 / number_2
        else:
            raise HTTPException(status_code=400, detail=f"Invalid operator '{operator}'. Use '+', '-', '*', or '/'")

        db_calc = Calculation(
        operator=operator,
        number_1=number_1,
        number_2=number_2,
        result=result,
        message="Successful"
        )
        db.add(db_calc)
        db.commit()
        db.refresh(db_calc)

        return {"Result": result, "Message": "Successful"}

@app.get("/results")
async def get_results(db: Session = Depends(get_db)):
    results = db.query(Calculation).all()
    return results