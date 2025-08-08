from telegram import Update, ChatPermissions
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes, ChatMemberHandler

BOT_TOKEN = "8266219983:AAF-EF7BlDyKFxDwNzZt6jn9Xb8Fa3PsmQU"
AUTO_SHARE_LINK = "https://t.me/skprofitzone"

# ✅ কেউ গ্রুপে জয়েন করলে অটো লিংক শেয়ার করবে
async def member_joined(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.chat_member.new_chat_members:
        full_name = member.full_name
        await context.bot.send_message(
            chat_id=update.chat_member.chat.id,
            text=f"👋 স্বাগতম {full_name}!\n👉 {AUTO_SHARE_LINK}"
        )

# ✅ কেউ লিংক শেয়ার করলে ডিলিট করবে
async def link_filter(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if "http" in update.message.text or "t.me/" in update.message.text:
        try:
            await update.message.delete()
            await update.message.reply_text("🚫 লিংক শেয়ার করা নিষেধ!")
        except:
            pass

# ✅ কাস্টম কমান্ড /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 আমি অ্যাক্টিভ! লিংক এবং স্প্যাম রোধ করব।")

app = ApplicationBuilder().token(BOT_TOKEN).build()

# হ্যান্ডলার যোগ করো
app.add_handler(CommandHandler("start", start))
app.add_handler(ChatMemberHandler(member_joined, ChatMemberHandler.CHAT_MEMBER))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), link_filter))

print("✅ Bot is running...")
app.run_polling()
