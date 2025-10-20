from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# --- Asosiy menyu ---
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛍 Kategoriyalar")],
        [KeyboardButton(text="🛒 Savat")],
    ],
    resize_keyboard=True
)

# --- Kategoriyalar ---
categories = [
    "👕 Erkaklar kiyimi", "👗 Ayollar kiyimi", "🧒 Bolalar kiyimi",
    "👟 Oyoq kiyimlar", "🧥 Kurtkalar", "👖 Shimlar", "🧢 Aksessuarlar"
]

category_kb = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text=cat, callback_data=f"cat_{i}")] for i, cat in enumerate(categories)]
)

# --- Admin menyu ---
admin_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="➕ Mahsulot qo‘shish")],
        [KeyboardButton(text="🏠 Asosiy menyu")],
    ],
    resize_keyboard=True
)

# --- To‘lov turlari ---
payment_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💵 Naqd"), KeyboardButton(text="💳 Karta orqali")]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)
