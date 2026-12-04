"""مولّد تلقائياً — مكتبة telesign لـ APL.

مكتبة telesign للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية telesign، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TELESIGN_FUNCS = {
    "تيليسيجن_ريست_ريست_كلينت": "telesign.rest.RestClient",
    "تيليسيجن_ريست_ريست_كلينت_احذف": "telesign.rest.RestClient.delete",
    "تيليسيجن_ريست_ريست_كلينت_باتش": "telesign.rest.RestClient.patch",
    "تيليسيجن_ريست_ريست_كلينت_بوت": "telesign.rest.RestClient.put",
    "تيليسيجن_ريست_ريست_كلينت_بوست": "telesign.rest.RestClient.post",
    "تيليسيجن_ريست_ريست_كلينت_جلب": "telesign.rest.RestClient.get",
    "تيليسيجن_ريست_ريست_كلينت_جينيرات_تيليسيجن_هيديرس": "telesign.rest.RestClient.generate_telesign_headers",
    "تيليسيجن_ريست_ريست_كلينت_ضبط_يندبوينت": "telesign.rest.RestClient.set_endpoint",
    "تيليسيجن_سكور_سكور_كلينت": "telesign.score.ScoreClient",
    "تيليسيجن_سكور_سكور_كلينت_سكور": "telesign.score.ScoreClient.score",
    "تيليسيجن_سكور_سكور_كلينت_يميل_ينتيليجينك": "telesign.score.ScoreClient.email_intelligence",
    "تيليسيجن_فونيد_فون_يد_كلينت": "telesign.phoneid.PhoneIdClient",
    "تيليسيجن_فونيد_فون_يد_كلينت_فونيد": "telesign.phoneid.PhoneIdClient.phoneid",
    "تيليسيجن_فويك_فويك_كلينت": "telesign.voice.VoiceClient",
    "تيليسيجن_فويك_فويك_كلينت_استدعاء": "telesign.voice.VoiceClient.call",
    "تيليسيجن_فويك_فويك_كلينت_ستاتوس": "telesign.voice.VoiceClient.status",
    "تيليسيجن_ميساجينج_ميساجينج_كلينت": "telesign.messaging.MessagingClient",
    "تيليسيجن_ميساجينج_ميساجينج_كلينت_ستاتوس": "telesign.messaging.MessagingClient.status",
    "تيليسيجن_ميساجينج_ميساجينج_كلينت_ميساج": "telesign.messaging.MessagingClient.message",
    "تيليسيجن_وتيل_إلى_وتك_رفك_3339": "telesign.util.to_utc_rfc3339",
    "تيليسيجن_وتيل_اوث_ميثود": "telesign.util.AuthMethod",
    "تيليسيجن_وتيل_عشوائي_ويث_ن_ديجيتس": "telesign.util.random_with_n_digits",
    "تيليسيجن_وتيل_فيريفي_تيليسيجن_رد_نداء_سيجناتور": "telesign.util.verify_telesign_callback_signature",
}

TELESIGN_CONSTS = {
    "تيليسيجن_سكور_EMAIL_ينتيليجينك_ريساورك": "telesign.score.EMAIL_INTELLIGENCE_RESOURCE",
    "تيليسيجن_سكور_ديتيكت_HOST": "telesign.score.DETECT_HOST",
    "تيليسيجن_سكور_ينتيليجينك_ريساورك": "telesign.score.INTELLIGENCE_RESOURCE",
    "تيليسيجن_فونيد_فونيد_ريساورك": "telesign.phoneid.PHONEID_RESOURCE",
    "تيليسيجن_فويك_VOICE_ريساورك": "telesign.voice.VOICE_RESOURCE",
    "تيليسيجن_فويك_VOICE_ستاتوس_ريساورك": "telesign.voice.VOICE_STATUS_RESOURCE",
    "تيليسيجن_ميساجينج_ميساجينج_ريساورك": "telesign.messaging.MESSAGING_RESOURCE",
    "تيليسيجن_ميساجينج_ميساجينج_ستاتوس_ريساورك": "telesign.messaging.MESSAGING_STATUS_RESOURCE",
}

IMPORT_MODULES = ['telesign', 'telesign.messaging', 'telesign.phoneid', 'telesign.rest', 'telesign.score', 'telesign.util', 'telesign.voice']
IMPORT_CHECK = r"(?<![\w.])(?:telesign)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TELESIGN_HELP = [
    "# telesign - مكتبة telesign للغة APL",
]

_TELESIGN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _telesign_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TELESIGN_CONSTS:
        return TELESIGN_CONSTS[word]
    if word in TELESIGN_FUNCS:
        return TELESIGN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TELESIGN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TELESIGN_TOKEN.sub(_telesign_replace, text)
