"""مولّد تلقائياً — مكتبة purl لـ APL.

مكتبة purl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية purl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURL_FUNCS = {
    "بورل_تيمبلات_تيمبلات": "purl.template.Template",
    "بورل_تيمبلات_تيمبلات_يكسباند": "purl.template.Template.expand",
    "بورل_تيمبلات_يكسباند": "purl.template.expand",
    "بورل_ورل_URL": "purl.url.URL",
    "بورل_ورل_URL_أضف_مسار_سيجمينت": "purl.url.URL.add_path_segment",
    "بورل_ورل_URL_ألحق_كويري_بارام": "purl.url.URL.append_query_param",
    "بورل_ورل_URL_احذف_كويري_بارام": "purl.url.URL.remove_query_param",
    "بورل_ورل_URL_اس_نص": "purl.url.URL.as_string",
    "بورل_ورل_URL_باسورد": "purl.url.URL.password",
    "بورل_ورل_URL_بورت": "purl.url.URL.port",
    "بورل_ورل_URL_دومين": "purl.url.URL.domain",
    "بورل_ورل_URL_ريلاتيف": "purl.url.URL.relative",
    "بورل_ورل_URL_ستشيم": "purl.url.URL.scheme",
    "بورل_ورل_URL_سوبدومين": "purl.url.URL.subdomain",
    "بورل_ورل_URL_سوبدومينس": "purl.url.URL.subdomains",
    "بورل_ورل_URL_فراجمينت": "purl.url.URL.fragment",
    "بورل_ورل_URL_فروم_نص": "purl.url.URL.from_string",
    "بورل_ورل_URL_كويري": "purl.url.URL.query",
    "بورل_ورل_URL_كويري_بارام": "purl.url.URL.query_param",
    "بورل_ورل_URL_كويري_بارامس": "purl.url.URL.query_params",
    "بورل_ورل_URL_مسار": "purl.url.URL.path",
    "بورل_ورل_URL_مسار_سيجمينت": "purl.url.URL.path_segment",
    "بورل_ورل_URL_مسار_سيجمينتس": "purl.url.URL.path_segments",
    "بورل_ورل_URL_نيتلوك": "purl.url.URL.netloc",
    "بورل_ورل_URL_هوست": "purl.url.URL.host",
    "بورل_ورل_URL_وسيرنام": "purl.url.URL.username",
    "بورل_ورل_URL_يملك_كويري_بارام": "purl.url.URL.has_query_param",
    "بورل_ورل_URL_يملك_كويري_بارامس": "purl.url.URL.has_query_params",
    "بورل_ورل_إلى_وتف_8": "purl.url.to_utf8",
    "بورل_ورل_إلى_ونيكود": "purl.url.to_unicode",
    "بورل_ورل_بارس": "purl.url.parse",
    "بورل_ورل_قاموس_إلى_ونيكود": "purl.url.dict_to_unicode",
    "بورل_ورل_ونيكود_كوت": "purl.url.unicode_quote",
    "بورل_ورل_ونيكود_كوت_مسار_سيجمينت": "purl.url.unicode_quote_path_segment",
    "بورل_ورل_ونيكود_ورلينكود": "purl.url.unicode_urlencode",
    "بورل_ورل_ونيكود_ونكوت": "purl.url.unicode_unquote",
}

PURL_CONSTS = {
}

IMPORT_MODULES = ['purl', 'purl.template', 'purl.url']
IMPORT_CHECK = r"(?<![\w.])(?:purl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURL_HELP = [
    "# purl - مكتبة purl للغة APL",
]

_PURL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _purl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURL_CONSTS:
        return PURL_CONSTS[word]
    if word in PURL_FUNCS:
        return PURL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURL_TOKEN.sub(_purl_replace, text)
