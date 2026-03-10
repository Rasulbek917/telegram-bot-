# 🍔 Telegram Restaurant Bot (Gaburger)

## Vercel-ga joylash (Deploy qilish)

Vercel faqat Web ilovasini (sayt qismini) internetga chiqarish uchun xizmat qiladi. Telegram bot (`bot.py`) fayli alohida, kompyuteringizda yoki `Render/Heroku` kabi boshqa serverda ishlashi kerak.

### 1-qadam: GitHub-ga yuklash
Loyiha papkasini o'z GitHub akkauntingizga yuklang (Push qiling).

### 2-qadam: Vercel-ga ulash
1. [Vercel.com](https://vercel.com/) saytiga kiring.
2. **Add New... > Project** tugmasini bosing.
3. GitHub-dagi repozitoriyangizni tanlang (`Import` tugmasi).
4. Hech qanday sozlamalarga tegmasdan **Deploy** tugmasini bosing.
5. Vercel loyihangizga manzil (URL) beradi. Masalan: `https://restaurant-bot-xxxx.vercel.app`

*(Eslatma: Vercel serverless tizim bo'lgani uchun Socket.IO (jonli yangilanishlar) funksiyasi HTTP polling orqali ishlaydi yoki qisman cheklanadi. Asosiy web-sahifalar va ma'lumotlar bazasi odatiy tarzda ishlayveradi).*

### 3-qadam: Bot bilan ulash
Vercel sizinga tayyor domen (URL) berganidan so'ng, kompyuteringizdagi (yoki doimiy serveringizdagi) `bot.py` faylini ochib, quyidagi o'zgarishni qiling:

```python
WEB_APP_URL = "https://restaurant-bot-xxxx.vercel.app" # Ana shu Vercel ssilkangiz
```

So'ngra, `bot.py` ni ishga tushirib doim yoniq qoldiring:
```bash
python bot.py
```

Ana shunda, Telegram orqali `/start` bosgan foydalanuvchilar to'g'ridan-to'g'ri Vercel-dagi saytingizni web ilova sifatida ko'rishadi!
