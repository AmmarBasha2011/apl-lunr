"""مولّد تلقائياً — مكتبة lunr لـ APL.

مكتبة lunr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lunr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUNR_FUNCS = {
    "لونر_إيقاف_كلمة_صفّي_جينيرات_إيقاف_كلمة_صفّي": "lunr.stop_word_filter.generate_stop_word_filter",
    "لونر_بويلدير_بويلدير": "lunr.builder.Builder",
    "لونر_بويلدير_بويلدير_أضف": "lunr.builder.Builder.add",
    "لونر_بويلدير_بويلدير_ب": "lunr.builder.Builder.b",
    "لونر_بويلدير_بويلدير_بويلد": "lunr.builder.Builder.build",
    "لونر_بويلدير_بويلدير_ريف": "lunr.builder.Builder.ref",
    "لونر_بويلدير_بويلدير_فيلد": "lunr.builder.Builder.field",
    "لونر_بويلدير_بويلدير_ك_1": "lunr.builder.Builder.k1",
    "لونر_بويلدير_بويلدير_وس": "lunr.builder.Builder.use",
    "لونر_بويلدير_فيلد": "lunr.builder.Field",
    "لونر_بيبيلين_بيبيلين": "lunr.pipeline.Pipeline",
    "لونر_بيبيلين_بيبيلين_أضف": "lunr.pipeline.Pipeline.add",
    "لونر_بيبيلين_بيبيلين_احذف": "lunr.pipeline.Pipeline.remove",
    "لونر_بيبيلين_بيبيلين_بعد": "lunr.pipeline.Pipeline.after",
    "لونر_بيبيلين_بيبيلين_حمّل": "lunr.pipeline.Pipeline.load",
    "لونر_بيبيلين_بيبيلين_ريجيستير_فونكتيون": "lunr.pipeline.Pipeline.register_function",
    "لونر_بيبيلين_بيبيلين_ريسيت": "lunr.pipeline.Pipeline.reset",
    "لونر_بيبيلين_بيبيلين_سكيب": "lunr.pipeline.Pipeline.skip",
    "لونر_بيبيلين_بيبيلين_سيرياليز": "lunr.pipeline.Pipeline.serialize",
    "لونر_بيبيلين_بيبيلين_شغّل": "lunr.pipeline.Pipeline.run",
    "لونر_بيبيلين_بيبيلين_شغّل_نص": "lunr.pipeline.Pipeline.run_string",
    "لونر_بيبيلين_بيبيلين_قبل": "lunr.pipeline.Pipeline.before",
    "لونر_بيبيلين_بيبيلين_وارن_يف_فونكتيون_نوت_ريجيستيريد": "lunr.pipeline.Pipeline.warn_if_function_not_registered",
    "لونر_تريمير_تريمير": "lunr.trimmer.trimmer",
    "لونر_توكين_توكين": "lunr.token.Token",
    "لونر_توكين_توكين_حدّث": "lunr.token.Token.update",
    "لونر_توكين_توكين_كلون": "lunr.token.Token.clone",
    "لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير": "lunr.token_set_builder.TokenSetBuilder",
    "لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير_أدرج": "lunr.token_set_builder.TokenSetBuilder.insert",
    "لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير_فينيش": "lunr.token_set_builder.TokenSetBuilder.finish",
    "لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير_مينيميز": "lunr.token_set_builder.TokenSetBuilder.minimize",
    "لونر_توكين_ضبط_توكين_ضبط": "lunr.token_set.TokenSet",
    "لونر_توكين_ضبط_توكين_ضبط_إلى_قائمة": "lunr.token_set.TokenSet.to_list",
    "لونر_توكين_ضبط_توكين_ضبط_فروم_فوزي_نص": "lunr.token_set.TokenSet.from_fuzzy_string",
    "لونر_توكين_ضبط_توكين_ضبط_فروم_قائمة": "lunr.token_set.TokenSet.from_list",
    "لونر_توكين_ضبط_توكين_ضبط_فروم_كلاوس": "lunr.token_set.TokenSet.from_clause",
    "لونر_توكين_ضبط_توكين_ضبط_فروم_نص": "lunr.token_set.TokenSet.from_string",
    "لونر_توكين_ضبط_توكين_ضبط_ينتيرسيكت": "lunr.token_set.TokenSet.intersect",
    "لونر_توكينيزير_افتراضي_سيباراتور": "lunr.tokenizer.default_separator",
    "لونر_توكينيزير_توكينيزير": "lunr.tokenizer.Tokenizer",
    "لونر_ستيمير_بورتير_ستيمير": "lunr.stemmer.PorterStemmer",
    "لونر_ستيمير_بورتير_ستيمير_ستيم": "lunr.stemmer.PorterStemmer.stem",
    "لونر_ستيمير_ستيم": "lunr.stemmer.stem",
    "لونر_ستيمير_ستيمير": "lunr.stemmer.stemmer",
    "لونر_طابق_بيانات_طابق_بيانات": "lunr.match_data.MatchData",
    "لونر_طابق_بيانات_طابق_بيانات_أضف": "lunr.match_data.MatchData.add",
    "لونر_طابق_بيانات_طابق_بيانات_كومبين": "lunr.match_data.MatchData.combine",
    "لونر_فهرس_فهرس": "lunr.index.Index",
    "لونر_فهرس_فهرس_إنشاء_كويري": "lunr.index.Index.create_query",
    "لونر_فهرس_فهرس_حمّل": "lunr.index.Index.load",
    "لونر_فهرس_فهرس_سيرتش": "lunr.index.Index.search",
    "لونر_فهرس_فهرس_سيرياليز": "lunr.index.Index.serialize",
    "لونر_فهرس_فهرس_كويري": "lunr.index.Index.query",
    "لونر_فيكتور_فيكتور": "lunr.vector.Vector",
    "لونر_فيكتور_فيكتور_أدرج": "lunr.vector.Vector.insert",
    "لونر_فيكتور_فيكتور_إلى_قائمة": "lunr.vector.Vector.to_list",
    "لونر_فيكتور_فيكتور_بوسيتيون_فور_فهرس": "lunr.vector.Vector.position_for_index",
    "لونر_فيكتور_فيكتور_دوت": "lunr.vector.Vector.dot",
    "لونر_فيكتور_فيكتور_سيرياليز": "lunr.vector.Vector.serialize",
    "لونر_فيكتور_فيكتور_سيميلاريتي": "lunr.vector.Vector.similarity",
    "لونر_فيكتور_فيكتور_وبسيرت": "lunr.vector.Vector.upsert",
    "لونر_فيلد_ريف_فيلد_ريف": "lunr.field_ref.FieldRef",
    "لونر_فيلد_ريف_فيلد_ريف_فروم_نص": "lunr.field_ref.FieldRef.from_string",
    "لونر_كويري_بارسير_كويري_بارسير": "lunr.query_parser.QueryParser",
    "لونر_كويري_بارسير_كويري_بارسير_استهلك_ليكسيم": "lunr.query_parser.QueryParser.consume_lexeme",
    "لونر_كويري_بارسير_كويري_بارسير_اطّلع_ليكسيم": "lunr.query_parser.QueryParser.peek_lexeme",
    "لونر_كويري_بارسير_كويري_بارسير_التالي_كلاوس": "lunr.query_parser.QueryParser.next_clause",
    "لونر_كويري_بارسير_كويري_بارسير_بارس": "lunr.query_parser.QueryParser.parse",
    "لونر_كويري_بارسير_كويري_بارسير_بارس_بريسينك": "lunr.query_parser.QueryParser.parse_presence",
    "لونر_كويري_بارسير_كويري_بارسير_بارس_بوست": "lunr.query_parser.QueryParser.parse_boost",
    "لونر_كويري_بارسير_كويري_بارسير_بارس_تيرم": "lunr.query_parser.QueryParser.parse_term",
    "لونر_كويري_بارسير_كويري_بارسير_بارس_فيلد": "lunr.query_parser.QueryParser.parse_field",
    "لونر_كويري_بارسير_كويري_بارسير_بارس_كلاوس": "lunr.query_parser.QueryParser.parse_clause",
    "لونر_كويري_بارسير_كويري_بارسير_بارس_يديت_ديستانك": "lunr.query_parser.QueryParser.parse_edit_distance",
    "لونر_كويري_كلاوس": "lunr.query.Clause",
    "لونر_كويري_كويري": "lunr.query.Query",
    "لونر_كويري_كويري_بريسينك": "lunr.query.QueryPresence",
    "لونر_كويري_كويري_تيرم": "lunr.query.Query.term",
    "لونر_كويري_كويري_كلاوس": "lunr.query.Query.clause",
    "لونر_كويري_كويري_هل_نيجاتيد": "lunr.query.Query.is_negated",
    "لونر_كويري_ليكسير_كويري_ليكسير": "lunr.query_lexer.QueryLexer",
    "لونر_كويري_ليكسير_كويري_ليكسير_اكسيبت_ديجيت_شغّل": "lunr.query_lexer.QueryLexer.accept_digit_run",
    "لونر_كويري_ليكسير_كويري_ليكسير_التالي": "lunr.query_lexer.QueryLexer.next",
    "لونر_كويري_ليكسير_كويري_ليكسير_باكوب": "lunr.query_lexer.QueryLexer.backup",
    "لونر_كويري_ليكسير_كويري_ليكسير_شريحة_نص": "lunr.query_lexer.QueryLexer.slice_string",
    "لونر_كويري_ليكسير_كويري_ليكسير_شغّل": "lunr.query_lexer.QueryLexer.run",
    "لونر_كويري_ليكسير_كويري_ليكسير_ليكس_EOS": "lunr.query_lexer.QueryLexer.lex_EOS",
    "لونر_كويري_ليكسير_كويري_ليكسير_ليكس_بوست": "lunr.query_lexer.QueryLexer.lex_boost",
    "لونر_كويري_ليكسير_كويري_ليكسير_ليكس_تيرم": "lunr.query_lexer.QueryLexer.lex_term",
    "لونر_كويري_ليكسير_كويري_ليكسير_ليكس_فيلد": "lunr.query_lexer.QueryLexer.lex_field",
    "لونر_كويري_ليكسير_كويري_ليكسير_ليكس_نص": "lunr.query_lexer.QueryLexer.lex_text",
    "لونر_كويري_ليكسير_كويري_ليكسير_ليكس_يديت_ديستانك": "lunr.query_lexer.QueryLexer.lex_edit_distance",
    "لونر_كويري_ليكسير_كويري_ليكسير_يجنور": "lunr.query_lexer.QueryLexer.ignore",
    "لونر_كويري_ليكسير_كويري_ليكسير_يسكاب_تشاراكتير": "lunr.query_lexer.QueryLexer.escape_character",
    "لونر_كويري_ليكسير_كويري_ليكسير_يميت": "lunr.query_lexer.QueryLexer.emit",
    "لونر_لانجواجيس_تريمير_جينيرات_تريمير": "lunr.languages.trimmer.generate_trimmer",
    "لونر_لانجواجيس_جلب_نلتك_بويلدير": "lunr.languages.get_nltk_builder",
    "لونر_لانجواجيس_ريجيستير_لانجواجيس": "lunr.languages.register_languages",
    "لونر_لانجواجيس_ستيمير_جلب_لانجواج_ستيمير": "lunr.languages.stemmer.get_language_stemmer",
    "لونر_لانجواجيس_ستيمير_نلتك_ستيمير": "lunr.languages.stemmer.nltk_stemmer",
    "لونر_وتيلس_اس_نص": "lunr.utils.as_string",
    "لونر_وتيلس_كومبليت_ضبط": "lunr.utils.CompleteSet",
    "لونر_وتيلس_كومبليت_ضبط_اتحاد": "lunr.utils.CompleteSet.union",
    "لونر_وتيلس_كومبليت_ضبط_تقاطع": "lunr.utils.CompleteSet.intersection",
    "لونر_يدف_يدف": "lunr.idf.idf",
    "لونر_يكسيبتيونس_أساس_لونر_استثناء": "lunr.exceptions.BaseLunrException",
    "لونر_يكسيبتيونس_كويري_بارس_خطأ": "lunr.exceptions.QueryParseError",
}

LUNR_CONSTS = {
    "لونر_توكينيزير_سيباراتور_CHARS": "lunr.tokenizer.SEPARATOR_CHARS",
    "لونر_فيلد_ريف_فيلد_ريف_جوينير": "lunr.field_ref.FieldRef.JOINER",
    "لونر_كويري_كويري_ويلدكارد": "lunr.query.Query.WILDCARD",
    "لونر_كويري_كويري_ويلدكارد_NONE": "lunr.query.Query.WILDCARD_NONE",
    "لونر_كويري_كويري_ويلدكارد_تريلينج": "lunr.query.Query.WILDCARD_TRAILING",
    "لونر_كويري_كويري_ويلدكارد_ليدينج": "lunr.query.Query.WILDCARD_LEADING",
    "لونر_كويري_ليكسير_كويري_ليكسير_BOOST": "lunr.query_lexer.QueryLexer.BOOST",
    "لونر_كويري_ليكسير_كويري_ليكسير_EDIT_ديستانك": "lunr.query_lexer.QueryLexer.EDIT_DISTANCE",
    "لونر_كويري_ليكسير_كويري_ليكسير_EOS": "lunr.query_lexer.QueryLexer.EOS",
    "لونر_كويري_ليكسير_كويري_ليكسير_FIELD": "lunr.query_lexer.QueryLexer.FIELD",
    "لونر_كويري_ليكسير_كويري_ليكسير_TERM": "lunr.query_lexer.QueryLexer.TERM",
    "لونر_كويري_ليكسير_كويري_ليكسير_بريسينك": "lunr.query_lexer.QueryLexer.PRESENCE",
    "لونر_لانجواجيس_لانجواج_سوبورت": "lunr.languages.LANGUAGE_SUPPORT",
}

IMPORT_MODULES = ['lunr', 'lunr.builder', 'lunr.exceptions', 'lunr.field_ref', 'lunr.idf', 'lunr.index', 'lunr.languages', 'lunr.languages.stemmer', 'lunr.languages.trimmer', 'lunr.lunr', 'lunr.match_data', 'lunr.pipeline', 'lunr.query', 'lunr.query_lexer', 'lunr.query_parser', 'lunr.stemmer', 'lunr.stop_word_filter', 'lunr.token', 'lunr.token_set', 'lunr.token_set_builder', 'lunr.tokenizer', 'lunr.trimmer', 'lunr.utils', 'lunr.vector']
IMPORT_CHECK = r"(?<![\w.])(?:lunr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUNR_HELP = [
    "# lunr - مكتبة lunr للغة APL",
]

_LUNR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lunr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUNR_CONSTS:
        return LUNR_CONSTS[word]
    if word in LUNR_FUNCS:
        return LUNR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUNR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUNR_TOKEN.sub(_lunr_replace, text)
