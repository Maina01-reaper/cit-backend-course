from fastapi import FastAPI, Query, HTTPException

app = FastAPI()

@app.get("/calculate")
def get_calculate(
    a: float,
    b: float,
    operation: str = "add"
):
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            raise HTTPException(status_code=400, detail="Division by zero not allowed")
        result = a / b
    else:
        raise HTTPException(status_code=400, detail="Invalid operation")
    
    return {"result": result}
