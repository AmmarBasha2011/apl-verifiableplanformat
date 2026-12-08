"""مولّد تلقائياً — مكتبة verifiableplanformat لـ APL.

مكتبة vpf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vpf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VERIFIABLEPLANFORMAT_FUNCS = {
    "فبف_أنواع_بدء": "vpf.types.Start",
    "فبف_أنواع_بروف": "vpf.types.Proof",
    "فبف_أنواع_بروفس_من": "vpf.types.proofs_of",
    "فبف_أنواع_بلان": "vpf.types.Plan",
    "فبف_أنواع_ستيب": "vpf.types.Step",
    "فبف_أنواع_ليميتس": "vpf.types.Limits",
    "فبف_أنواع_نيد": "vpf.types.Need",
    "فبف_كلي_مين": "vpf.cli.main",
}

VERIFIABLEPLANFORMAT_CONSTS = {
    "فبف_أنواع_ستشيما": "vpf.types.SCHEMA",
    "فبف_ستشيما": "vpf.SCHEMA",
}

IMPORT_MODULES = ['vpf', 'vpf.check', 'vpf.cli', 'vpf.types', 'vpf.words']
IMPORT_CHECK = r"(?<![\w.])(?:vpf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VERIFIABLEPLANFORMAT_HELP = [
    "# verifiableplanformat - مكتبة vpf للغة APL",
]

_VERIFIABLEPLANFORMAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _verifiableplanformat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VERIFIABLEPLANFORMAT_CONSTS:
        return VERIFIABLEPLANFORMAT_CONSTS[word]
    if word in VERIFIABLEPLANFORMAT_FUNCS:
        return VERIFIABLEPLANFORMAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VERIFIABLEPLANFORMAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VERIFIABLEPLANFORMAT_TOKEN.sub(_verifiableplanformat_replace, text)
