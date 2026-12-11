from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints, model_validator

ShortText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
ProductName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=140)]
Description = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
Quantity = Annotated[int, Field(ge=1, le=999)]
Money = Annotated[int, Field(ge=0, le=100_000_000)]

class ReadModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class CategoryCreate(BaseModel):
    name: ShortText
    name_ru: ShortText

class CategoryRead(CategoryCreate, ReadModel):
    id: int

class ProductCreate(BaseModel):
    category_id: int = Field(gt=0)
    name: ProductName
    name_ru: ProductName
    description: Description
    description_ru: Description
    price: Money
    stock: int = Field(ge=0, le=100_000)
    min_age: int = Field(ge=0, le=18)
    image: str = Field(pattern=r"^/static/(images|uploads)/[A-Za-z0-9._-]+\.(png|jpg|webp)$", max_length=255)
    old_price: Money | None = None
    popular: bool = False

    @model_validator(mode="after")
    def check_discount(self):
        if self.old_price is not None and self.old_price <= self.price:
            raise ValueError("old_price must exceed price")
        return self

class ProductRead(ProductCreate, ReadModel):
    id: int
    active: bool

class ProductPage(BaseModel):
    items: list[ProductRead]
    total: int
    page: int
    pages: int

class Register(BaseModel):
    email: EmailStr
    name: ShortText
    password: str = Field(min_length=8, max_length=128)

class UserRead(ReadModel):
    id: int
    email: EmailStr
    name: str
    role: str

class Token(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"

class CartQuantity(BaseModel):
    quantity: Quantity

class CartAdd(CartQuantity):
    product_id: int = Field(gt=0)

class CartLine(BaseModel):
    id: int
    product: ProductRead
    quantity: int
    subtotal: int

class CartRead(BaseModel):
    items: list[CartLine]
    total: int

class OrderCreate(BaseModel):
    name: ShortText
    phone: str = Field(pattern=r"^\+?[0-9 ()-]{7,25}$")
    city: ShortText
    address: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=240)]
    promo_code: str | None = Field(default=None, max_length=32)

class OrderStatus(BaseModel):
    status: Literal["pending", "confirmed", "shipped", "delivered"]

class OrderLine(ReadModel):
    id: int
    product_id: int
    name: str
    name_ru: str
    price: int
    quantity: int

class OrderRead(OrderCreate, ReadModel):
    id: int
    number: str
    status: str
    total: int
    discount: int
    created_at: str
    items: list[OrderLine]

class ReviewCreate(BaseModel):
    rating: int = Field(ge=1, le=5)
    comment: Description
