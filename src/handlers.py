from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext


from src.keybords import reply_buttons, inline_buttons
from db.users2 import get_user, create_user, update_user_username, delete_user
from db.results import get_history, get_score, save_result
from db.questions import get_all_questions
from db.stats import get_history, get_hardest_question, get_top_users


router = Router()


class Quiz(StatesGroup):
    waiting_answer = State()


# @router.message(CommandStart())
# async def start(message: Message):
#     await message.answer(
#         f"Привет! Выбери язык:",
#         reply_markup=reply_buttons
    # )


@router.message(CommandStart())
async def cmd_start(message: Message):
    user = create_user(
            telegram_id=message.from_user.id,
            username=message.from_user.full_name
        )
    await message.answer(
        f"Привет, {message.from_user.full_name}!\nЯ твой бот. Вот такой ответ от БД: {user}",
        reply_markup=reply_buttons
    )
    print(f"команду старт вызвал ползователь  {message.from_user.full_name}")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start -  приветствие по имени\n"
        f"/help - показать все команды",
        reply_markup=inline_buttons
        )

@router.message(Command('score'))
async def cmd_score(message: Message):
    user = get_user(telegram_id=message.from_user.id)
    if not user:
        await message.answer("/Сначала напиши команду /start")
        return
    data = get_score(user_id=user["id"])
    await message.answer(f"Твой счет: {data["correct"]}/{data["total"]}")


@router.message(Command('history'))
async def cmd_history(message: Message):
    history = get_history(telegram_id=message.from_user.id)
    if not history:
        await message.answer("В БД ответов нету!")
        return


    text = 'Последние ответы:\n\n'
    for i, row in enumerate(history, 1):
        mark = 'Верно' if row['is_correct'] else 'Неверно'
        text += f"{i}. {mark} - {row['question_text']}\n"


    await message.answer(text)




# FSM
# Старт викторины по инлайн кнопке

@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    questions = get_all_questions()     #тянем из БД
    if not questions:
        await callback.message.answer("Вопросов  нет в БД")
        return

    await state.update_data(index=0, score=0, questions=questions)        # сохраняю прогресс
    await state.set_state(Quiz.waiting_answer)       # присвоение состояния
    await callback.message.answer(f"Вопрос 1: {questions[0]['questions_text']}")


@router.message(Quiz.waiting_answer)       
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]
    questions = data["questions"]
    user = get_user(telegram_id=message.from_user.id)
    q = questions[index]      #текущий вопрос



    answer = (message.text or "").strip().lower()
    correct_answer = q["correct_answer"].strip().lower()
    is_correct = answer == correct_answer
    save_result(
        user_id=user["id"],
        question_id=q['id'],
        is_correct=is_correct
        )

    if is_correct:
        score += 1
        await message.answer('Правильно! +1')
    else:
        await message.answer(f"Неверно. Праивильный ответ: {q["correct_answer"]}")


    index += 1
    if index >= len(questions):
        await message.answer(f"Конец! Счет: {score}/{len(questions)}")
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {questions[index]['questions_text']}")



@router.message(F.text.lower() == 'группа')
async def cmd_group(message: Message):
    await message.answer("Твоя группа 72-1!")


@router.message(F.text.lower() == 'корзина')
async def cmd_group(message: Message):
    await message.answer("Вот твоя корзина! ЛОВИ!!!")


#  Эхо  - повторяем любое сообщение (ВСЕГДА последний!)
@router.message()
async def echo(message: Message):
    await message.answer(f'Ты написал: {message.text}')






#homework5
# from aiogram import F, Router
# from aiogram.types import Message, CallbackQuery
# from aiogram.filters import CommandStart, Command, CommandObject
# from aiogram.fsm.state import State, StatesGroup
# from aiogram.fsm.context import FSMContext


# from db.users2 import get_user, create_user, update_user_username, delete_user

# router = Router()


# # CREATE

# @router.message(Command('register'))
# async def register(message: Message):
#     telegram_id = message.from_user.id
#     if get_user(telegram_id):
#         await message.answer('Вы уже зарегистрированы.')
#         return

#     name = message.from_user.username or message.from_user.first_name
#     create_user(telegram_id, name)
#     await message.answer(f'Регистрация прошла успешно, {name}!')


# # READ

# @router.message(Command('profile'))
# async def profile(message: Message):
#     user = get_user(message.from_user.id)
#     if not user:
#         await message.answer('Сначала зарегистрируйтесь: /register')
#         return

#     await message.answer(
#         f"ID: {user['id']}\n"
#         f"Telegram ID: {user['telegram_id']}\n"
#         f"Имя: {user['username']}"
#     )


