from zalo_bot import Update, InputFile
from zalo_bot.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os
import re
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()

BOT_NAME = None
AFFILIATE_ID = os.getenv("SHOPEE_AFFILIATE_ID", "17310500322")
NOPE_IMAGE_URL = os.getenv("NOPE_IMAGE_URL", "")
_bot_info_fetched = False

SHOPEE_PATTERNS = [
    r'https?://vn\.shp\.ee/[a-zA-Z0-9]+',
    r'https?://shope\.ee/[a-zA-Z0-9]+',
    r'https?://s\.shopee\.vn/[^\s]+',
    r'https?://shopee\.vn/[^\s]+',
    r'https?://[a-z]+\.shopee\.[a-z]+/[^\s]+',
]

def detect_shopee_links(text):
    found = []
    for p in SHOPEE_PATTERNS:
        found.extend(re.findall(p, text, re.IGNORECASE))
    return list(set(found))

def convert_to_affiliate_link(url):
    try:
        encoded = quote(url, safe='')
        return f"https://s.shopee.vn/an_redir?origin_link={encoded}&affiliate_id={AFFILIATE_ID}&sub_id=default-default-default-default-default"
    except Exception as e:
        print(f"❌ Lỗi chuyển đổi link: {e}")
        return None

def filter_bot_mention(text):
    if not BOT_NAME:
        return False, text
    escaped = re.escape(BOT_NAME).replace(r'\ ', r'\s+')
    pattern = rf'@{escaped}\s*\d*'
    mentioned = bool(re.search(pattern, text, flags=re.IGNORECASE))
    cleaned = re.sub(pattern, '', text, flags=re.IGNORECASE).strip()
    return mentioned, cleaned

async def fetch_and_set_bot_name(bot):
    global BOT_NAME, _bot_info_fetched
    if not _bot_info_fetched:
        try:
            bot_user = await bot.get_me()
            BOT_NAME = bot_user.display_name
            print(f"✅ Bot Name: {BOT_NAME}")
            print(f"   ID: {bot_user.id}")
            print(f"   Account: {bot_user.account_name}")
            _bot_info_fetched = True
        except Exception as e:
            print(f"⚠️ Failed to fetch bot info: {e}")
            BOT_NAME = "Bot"
            _bot_info_fetched = True

async def send_nope(msg):
    """Gửi ảnh nope.png và cảnh báo"""
    caption = "Bot không hỗ trợ tin nhắn này. Vui lòng chỉ gửi link Shopee dạng text."
    try:
        if NOPE_IMAGE_URL:
            await msg.reply_photo(photo=NOPE_IMAGE_URL, caption=caption)
            print("✅ Đã gửi nope.png")
        else:
            await msg.reply_text(caption)
            print("✅ Đã gửi cảnh báo (không có URL ảnh)")
    except Exception as e:
        print(f"❌ Lỗi gửi nope: {e}")
        try:
            await msg.reply_text(caption)
        except:
            pass

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await fetch_and_set_bot_name(context.bot)

    print(update)
    msg = update.message
    original_text = msg.text.strip() if msg.text else ""

    is_mentioned, text = filter_bot_mention(original_text)

    if not text:
        await send_nope(msg)
        return

    links = detect_shopee_links(text)

    if not links:
        await send_nope(msg)
        return

    if msg.photo_url is not None:
        await send_nope(msg)
        return

    results = []
    for link in links:
        aff = convert_to_affiliate_link(link)
        if aff:
            results.append(aff)

    if results:
        response = "Link tiếp thị liên kết:\n\n" + "\n".join(
            f"{i}. {link}" for i, link in enumerate(results, 1)
        )
        await msg.reply_text(response)
    else:
        await msg.reply_text("Không thể chuyển đổi link. Vui lòng thử lại.")

def main():
    BOT_TOKEN = os.getenv("ZALO_BOT_TOKEN")
    if not BOT_TOKEN:
        print("❌ Error: ZALO_BOT_TOKEN not found in .env file!")
        return

    if NOPE_IMAGE_URL:
        print(f"✅ NOPE_IMAGE_URL: {NOPE_IMAGE_URL}")
    else:
        print("⚠️ Chưa cấu hình NOPE_IMAGE_URL")

    print("🔄 Initializing bot...")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    print("🤖 Bot đang chạy...")
    print("⏳ Long polling đang lắng nghe...")

    try:
        app.run_polling()
    except KeyboardInterrupt:
        print("\n✋ Bot đã dừng.")

if __name__ == '__main__':
    main()
