"""مولّد تلقائياً — مكتبة ialog لـ APL.

مكتبة ialog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ialog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IALOG_FUNCS = {
    "يالوج_كلي_اناليز_لوجس": "ialog.cli.analyze_logs",
    "يالوج_كلي_بارس_ارجس": "ialog.cli.parse_args",
    "يالوج_كلي_جلب_إعداد_مسار": "ialog.cli.get_config_path",
    "يالوج_كلي_جلب_اناليسيس_برومبت": "ialog.cli.get_analysis_prompt",
    "يالوج_كلي_حمّل_إعداد": "ialog.cli.load_config",
    "يالوج_كلي_حمّل_توكين": "ialog.cli.load_token",
    "يالوج_كلي_ساف_توكين": "ialog.cli.save_token",
    "يالوج_كلي_شو_اناليسيس_أنواع": "ialog.cli.show_analysis_types",
    "يالوج_كلي_شو_موديلس": "ialog.cli.show_models",
    "يالوج_كلي_فورمات_اوتبوت": "ialog.cli.format_output",
    "يالوج_كلي_كونفيجور_توكين": "ialog.cli.configure_token",
    "يالوج_كلي_مين": "ialog.cli.main",
}

IALOG_CONSTS = {
}

IMPORT_MODULES = ['ialog', 'ialog.cli']
IMPORT_CHECK = r"(?<![\w.])(?:ialog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IALOG_HELP = [
    "# ialog - مكتبة ialog للغة APL",
]

_IALOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ialog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IALOG_CONSTS:
        return IALOG_CONSTS[word]
    if word in IALOG_FUNCS:
        return IALOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IALOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IALOG_TOKEN.sub(_ialog_replace, text)
