Last updated: 2026-12-05

# مكتبة lunr للغة APL

مكتبة lunr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lunr`.

## التثبيت

```
عمار مكتبة تحميل lunr
```

أو من داخل مشروعك:

```apl
استورد lunr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lunr`، فلازم تكون متسطبة:

```
pip install lunr
```

## الكلمات اللي بتضيفها

**120 عنصراً عربياً** (الدوال: 107، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لونر_إيقاف_كلمة_صفّي_جينيرات_إيقاف_كلمة_صفّي` | `lunr.stop_word_filter.generate_stop_word_filter` | دالة |
| `لونر_بويلدير_بويلدير` | `lunr.builder.Builder` | دالة |
| `لونر_بويلدير_بويلدير_أضف` | `lunr.builder.Builder.add` | دالة |
| `لونر_بويلدير_بويلدير_ب` | `lunr.builder.Builder.b` | دالة |
| `لونر_بويلدير_بويلدير_بويلد` | `lunr.builder.Builder.build` | دالة |
| `لونر_بويلدير_بويلدير_ريف` | `lunr.builder.Builder.ref` | دالة |
| `لونر_بويلدير_بويلدير_فيلد` | `lunr.builder.Builder.field` | دالة |
| `لونر_بويلدير_بويلدير_ك_1` | `lunr.builder.Builder.k1` | دالة |
| `لونر_بويلدير_بويلدير_وس` | `lunr.builder.Builder.use` | دالة |
| `لونر_بويلدير_فيلد` | `lunr.builder.Field` | دالة |
| `لونر_بيبيلين_بيبيلين` | `lunr.pipeline.Pipeline` | دالة |
| `لونر_بيبيلين_بيبيلين_أضف` | `lunr.pipeline.Pipeline.add` | دالة |
| `لونر_بيبيلين_بيبيلين_احذف` | `lunr.pipeline.Pipeline.remove` | دالة |
| `لونر_بيبيلين_بيبيلين_بعد` | `lunr.pipeline.Pipeline.after` | دالة |
| `لونر_بيبيلين_بيبيلين_حمّل` | `lunr.pipeline.Pipeline.load` | دالة |
| `لونر_بيبيلين_بيبيلين_ريجيستير_فونكتيون` | `lunr.pipeline.Pipeline.register_function` | دالة |
| `لونر_بيبيلين_بيبيلين_ريسيت` | `lunr.pipeline.Pipeline.reset` | دالة |
| `لونر_بيبيلين_بيبيلين_سكيب` | `lunr.pipeline.Pipeline.skip` | دالة |
| `لونر_بيبيلين_بيبيلين_سيرياليز` | `lunr.pipeline.Pipeline.serialize` | دالة |
| `لونر_بيبيلين_بيبيلين_شغّل` | `lunr.pipeline.Pipeline.run` | دالة |
| `لونر_بيبيلين_بيبيلين_شغّل_نص` | `lunr.pipeline.Pipeline.run_string` | دالة |
| `لونر_بيبيلين_بيبيلين_قبل` | `lunr.pipeline.Pipeline.before` | دالة |
| `لونر_بيبيلين_بيبيلين_وارن_يف_فونكتيون_نوت_ريجيستيريد` | `lunr.pipeline.Pipeline.warn_if_function_not_registered` | دالة |
| `لونر_تريمير_تريمير` | `lunr.trimmer.trimmer` | دالة |
| `لونر_توكين_توكين` | `lunr.token.Token` | دالة |
| `لونر_توكين_توكين_حدّث` | `lunr.token.Token.update` | دالة |
| `لونر_توكين_توكين_كلون` | `lunr.token.Token.clone` | دالة |
| `لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير` | `lunr.token_set_builder.TokenSetBuilder` | دالة |
| `لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير_أدرج` | `lunr.token_set_builder.TokenSetBuilder.insert` | دالة |
| `لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير_فينيش` | `lunr.token_set_builder.TokenSetBuilder.finish` | دالة |
| `لونر_توكين_ضبط_بويلدير_توكين_ضبط_بويلدير_مينيميز` | `lunr.token_set_builder.TokenSetBuilder.minimize` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط` | `lunr.token_set.TokenSet` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط_إلى_قائمة` | `lunr.token_set.TokenSet.to_list` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط_فروم_فوزي_نص` | `lunr.token_set.TokenSet.from_fuzzy_string` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط_فروم_قائمة` | `lunr.token_set.TokenSet.from_list` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط_فروم_كلاوس` | `lunr.token_set.TokenSet.from_clause` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط_فروم_نص` | `lunr.token_set.TokenSet.from_string` | دالة |
| `لونر_توكين_ضبط_توكين_ضبط_ينتيرسيكت` | `lunr.token_set.TokenSet.intersect` | دالة |
| `لونر_توكينيزير_افتراضي_سيباراتور` | `lunr.tokenizer.default_separator` | دالة |
| `لونر_توكينيزير_توكينيزير` | `lunr.tokenizer.Tokenizer` | دالة |
| `لونر_ستيمير_بورتير_ستيمير` | `lunr.stemmer.PorterStemmer` | دالة |
| `لونر_ستيمير_بورتير_ستيمير_ستيم` | `lunr.stemmer.PorterStemmer.stem` | دالة |
| `لونر_ستيمير_ستيم` | `lunr.stemmer.stem` | دالة |
| `لونر_ستيمير_ستيمير` | `lunr.stemmer.stemmer` | دالة |
| `لونر_طابق_بيانات_طابق_بيانات` | `lunr.match_data.MatchData` | دالة |
| `لونر_طابق_بيانات_طابق_بيانات_أضف` | `lunr.match_data.MatchData.add` | دالة |
| `لونر_طابق_بيانات_طابق_بيانات_كومبين` | `lunr.match_data.MatchData.combine` | دالة |
| `لونر_فهرس_فهرس` | `lunr.index.Index` | دالة |
| `لونر_فهرس_فهرس_إنشاء_كويري` | `lunr.index.Index.create_query` | دالة |
| `لونر_فهرس_فهرس_حمّل` | `lunr.index.Index.load` | دالة |
| `لونر_فهرس_فهرس_سيرتش` | `lunr.index.Index.search` | دالة |
| `لونر_فهرس_فهرس_سيرياليز` | `lunr.index.Index.serialize` | دالة |
| `لونر_فهرس_فهرس_كويري` | `lunr.index.Index.query` | دالة |
| `لونر_فيكتور_فيكتور` | `lunr.vector.Vector` | دالة |
| `لونر_فيكتور_فيكتور_أدرج` | `lunr.vector.Vector.insert` | دالة |
| `لونر_فيكتور_فيكتور_إلى_قائمة` | `lunr.vector.Vector.to_list` | دالة |
| `لونر_فيكتور_فيكتور_بوسيتيون_فور_فهرس` | `lunr.vector.Vector.position_for_index` | دالة |
| `لونر_فيكتور_فيكتور_دوت` | `lunr.vector.Vector.dot` | دالة |
| `لونر_فيكتور_فيكتور_سيرياليز` | `lunr.vector.Vector.serialize` | دالة |
| `لونر_فيكتور_فيكتور_سيميلاريتي` | `lunr.vector.Vector.similarity` | دالة |
| `لونر_فيكتور_فيكتور_وبسيرت` | `lunr.vector.Vector.upsert` | دالة |
| `لونر_فيلد_ريف_فيلد_ريف` | `lunr.field_ref.FieldRef` | دالة |
| `لونر_فيلد_ريف_فيلد_ريف_فروم_نص` | `lunr.field_ref.FieldRef.from_string` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير` | `lunr.query_parser.QueryParser` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_استهلك_ليكسيم` | `lunr.query_parser.QueryParser.consume_lexeme` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_اطّلع_ليكسيم` | `lunr.query_parser.QueryParser.peek_lexeme` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_التالي_كلاوس` | `lunr.query_parser.QueryParser.next_clause` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس` | `lunr.query_parser.QueryParser.parse` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس_بريسينك` | `lunr.query_parser.QueryParser.parse_presence` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس_بوست` | `lunr.query_parser.QueryParser.parse_boost` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس_تيرم` | `lunr.query_parser.QueryParser.parse_term` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس_فيلد` | `lunr.query_parser.QueryParser.parse_field` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس_كلاوس` | `lunr.query_parser.QueryParser.parse_clause` | دالة |
| `لونر_كويري_بارسير_كويري_بارسير_بارس_يديت_ديستانك` | `lunr.query_parser.QueryParser.parse_edit_distance` | دالة |
| `لونر_كويري_كلاوس` | `lunr.query.Clause` | دالة |
| `لونر_كويري_كويري` | `lunr.query.Query` | دالة |
| `لونر_كويري_كويري_بريسينك` | `lunr.query.QueryPresence` | دالة |
| `لونر_كويري_كويري_تيرم` | `lunr.query.Query.term` | دالة |
| `لونر_كويري_كويري_كلاوس` | `lunr.query.Query.clause` | دالة |
| `لونر_كويري_كويري_هل_نيجاتيد` | `lunr.query.Query.is_negated` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير` | `lunr.query_lexer.QueryLexer` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_اكسيبت_ديجيت_شغّل` | `lunr.query_lexer.QueryLexer.accept_digit_run` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_التالي` | `lunr.query_lexer.QueryLexer.next` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_باكوب` | `lunr.query_lexer.QueryLexer.backup` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_شريحة_نص` | `lunr.query_lexer.QueryLexer.slice_string` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_شغّل` | `lunr.query_lexer.QueryLexer.run` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_ليكس_EOS` | `lunr.query_lexer.QueryLexer.lex_EOS` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_ليكس_بوست` | `lunr.query_lexer.QueryLexer.lex_boost` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_ليكس_تيرم` | `lunr.query_lexer.QueryLexer.lex_term` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_ليكس_فيلد` | `lunr.query_lexer.QueryLexer.lex_field` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_ليكس_نص` | `lunr.query_lexer.QueryLexer.lex_text` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_ليكس_يديت_ديستانك` | `lunr.query_lexer.QueryLexer.lex_edit_distance` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_يجنور` | `lunr.query_lexer.QueryLexer.ignore` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_يسكاب_تشاراكتير` | `lunr.query_lexer.QueryLexer.escape_character` | دالة |
| `لونر_كويري_ليكسير_كويري_ليكسير_يميت` | `lunr.query_lexer.QueryLexer.emit` | دالة |
| `لونر_لانجواجيس_تريمير_جينيرات_تريمير` | `lunr.languages.trimmer.generate_trimmer` | دالة |
| `لونر_لانجواجيس_جلب_نلتك_بويلدير` | `lunr.languages.get_nltk_builder` | دالة |
| `لونر_لانجواجيس_ريجيستير_لانجواجيس` | `lunr.languages.register_languages` | دالة |
| `لونر_لانجواجيس_ستيمير_جلب_لانجواج_ستيمير` | `lunr.languages.stemmer.get_language_stemmer` | دالة |
| `لونر_لانجواجيس_ستيمير_نلتك_ستيمير` | `lunr.languages.stemmer.nltk_stemmer` | دالة |
| `لونر_وتيلس_اس_نص` | `lunr.utils.as_string` | دالة |
| `لونر_وتيلس_كومبليت_ضبط` | `lunr.utils.CompleteSet` | دالة |
| `لونر_وتيلس_كومبليت_ضبط_اتحاد` | `lunr.utils.CompleteSet.union` | دالة |
| `لونر_وتيلس_كومبليت_ضبط_تقاطع` | `lunr.utils.CompleteSet.intersection` | دالة |
| `لونر_يدف_يدف` | `lunr.idf.idf` | دالة |
| `لونر_يكسيبتيونس_أساس_لونر_استثناء` | `lunr.exceptions.BaseLunrException` | دالة |
| `لونر_يكسيبتيونس_كويري_بارس_خطأ` | `lunr.exceptions.QueryParseError` | دالة |
| `لونر_توكينيزير_سيباراتور_CHARS` | `lunr.tokenizer.SEPARATOR_CHARS` | ثابت |
| `لونر_فيلد_ريف_فيلد_ريف_جوينير` | `lunr.field_ref.FieldRef.JOINER` | ثابت |
| `لونر_كويري_كويري_ويلدكارد` | `lunr.query.Query.WILDCARD` | ثابت |
| `لونر_كويري_كويري_ويلدكارد_NONE` | `lunr.query.Query.WILDCARD_NONE` | ثابت |
| `لونر_كويري_كويري_ويلدكارد_تريلينج` | `lunr.query.Query.WILDCARD_TRAILING` | ثابت |
| `لونر_كويري_كويري_ويلدكارد_ليدينج` | `lunr.query.Query.WILDCARD_LEADING` | ثابت |
| `لونر_كويري_ليكسير_كويري_ليكسير_BOOST` | `lunr.query_lexer.QueryLexer.BOOST` | ثابت |
| `لونر_كويري_ليكسير_كويري_ليكسير_EDIT_ديستانك` | `lunr.query_lexer.QueryLexer.EDIT_DISTANCE` | ثابت |
| `لونر_كويري_ليكسير_كويري_ليكسير_EOS` | `lunr.query_lexer.QueryLexer.EOS` | ثابت |
| `لونر_كويري_ليكسير_كويري_ليكسير_FIELD` | `lunr.query_lexer.QueryLexer.FIELD` | ثابت |
| `لونر_كويري_ليكسير_كويري_ليكسير_TERM` | `lunr.query_lexer.QueryLexer.TERM` | ثابت |
| `لونر_كويري_ليكسير_كويري_ليكسير_بريسينك` | `lunr.query_lexer.QueryLexer.PRESENCE` | ثابت |
| `لونر_لانجواجيس_لانجواج_سوبورت` | `lunr.languages.LANGUAGE_SUPPORT` | ثابت |
