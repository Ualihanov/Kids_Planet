from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import ROOT
from app.routers import auth, catalog, shop
from app.seed import init_db
from app.security import DB, require_admin, require_user

@asynccontextmanager
async def lifespan(app):
    init_db()
    yield

app = FastAPI(title="Kids Planet API", version="1.0.0", lifespan=lifespan)
app.include_router(auth.router)
app.include_router(catalog.router)
app.include_router(shop.router)
app.mount("/static", StaticFiles(directory=ROOT / "app" / "static"), name="static")
templates = Jinja2Templates(directory=ROOT / "app" / "templates")

@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "same-origin"
    if request.url.path.startswith(("/auth", "/api/cart", "/api/orders", "/api/favorites", "/admin")):
        response.headers["Cache-Control"] = "no-store"
    return response

@app.get("/", include_in_schema=False)
@app.get("/catalog", include_in_schema=False)
@app.get("/product/{product_id}", include_in_schema=False)
@app.get("/cart", include_in_schema=False)
@app.get("/checkout", include_in_schema=False)
@app.get("/account", include_in_schema=False)
@app.get("/login", include_in_schema=False)
@app.get("/register", include_in_schema=False)
def storefront(request: Request, product_id: int = 0):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/admin", include_in_schema=False)
def admin_page(request: Request, db: DB):
    token = request.cookies.get("kids_admin_session")
    if not token:
        return RedirectResponse("/login?next=/admin", status_code=303)
    require_admin(require_user(db, token))
    return storefront(request)
