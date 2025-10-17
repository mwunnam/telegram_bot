#!/usr/bin/env python3

from telegram import Update, BotCommand
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

bot_token = "8059379590:AAF23K-M1Gl4RAky5e0N9CeCN6H7iTRzpKE"

# 1. Define a command function
async def start(update: Update, Context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello I am your Expense Bot\n"
        "I will help you keep you financis in check at all the time"
    )

async def help(update: Update, Context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        " Available commands:\n"
        "/start - Start the bot\n"
        "/help - Show you the help message\n"
        "/about - Tells you more about me"
    )


async def about(update: Update, Context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "I am your personal expense planner to help you get your financis right always"
    )

# 2. Main function to start bot
def main():
    app = ApplicationBuilder().token(bot_token).build()

    # 3. Add the command handler 
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help))
    app.add_handler(CommandHandler("about", about))

    app.bot_data["commands"] = [
        BotCommand("start", "start the bot"),
        BotCommand("help", "shows help message"),
        BotCommand("about", "Learn about the bot"),
    ]

    async def set_commands(app):
        await app.bot.set_my_commands(app.bot_data["commands"])

    app.post_init = set_commands


    print("Bot is running ...")
    app.run_polling()


if __name__ == "__main__":
    main()
