import json
import os

PRODUCTS_PATH = "data/products.json"
CARTS_PATH = "data/carts.json"

# Papkani yaratish
os.makedirs("data", exist_ok=True)

# ---- MAHSULOTLAR ----
def load_products():
    if not os.path.exists(PRODUCTS_PATH):
        return []
    with open(PRODUCTS_PATH, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            # Fayl bo'sh yoki noto'g'ri JSON bo'lsa, bo'sh ro'yxat qaytaradi
            return []

def save_products(products):
    with open(PRODUCTS_PATH, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=4, ensure_ascii=False)

def add_product(product):
    products = load_products()
    products.append(product)
    save_products(products)

# ---- SAVATLAR ----
def load_carts():
    if not os.path.exists(CARTS_PATH):
        return {}
    with open(CARTS_PATH, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            # Fayl bo'sh yoki noto'g'ri JSON bo'lsa, bo'sh lug'at qaytaradi
            return {}

def save_carts(carts):
    with open(CARTS_PATH, "w", encoding="utf-8") as f:
        json.dump(carts, f, indent=4, ensure_ascii=False)

def add_to_cart(user_id, product):
    carts = load_carts()
    user_id = str(user_id)
    if user_id not in carts:
        carts[user_id] = []
    carts[user_id].append(product)
    save_carts(carts)

def get_user_cart(user_id):
    carts = load_carts()
    return carts.get(str(user_id), [])

def clear_cart(user_id):
    carts = load_carts()
    user_id = str(user_id)
    if user_id in carts:
        carts[user_id] = []
        save_carts(carts)
