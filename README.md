Last updated: 2026-12-04

# مكتبة telesign للغة APL

مكتبة telesign للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `telesign`.

## التثبيت

```
عمار مكتبة تحميل telesign
```

أو من داخل مشروعك:

```apl
استورد telesign
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `telesign`، فلازم تكون متسطبة:

```
pip install telesign
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 23، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيليسيجن_ريست_ريست_كلينت` | `telesign.rest.RestClient` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_احذف` | `telesign.rest.RestClient.delete` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_باتش` | `telesign.rest.RestClient.patch` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_بوت` | `telesign.rest.RestClient.put` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_بوست` | `telesign.rest.RestClient.post` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_جلب` | `telesign.rest.RestClient.get` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_جينيرات_تيليسيجن_هيديرس` | `telesign.rest.RestClient.generate_telesign_headers` | دالة |
| `تيليسيجن_ريست_ريست_كلينت_ضبط_يندبوينت` | `telesign.rest.RestClient.set_endpoint` | دالة |
| `تيليسيجن_سكور_سكور_كلينت` | `telesign.score.ScoreClient` | دالة |
| `تيليسيجن_سكور_سكور_كلينت_سكور` | `telesign.score.ScoreClient.score` | دالة |
| `تيليسيجن_سكور_سكور_كلينت_يميل_ينتيليجينك` | `telesign.score.ScoreClient.email_intelligence` | دالة |
| `تيليسيجن_فونيد_فون_يد_كلينت` | `telesign.phoneid.PhoneIdClient` | دالة |
| `تيليسيجن_فونيد_فون_يد_كلينت_فونيد` | `telesign.phoneid.PhoneIdClient.phoneid` | دالة |
| `تيليسيجن_فويك_فويك_كلينت` | `telesign.voice.VoiceClient` | دالة |
| `تيليسيجن_فويك_فويك_كلينت_استدعاء` | `telesign.voice.VoiceClient.call` | دالة |
| `تيليسيجن_فويك_فويك_كلينت_ستاتوس` | `telesign.voice.VoiceClient.status` | دالة |
| `تيليسيجن_ميساجينج_ميساجينج_كلينت` | `telesign.messaging.MessagingClient` | دالة |
| `تيليسيجن_ميساجينج_ميساجينج_كلينت_ستاتوس` | `telesign.messaging.MessagingClient.status` | دالة |
| `تيليسيجن_ميساجينج_ميساجينج_كلينت_ميساج` | `telesign.messaging.MessagingClient.message` | دالة |
| `تيليسيجن_وتيل_إلى_وتك_رفك_3339` | `telesign.util.to_utc_rfc3339` | دالة |
| `تيليسيجن_وتيل_اوث_ميثود` | `telesign.util.AuthMethod` | دالة |
| `تيليسيجن_وتيل_عشوائي_ويث_ن_ديجيتس` | `telesign.util.random_with_n_digits` | دالة |
| `تيليسيجن_وتيل_فيريفي_تيليسيجن_رد_نداء_سيجناتور` | `telesign.util.verify_telesign_callback_signature` | دالة |
| `تيليسيجن_سكور_EMAIL_ينتيليجينك_ريساورك` | `telesign.score.EMAIL_INTELLIGENCE_RESOURCE` | ثابت |
| `تيليسيجن_سكور_ديتيكت_HOST` | `telesign.score.DETECT_HOST` | ثابت |
| `تيليسيجن_سكور_ينتيليجينك_ريساورك` | `telesign.score.INTELLIGENCE_RESOURCE` | ثابت |
| `تيليسيجن_فونيد_فونيد_ريساورك` | `telesign.phoneid.PHONEID_RESOURCE` | ثابت |
| `تيليسيجن_فويك_VOICE_ريساورك` | `telesign.voice.VOICE_RESOURCE` | ثابت |
| `تيليسيجن_فويك_VOICE_ستاتوس_ريساورك` | `telesign.voice.VOICE_STATUS_RESOURCE` | ثابت |
| `تيليسيجن_ميساجينج_ميساجينج_ريساورك` | `telesign.messaging.MESSAGING_RESOURCE` | ثابت |
| `تيليسيجن_ميساجينج_ميساجينج_ستاتوس_ريساورك` | `telesign.messaging.MESSAGING_STATUS_RESOURCE` | ثابت |
