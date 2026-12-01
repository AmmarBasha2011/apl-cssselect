"""مولّد تلقائياً — مكتبة cssselect لـ APL.

محددات CSS.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cssselect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CSSSELECT_FUNCS = {
    "سي_اس_اس_بارسير_EOF_توكين": "cssselect.parser.EOFToken",
    "سي_اس_اس_بارسير_اتريب": "cssselect.parser.Attrib",
    "سي_اس_اس_بارسير_اتريب_سبيسيفيسيتي": "cssselect.parser.Attrib.specificity",
    "سي_اس_اس_بارسير_اتريب_كانونيكال": "cssselect.parser.Attrib.canonical",
    "سي_اس_اس_بارسير_اسي_لوير": "cssselect.parser.ascii_lower",
    "سي_اس_اس_بارسير_بارس": "cssselect.parser.parse",
    "سي_اس_اس_بارسير_بارس_اتريب": "cssselect.parser.parse_attrib",
    "سي_اس_اس_بارسير_بارس_ارجومينتس": "cssselect.parser.parse_arguments",
    "سي_اس_اس_بارسير_بارس_ريلاتيف_سيليكتور": "cssselect.parser.parse_relative_selector",
    "سي_اس_اس_بارسير_بارس_سيريس": "cssselect.parser.parse_series",
    "سي_اس_اس_بارسير_بارس_سيليكتور": "cssselect.parser.parse_selector",
    "سي_اس_اس_بارسير_بارس_سيليكتور_جمّع": "cssselect.parser.parse_selector_group",
    "سي_اس_اس_بارسير_بارس_سيمبل_سيليكتور": "cssselect.parser.parse_simple_selector",
    "سي_اس_اس_بارسير_بارس_سيمبل_سيليكتور_ارجومينتس": "cssselect.parser.parse_simple_selector_arguments",
    "سي_اس_اس_بارسير_بسيودو": "cssselect.parser.Pseudo",
    "سي_اس_اس_بارسير_بسيودو_سبيسيفيسيتي": "cssselect.parser.Pseudo.specificity",
    "سي_اس_اس_بارسير_بسيودو_كانونيكال": "cssselect.parser.Pseudo.canonical",
    "سي_اس_اس_بارسير_توكين": "cssselect.parser.Token",
    "سي_اس_اس_بارسير_توكين_تدفق": "cssselect.parser.TokenStream",
    "سي_اس_اس_بارسير_توكين_تدفق_اطّلع": "cssselect.parser.TokenStream.peek",
    "سي_اس_اس_بارسير_توكين_تدفق_التالي": "cssselect.parser.TokenStream.next",
    "سي_اس_اس_بارسير_توكين_تدفق_التالي_يدينت": "cssselect.parser.TokenStream.next_ident",
    "سي_اس_اس_بارسير_توكين_تدفق_التالي_يدينت_ور_ستار": "cssselect.parser.TokenStream.next_ident_or_star",
    "سي_اس_اس_بارسير_توكين_تدفق_سكيب_وهيتيسباك": "cssselect.parser.TokenStream.skip_whitespace",
    "سي_اس_اس_بارسير_توكين_كس": "cssselect.parser.Token.css",
    "سي_اس_اس_بارسير_توكين_ماكروس": "cssselect.parser.TokenMacros",
    "سي_اس_اس_بارسير_توكين_هل_ديليم": "cssselect.parser.Token.is_delim",
    "سي_اس_اس_بارسير_توكينيز": "cssselect.parser.tokenize",
    "سي_اس_اس_بارسير_ريلاتيون": "cssselect.parser.Relation",
    "سي_اس_اس_بارسير_ريلاتيون_سبيسيفيسيتي": "cssselect.parser.Relation.specificity",
    "سي_اس_اس_بارسير_ريلاتيون_كانونيكال": "cssselect.parser.Relation.canonical",
    "سي_اس_اس_بارسير_سبيسيفيسيتي_ادجوستمينت": "cssselect.parser.SpecificityAdjustment",
    "سي_اس_اس_بارسير_سبيسيفيسيتي_ادجوستمينت_سبيسيفيسيتي": "cssselect.parser.SpecificityAdjustment.specificity",
    "سي_اس_اس_بارسير_سبيسيفيسيتي_ادجوستمينت_كانونيكال": "cssselect.parser.SpecificityAdjustment.canonical",
    "سي_اس_اس_بارسير_سيليكتور": "cssselect.parser.Selector",
    "سي_اس_اس_بارسير_سيليكتور_خطأ": "cssselect.parser.SelectorError",
    "سي_اس_اس_بارسير_سيليكتور_سبيسيفيسيتي": "cssselect.parser.Selector.specificity",
    "سي_اس_اس_بارسير_سيليكتور_سينتاكس_خطأ": "cssselect.parser.SelectorSyntaxError",
    "سي_اس_اس_بارسير_سيليكتور_كانونيكال": "cssselect.parser.Selector.canonical",
    "سي_اس_اس_بارسير_طابق_فونك": "cssselect.parser.MatchFunc",
    "سي_اس_اس_بارسير_فونكتيون": "cssselect.parser.Function",
    "سي_اس_اس_بارسير_فونكتيون_ارجومينت_أنواع": "cssselect.parser.Function.argument_types",
    "سي_اس_اس_بارسير_فونكتيون_سبيسيفيسيتي": "cssselect.parser.Function.specificity",
    "سي_اس_اس_بارسير_فونكتيون_كانونيكال": "cssselect.parser.Function.canonical",
    "سي_اس_اس_بارسير_فونكتيونال_بسيودو_يليمينت": "cssselect.parser.FunctionalPseudoElement",
    "سي_اس_اس_بارسير_فونكتيونال_بسيودو_يليمينت_ارجومينت_أنواع": "cssselect.parser.FunctionalPseudoElement.argument_types",
    "سي_اس_اس_بارسير_فونكتيونال_بسيودو_يليمينت_كانونيكال": "cssselect.parser.FunctionalPseudoElement.canonical",
    "سي_اس_اس_بارسير_كلاس": "cssselect.parser.Class",
    "سي_اس_اس_بارسير_كلاس_سبيسيفيسيتي": "cssselect.parser.Class.specificity",
    "سي_اس_اس_بارسير_كلاس_كانونيكال": "cssselect.parser.Class.canonical",
    "سي_اس_اس_بارسير_كومبينيد_سيليكتور": "cssselect.parser.CombinedSelector",
    "سي_اس_اس_بارسير_كومبينيد_سيليكتور_سبيسيفيسيتي": "cssselect.parser.CombinedSelector.specificity",
    "سي_اس_اس_بارسير_كومبينيد_سيليكتور_كانونيكال": "cssselect.parser.CombinedSelector.canonical",
    "سي_اس_اس_بارسير_ماتشينج": "cssselect.parser.Matching",
    "سي_اس_اس_بارسير_ماتشينج_سبيسيفيسيتي": "cssselect.parser.Matching.specificity",
    "سي_اس_اس_بارسير_ماتشينج_كانونيكال": "cssselect.parser.Matching.canonical",
    "سي_اس_اس_بارسير_نيجاتيون": "cssselect.parser.Negation",
    "سي_اس_اس_بارسير_نيجاتيون_سبيسيفيسيتي": "cssselect.parser.Negation.specificity",
    "سي_اس_اس_بارسير_نيجاتيون_كانونيكال": "cssselect.parser.Negation.canonical",
    "سي_اس_اس_بارسير_هاش": "cssselect.parser.Hash",
    "سي_اس_اس_بارسير_هاش_سبيسيفيسيتي": "cssselect.parser.Hash.specificity",
    "سي_اس_اس_بارسير_هاش_كانونيكال": "cssselect.parser.Hash.canonical",
    "سي_اس_اس_بارسير_ونيسكاب_يدينت": "cssselect.parser.unescape_ident",
    "سي_اس_اس_بارسير_يليمينت": "cssselect.parser.Element",
    "سي_اس_اس_بارسير_يليمينت_سبيسيفيسيتي": "cssselect.parser.Element.specificity",
    "سي_اس_اس_بارسير_يليمينت_كانونيكال": "cssselect.parser.Element.canonical",
    "سي_اس_اس_كسباث_HTML_ترانسلاتور": "cssselect.xpath.HTMLTranslator",
    "سي_اس_اس_كسباث_HTML_ترانسلاتور_كسباث_تشيكيد_بسيودو": "cssselect.xpath.HTMLTranslator.xpath_checked_pseudo",
    "سي_اس_اس_كسباث_HTML_ترانسلاتور_كسباث_ديسابليد_بسيودو": "cssselect.xpath.HTMLTranslator.xpath_disabled_pseudo",
    "سي_اس_اس_كسباث_HTML_ترانسلاتور_كسباث_لانج_فونكتيون": "cssselect.xpath.HTMLTranslator.xpath_lang_function",
    "سي_اس_اس_كسباث_HTML_ترانسلاتور_كسباث_لينك_بسيودو": "cssselect.xpath.HTMLTranslator.xpath_link_pseudo",
    "سي_اس_اس_كسباث_HTML_ترانسلاتور_كسباث_ينابليد_بسيودو": "cssselect.xpath.HTMLTranslator.xpath_enabled_pseudo",
    "سي_اس_اس_كسباث_X_مسار_يكسبر": "cssselect.xpath.XPathExpr",
    "سي_اس_اس_كسباث_X_مسار_يكسبر_أضف_اسم_تيست": "cssselect.xpath.XPathExpr.add_name_test",
    "سي_اس_اس_كسباث_X_مسار_يكسبر_أضف_ستار_بريفيكس": "cssselect.xpath.XPathExpr.add_star_prefix",
    "سي_اس_اس_كسباث_X_مسار_يكسبر_أضف_شرط": "cssselect.xpath.XPathExpr.add_condition",
    "سي_اس_اس_كسباث_X_مسار_يكسبر_اربط": "cssselect.xpath.XPathExpr.join",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور": "cssselect.xpath.GenericTranslator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_بسيودو_أبداً_مطابقات": "cssselect.xpath.GenericTranslator.pseudo_never_matches",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_سيليكتور_إلى_كسباث": "cssselect.xpath.GenericTranslator.selector_to_xpath",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كس_إلى_كسباث": "cssselect.xpath.GenericTranslator.css_to_xpath",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث": "cssselect.xpath.GenericTranslator.xpath",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_آخر_تشيلد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_last_child_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_آخر_من_نوع_بسيودو": "cssselect.xpath.GenericTranslator.xpath_last_of_type_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_أول_تشيلد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_first_child_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_أول_من_نوع_بسيودو": "cssselect.xpath.GenericTranslator.xpath_first_of_type_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب": "cssselect.xpath.GenericTranslator.xpath_attrib",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_بريفيكسماتش": "cssselect.xpath.GenericTranslator.xpath_attrib_prefixmatch",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_داشماتش": "cssselect.xpath.GenericTranslator.xpath_attrib_dashmatch",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_ديفيرينت": "cssselect.xpath.GenericTranslator.xpath_attrib_different",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_سوبسترينجماتش": "cssselect.xpath.GenericTranslator.xpath_attrib_substringmatch",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_سوفيكسماتش": "cssselect.xpath.GenericTranslator.xpath_attrib_suffixmatch",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_يكسيستس": "cssselect.xpath.GenericTranslator.xpath_attrib_exists",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_يكوالس": "cssselect.xpath.GenericTranslator.xpath_attrib_equals",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اتريب_ينكلوديس": "cssselect.xpath.GenericTranslator.xpath_attrib_includes",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_اكتيف_بسيودو": "cssselect.xpath.GenericTranslator.xpath_active_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_الترتيب_آخر_تشيلد_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_nth_last_child_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_الترتيب_آخر_من_نوع_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_nth_last_of_type_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_الترتيب_تشيلد_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_nth_child_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_الترتيب_من_نوع_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_nth_of_type_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_بسيودو": "cssselect.xpath.GenericTranslator.xpath_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_بسيودو_يليمينت": "cssselect.xpath.GenericTranslator.xpath_pseudo_element",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_تارجيت_بسيودو": "cssselect.xpath.GenericTranslator.xpath_target_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_تشيكيد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_checked_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_تشيلد_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_child_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ديريكت_ادجاسينت_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_direct_adjacent_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ديسابليد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_disabled_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ديسيندانت_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_descendant_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_روت_بسيودو": "cssselect.xpath.GenericTranslator.xpath_root_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ريلاتيون": "cssselect.xpath.GenericTranslator.xpath_relation",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ريلاتيون_تشيلد_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_relation_child_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ريلاتيون_ديريكت_ادجاسينت_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_relation_direct_adjacent_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ريلاتيون_ديسيندانت_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_relation_descendant_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ريلاتيون_ينديريكت_ادجاسينت_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_relation_indirect_adjacent_combinator",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_سبيسيفيسيتيادجوستمينت": "cssselect.xpath.GenericTranslator.xpath_specificityadjustment",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_سكوب_بسيودو": "cssselect.xpath.GenericTranslator.xpath_scope_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_فقط_تشيلد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_only_child_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_فقط_من_نوع_بسيودو": "cssselect.xpath.GenericTranslator.xpath_only_of_type_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_فوكوس_بسيودو": "cssselect.xpath.GenericTranslator.xpath_focus_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_فيسيتيد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_visited_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_كلاس": "cssselect.xpath.GenericTranslator.xpath_class",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_كومبينيدسيليكتور": "cssselect.xpath.GenericTranslator.xpath_combinedselector",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_لانج_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_lang_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ليتيرال": "cssselect.xpath.GenericTranslator.xpath_literal",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_لينك_بسيودو": "cssselect.xpath.GenericTranslator.xpath_link_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ماتشينج": "cssselect.xpath.GenericTranslator.xpath_matching",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_نيجاتيون": "cssselect.xpath.GenericTranslator.xpath_negation",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_هاش": "cssselect.xpath.GenericTranslator.xpath_hash",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_هوفير_بسيودو": "cssselect.xpath.GenericTranslator.xpath_hover_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_يحتوي_فونكتيون": "cssselect.xpath.GenericTranslator.xpath_contains_function",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_يليمينت": "cssselect.xpath.GenericTranslator.xpath_element",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_يمبتي_بسيودو": "cssselect.xpath.GenericTranslator.xpath_empty_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ينابليد_بسيودو": "cssselect.xpath.GenericTranslator.xpath_enabled_pseudo",
    "سي_اس_اس_كسباث_جينيريك_ترانسلاتور_كسباث_ينديريكت_ادجاسينت_كومبيناتور": "cssselect.xpath.GenericTranslator.xpath_indirect_adjacent_combinator",
    "سي_اس_اس_كسباث_يكسبريسيون_خطأ": "cssselect.xpath.ExpressionError",
}

CSSSELECT_CONSTS = {
    "سي_اس_اس_بارسير_TYPE_تشيكينج": "cssselect.parser.TYPE_CHECKING",
    "سي_اس_اس_فيرسيون": "cssselect.VERSION",
    "سي_اس_اس_كسباث_TYPE_تشيكينج": "cssselect.xpath.TYPE_CHECKING",
}

IMPORT_MODULES = ['cssselect', 'cssselect.parser', 'cssselect.xpath']
IMPORT_CHECK = r"(?<![\w.])(?:cssselect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CSSSELECT_HELP = [
    "# cssselect - محددات CSS",
]

_CSSSELECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cssselect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CSSSELECT_CONSTS:
        return CSSSELECT_CONSTS[word]
    if word in CSSSELECT_FUNCS:
        return CSSSELECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CSSSELECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CSSSELECT_TOKEN.sub(_cssselect_replace, text)
