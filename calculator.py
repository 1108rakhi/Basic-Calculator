from fastapi import FastAPI
app = FastAPI()
@app.post("/calculate")
def calculate(operator: str, number_1: float, number_2: float):
    try:
        if operator == "+":
            result = number_1 + number_2
        elif operator == "-":
            result = number_1 - number_2
        elif operator == "*":
            result = number_1 * number_2
        elif operator == "/":
            if number_2 == 0:
                raise ZeroDivisionError("Division by zero is not allowed")
            result = number_1 / number_2
        else:
            raise ValueError(f"Invalid operator '{operator}'. Use '+', '-', '*', or '/'.")
        return {"Result": result, "Message": "Successful"}
    except ZeroDivisionError as zde:
        return {"Result": None, "Message": f"Error: {zde}"}
    except ValueError as ve:
        return {"Result": None, "Message": f"Error: {ve}"}
    except Exception as e:
        return {"Result": None, "Message": f"Unexpected error: {e}"}


