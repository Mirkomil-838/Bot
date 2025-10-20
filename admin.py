import json
from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboards import admin_menu, categories
from database import add_product
import os

router = Router()

# FSM — Mahsulot yuklash holatlari
class AddProduct(StatesGroup):
    category = State()
    photo = State()
    name = State()
    price = State()
    size = State()
    description = State()

@router.message(F.text == "➕ Mahsulot qo‘shish")
async def add_product_start(message: types.Message, state: FSMContext):
    await message.answer("Mahsulot kategoriyasini tanlang:", reply_markup=types.ReplyKeyboardMarkup(
        keyboard=[[types.KeyboardButton(text=cat)] for cat in categories],
        resize_keyboard=True
    ))
    await state.set_state(AddProduct.category)

@router.message(AddProduct.category)
async def add_category(message: types.Message, state: FSMContext):
    await state.update_data(category=message.text)
    await message.answer("Mahsulot rasmini yuboring:")
    await state.set_state(AddProduct.photo)

@router.message(AddProduct.photo)
async def add_photo(message: types.Message, state: FSMContext):
    if not message.photo:
        await message.answer("Iltimos, rasm yuboring!")
        return
    photo_id = message.photo[-1].file_id
    await state.update_data(photo=photo_id)
    await message.answer("Mahsulot nomini kiriting:")
    await state.set_state(AddProduct.name)

@router.message(AddProduct.name)
async def add_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Mahsulot narxini kiriting:")
    await state.set_state(AddProduct.price)

@router.message(AddProduct.price)
async def add_price(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Iltimos, faqat raqam kiriting!")
        return
    await state.update_data(price=int(message.text))
    await message.answer("Mahsulot razmerini kiriting:")
    await state.set_state(AddProduct.size)

@router.message(AddProduct.size)
async def add_size(message: types.Message, state: FSMContext):
    await state.update_data(size=message.text)
    await message.answer("Mahsulot tavsifini yozing:")
    await state.set_state(AddProduct.description)

@router.message(AddProduct.description)
async def add_description(message: types.Message, state: FSMContext):
    await state.update_data(description=message.text)
    data = await state.get_data()

    product = {
        "category": data["category"],
        "photo": data["photo"],
        "name": data["name"],
        "price": data["price"],
        "size": data["size"],
        "description": data["description"]
    }

    add_product(product)

    await message.answer("✅ Mahsulot muvaffaqiyatli qo‘shildi!", reply_markup=admin_menu)
    await state.clear()
