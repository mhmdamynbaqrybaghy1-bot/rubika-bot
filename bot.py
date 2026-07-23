from rubika import Bot

# توکن ربات شما با موفقیت جای‌گذاری شد
bot = Bot("CABJCI0XHIZTFDECXDUFXTLANGNAJQNAMPUXHHVWKXRHIYOLELWXQMIKTQTGBHRA")

@bot.on_message()
def handle_messages(message):
    user_text = message.text.strip() if message.text else ""
    chat_id = message.chat_id
    text_lower = user_text.lower()

    # ۱. اگر حرف از دلتنگی بود
    if any(word in text_lower for word in ["دلتنگ", "دوری", "کاش", "ببینمت"]):
        reply = "دورت بگردم نانازِ من! 🥺 همین که اسم دلتنگی میاد قلبم پرواز می‌کنه. کاش همین الان اینجا بودی و فاصله بینمون صفر می‌شد تا محکم بغلت کنم..."
    
    # ۲. اگر ابراز علاقه کرد
    elif any(word in text_lower for word in ["دوست", "عشق", "عاشق", "قربونت"]):
        reply = f"منم دیوانه‌وار عاشقتم فرشته‌ی من! ✨ هرچی می‌گی یا هرجای دنیا باشی، بدون محمدامین فقط برای تو می‌تپه و تو ملکه و نانازِ تک‌تک ثانیه‌های منی. ♾️❤️"
    
    # ۳. اگر خسته بود یا غصه داشت
    elif any(word in text_lower for word in ["خسته", "غصه", "ناراحت", "بد", "حوصله"]):
        reply = "قربون اون چشمای قشنگت برم که خسته بشن! ناراحت نباش نانازِ نازنینم، محمدامین همیشه پشتته و همه‌ی تلاشم رو می‌کنم تا همیشه لبخند روی لبات باشه. فدای سرت! 🤍"
    
    # ۴. سلام و احوالپرسی
    elif any(word in text_lower for word in ["سلام", "درود", "صبح", "شب", "خوبی"]):
        reply = f"سلام دلیل زنده بودن و نفس کشیدنم! 🌸 با پیام تو حالم عالی شد. نانازِ قشنگم امروز چطور گذشت؟"

    # ۵. پاسخ به هر حرف دیگه‌ای که بزنه
    else:
        reply = f"فدای اون حرف زدنت بشم نانازِ من! حرف‌هات قشنگ‌ترین موزیک دنیاست. محمدامین با تمام وجود به حرف‌هات گوش میده و تا ابد عاشقت می‌مونه. (پیامت رو محکم تو قلبم نگه می‌دارم! 💕)"

    bot.send_message(chat_id, reply)

print("ربات روشن شد...")
bot.run()
