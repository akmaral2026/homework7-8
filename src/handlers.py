from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext


from src.keybords import reply_buttons, inline_buttons, restart_buttons
from src.questions import QUESTIONS


router = Router()


class Quiz(StatesGroup):
    waiting_answer = State()
    

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой бот.",
        reply_markup=reply_buttons
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start -  приветствие по имени\n"
        f"/help - показать все команды",
        reply_markup=inline_buttons
        )


@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    await state.update_data(index=0, score=0)        
    await state.set_state(Quiz.waiting_answer)       
    await callback.message.answer(
        f"Начинаем викторину!\n"
        f"Вопрос 1: {QUESTIONS[0] ['q']}"
    )


@router.message(Quiz.waiting_answer)       
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]


    user_a = message.text.strip().lower() if message.text else ""
    correct_a = [a.lower() for a in QUESTIONS[index]["a"]]

    
    if user_a in correct_a:
        score += 1
        await message.answer('Правильно! +1')
    else:
        await message.answer(f"Неверно. Правильный ответ: {QUESTIONS[index]['a']}")


    index += 1
    if index >= len(QUESTIONS):
        await message.answer(
            f"Конец! Твой счет: {score}/{len(QUESTIONS)}\nСыграем еще раз?",
            reply_markup=restart_buttons
        )
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index +1}: {QUESTIONS[index]['q']}")




# @router.message(CommandStart())
# async def start(message: Message):
#     await message.answer(
#         f"Привет! Выбери язык:",
#         reply_markup=reply_buttons
#     )


# @router.message(CommandStart())
# async def cmd_start(message: Message):
#     await message.answer(
#         f"Привет, {message.from_user.full_name}! Я твой бот.",
#         reply_markup=reply_buttons
#     )
# #     print(f"команду старт вызвал ползователь  {message.from_user.full_name}")


# @router.message(Command("help"))
# async def cmd_help(message: Message):
#     await message.answer(
#         f"/start -  приветствие по имени\n"
#         f"/help - показать все команды",
#         reply_markup=inline_buttons
#         )

    
# FSM
# Старт викторины по инлайн кнопке

# @router.callback_query(F.data == "start_quiz")
# async def quiz_start(callback: CallbackQuery, state: FSMContext):
#     await callback.answer("Начинаем игру!!!", show_alert=True)
#     await state.update_data(index=0, score=0)        # сохраняю прогресс
#     await state.set_state(Quiz.waiting_answer)       # присвоение состояния
#     await callback.message.answer(f"Вопрос 1: {QUESTIONS[0] ['q']}")


# @router.message(Quiz.waiting_answer)       
# async def handle_message(message: Message, state: FSMContext):
#     data = await state.get_data()
#     index = data["index"]
#     score = data["score"]

#     if message.text.lower() == QUESTIONS[index]['a']:
#         score += 1
#         await message.answer('Правильно! +1')
#     else:
#         await message.answer(f"Неверно. Праивильный ответ: {QUESTIONS[index]['a']}")


#     index += 1
#     if index >= len(QUESTIONS):
#         await message.answer("Конец! Счет: {score}/{len(QUESTIONS)}")
#         await state.clear()
#     else:
#         await state.update_data(index=index, score=score)
#         await message.answer(f"Вопрос {index +1}: {QUESTIONS[index]['q']}")



# @router.message(F.text.lower() == 'группа')
# async def cmd_group(message: Message):
#     await message.answer("Твоя группа 72-1!")


# @router.message(F.text.lower() == 'корзина')
# async def cmd_group(message: Message):
#     await message.answer("Вот твоя корзина! ЛОВИ!!!")


# #  Эхо  - повторяем любое сообщение (ВСЕГДА последний!)
# @router.message()
# async def echo(message: Message):
#     await message.answer(f'Ты написал: {message.text}')



#homework3
# @router.message(F.text == 'Python')
# async def python_info(message: Message):
#     await message.answer("Python - простой язык для ботов,, сайтов и анализа данных.")


# @router.message(F.text == 'Java')
# async def java_info(message: Message):
#     await message.answer("Java — язык для Android-приложений и крупных серверных систем.")


# @router.message(F.text == 'JavaScript')
# async def javascript_info(message: Message):
#     await message.answer("JavaScript — язык, который делает сайты интерактивными.")


# @router.message(Command("docs"))
# async def start(message: Message):
#     await message.answer(
#         f"Выбери язык, чтобы перейти к официальной документации:",
#         reply_markup=inline_buttons
#     )
