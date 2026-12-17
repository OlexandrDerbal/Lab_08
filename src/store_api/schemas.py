from decimal import Decimal
from typing import Annotated, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

Code = Annotated[int, Field(gt=0, le=2**63 - 1)]
Price = Annotated[Decimal, Field(ge=0, max_digits=11, decimal_places=2)]
Stock = Annotated[int, Field(strict=True, ge=0, le=1_000_000)]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class ProductCreate(Input):
    name: str = Field(min_length=1, max_length=100)
    category_id: Code = Field(strict=True)
    price: Price
    quantity: Stock
    description: str | None = Field(default=None, max_length=500)


class ProductPatch(Input):
    price: Price | None = None
    quantity: Stock | None = None

    @model_validator(mode="after")
    def check_changes(self) -> Self:
        if not self.model_fields_set or None in self.model_dump(exclude_unset=True).values():
            raise ValueError("Вкажіть ціну або кількість без null")
        return self


class Purchase(Input):
    quantity: int = Field(strict=True, gt=0, le=1_000_000)


class ProductOut(BaseModel):
    id: int
    name: str
    category_id: int
    price: Decimal
    quantity: int
    description: str | None


class Summary(BaseModel):
    stock_value: Decimal
    most_expensive: ProductOut | None


class Receipt(BaseModel):
    id: int
    remaining: int


class Result(BaseModel):
    id: int
    status: int
    attempts: int
    product: ProductOut | None = None
