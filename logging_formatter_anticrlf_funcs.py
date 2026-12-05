"""مولّد تلقائياً — مكتبة logging_formatter_anticrlf لـ APL.

مكتبة anticrlf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anticrlf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGGING_FORMATTER_ANTICRLF_FUNCS = {
    "انتيكرلف_أنواع_سوبستيتوتيون_طبّق": "anticrlf.types.SubstitutionMap",
    "انتيكرلف_أنواع_سوبستيتوتيون_طبّق_تشيك_قيمة": "anticrlf.types.SubstitutionMap.check_value",
    "انتيكرلف_استثناء_ونساف_سوبستيتوتيون_خطأ": "anticrlf.exception.UnsafeSubstitutionError",
    "انتيكرلف_سجل_فورماتير": "anticrlf.LogFormatter",
    "انتيكرلف_سجل_فورماتير_فورمات": "anticrlf.LogFormatter.format",
}

LOGGING_FORMATTER_ANTICRLF_CONSTS = {
}

IMPORT_MODULES = ['anticrlf', 'anticrlf.exception', 'anticrlf.types']
IMPORT_CHECK = r"(?<![\w.])(?:anticrlf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGGING_FORMATTER_ANTICRLF_HELP = [
    "# logging_formatter_anticrlf - مكتبة anticrlf للغة APL",
]

_LOGGING_FORMATTER_ANTICRLF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logging_formatter_anticrlf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGGING_FORMATTER_ANTICRLF_CONSTS:
        return LOGGING_FORMATTER_ANTICRLF_CONSTS[word]
    if word in LOGGING_FORMATTER_ANTICRLF_FUNCS:
        return LOGGING_FORMATTER_ANTICRLF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGGING_FORMATTER_ANTICRLF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGGING_FORMATTER_ANTICRLF_TOKEN.sub(_logging_formatter_anticrlf_replace, text)
