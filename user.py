import json
import re
from aiogram import Router, types, F
from keyboards import categories, category_kb
from database import load_products

router = Router()

# MarkdownV2 escape
def escape_md(text: str) -> str:
    return re.sub(r'([_*[\]()~`>#+\-=|{}.!])', r'\\\1', text)

@router.message(F.text == "🛍 Kategoriyalar")
async def show_categories(message: types.Message):
    await message.answer("Kategoriyani tanlang:", reply_markup=category_kb)

@router.callback_query(lambda c: c.data.startswith("cat_"))
async def show_products(callback: types.CallbackQuery):
    index = int(callback.data.replace("cat_", ""))
    category = categories[index]
    products = load_products()
    products_in_cat = [p for p in products if p["category"] == category]

    if not products_in_cat:
        await callback.message.answer("Bu toifada mahsulot yo‘q.")
        return

    for product in products_in_cat:
        name = escape_md(product['name'])
        price = escape_md(str(product['price']))
        size = escape_md(str(product['size']))
        description = escape_md(product['description'])

        caption = f"*{name}*\n💵 Narx: {price}\n📏 Razmer: {size}\n📝 {description}"

        markup = types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="🛒 Savatga qo‘shish", callback_data=f"add_{product['name']}")]
        ])

        await callback.message.answer_photo(product['photo'], caption=caption, parse_mode="MarkdownV2", reply_markup=markup)
