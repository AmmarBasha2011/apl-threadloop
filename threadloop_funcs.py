"""مولّد تلقائياً — مكتبة threadloop لـ APL.

مكتبة threadloop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية threadloop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THREADLOOP_FUNCS = {
    "ثريدلوب_ثريدلوب_ثريد_لوب": "threadloop.threadloop.ThreadLoop",
    "ثريدلوب_ثريدلوب_ثريد_لوب_إيقاف": "threadloop.threadloop.ThreadLoop.stop",
    "ثريدلوب_ثريدلوب_ثريد_لوب_بدء": "threadloop.threadloop.ThreadLoop.start",
    "ثريدلوب_ثريدلوب_ثريد_لوب_سوبميت": "threadloop.threadloop.ThreadLoop.submit",
    "ثريدلوب_ثريدلوب_ثريد_لوب_هل_ريدي": "threadloop.threadloop.ThreadLoop.is_ready",
    "ثريدلوب_يكسيبتيونس_ثريد_لوب_استثناء": "threadloop.exceptions.ThreadLoopException",
    "ثريدلوب_يكسيبتيونس_ثريد_نوت_ستارتيد_خطأ": "threadloop.exceptions.ThreadNotStartedError",
}

THREADLOOP_CONSTS = {
}

IMPORT_MODULES = ['threadloop', 'threadloop.exceptions', 'threadloop.threadloop']
IMPORT_CHECK = r"(?<![\w.])(?:threadloop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THREADLOOP_HELP = [
    "# threadloop - مكتبة threadloop للغة APL",
]

_THREADLOOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _threadloop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THREADLOOP_CONSTS:
        return THREADLOOP_CONSTS[word]
    if word in THREADLOOP_FUNCS:
        return THREADLOOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THREADLOOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THREADLOOP_TOKEN.sub(_threadloop_replace, text)