# # UPDATE

# @router.message(Command('rename'))
# async def rename(message: Message, command: CommandObject):
#     if not command.args:
#         await message.answer('Напишите имя после команды: /rename Акмарал.')
#         return

#     new_name = command.args.strip()
#     if update_user_username(message.from_user.id, new_name):
#         await message.answer(f'Новое имя: {new_name}')
#     else:
#         await message.answer(f'Сначала зарегистрируйтесь: /register')


# # DELETE

# @router.message(Command('delete'))
# async def delete(message: Message):
#     if delete_user(message.from_user.id):
#         await message.answer(f'Ваш профиль удален')
#     else:
#         await message.answer(f'Вы не зарегистрированы')
        


# homework4
# @router.message(CommandStart())
# async def cmd_start(message: Message):
#     await message.answer(
#         f"Привет, {message.from_user.full_name}! Я твой бот.",
#         reply_markup=reply_buttons
#     )


# @router.message(Command("help"))
# async def cmd_help(message: Message):
#     await message.answer(
#         f"/start -  приветствие по имени\n"
#         f"/help - показать все команды",
#         reply_markup=inline_buttons
#         )


# @router.callback_query(F.data == "start_quiz")
# async def quiz_start(callback: CallbackQuery, state: FSMContext):
#     await callback.answer("Начинаем игру!!!", show_alert=True)
#     await state.update_data(index=0, score=0)        
#     await state.set_state(Quiz.waiting_answer)       
#     await callback.message.answer(
#         f"Начинаем викторину!\n"
#         f"Вопрос 1: {QUESTIONS[0] ['q']}"
#     )


# @router.message(Quiz.waiting_answer)       
# async def handle_message(message: Message, state: FSMContext):
#     data = await state.get_data()
#     index = data["index"]
#     score = data["score"]


#     user_a = message.text.strip().lower() if message.text else ""
#     correct_a = [a.lower() for a in QUESTIONS[index]["a"]]

    
#     if user_a in correct_a:
#         score += 1
#         await message.answer('Правильно! +1')
#     else:
#         await message.answer(f"Неверно. Правильный ответ: {QUESTIONS[index]['a']}")


#     index += 1
#     if index >= len(QUESTIONS):
#         await message.answer(
#             f"Конец! Твой счет: {score}/{len(QUESTIONS)}\nСыграем еще раз?",
#             reply_markup=restart_buttons
#         )
#         await state.clear()
#     else:
#         await state.update_data(index=index, score=score)
#         await message.answer(f"Вопрос {index +1}: {QUESTIONS[index]['q']}")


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


# from aiogram import F, Router
# from aiogram.types import Message, CallbackQuery
# from aiogram.filters import CommandStart, Command, CommandObject
# from aiogram.fsm.state import State, StatesGroup
# from aiogram.fsm.context import FSMContext


# from db.users2 import get_user, create_user, update_user_username, delete_user

# router = Router()


# # CREATE

# @router.message(Command('register'))
# async def register(message: Message):
#     telegram_id = message.from_user.id
#     if get_user(telegram_id):
#         await message.answer('Вы уже зарегистрированы.')
#         return

#     name = message.from_user.username or message.from_user.first_name
#     create_user(telegram_id, name)
#     await message.answer(f'Регистрация прошла успешно, {name}!')


# # READ

# @router.message(Command('profile'))
# async def profile(message: Message):
#     user = get_user(message.from_user.id)
#     if not user:
#         await message.answer('Сначала зарегистрируйтесь: /register')
#         return

#     await message.answer(
#         f"ID: {user['id']}\n"
#         f"Telegram ID: {user['telegram_id']}\n"
#         f"Имя: {user['username']}"
#     )


# # UPDATE

# @router.message(Command('rename'))
# async def rename(message: Message, command: CommandObject):
#     if not command.args:
#         await message.answer('Напишите имя после команды: /rename Акмарал.')
#         return

#     new_name = command.args.strip()
#     if update_user_username(message.from_user.id, new_name):
#         await message.answer(f'Новое имя: {new_name}')
#     else:
#         await message.answer(f'Сначала зарегистрируйтесь: /register')


# # DELETE

# @router.message(Command('delete'))
# async def delete(message: Message):
#     if delete_user(message.from_user.id):
#         await message.answer('Напишите имя после команды: /rename Акмарал.')
#         return

#     new_name = command.args.strip()
#     if update_user_username(message.from_user.id, new_name):
#         await message.answer(f'Ваш профиль удален')
#     else:
#         await message.answer(f'Вы не зарегистрированы')