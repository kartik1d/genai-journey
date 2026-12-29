"""Pydantic basics: field rules, a custom validator, nested models and JSON."""

from pydantic import BaseModel, Field, field_validator, model_validator


class User(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=100)
    city: str | None = None

    @field_validator("name")
    @classmethod
    def no_number(cls, value: str) -> str:
        if any(ch.isdigit() for ch in value):
            raise ValueError("Name cannot contain Numbers")
        return value


class Address(BaseModel):
    city: str
    pincode: int


class Customer(BaseModel):
    name: str
    address: Address


class JobFilter(BaseModel):
    min_salary: int
    max_salary: int

    @model_validator(mode="after")
    def check_salary(self):
        if self.max_salary < self.min_salary:
            raise ValueError("max_salary can't be less than min_salary")
        return self


if __name__ == "__main__":
    print(User(name="Kartik", age="25"))

    # An LLM replies with text, so parse and check it in one step.
    reply = '{"name": "Asha", "address": {"city": "Pune", "pincode": "411001"}}'
    customer = Customer.model_validate_json(reply)
    print(customer.name, customer.address.pincode)
    print(customer.model_dump_json())
    print(JobFilter(min_salary=10, max_salary=20))

    # Fails on purpose: the name contains numbers.
    print(User(name="Kartik123", age=25))
