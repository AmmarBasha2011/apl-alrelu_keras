"""مولّد تلقائياً — مكتبة alrelu_keras لـ APL.

مكتبة alrelu_keras للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alrelu_keras، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALRELU_KERAS_FUNCS = {
    "الريلو_كيراس_اكتيفاتيونس_الريلو": "alrelu_keras.activations.alrelu",
    "الريلو_كيراس_اكتيفاتيونس_ريجيستير_الريلو": "alrelu_keras.activations.register_alrelu",
    "الريلو_كيراس_ليرس_AL_ري_LU": "alrelu_keras.layers.ALReLU",
    "الريلو_كيراس_ليرس_AL_ري_LU_استدعاء": "alrelu_keras.layers.ALReLU.call",
    "الريلو_كيراس_ليرس_AL_ري_LU_جلب_إعداد": "alrelu_keras.layers.ALReLU.get_config",
    "الريلو_كيراس_ليرس_ترينابل_AL_ري_LU": "alrelu_keras.layers.TrainableALReLU",
    "الريلو_كيراس_ليرس_ترينابل_AL_ري_LU_استدعاء": "alrelu_keras.layers.TrainableALReLU.call",
    "الريلو_كيراس_ليرس_ترينابل_AL_ري_LU_بويلد": "alrelu_keras.layers.TrainableALReLU.build",
    "الريلو_كيراس_ليرس_ترينابل_AL_ري_LU_جلب_إعداد": "alrelu_keras.layers.TrainableALReLU.get_config",
}

ALRELU_KERAS_CONSTS = {
}

IMPORT_MODULES = ['alrelu_keras', 'alrelu_keras.activations', 'alrelu_keras.layers']
IMPORT_CHECK = r"(?<![\w.])(?:alrelu_keras)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALRELU_KERAS_HELP = [
    "# alrelu_keras - مكتبة alrelu_keras للغة APL",
]

_ALRELU_KERAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alrelu_keras_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALRELU_KERAS_CONSTS:
        return ALRELU_KERAS_CONSTS[word]
    if word in ALRELU_KERAS_FUNCS:
        return ALRELU_KERAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALRELU_KERAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALRELU_KERAS_TOKEN.sub(_alrelu_keras_replace, text)
