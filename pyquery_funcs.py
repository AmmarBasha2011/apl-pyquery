"""مولّد تلقائياً — مكتبة pyquery لـ APL.

استعلامات HTML بأسلوب jQuery.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyquery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYQUERY_FUNCS = {
    "باي_كويري_بيكويري_بويلد_كاميل_كاس_الياسيس": "pyquery.pyquery.build_camel_case_aliases",
    "باي_كويري_بيكويري_بي_كويري": "pyquery.pyquery.PyQuery",
    "باي_كويري_بيكويري_بي_كويري_أدرج_بعد": "pyquery.pyquery.PyQuery.insertAfter",
    "باي_كويري_بيكويري_بي_كويري_أدرج_قبل": "pyquery.pyquery.PyQuery.insertBefore",
    "باي_كويري_بيكويري_بي_كويري_أضف_كلاس": "pyquery.pyquery.PyQuery.addClass",
    "باي_كويري_بيكويري_بي_كويري_ألحق": "pyquery.pyquery.PyQuery.append",
    "باي_كويري_بيكويري_بي_كويري_ألحق_إلى": "pyquery.pyquery.PyQuery.appendTo",
    "باي_كويري_بيكويري_بي_كويري_احذف": "pyquery.pyquery.PyQuery.remove",
    "باي_كويري_بيكويري_بي_كويري_احذف_اتر": "pyquery.pyquery.PyQuery.removeAttr",
    "باي_كويري_بيكويري_بي_كويري_احذف_كلاس": "pyquery.pyquery.PyQuery.removeClass",
    "باي_كويري_بيكويري_بي_كويري_احذف_ناميسباسيس": "pyquery.pyquery.PyQuery.remove_namespaces",
    "باي_كويري_بيكويري_بي_كويري_التالي": "pyquery.pyquery.PyQuery.next",
    "باي_كويري_بيكويري_بي_كويري_التالي_كل": "pyquery.pyquery.PyQuery.nextAll",
    "باي_كويري_بيكويري_بي_كويري_التالي_ونتيل": "pyquery.pyquery.PyQuery.nextUntil",
    "باي_كويري_بيكويري_بي_كويري_اوتير_هتمل": "pyquery.pyquery.PyQuery.outerHtml",
    "باي_كويري_بيكويري_بي_كويري_بارينت": "pyquery.pyquery.PyQuery.parent",
    "باي_كويري_بيكويري_بي_كويري_بارينتس": "pyquery.pyquery.PyQuery.parents",
    "باي_كويري_بيكويري_بي_كويري_بريبيند": "pyquery.pyquery.PyQuery.prepend",
    "باي_كويري_بيكويري_بي_كويري_بريبيند_إلى": "pyquery.pyquery.PyQuery.prependTo",
    "باي_كويري_بيكويري_بي_كويري_بريف": "pyquery.pyquery.PyQuery.prev",
    "باي_كويري_بيكويري_بي_كويري_بريف_كل": "pyquery.pyquery.PyQuery.prevAll",
    "باي_كويري_بيكويري_بي_كويري_بعد": "pyquery.pyquery.PyQuery.after",
    "باي_كويري_بيكويري_بي_كويري_تشيلدرين": "pyquery.pyquery.PyQuery.children",
    "باي_كويري_بيكويري_بي_كويري_توجل_كلاس": "pyquery.pyquery.PyQuery.toggleClass",
    "باي_كويري_بيكويري_بي_كويري_جد": "pyquery.pyquery.PyQuery.find",
    "باي_كويري_بيكويري_بي_كويري_حجم": "pyquery.pyquery.PyQuery.size",
    "باي_كويري_بيكويري_بي_كويري_ريبلاك_كل": "pyquery.pyquery.PyQuery.replaceAll",
    "باي_كويري_بيكويري_بي_كويري_ريبلاك_ويث": "pyquery.pyquery.PyQuery.replaceWith",
    "باي_كويري_بيكويري_بي_كويري_سيبلينجس": "pyquery.pyquery.PyQuery.siblings",
    "باي_كويري_بيكويري_بي_كويري_سيرياليز": "pyquery.pyquery.PyQuery.serialize",
    "باي_كويري_بيكويري_بي_كويري_سيرياليز_أزواج": "pyquery.pyquery.PyQuery.serializePairs",
    "باي_كويري_بيكويري_بي_كويري_سيرياليز_اري": "pyquery.pyquery.PyQuery.serializeArray",
    "باي_كويري_بيكويري_بي_كويري_سيرياليز_قاموس": "pyquery.pyquery.PyQuery.serializeDict",
    "باي_كويري_بيكويري_بي_كويري_شو": "pyquery.pyquery.PyQuery.show",
    "باي_كويري_بيكويري_بي_كويري_صفّي": "pyquery.pyquery.PyQuery.filter",
    "باي_كويري_بيكويري_بي_كويري_طبّق": "pyquery.pyquery.PyQuery.map",
    "باي_كويري_بيكويري_بي_كويري_عناصر": "pyquery.pyquery.PyQuery.items",
    "باي_كويري_بيكويري_بي_كويري_فال": "pyquery.pyquery.PyQuery.val",
    "باي_كويري_بيكويري_بي_كويري_قبل": "pyquery.pyquery.PyQuery.before",
    "باي_كويري_بيكويري_بي_كويري_كسهتمل_إلى_هتمل": "pyquery.pyquery.PyQuery.xhtml_to_html",
    "باي_كويري_بيكويري_بي_كويري_كلوسيست": "pyquery.pyquery.PyQuery.closest",
    "باي_كويري_بيكويري_بي_كويري_كلون": "pyquery.pyquery.PyQuery.clone",
    "باي_كويري_بيكويري_بي_كويري_كونتينتس": "pyquery.pyquery.PyQuery.contents",
    "باي_كويري_بيكويري_بي_كويري_ماك_لينكس_ابسولوت": "pyquery.pyquery.PyQuery.make_links_absolute",
    "باي_كويري_بيكويري_بي_كويري_مدّد": "pyquery.pyquery.PyQuery.extend",
    "باي_كويري_بيكويري_بي_كويري_نص": "pyquery.pyquery.PyQuery.text",
    "باي_كويري_بيكويري_بي_كويري_نهاية": "pyquery.pyquery.PyQuery.end",
    "باي_كويري_بيكويري_بي_كويري_نوت": "pyquery.pyquery.PyQuery.not_",
    "باي_كويري_بيكويري_بي_كويري_هتمل": "pyquery.pyquery.PyQuery.html",
    "باي_كويري_بيكويري_بي_كويري_هيد": "pyquery.pyquery.PyQuery.hide",
    "باي_كويري_بيكويري_بي_كويري_هيغت": "pyquery.pyquery.PyQuery.height",
    "باي_كويري_بيكويري_بي_كويري_وراب": "pyquery.pyquery.PyQuery.wrap",
    "باي_كويري_بيكويري_بي_كويري_وراب_كل": "pyquery.pyquery.PyQuery.wrapAll",
    "باي_كويري_بيكويري_بي_كويري_ويدث": "pyquery.pyquery.PyQuery.width",
    "باي_كويري_بيكويري_بي_كويري_يتش": "pyquery.pyquery.PyQuery.each",
    "باي_كويري_بيكويري_بي_كويري_يس": "pyquery.pyquery.PyQuery.is_",
    "باي_كويري_بيكويري_بي_كويري_يق": "pyquery.pyquery.PyQuery.eq",
    "باي_كويري_بيكويري_بي_كويري_يمبتي": "pyquery.pyquery.PyQuery.empty",
    "باي_كويري_بيكويري_بي_كويري_يملك_كلاس": "pyquery.pyquery.PyQuery.hasClass",
    "باي_كويري_بيكويري_جيتارجسبيك": "pyquery.pyquery.getargspec",
    "باي_كويري_بيكويري_رد_نداء": "pyquery.pyquery.callback",
    "باي_كويري_بيكويري_فرومسترينج": "pyquery.pyquery.fromstring",
    "باي_كويري_بيكويري_فليكسيبل_يليمينت": "pyquery.pyquery.FlexibleElement",
    "باي_كويري_بيكويري_ورديريد_قاموس": "pyquery.pyquery.OrderedDict",
    "باي_كويري_بيكويري_ويث_كاميل_كاس_الياس": "pyquery.pyquery.with_camel_case_alias",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور": "pyquery.cssselectpatch.JQueryTranslator",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_آخر_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_last_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_أول_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_first_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_بارينت_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_parent_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_باسورد_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_password_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_بوتون_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_button_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_تشيكبوكس_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_checkbox_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_تشيكيد_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_checked_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_جت_فونكتيون": "pyquery.cssselectpatch.JQueryTranslator.xpath_gt_function",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_ديسابليد_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_disabled_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_راديو_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_radio_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_ريسيت_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_reset_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_سوبميت_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_submit_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_سيليكتيد_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_selected_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_لت_فونكتيون": "pyquery.cssselectpatch.JQueryTranslator.xpath_lt_function",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_ملف_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_file_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_نص_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_text_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_هيدير_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_header_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_هيدين_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_hidden_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_ود_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_odd_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_يحتوي_فونكتيون": "pyquery.cssselectpatch.JQueryTranslator.xpath_contains_function",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_يفين_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_even_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_يق_فونكتيون": "pyquery.cssselectpatch.JQueryTranslator.xpath_eq_function",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_يماج_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_image_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_يمبتي_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_empty_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_يملك_فونكتيون": "pyquery.cssselectpatch.JQueryTranslator.xpath_has_function",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_ينابليد_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_enabled_pseudo",
    "باي_كويري_كسيليكتباتش_J_كويري_ترانسلاتور_كسباث_ينبوت_بسيودو": "pyquery.cssselectpatch.JQueryTranslator.xpath_input_pseudo",
    "باي_كويري_كسيليكتباتش_X_مسار_يكسبر": "pyquery.cssselectpatch.XPathExpr",
    "باي_كويري_كسيليكتباتش_X_مسار_يكسبر_أضف_بوست_شرط": "pyquery.cssselectpatch.XPathExpr.add_post_condition",
    "باي_كويري_كسيليكتباتش_X_مسار_يكسبر_اربط": "pyquery.cssselectpatch.XPathExpr.join",
    "باي_كويري_نص_سكواش_هتمل_وهيتيسباك": "pyquery.text.squash_html_whitespace",
    "باي_كويري_نص_يكستراكت_نص": "pyquery.text.extract_text",
    "باي_كويري_نص_يكستراكت_نص_اري": "pyquery.text.extract_text_array",
    "باي_كويري_وبينيرس_ورل_وبينير": "pyquery.openers.url_opener",
}

PYQUERY_CONSTS = {
    "باي_كويري_وبينيرس_HAS_ريكويست": "pyquery.openers.HAS_REQUEST",
    "باي_كويري_وبينيرس_افتراضي_مهلة": "pyquery.openers.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['pyquery', 'pyquery.cssselectpatch', 'pyquery.openers', 'pyquery.pyquery', 'pyquery.text']
IMPORT_CHECK = r"(?<![\w.])(?:pyquery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYQUERY_HELP = [
    "# pyquery - استعلامات HTML بأسلوب jQuery",
]

_PYQUERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyquery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYQUERY_CONSTS:
        return PYQUERY_CONSTS[word]
    if word in PYQUERY_FUNCS:
        return PYQUERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYQUERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYQUERY_TOKEN.sub(_pyquery_replace, text)
