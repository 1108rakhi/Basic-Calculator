from fastapi import FastAPI, HTTPException
app = FastAPI()
@app.post("/calculate")
def calculate(operator: str, number_1: float, number_2: float):   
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
        return {"Result": result, "Message": "Successful"}