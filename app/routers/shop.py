from fastapi import APIRouter, HTTPException
from sqlalchemy import delete, select, text, update
from sqlalchemy.dialects.sqlite import insert

from app.models import Cart, CartItem, Favorite, Order, OrderItem, Product, PromoCode
from app.routers.catalog import get_product
from app.schemas import CartAdd, CartQuantity, CartRead, OrderCreate, OrderRead, OrderStatus, ProductRead
from app.security import Admin, CurrentUser, DB

router = APIRouter(prefix="/api", tags=["Shopping"])

def cart_rows(db, user_id):
    return db.execute(select(CartItem, Product).join(Product, CartItem.product_id == Product.id)
                      .join(Cart, CartItem.cart_id == Cart.id)
                      .where(Cart.user_id == user_id).order_by(CartItem.id)).all()

def cart_snapshot(db, user_id):
    items = [{"id": item.id, "product": product, "quantity": item.quantity,
              "subtotal": product.price * item.quantity} for item, product in cart_rows(db, user_id)]
    return {"items": items, "total": sum(item["subtotal"] for item in items)}

def begin_write(db):
    # End the auth lookup transaction and take SQLite's writer lock before reading stock.
    db.commit()
    db.execute(text("BEGIN IMMEDIATE"))

@router.get("/cart", response_model=CartRead)
def read_cart(db: DB, user: CurrentUser):
    return cart_snapshot(db, user.id)

@router.post("/cart/items", response_model=CartRead, status_code=201)
def add_item(data: CartAdd, db: DB, user: CurrentUser):
    begin_write(db)
    product = get_product(db, data.product_id)
    cart_id = db.scalar(select(Cart.id).where(Cart.user_id == user.id))
    item = db.scalar(select(CartItem).where(CartItem.cart_id == cart_id, CartItem.product_id == product.id))
    quantity = data.quantity + (item.quantity if item else 0)
    if quantity > min(product.stock, 999):
        raise HTTPException(409, "stock_conflict")
    if item:
        item.quantity = quantity
    else:
        db.add(CartItem(cart_id=cart_id, product_id=product.id, quantity=quantity))
    db.commit()
    return cart_snapshot(db, user.id)

def owned_item(item_id, db, user):
    item = db.scalar(select(CartItem).join(Cart, Cart.id == CartItem.cart_id)
                     .where(Cart.user_id == user.id, CartItem.id == item_id))
    if not item:
        raise HTTPException(404, "cart_item_missing")
    return item

@router.patch("/cart/items/{item_id}", response_model=CartRead)
def change_item(item_id: int, data: CartQuantity, db: DB, user: CurrentUser):
    begin_write(db)
    item = owned_item(item_id, db, user)
    product = get_product(db, item.product_id)
    if data.quantity > product.stock:
        raise HTTPException(409, "stock_conflict")
    item.quantity = data.quantity
    db.commit()
    return cart_snapshot(db, user.id)

@router.delete("/cart/items/{item_id}", status_code=204)
def remove_item(item_id: int, db: DB, user: CurrentUser):
    begin_write(db)
    db.delete(owned_item(item_id, db, user))
    db.commit()

def serialize_order(db, order):
    return {
        **{key: getattr(order, key) for key in (
            "id", "name", "phone", "city", "address", "promo_code", "discount", "status", "total",
        )},
        "number": f"KP-{order.id:06d}", "created_at": order.created_at.isoformat() + (
            "Z" if order.created_at.tzinfo is None else ""
        ),
        "items": db.scalars(select(OrderItem).where(OrderItem.order_id == order.id).order_by(OrderItem.id)).all(),
    }

@router.post("/orders", response_model=OrderRead, status_code=201)
def place_order(data: OrderCreate, db: DB, user: CurrentUser):
    begin_write(db)
    rows = cart_rows(db, user.id)
    if not rows:
        raise HTTPException(409, "empty_cart")
    code = (data.promo_code or "").strip().upper() or None
    promo = db.get(PromoCode, code) if code else None
    if code and not promo:
        raise HTTPException(422, "invalid_promo")
    subtotal = sum(product.price * line.quantity for line, product in rows)
    discount = subtotal * promo.percent // 100 if promo else 0
    order = Order(**data.model_dump(exclude={"promo_code"}), user_id=user.id, promo_code=code,
                  discount=discount, total=subtotal - discount)
    db.add(order)
    db.flush()
    for line, product in rows:
        result = db.execute(update(Product).where(Product.id == product.id, Product.active.is_(True),
                            Product.stock >= line.quantity).values(stock=Product.stock - line.quantity))
        if result.rowcount != 1:
            raise HTTPException(409, "stock_conflict")
        db.add(OrderItem(order_id=order.id, product_id=product.id, name=product.name, name_ru=product.name_ru,
                         price=product.price, quantity=line.quantity))
        db.delete(line)
    db.commit()
    return serialize_order(db, order)

@router.get("/orders/my", response_model=list[OrderRead])
def my_orders(db: DB, user: CurrentUser):
    return [serialize_order(db, order) for order in db.scalars(
        select(Order).where(Order.user_id == user.id).order_by(Order.id.desc())
    )]

@router.get("/orders", response_model=list[OrderRead])
def all_orders(db: DB, admin: Admin):
    return [serialize_order(db, order) for order in db.scalars(select(Order).order_by(Order.id.desc()))]

@router.patch("/orders/{order_id}", response_model=OrderRead)
def set_order_status(order_id: int, data: OrderStatus, db: DB, admin: Admin):
    order = db.get(Order, order_id)
    if not order:
        raise HTTPException(404, "order_missing")
    order.status = data.status
    db.commit()
    return serialize_order(db, order)

@router.get("/favorites", response_model=list[ProductRead])
def favorites(db: DB, user: CurrentUser):
    return db.scalars(select(Product).join(Favorite, Favorite.product_id == Product.id)
                      .where(Favorite.user_id == user.id, Product.active.is_(True))).all()

@router.put("/favorites/{product_id}", status_code=204)
def add_favorite(product_id: int, db: DB, user: CurrentUser):
    get_product(db, product_id)
    db.execute(insert(Favorite).values(user_id=user.id, product_id=product_id).on_conflict_do_nothing())
    db.commit()

@router.delete("/favorites/{product_id}", status_code=204)
def delete_favorite(product_id: int, db: DB, user: CurrentUser):
    db.execute(delete(Favorite).where(Favorite.user_id == user.id, Favorite.product_id == product_id))
    db.commit()
