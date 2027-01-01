import csv
from datetime import datetime
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Remember who is currently placing an order
waiting_for_order = set()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  await update.message.reply_text(
      f"Hello {update.effective_user.first_name}! I am your demo shop bot.\n"
      "Type /price to see prices or /order to buy."
  )


async def price(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  await update.message.reply_text(
      "Here is our price list:\n"
      "1. Basic Item - $10\n"
      "2. Pro Item - $25\n"
      "Type /order when you are ready to buy."
  )


async def order(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  waiting_for_order.add(update.effective_user.id)
  await update.message.reply_text(
      "To place a demo order, send one message with:\n"
      "1. Item (Basic or Pro)\n"
      "2. Quantity\n"
      "3. Delivery city/note"
  )


async def save_order(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
  user_id = update.effective_user.id
  if user_id not in waiting_for_order:
    return

  waiting_for_order.remove(user_id)
  customer_name = update.effective_user.first_name
  order_text = update.message.text
  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  # Save order to orders.csv
  with open("orders.csv", mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([timestamp, user_id, customer_name, order_text])

  await update.message.reply_text(
      "Got it! Your order has been saved:\n"
      f"{order_text}\n"
      "Thank you for ordering!"
  )


def main() -> None:
  app = ApplicationBuilder().token("YOUR_BOT_TOKEN_HERE").build()
  app.add_handler(CommandHandler("start", start))
  app.add_handler(CommandHandler("price", price))
  app.add_handler(CommandHandler("order", order))
  app.add_handler(
      MessageHandler(filters.TEXT & ~filters.COMMAND, save_order)
  )

  print("Bot is running... Press Ctrl+C to stop.")
  app.run_polling()


if __name__ == "__main__":
  main()
