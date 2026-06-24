from pydantic import BaseModel, Field, EmailStr, model_validator


class Address(BaseModel):
    city: str = Field(min_length=2)
    street: str = Field(min_length=3)
    house_number: int = Field(gt=0)



class User(BaseModel):
    name: str = Field(min_length=2, pattern=r"^[A-Za-z ]+$")
    age: int = Field(gt=0, lt=120)
    email: EmailStr
    is_employed: bool
    address: Address

    @model_validator(mode="after")
    def employed_age_check(self):
        if self.is_employed and not (18 <= self.age <= 65):
           raise ValueError("Трудоустроенный пользователь должен быть в возрасте от 18 до 65 лет")
        return self




def json_check(file: str):
    user = User.model_validate_json(file)
    return user.model_dump_json()



json_fail_employed_too_young = """{
    "name": "John",
    "age": 17,
    "email": "john@example.com",
    "is_employed": true,
    "address": {
        "city": "London",
        "street": "Baker Street",
        "house_number": 221
    }
}"""


json_fail_invalid_name = """{
    "name": "Oleh123",
    "age": 30,
    "email": "oleh123@example.com",
    "is_employed": false,
    "address": {
        "city": "Paris",
        "street": "Rue de Rivoli",
        "house_number": 10
    }
}"""


json_fail_bad_address = """{
    "name": "Anna",
    "age": 40,
    "email": "anna@example.com",
    "is_employed": true,
    "address": {
        "city": "A",
        "street": "Long Street",
        "house_number": 0
    }
}"""




try:
    json_check(json_fail_employed_too_young)
    print("ne norm")
except Exception as e:
    print("norm")
    print(e)


try:
    json_check(json_fail_invalid_name)
    print("ne norm")
except Exception as e:
    print("norm")
    print(e)


try:
    json_check(json_fail_bad_address)
    print("ne norm")
except Exception as e:
    print("norm")
    print(e)