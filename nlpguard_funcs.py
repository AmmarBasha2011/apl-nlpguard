"""مولّد تلقائياً — مكتبة nlpguard لـ APL.

مكتبة nlpguard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nlpguard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NLPGUARD_FUNCS = {
    "نلبجوارد_موديراتور_موديراتور_بانداس_بيانات_فرام_موديراتور": "nlpguard.moderator.moderator.PandasDataFrameModerator",
    "نلبجوارد_موديراتور_موديراتور_بانداس_بيانات_فرام_موديراتور_حمّل_جلو_في_يمبيدينج_موديل": "nlpguard.moderator.moderator.PandasDataFrameModerator.load_GloVe_embedding_model",
    "نلبجوارد_موديراتور_موديراتور_بانداس_بيانات_فرام_موديراتور_سينتينسيس_ريموفال_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.PandasDataFrameModerator.sentences_removal_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_بانداس_بيانات_فرام_موديراتور_كلمات_ريموفال_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.PandasDataFrameModerator.words_removal_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_بانداس_بيانات_فرام_موديراتور_كلمة_ريبلاسيمينت_ويث_سينونيمس_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.PandasDataFrameModerator.word_replacement_with_synonyms_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_بانداس_بيانات_فرام_موديراتور_كلمة_ريبلاسيمينت_ويث_هيبيرنيم_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.PandasDataFrameModerator.word_replacement_with_hypernym_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_موديراتور": "nlpguard.moderator.moderator.Moderator",
    "نلبجوارد_موديراتور_موديراتور_موديراتور_سينتينسيس_ريموفال_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.Moderator.sentences_removal_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_موديراتور_كلمات_ريموفال_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.Moderator.words_removal_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_موديراتور_كلمة_ريبلاسيمينت_ويث_سينونيمس_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.Moderator.word_replacement_with_synonyms_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_موديراتور_كلمة_ريبلاسيمينت_ويث_هيبيرنيم_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.Moderator.word_replacement_with_hypernym_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_هوجينج_فاك_داتاسيت_موديراتور": "nlpguard.moderator.moderator.HuggingFaceDatasetModerator",
    "نلبجوارد_موديراتور_موديراتور_هوجينج_فاك_داتاسيت_موديراتور_سينتينسيس_ريموفال_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.HuggingFaceDatasetModerator.sentences_removal_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_هوجينج_فاك_داتاسيت_موديراتور_كلمات_ريموفال_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.HuggingFaceDatasetModerator.words_removal_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_هوجينج_فاك_داتاسيت_موديراتور_كلمة_ريبلاسيمينت_ويث_سينونيمس_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.HuggingFaceDatasetModerator.word_replacement_with_synonyms_mitigation_strategy",
    "نلبجوارد_موديراتور_موديراتور_هوجينج_فاك_داتاسيت_موديراتور_كلمة_ريبلاسيمينت_ويث_هيبيرنيم_ميتيجاتيون_ستراتيجي": "nlpguard.moderator.moderator.HuggingFaceDatasetModerator.word_replacement_with_hypernym_mitigation_strategy",
    "نلبجوارد_يدينتيفير_يدينتيفير_ولد_L_لاما_يدينتيفير": "nlpguard.identifier.identifier_old.LLamaIdentifier",
    "نلبجوارد_يدينتيفير_يدينتيفير_ولد_L_لاما_يدينتيفير_انوتات_بروتيكتيد_اتريبوتيس": "nlpguard.identifier.identifier_old.LLamaIdentifier.annotate_protected_attributes",
    "نلبجوارد_يدينتيفير_يدينتيفير_ولد_تشات_GPT_يدينتيفير": "nlpguard.identifier.identifier_old.ChatGPTIdentifier",
    "نلبجوارد_يدينتيفير_يدينتيفير_ولد_تشات_GPT_يدينتيفير_انوتات_بروتيكتيد_اتريبوتيس": "nlpguard.identifier.identifier_old.ChatGPTIdentifier.annotate_protected_attributes",
    "نلبجوارد_يدينتيفير_يدينتيفير_ولد_يدينتيفير": "nlpguard.identifier.identifier_old.Identifier",
    "نلبجوارد_يدينتيفير_يدينتيفير_ولد_يدينتيفير_انوتات_بروتيكتيد_اتريبوتيس": "nlpguard.identifier.identifier_old.Identifier.annotate_protected_attributes",
}

NLPGUARD_CONSTS = {
}

IMPORT_MODULES = ['nlpguard', 'nlpguard.identifier.identifier_old', 'nlpguard.moderator.moderator']
IMPORT_CHECK = r"(?<![\w.])(?:nlpguard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NLPGUARD_HELP = [
    "# nlpguard - مكتبة nlpguard للغة APL",
]

_NLPGUARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nlpguard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NLPGUARD_CONSTS:
        return NLPGUARD_CONSTS[word]
    if word in NLPGUARD_FUNCS:
        return NLPGUARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NLPGUARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NLPGUARD_TOKEN.sub(_nlpguard_replace, text)
