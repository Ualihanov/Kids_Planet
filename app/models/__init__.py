from datetime import datetime, timezone

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column as col

from app.database import Base

def now():
    return datetime.now(timezone.utc)

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = col(primary_key=True)
    email: Mapped[str] = col(String(254), unique=True)
    name: Mapped[str] = col(String(100))
    password_hash: Mapped[str] = col(String(255))
    role: Mapped[str] = col(String(10), default="buyer")

class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = col(primary_key=True)
    name: Mapped[str] = col(String(100), unique=True)
    name_ru: Mapped[str] = col(String(100), unique=True)

class Product(Base):
    __tablename__ = "products"
    __table_args__ = (CheckConstraint("price >= 0 AND stock >= 0"),)
    id: Mapped[int] = col(primary_key=True)
    category_id: Mapped[int] = col(ForeignKey("categories.id"), index=True)
    name: Mapped[str] = col(String(140))
    name_ru: Mapped[str] = col(String(140))
    description: Mapped[str] = col(Text)
    description_ru: Mapped[str] = col(Text)
    price: Mapped[int] = col(Integer)
    stock: Mapped[int] = col(Integer)
    min_age: Mapped[int] = col(Integer)
    image: Mapped[str] = col(String(255))
    old_price: Mapped[int | None] = col(Integer)
    popular: Mapped[bool] = col(Boolean, default=False)
    active: Mapped[bool] = col(Boolean, default=True)

class Cart(Base):
    __tablename__ = "carts"
    id: Mapped[int] = col(primary_key=True)
    user_id: Mapped[int] = col(ForeignKey("users.id"), unique=True)

class CartItem(Base):
    __tablename__ = "cart_items"
    __table_args__ = (UniqueConstraint("cart_id", "product_id"), CheckConstraint("quantity > 0"))
    id: Mapped[int] = col(primary_key=True)
    cart_id: Mapped[int] = col(ForeignKey("carts.id"), index=True)
    product_id: Mapped[int] = col(ForeignKey("products.id"))
    quantity: Mapped[int] = col(Integer)

class PromoCode(Base):
    __tablename__ = "promocodes"
    code: Mapped[str] = col(String(32), primary_key=True)
    percent: Mapped[int] = col(Integer)
    __table_args__ = (CheckConstraint("percent BETWEEN 1 AND 100"),)

class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = col(primary_key=True)
    user_id: Mapped[int] = col(ForeignKey("users.id"), index=True)
    name: Mapped[str] = col(String(100))
    phone: Mapped[str] = col(String(30))
    city: Mapped[str] = col(String(100))
    address: Mapped[str] = col(String(240))
    status: Mapped[str] = col(String(20), default="pending")
    total: Mapped[int] = col(Integer)
    discount: Mapped[int] = col(Integer, default=0)
    promo_code: Mapped[str | None] = col(ForeignKey("promocodes.code"))
    created_at: Mapped[datetime] = col(DateTime, default=now)

class OrderItem(Base):
    __tablename__ = "order_items"
    id: Mapped[int] = col(primary_key=True)
    order_id: Mapped[int] = col(ForeignKey("orders.id"), index=True)
    product_id: Mapped[int] = col(ForeignKey("products.id"))
    name: Mapped[str] = col(String(140))
    name_ru: Mapped[str] = col(String(140))
    price: Mapped[int] = col(Integer)
    quantity: Mapped[int] = col(Integer)

class Review(Base):
    __tablename__ = "reviews"
    __table_args__ = (UniqueConstraint("user_id", "product_id"), CheckConstraint("rating BETWEEN 1 AND 5"))
    id: Mapped[int] = col(primary_key=True)
    user_id: Mapped[int] = col(ForeignKey("users.id"))
    product_id: Mapped[int] = col(ForeignKey("products.id"), index=True)
    rating: Mapped[int] = col(Integer)
    comment: Mapped[str] = col(Text)

class Favorite(Base):
    __tablename__ = "favorites"
    user_id: Mapped[int] = col(ForeignKey("users.id"), primary_key=True)
    product_id: Mapped[int] = col(ForeignKey("products.id"), primary_key=True)
