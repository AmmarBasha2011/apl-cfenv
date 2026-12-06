"""مولّد تلقائياً — مكتبة cfenv لـ APL.

مكتبة cfenv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cfenv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CFENV_FUNCS = {
    "كفينف_اب_ينف": "cfenv.AppEnv",
    "كفينف_اب_ينف_جلب_سيرفيك": "cfenv.AppEnv.get_service",
    "كفينف_اب_ينف_جلب_كريدينتيال": "cfenv.AppEnv.get_credential",
    "كفينف_سيرفيك": "cfenv.Service",
    "كفينف_سيرفيك_جلب_ورل": "cfenv.Service.get_url",
    "كفينف_طابق": "cfenv.match",
    "كفينف_طابق_كل": "cfenv.match_all",
}

CFENV_CONSTS = {
}

IMPORT_MODULES = ['cfenv']
IMPORT_CHECK = r"(?<![\w.])(?:cfenv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CFENV_HELP = [
    "# cfenv - مكتبة cfenv للغة APL",
]

_CFENV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cfenv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CFENV_CONSTS:
        return CFENV_CONSTS[word]
    if word in CFENV_FUNCS:
        return CFENV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CFENV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CFENV_TOKEN.sub(_cfenv_replace, text)
