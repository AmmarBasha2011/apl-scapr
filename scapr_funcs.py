"""مولّد تلقائياً — مكتبة scapr لـ APL.

مكتبة scapr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scapr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCAPR_FUNCS = {
    "سكابر_سكاب_اب_خيارات": "scapr.scap.AppOptions",
    "سكابر_سكاب_اكتب_سجل": "scapr.scap.write_log",
    "سكابر_سكاب_برينت_سجل": "scapr.scap.print_log",
    "سكابر_سكاب_جلب_ارجس": "scapr.scap.get_args",
    "سكابر_سكاب_جلب_وبتس": "scapr.scap.get_opts",
    "سكابر_سكاب_مين": "scapr.scap.main",
}

SCAPR_CONSTS = {
    "سكابر_سكاب_MAX_ثوانٍ": "scapr.scap.MAX_SECONDS",
    "سكابر_سكاب_افتراضي_ثوانٍ": "scapr.scap.DEFAULT_SECONDS",
}

IMPORT_MODULES = ['scapr', 'scapr.scap']
IMPORT_CHECK = r"(?<![\w.])(?:scapr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCAPR_HELP = [
    "# scapr - مكتبة scapr للغة APL",
]

_SCAPR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scapr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCAPR_CONSTS:
        return SCAPR_CONSTS[word]
    if word in SCAPR_FUNCS:
        return SCAPR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCAPR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCAPR_TOKEN.sub(_scapr_replace, text)
