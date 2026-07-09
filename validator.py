from pydantic import BaseModel, Field, ValidationError


class Test(BaseModel):
    user_id: int
    user_name: str
    token_budget: int = Field(gt=0)


good_data = {
    "user_id": 2,
    "user_name": "karthik",
    "token_budget": 11
}

try:
    user = Test(**good_data)
    print("Validation succeeded:", user)
except ValidationError as e:
    print("Validation error:")
    print(e)