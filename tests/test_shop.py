import os
import tempfile
import unittest
from pathlib import Path

workspace = tempfile.TemporaryDirectory()
os.environ["KIDS_DATABASE"] = f"sqlite:///{(Path(workspace.name) / 'test.sqlite3').as_posix()}"
os.environ["KIDS_JWT_SECRET"] = "test-only-key-for-isolated-kids-planet-suite"

from fastapi.testclient import TestClient

from app.main import app
from app.database import engine

def tearDownModule():
    engine.dispose()
    workspace.cleanup()
from app.seed import create_admin
from app.schemas import Register

class ShopFlow(unittest.TestCase):
    def check(self, response, status, label):
        self.assertEqual(response.status_code, status, response.text)
        print(f"{label} -> HTTP {status}", flush=True)
        if status != 204 and "application/json" in response.headers.get("content-type", ""):
            return response.json()

    def test_workflow(self):
        with TestClient(app) as client:
            create_admin(Register(name="Admin", email="admin@example.com", password="Test-admin-22"))
            for view in ("/", "/catalog", "/product/1", "/cart", "/checkout", "/account", "/login", "/register"):
                self.check(client.get(view), 200, f"GET {view}")
            for page in ("/docs", "/redoc", "/openapi.json"):
                self.check(client.get(page), 200, f"GET {page}")
            draft = {"name": "Сынақ", "email": "buyer@example.com", "password": "Test-buyer-22"}
            self.check(client.post("/auth/register", json=draft), 201, "Buyer registration")
            self.check(client.post("/auth/register", json=draft), 409, "Duplicate registration")
            self.check(client.post("/auth/register", json={**draft, "email": "invalid"}), 422, "Email validation")
            self.check(client.post("/auth/login", data={"username": draft["email"], "password": "wrong"}), 401, "Bad credentials")

            def login(email, password):
                result = self.check(client.post("/auth/login", data={"username": email, "password": password}), 200, f"Login {email}")
                return {"Authorization": "Bearer " + result["access_token"]}

            buyer = login(draft["email"], draft["password"])
            self.check(client.get("/admin", follow_redirects=False), 303, "Admin page requires admin session")
            admin = login("admin@example.com", "Test-admin-22")
            self.check(client.get("/admin"), 200, "Admin page opens for admin")
            products = self.check(client.get("/api/products"), 200, "Catalog listing")
            self.assertEqual((products["total"], products["pages"]), (16, 2))
            first = self.check(client.get("/api/products/1"), 200, "Product detail")
            self.check(client.get(first["image"]), 200, "Product image")
            found = self.check(client.get("/api/products", params={"q": "КЕМПІР", "category": 1,
                               "age": 2, "min_price": 5000, "max_price": 5500}), 200, "Search and filters")
            self.assertEqual([p["id"] for p in found["items"]], [1])
            page = self.check(client.get("/api/products?sort=price_asc&page=2"), 200, "Sort and paginate")
            self.assertEqual(len(page["items"]), 8)
            self.check(client.post("/api/products", json=first, headers=buyer), 403, "Buyer cannot create products")
            self.check(client.get("/api/orders", headers=buyer), 403, "Buyer cannot list all orders")
            self.check(client.get("/api/cart", headers={"Authorization": "Bearer invalid"}), 401, "JWT rejection")

            favorite = "/api/favorites/1"
            self.check(client.put(favorite, headers=buyer), 204, "Save a favorite")
            self.assertEqual(client.get("/api/favorites", headers=buyer).json()[0]["id"], 1)
            self.check(client.delete(favorite, headers=buyer), 204, "Remove a favorite")
            self.check(client.put("/api/products/1/reviews", headers=buyer, json={"rating": 5, "comment": "Тексеру"}), 200, "Review submission")
            self.assertEqual(client.get("/api/products/1/reviews").json()[0]["rating"], 5)
            self.check(client.post("/api/cart/items", headers=buyer, json={"product_id": 1, "quantity": 0}), 422, "Pydantic rejects quantity 0")
            cart = self.check(client.post("/api/cart/items", headers=buyer, json={"product_id": 1, "quantity": 1}), 201, "Add to cart")
            item = cart["items"][0]["id"]
            url = f"/api/cart/items/{item}"
            self.check(client.patch(url, headers=admin, json={"quantity": 2}), 404, "Cart ownership")
            cart = self.check(client.patch(url, headers=buyer, json={"quantity": 2}), 200, "Change quantity")
            self.assertEqual(cart["total"], first["price"] * 2)
            self.check(client.patch(url, headers=buyer, json={"quantity": 999}), 409, "Insufficient stock")
            self.check(client.delete(url, headers=buyer), 204, "Remove from cart")
            self.check(client.post("/api/cart/items", headers=buyer, json={"product_id": 1, "quantity": 2}), 201, "Re-add for checkout")
            delivery = {"name": "Сынақ", "phone": "+7 700 123 4567", "city": "Қызылорда", "address": "Сынақ көшесі 1",
                        "promo_code": "PLANET10"}
            order = self.check(client.post("/api/orders", headers=buyer, json=delivery), 201, "Checkout and promo")
            self.assertEqual(order["total"], first["price"] * 2 * 90 // 100)
            self.assertEqual(order["items"][0]["quantity"], 2)
            self.assertEqual(client.get("/api/products/1").json()["stock"], first["stock"] - 2)
            self.assertEqual(client.get("/api/cart", headers=buyer).json()["items"], [])
            self.check(client.post("/api/orders", headers=buyer, json=delivery), 409, "Empty cart prevents repeated checkout")
            history = self.check(client.get("/api/orders/my", headers=buyer), 200, "Order history")
            self.assertEqual(history[0]["number"], order["number"])
            self.check(client.get("/api/orders", headers=admin), 200, "Admin order queue")
            self.check(client.patch(f"/api/orders/{order['id']}", headers=admin, json={"status": "shipped"}), 200, "Admin updates status")
            self.assertEqual(client.get("/api/orders/my", headers=buyer).json()[0]["status"], "shipped")

            category = self.check(client.post("/api/categories", headers=admin, json={"name": "Сынақ", "name_ru": "Тест"}), 201, "Admin adds category")
            cat_url = f"/api/categories/{category['id']}"
            self.check(client.put(cat_url, headers=admin, json={"name": "Тексеру", "name_ru": "Проверка"}), 200, "Admin edits category")
            self.check(client.delete(cat_url, headers=admin), 204, "Admin removes unused category")
            self.check(client.post("/api/uploads", headers=buyer, files={"image": ("bad.png", b"bad", "image/png")}), 403, "Upload access control")
            self.check(client.post("/api/uploads", headers=admin, files={"image": ("bad.png", b"bad", "image/png")}), 422, "Image validation")
            image = client.get(first["image"]).content
            upload = self.check(client.post("/api/uploads", headers=admin, files={"image": ("toy.webp", image, "image/webp")}), 201, "Admin image upload")
            try:
                payload = dict(first, name="Сынақ тауары", name_ru="Тестовый товар", image=upload["image"], old_price=None)
                error = self.check(client.post("/api/products", headers=admin, json=dict(payload, price=-1)), 422, "Pydantic rejects negative price")
                self.assertEqual(error["detail"][0]["loc"], ["body", "price"])
                product = self.check(client.post("/api/products", headers=admin, json=payload), 201, "Admin adds product")
                path = f"/api/products/{product['id']}"
                updated = self.check(client.put(path, headers=admin, json=dict(payload, stock=7)), 200, "Admin updates stock")
                self.assertEqual(updated["stock"], 7)
                self.check(client.delete(path, headers=admin), 204, "Admin removes product")
                self.check(client.get(path), 404, "Removed product is hidden")
            finally:
                Path("app" + upload["image"]).unlink(missing_ok=True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
