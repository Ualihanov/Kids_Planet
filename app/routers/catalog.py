from io import BytesIO
from typing import Annotated, Literal
from uuid import uuid4

from fastapi import APIRouter, File, HTTPException, Query, UploadFile
from PIL import Image, ImageOps, UnidentifiedImageError
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError

from app.database import ROOT
from app.models import Category, Product, Review, User
from app.schemas import CategoryCreate, CategoryRead, ProductCreate, ProductPage, ProductRead, ReviewCreate
from app.security import Admin, CurrentUser, DB

router = APIRouter(prefix="/api", tags=["Catalog"])
STATIC = ROOT / "app" / "static"
UPLOADS = STATIC / "uploads"
UPLOADS.mkdir(exist_ok=True)
Image.MAX_IMAGE_PIXELS = 12_000_000

def get_product(db, product_id, include_inactive=False):
    product = db.get(Product, product_id)
    if not product or (not product.active and not include_inactive):
        raise HTTPException(404, "product_missing")
    return product

@router.get("/categories", response_model=list[CategoryRead])
def categories(db: DB):
    return db.scalars(select(Category).order_by(Category.id)).all()

@router.post("/categories", response_model=CategoryRead, status_code=201)
def create_category(data: CategoryCreate, db: DB, admin: Admin):
    category = Category(**data.model_dump())
    db.add(category)
    save_category(db)
    return category

def save_category(db):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "category_conflict")

@router.put("/categories/{category_id}", response_model=CategoryRead)
def update_category(category_id: int, data: CategoryCreate, db: DB, admin: Admin):
    category = db.get(Category, category_id)
    if not category:
        raise HTTPException(404, "category_missing")
    category.name, category.name_ru = data.name, data.name_ru
    save_category(db)
    return category

@router.delete("/categories/{category_id}", status_code=204)
def delete_category(category_id: int, db: DB, admin: Admin):
    category = db.get(Category, category_id)
    if not category:
        raise HTTPException(404, "category_missing")
    db.delete(category)
    save_category(db)

@router.get("/products", response_model=ProductPage)
def products(
    db: DB,
    q: Annotated[str, Query(max_length=120)] = "",
    category: Annotated[int | None, Query(gt=0)] = None,
    min_price: Annotated[int | None, Query(ge=0)] = None,
    max_price: Annotated[int | None, Query(ge=0)] = None,
    age: Annotated[int | None, Query(ge=0, le=18)] = None,
    sort: Literal["new", "price_asc", "price_desc", "popular"] = "new",
    collection: Literal["all", "popular", "sale"] = "all",
    page: Annotated[int, Query(ge=1, le=100000)] = 1,
    limit: Annotated[int, Query(ge=1, le=48)] = 8,
):
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(422, "price_range")
    query = select(Product).where(Product.active.is_(True))
    if category is not None:
        query = query.where(Product.category_id == category)
    if min_price is not None:
        query = query.where(Product.price >= min_price)
    if max_price is not None:
        query = query.where(Product.price <= max_price)
    if age is not None:
        query = query.where(Product.min_age <= age)
    if collection == "popular":
        query = query.where(Product.popular.is_(True))
    if collection == "sale":
        query = query.where(Product.old_price.is_not(None))
    order = {
        "new": Product.id.desc(), "price_asc": Product.price.asc(),
        "price_desc": Product.price.desc(), "popular": Product.popular.desc(),
    }
    query = query.order_by(order[sort], Product.id.desc())
    term = q.strip().casefold()
    if term:
        matches = [p for p in db.scalars(query) if term in p.name.casefold() or term in p.name_ru.casefold()]
        total = len(matches)
        items = matches[(page - 1) * limit : page * limit]
    else:
        total = db.scalar(select(func.count()).select_from(query.order_by(None).subquery()))
        items = db.scalars(query.offset((page - 1) * limit).limit(limit)).all()
    return {"items": items, "total": total, "page": page, "pages": (total + limit - 1) // limit}

@router.get("/products/{product_id}", response_model=ProductRead)
def product_detail(product_id: int, db: DB):
    return get_product(db, product_id)

def validate_product(data, db):
    if not db.get(Category, data.category_id):
        raise HTTPException(422, "category_missing")
    if not (STATIC / data.image.removeprefix("/static/")).is_file():
        raise HTTPException(422, "image_missing")

@router.post("/products", response_model=ProductRead, status_code=201)
def create_product(data: ProductCreate, db: DB, admin: Admin):
    validate_product(data, db)
    product = Product(**data.model_dump())
    db.add(product)
    db.commit()
    return product

@router.put("/products/{product_id}", response_model=ProductRead)
def update_product(product_id: int, data: ProductCreate, db: DB, admin: Admin):
    product = get_product(db, product_id)
    validate_product(data, db)
    for key, value in data.model_dump().items():
        setattr(product, key, value)
    db.commit()
    return product

@router.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: DB, admin: Admin):
    product = get_product(db, product_id)
    product.active = False
    db.commit()

@router.post("/uploads", status_code=201)
async def upload_image(admin: Admin, image: Annotated[UploadFile, File()]):
    content = await image.read(5_000_001)
    if len(content) > 5_000_000:
        raise HTTPException(413, "image_size")
    try:
        with Image.open(BytesIO(content), formats=["PNG", "JPEG", "WEBP"]) as original:
            if original.width * original.height > Image.MAX_IMAGE_PIXELS:
                raise HTTPException(413, "image_size")
            preview = ImageOps.exif_transpose(original).convert("RGB")
            preview.thumbnail((1400, 1400))
            filename = f"{uuid4().hex}.webp"
            preview.save(UPLOADS / filename, "WEBP", quality=87)
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise HTTPException(422, "invalid_image")
    return {"image": f"/static/uploads/{filename}"}

@router.get("/products/{product_id}/reviews")
def reviews(product_id: int, db: DB):
    get_product(db, product_id)
    rows = db.execute(select(Review, User.name).join(User, User.id == Review.user_id)
                      .where(Review.product_id == product_id).order_by(Review.id.desc())).all()
    return [{"rating": review.rating, "comment": review.comment, "author": name} for review, name in rows]

@router.put("/products/{product_id}/reviews")
def save_review(product_id: int, data: ReviewCreate, db: DB, user: CurrentUser):
    get_product(db, product_id)
    from sqlalchemy.dialects.sqlite import insert
    statement = insert(Review).values(user_id=user.id, product_id=product_id, **data.model_dump())
    db.execute(statement.on_conflict_do_update(
        index_elements=["user_id", "product_id"], set_=data.model_dump(),
    ))
    db.commit()
    return data
