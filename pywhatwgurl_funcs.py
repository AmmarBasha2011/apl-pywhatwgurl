"""مولّد تلقائياً — مكتبة pywhatwgurl لـ APL.

مكتبة pywhatwgurl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywhatwgurl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWHATWGURL_FUNCS = {
    "بيوهاتوجورل_بارسير_بارسير_حالة": "pywhatwgurl.parser.ParserState",
    "بيوهاتوجورل_ريكورد_URL_ريكورد": "pywhatwgurl.record.URLRecord",
    "بيوهاتوجورل_ريكورد_URL_ريكورد_افتراضي_بورت": "pywhatwgurl.record.URLRecord.default_port",
    "بيوهاتوجورل_ريكورد_URL_ريكورد_كانوت_هاف_وسيرنام_باسورد_بورت": "pywhatwgurl.record.URLRecord.cannot_have_username_password_port",
    "بيوهاتوجورل_ريكورد_URL_ريكورد_هل_سبيسيال": "pywhatwgurl.record.URLRecord.is_special",
    "بيوهاتوجورل_ريكورد_URL_ريكورد_يملك_وباكوي_مسار": "pywhatwgurl.record.URLRecord.has_opaque_path",
    "بيوهاتوجورل_ريكورد_URL_ريكورد_ينكلوديس_كريدينتيالس": "pywhatwgurl.record.URLRecord.includes_credentials",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل": "pywhatwgurl.search_params.URLSearchParamsImpl",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_ألحق": "pywhatwgurl.search_params.URLSearchParamsImpl.append",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_إلى_نص": "pywhatwgurl.search_params.URLSearchParamsImpl.to_string",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_احذف": "pywhatwgurl.search_params.URLSearchParamsImpl.delete",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_جلب": "pywhatwgurl.search_params.URLSearchParamsImpl.get",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_جلب_كل": "pywhatwgurl.search_params.URLSearchParamsImpl.get_all",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_رتّب": "pywhatwgurl.search_params.URLSearchParamsImpl.sort",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_ضبط": "pywhatwgurl.search_params.URLSearchParamsImpl.set",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_فور_يتش": "pywhatwgurl.search_params.URLSearchParamsImpl.for_each",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_يملك": "pywhatwgurl.search_params.URLSearchParamsImpl.has",
    "بيوهاتوجورل_سيرتش_بارامس_URL_سيرتش_بارامس_يمبل_ينتريس": "pywhatwgurl.search_params.URLSearchParamsImpl.entries",
    "بيوهاتوجورل_ورل_URL_يمبل": "pywhatwgurl.url.URLImpl",
    "بيوهاتوجورل_ورل_URL_يمبل_بارس": "pywhatwgurl.url.URLImpl.parse",
    "بيوهاتوجورل_ورل_URL_يمبل_كان_بارس": "pywhatwgurl.url.URLImpl.can_parse",
    "بيوهاتوجورل_يدنا_بروسيسور_دومين_إلى_اسي": "pywhatwgurl.idna_processor.domain_to_ascii",
    "بيوهاتوجورل_يدنا_بروسيسور_دومين_إلى_ونيكود": "pywhatwgurl.idna_processor.domain_to_unicode",
    "بيوهاتوجورل_ينتيرفاسيس_URL": "pywhatwgurl.interfaces.URL",
    "بيوهاتوجورل_ينتيرفاسيس_URL_إلى_جسون": "pywhatwgurl.interfaces.URL.to_json",
    "بيوهاتوجورل_ينتيرفاسيس_URL_إلى_نص": "pywhatwgurl.interfaces.URL.to_string",
    "بيوهاتوجورل_ينتيرفاسيس_URL_بارس": "pywhatwgurl.interfaces.URL.parse",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس": "pywhatwgurl.interfaces.URLSearchParams",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_ألحق": "pywhatwgurl.interfaces.URLSearchParams.append",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_إلى_نص": "pywhatwgurl.interfaces.URLSearchParams.to_string",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_احذف": "pywhatwgurl.interfaces.URLSearchParams.delete",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_جلب": "pywhatwgurl.interfaces.URLSearchParams.get",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_جلب_كل": "pywhatwgurl.interfaces.URLSearchParams.get_all",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_رتّب": "pywhatwgurl.interfaces.URLSearchParams.sort",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_ضبط": "pywhatwgurl.interfaces.URLSearchParams.set",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_عناصر": "pywhatwgurl.interfaces.URLSearchParams.items",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_فور_يتش": "pywhatwgurl.interfaces.URLSearchParams.for_each",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_قيم": "pywhatwgurl.interfaces.URLSearchParams.values",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_مفاتيح": "pywhatwgurl.interfaces.URLSearchParams.keys",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_يملك": "pywhatwgurl.interfaces.URLSearchParams.has",
    "بيوهاتوجورل_ينتيرفاسيس_URL_سيرتش_بارامس_ينتريس": "pywhatwgurl.interfaces.URLSearchParams.entries",
    "بيوهاتوجورل_ينتيرفاسيس_URL_كان_بارس": "pywhatwgurl.interfaces.URL.can_parse",
    "بيوهاتوجورل_ينكودينج_بيرسينت_ينكود_بعد_ينكودينج": "pywhatwgurl.encoding.percent_encode_after_encoding",
}

PYWHATWGURL_CONSTS = {
    "بيوهاتوجورل_بارسير_C0_كونترول_AND_SPACE": "pywhatwgurl.parser.C0_CONTROL_AND_SPACE",
    "بيوهاتوجورل_بارسير_بارسير_حالة_FILE": "pywhatwgurl.parser.ParserState.FILE",
    "بيوهاتوجورل_بارسير_بارسير_حالة_FILE_HOST": "pywhatwgurl.parser.ParserState.FILE_HOST",
    "بيوهاتوجورل_بارسير_بارسير_حالة_FILE_SLASH": "pywhatwgurl.parser.ParserState.FILE_SLASH",
    "بيوهاتوجورل_بارسير_بارسير_حالة_HOST": "pywhatwgurl.parser.ParserState.HOST",
    "بيوهاتوجورل_بارسير_بارسير_حالة_NO_ستشيم": "pywhatwgurl.parser.ParserState.NO_SCHEME",
    "بيوهاتوجورل_بارسير_بارسير_حالة_PATH": "pywhatwgurl.parser.ParserState.PATH",
    "بيوهاتوجورل_بارسير_بارسير_حالة_PATH_OR_اوثوريتي": "pywhatwgurl.parser.ParserState.PATH_OR_AUTHORITY",
    "بيوهاتوجورل_بارسير_بارسير_حالة_PATH_START": "pywhatwgurl.parser.ParserState.PATH_START",
    "بيوهاتوجورل_بارسير_بارسير_حالة_PORT": "pywhatwgurl.parser.ParserState.PORT",
    "بيوهاتوجورل_بارسير_بارسير_حالة_QUERY": "pywhatwgurl.parser.ParserState.QUERY",
    "بيوهاتوجورل_بارسير_بارسير_حالة_اوثوريتي": "pywhatwgurl.parser.ParserState.AUTHORITY",
    "بيوهاتوجورل_بارسير_بارسير_حالة_ريلاتيف": "pywhatwgurl.parser.ParserState.RELATIVE",
    "بيوهاتوجورل_بارسير_بارسير_حالة_ريلاتيف_SLASH": "pywhatwgurl.parser.ParserState.RELATIVE_SLASH",
    "بيوهاتوجورل_بارسير_بارسير_حالة_سبيسيال_اوثوريتي_سلاشيس": "pywhatwgurl.parser.ParserState.SPECIAL_AUTHORITY_SLASHES",
    "بيوهاتوجورل_بارسير_بارسير_حالة_سبيسيال_اوثوريتي_يجنور_سلاشيس": "pywhatwgurl.parser.ParserState.SPECIAL_AUTHORITY_IGNORE_SLASHES",
    "بيوهاتوجورل_بارسير_بارسير_حالة_سبيسيال_ريلاتيف_OR_اوثوريتي": "pywhatwgurl.parser.ParserState.SPECIAL_RELATIVE_OR_AUTHORITY",
    "بيوهاتوجورل_بارسير_بارسير_حالة_ستشيم": "pywhatwgurl.parser.ParserState.SCHEME",
    "بيوهاتوجورل_بارسير_بارسير_حالة_ستشيم_START": "pywhatwgurl.parser.ParserState.SCHEME_START",
    "بيوهاتوجورل_بارسير_بارسير_حالة_فراجمينت": "pywhatwgurl.parser.ParserState.FRAGMENT",
    "بيوهاتوجورل_بارسير_بارسير_حالة_هوستنام": "pywhatwgurl.parser.ParserState.HOSTNAME",
    "بيوهاتوجورل_بارسير_بارسير_حالة_وباكوي_PATH": "pywhatwgurl.parser.ParserState.OPAQUE_PATH",
    "بيوهاتوجورل_سيرتش_بارامس_TYPE_تشيكينج": "pywhatwgurl.search_params.TYPE_CHECKING",
    "بيوهاتوجورل_ينكودينج_C0_كونترول_AND_SPACE": "pywhatwgurl.encoding.C0_CONTROL_AND_SPACE",
}

IMPORT_MODULES = ['pywhatwgurl', 'pywhatwgurl.encoding', 'pywhatwgurl.idna_processor', 'pywhatwgurl.interfaces', 'pywhatwgurl.parser', 'pywhatwgurl.record', 'pywhatwgurl.search_params', 'pywhatwgurl.url']
IMPORT_CHECK = r"(?<![\w.])(?:pywhatwgurl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWHATWGURL_HELP = [
    "# pywhatwgurl - مكتبة pywhatwgurl للغة APL",
]

_PYWHATWGURL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywhatwgurl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWHATWGURL_CONSTS:
        return PYWHATWGURL_CONSTS[word]
    if word in PYWHATWGURL_FUNCS:
        return PYWHATWGURL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWHATWGURL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWHATWGURL_TOKEN.sub(_pywhatwgurl_replace, text)
