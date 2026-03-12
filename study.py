import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Savollar
quiz_questions = [
    {
        "question": "Python qaysi turdagi til?",
        "options": ["Kompyuter tili", "Dasturlash tili", "O'yin", "Brauzer"],
        "answer": 1,
    },
    {
        "question": "print() nima qiladi?",
        "options": ["Ma'lumot chiqaradi", "O'chiradi", "Saqlaydi", "Yuklaydi"],
        "answer": 0,
    },
    {
        "question": "int() funksiyasi nima qiladi?",
        "options": ["Matn qiladi", "Butun songa aylantiradi", "O'chiradi", "Qo'shadi"],
        "answer": 1,
    },
]

user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom 🎓\nQuiz test boshlash uchun /quiz ni bosing."
    )

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_data[user_id] = {"score": 0, "current": 0}
    await send_question(update, context, user_id)

async def send_question(update, context, user_id):
    current = user_data[user_id]["current"]

    if current >= len(quiz_questions):
        score = user_data[user_id]["score"]
        await update.message.reply_text(
            f"🎉 Test tugadi!\nNatija: {score}/{len(quiz_questions)}"
        )
        return

    question_data = quiz_questions[current]
    keyboard = [
        [InlineKeyboardButton(opt, callback_data=str(i))]
        for i, opt in enumerate(question_data["options"])
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.callback_query:
        await update.callback_query.message.reply_text(
            question_data["question"], reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(
            question_data["question"], reply_markup=reply_markup
        )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    selected = int(query.data)
    current = user_data[user_id]["current"]
    correct = quiz_questions[current]["answer"]

    if selected == correct:
        user_data[user_id]["score"] += 1
        await query.message.reply_text("✅ To'g'ri!")
    else:
        await query.message.reply_text("❌ Noto'g'ri!")

    user_data[user_id]["current"] += 1
    await send_question(update, context, user_id)

def main():
    app = ApplicationBuilder().token("8370162115:AAHVLkPuH9_7aX268kLTjgXUT_GEjEjHDr0").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", quiz))
    app.add_handler(CallbackQueryHandler(button))

    print("Quiz Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()