from aiogram import types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import add_to_cart, get_user_cart, clear_cart, load_products
from keyboards import main_menu, payment_keyboard
from config import ADMIN_ID

# FSM holatlari
class OrderState(StatesGroup):
    phone = State()
    location = State()
    payment = State()

# Savatga qo'shish callback
async def add_to_cart_callback(call: types.CallbackQuery):
    product_name = call.data.replace("add_", "")
    products = load_products()
    for p in products:
        if p["name"] == product_name:
            add_to_cart(call.from_user.id, p)
            await call.answer("🛒 Savatga qo‘shildi!", show_alert=True)
            break

# Savatni ko'rsatish
async def show_cart(message: types.Message):
    cart_items = get_user_cart(message.from_user.id)
    if not cart_items:
        await message.answer("🛒 Savat bo‘sh!", reply_markup=main_menu)
        return

    text = "🛍 <b>Sizning savatingiz:</b>\n\n"
    total = 0
    for p in cart_items:
        text += f"📦 {p['name']} - {p['price']} so‘m\n"
        total += int(p['price'])
    text += f"\n💰 <b>Jami:</b> {total} so‘m"

    await message.answer(text, parse_mode="HTML")
    await message.answer("Buyurtmani tasdiqlash uchun /buyurtma yuboring")

# Buyurtma boshlash
async def start_order(message: types.Message, state: FSMContext):
    cart_items = get_user_cart(message.from_user.id)
    if not cart_items:
        await message.answer("Savat bo‘sh 😔")
        return
    await message.answer("📞 Telefon raqamingizni kiriting:")
    await state.set_state(OrderState.phone)

# Telefon raqamini olish
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)

    # To‘g‘ri ReplyKeyboardMarkup
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[[types.KeyboardButton(text="📍 Lokatsiyani yuborish", request_location=True)]],
        resize_keyboard=True,
        one_time_keyboard=True
    )

    await message.answer("📍 Lokatsiyani yuboring:", reply_markup=keyboard)
    await state.set_state(OrderState.location)

# Lokatsiyani olish
async def get_location(message: types.Message, state: FSMContext):
    if not message.location:
        await message.answer("Iltimos, lokatsiyani yuboring 📍")
        return
    await state.update_data(location=(message.location.latitude, message.location.longitude))
    await message.answer("💳 To‘lov turini tanlang:", reply_markup=payment_keyboard)
    await state.set_state(OrderState.payment)

# To‘lovni olish va buyurtmani tasdiqlash
async def get_payment(message: types.Message, state: FSMContext):
    await state.update_data(payment=message.text)
    data = await state.get_data()
    cart_items = get_user_cart(message.from_user.id)
    total = sum(int(p["price"]) for p in cart_items)
    lat, lon = data['location']

    text = (
        f"🛍 <b>Yangi buyurtma!</b>\n"
        f"👤 {message.from_user.full_name}\n"
        f"📞 {data['phone']}\n"
        f"📍 {lat}, {lon}\n"
        f"💳 {data['payment']}\n"
        f"💰 Jami: {total} so‘m\n\n"
    )

    for p in cart_items:
        text += f"📦 {p['name']} - {p['price']} so‘m\n"

    await message.answer("✅ Buyurtmangiz qabul qilindi! Tez orada bog‘lanamiz.", reply_markup=main_menu)
    await message.bot.send_message(ADMIN_ID, text, parse_mode="HTML")
    clear_cart(message.from_user.id)
    await state.clear()

# Handlerlarni ro'yxatga olish
def register_order_handlers(dp):
    dp.callback_query.register(add_to_cart_callback, lambda c: c.data.startswith("add_"))
    dp.message.register(show_cart, text="🛒 Savat")
    dp.message.register(start_order, commands=["buyurtma"])
    dp.message.register(get_phone, state=OrderState.phone)
    dp.message.register(get_location, content_types=types.ContentType.LOCATION, state=OrderState.location)
    dp.message.register(get_payment, state=OrderState.payment)
