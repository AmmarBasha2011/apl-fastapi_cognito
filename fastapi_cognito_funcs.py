"""مولّد تلقائياً — مكتبة fastapi_cognito لـ APL.

مكتبة fastapi_cognito للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_cognito، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_COGNITO_FUNCS = {
    "فاستابي_كوجنيتو_سيتينجس_بارسيرس_كوجنيتو_سيتينجس": "fastapi_cognito.settings_parsers.CognitoSettings",
    "فاستابي_كوجنيتو_سيتينجس_بارسيرس_كوجنيتو_سيتينجس_حمّل_جسون": "fastapi_cognito.settings_parsers.CognitoSettings.load_json",
    "فاستابي_كوجنيتو_سيتينجس_بارسيرس_كوجنيتو_سيتينجس_حمّل_يامل": "fastapi_cognito.settings_parsers.CognitoSettings.load_yaml",
    "فاستابي_كوجنيتو_سيتينجس_بارسيرس_كوجنيتو_سيتينجس_فروم_جلوبال_سيتينجس": "fastapi_cognito.settings_parsers.CognitoSettings.from_global_settings",
    "فاستابي_كوجنيتو_فاستابي_كوجنيتو_كوجنيتو_اوث": "fastapi_cognito.fastapi_cognito.CognitoAuth",
    "فاستابي_كوجنيتو_فاستابي_كوجنيتو_كوجنيتو_اوث_اوث_ريكويريد": "fastapi_cognito.fastapi_cognito.CognitoAuth.auth_required",
    "فاستابي_كوجنيتو_فاستابي_كوجنيتو_كوجنيتو_اوث_اوث_وبتيونال": "fastapi_cognito.fastapi_cognito.CognitoAuth.auth_optional",
    "فاستابي_كوجنيتو_كوجنيتو_جوت_ديكود_ديكود_كوجنيتو_جوت": "fastapi_cognito.cognito_jwt.decode.decode_cognito_jwt",
    "فاستابي_كوجنيتو_كوجنيتو_جوت_وتيلس_تشيك_كلينت_يد": "fastapi_cognito.cognito_jwt.utils.check_client_id",
    "فاستابي_كوجنيتو_كوجنيتو_جوت_وتيلس_تشيك_منتهي": "fastapi_cognito.cognito_jwt.utils.check_expired",
    "فاستابي_كوجنيتو_كوجنيتو_جوت_وتيلس_جلب_ونفيريفيد_توكين_هيدير": "fastapi_cognito.cognito_jwt.utils.get_unverified_token_header",
    "فاستابي_كوجنيتو_كوجنيتو_جوت_يكسيبتيونس_كوجنيتو_JWT_استثناء": "fastapi_cognito.cognito_jwt.exceptions.CognitoJWTException",
    "فاستابي_كوجنيتو_موديلس_كوجنيتو_توكين": "fastapi_cognito.models.CognitoToken",
    "فاستابي_كوجنيتو_موديلس_وسيربول_موديل": "fastapi_cognito.models.UserpoolModel",
    "فاستابي_كوجنيتو_يكسيبتيونس_كوجنيتو_اوث_خطأ": "fastapi_cognito.exceptions.CognitoAuthError",
}

FASTAPI_COGNITO_CONSTS = {
    "فاستابي_كوجنيتو_كوجنيتو_جوت_ديكود_بوبليك_KEYS_URL_تيمبلات": "fastapi_cognito.cognito_jwt.decode.PUBLIC_KEYS_URL_TEMPLATE",
    "فاستابي_كوجنيتو_كوجنيتو_جوت_كونستانتس_بوبليك_KEYS_URL_تيمبلات": "fastapi_cognito.cognito_jwt.constants.PUBLIC_KEYS_URL_TEMPLATE",
}

IMPORT_MODULES = ['fastapi_cognito', 'fastapi_cognito.cognito_jwt.constants', 'fastapi_cognito.cognito_jwt.decode', 'fastapi_cognito.cognito_jwt.exceptions', 'fastapi_cognito.cognito_jwt.utils', 'fastapi_cognito.exceptions', 'fastapi_cognito.fastapi_cognito', 'fastapi_cognito.models', 'fastapi_cognito.settings_parsers']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_cognito)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_COGNITO_HELP = [
    "# fastapi_cognito - مكتبة fastapi_cognito للغة APL",
]

_FASTAPI_COGNITO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_cognito_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_COGNITO_CONSTS:
        return FASTAPI_COGNITO_CONSTS[word]
    if word in FASTAPI_COGNITO_FUNCS:
        return FASTAPI_COGNITO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_COGNITO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_COGNITO_TOKEN.sub(_fastapi_cognito_replace, text)
