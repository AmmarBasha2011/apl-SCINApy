"""مولّد تلقائياً — مكتبة SCINApy لـ APL.

مكتبة SCINApy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية SCINApy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCINAPY_FUNCS = {
    "مكتبة_فيسوال_بلوثيت_سينا": "SCINApy.visual.plotheat_scina",
    "مكتبة_كور_SCINA": "SCINApy.core.SCINA",
    "مكتبة_كور_تشيك_ينبوتس": "SCINApy.core.check_inputs",
    "مكتبة_كور_دينسيتي_راتيو": "SCINApy.core.density_ratio",
    "مكتبة_وتيلس_بريبروسيس_سيجناتوريس": "SCINApy.utils.preprocess_signatures",
    "مكتبة_وتيلس_حمّل_عينة_بيانات": "SCINApy.utils.load_sample_data",
}

SCINAPY_CONSTS = {
}

IMPORT_MODULES = ['SCINApy', 'SCINApy.core', 'SCINApy.utils', 'SCINApy.visual']
IMPORT_CHECK = r"(?<![\w.])(?:SCINApy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCINAPY_HELP = [
    "# SCINApy - مكتبة SCINApy للغة APL",
]

_SCINAPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _SCINApy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCINAPY_CONSTS:
        return SCINAPY_CONSTS[word]
    if word in SCINAPY_FUNCS:
        return SCINAPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCINAPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCINAPY_TOKEN.sub(_SCINApy_replace, text)
