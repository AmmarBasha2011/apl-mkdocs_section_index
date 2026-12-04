"""مولّد تلقائياً — مكتبة mkdocs_section_index لـ APL.

مكتبة mkdocs_section_index للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_section_index، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_SECTION_INDEX_FUNCS = {
    "مكدوكس_سيكتيون_فهرس_بلوجين_سيكتيون_فهرس_بلوجين": "mkdocs_section_index.plugin.SectionIndexPlugin",
    "مكدوكس_سيكتيون_فهرس_بلوجين_سيكتيون_فهرس_بلوجين_عند_باج_كونتيكست": "mkdocs_section_index.plugin.SectionIndexPlugin.on_page_context",
    "مكدوكس_سيكتيون_فهرس_بلوجين_سيكتيون_فهرس_بلوجين_عند_بوست_بويلد": "mkdocs_section_index.plugin.SectionIndexPlugin.on_post_build",
    "مكدوكس_سيكتيون_فهرس_بلوجين_سيكتيون_فهرس_بلوجين_عند_ناف": "mkdocs_section_index.plugin.SectionIndexPlugin.on_nav",
    "مكدوكس_سيكتيون_فهرس_بلوجين_سيكتيون_فهرس_بلوجين_عند_ينف": "mkdocs_section_index.plugin.SectionIndexPlugin.on_env",
    "مكدوكس_سيكتيون_فهرس_ريوريتيس_تيمبلات_ريوريتينج_لودير": "mkdocs_section_index.rewrites.TemplateRewritingLoader",
    "مكدوكس_سيكتيون_فهرس_ريوريتيس_تيمبلات_ريوريتينج_لودير_جلب_ساورك": "mkdocs_section_index.rewrites.TemplateRewritingLoader.get_source",
    "مكدوكس_سيكتيون_فهرس_سيكتيون_باج": "mkdocs_section_index.SectionPage",
}

MKDOCS_SECTION_INDEX_CONSTS = {
    "مكدوكس_سيكتيون_فهرس_بلوجين_TYPE_تشيكينج": "mkdocs_section_index.plugin.TYPE_CHECKING",
}

IMPORT_MODULES = ['mkdocs_section_index', 'mkdocs_section_index.plugin', 'mkdocs_section_index.rewrites']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_section_index)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_SECTION_INDEX_HELP = [
    "# mkdocs_section_index - مكتبة mkdocs_section_index للغة APL",
]

_MKDOCS_SECTION_INDEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_section_index_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_SECTION_INDEX_CONSTS:
        return MKDOCS_SECTION_INDEX_CONSTS[word]
    if word in MKDOCS_SECTION_INDEX_FUNCS:
        return MKDOCS_SECTION_INDEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_SECTION_INDEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_SECTION_INDEX_TOKEN.sub(_mkdocs_section_index_replace, text)
