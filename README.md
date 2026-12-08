# مكتبة bepo للغة APL

مكتبة bepo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bepo`.

## التثبيت

```
عمار مكتبة تحميل bepo
```

أو من داخل مشروعك:

```apl
استورد bepo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bepo`، فلازم تكون متسطبة:

```
pip install bepo
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 40، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبو_فينجيربرينت_جد_دوبليكاتيس` | `bepo.fingerprint.find_duplicates` | دالة |
| `بيبو_فينجيربرينت_دوبليكات` | `bepo.fingerprint.Duplicate` | دالة |
| `بيبو_فينجيربرينت_فينجيربرينت` | `bepo.fingerprint.Fingerprint` | دالة |
| `بيبو_فينجيربرينت_فينجيربرينت_بر` | `bepo.fingerprint.fingerprint_pr` | دالة |
| `بيبو_فينجيربرينت_فينجيربرينت_سيميلاريتي` | `bepo.fingerprint.Fingerprint.similarity` | دالة |
| `بيبو_كلي_برينت_بروجريس` | `bepo.cli.print_progress` | دالة |
| `بيبو_كلي_تشيك_غ_ينستاليد` | `bepo.cli.check_gh_installed` | دالة |
| `بيبو_كلي_جلب_ذاكرة_مؤقتة_دير` | `bepo.cli.get_cache_dir` | دالة |
| `بيبو_كلي_جلب_ذاكرة_مؤقتة_مفتاح` | `bepo.cli.get_cache_key` | دالة |
| `بيبو_كلي_جلب_كوميت_ذاكرة_مؤقتة_مفتاح` | `bepo.cli.get_commit_cache_key` | دالة |
| `بيبو_كلي_حمّل_مخزّن_ديف` | `bepo.cli.load_cached_diff` | دالة |
| `بيبو_كلي_حمّل_مخزّن_كوميت_ديف` | `bepo.cli.load_cached_commit_diff` | دالة |
| `بيبو_كلي_ساف_مخزّن_ديف` | `bepo.cli.save_cached_diff` | دالة |
| `بيبو_كلي_ساف_مخزّن_كوميت_ديف` | `bepo.cli.save_cached_commit_diff` | دالة |
| `بيبو_كلي_شغّل_امسح_ذاكرة_مؤقتة` | `bepo.cli.run_clear_cache` | دالة |
| `بيبو_كلي_شغّل_تشيك` | `bepo.cli.run_check` | دالة |
| `بيبو_كلي_شغّل_تشيك_بر` | `bepo.cli.run_check_pr` | دالة |
| `بيبو_كلي_شغّل_تشيك_كوميت` | `bepo.cli.run_check_commit` | دالة |
| `بيبو_كلي_فيتش_بر_معلومات` | `bepo.cli.fetch_pr_info` | دالة |
| `بيبو_كلي_فيتش_برس` | `bepo.cli.fetch_prs` | دالة |
| `بيبو_كلي_فيتش_ديف` | `bepo.cli.fetch_diff` | دالة |
| `بيبو_كلي_فيتش_ريسينت_كوميتس` | `bepo.cli.fetch_recent_commits` | دالة |
| `بيبو_كلي_فيتش_كوميت_ديف` | `bepo.cli.fetch_commit_diff` | دالة |
| `بيبو_كلي_فيتش_كوميت_معلومات` | `bepo.cli.fetch_commit_info` | دالة |
| `بيبو_كلي_كولورس` | `bepo.cli.Colors` | دالة |
| `بيبو_كلي_كولورس_ديسابل` | `bepo.cli.Colors.disable` | دالة |
| `بيبو_كلي_مين` | `bepo.cli.main` | دالة |
| `بيبو_يدف_بوكيتس_IDF_موديل` | `bepo.idf_buckets.IDFModel` | دالة |
| `بيبو_يدف_بوكيتس_IDF_موديل_توب_تيرمس` | `bepo.idf_buckets.IDFModel.top_terms` | دالة |
| `بيبو_يدف_بوكيتس_IDF_موديل_سكور_بر` | `bepo.idf_buckets.IDFModel.score_pr` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير` | `bepo.idf_buckets.AdaptiveIDFBucketer` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_إحصاءات` | `bepo.idf_buckets.AdaptiveIDFBucketer.stats` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_بوكيت_سوماري` | `bepo.idf_buckets.AdaptiveIDFBucketer.bucket_summary` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_توب_بوكيت_تيرمس` | `bepo.idf_buckets.AdaptiveIDFBucketer.top_bucket_terms` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_جلب_أزواج` | `bepo.idf_buckets.AdaptiveIDFBucketer.get_pairs` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_فيت` | `bepo.idf_buckets.AdaptiveIDFBucketer.fit` | دالة |
| `بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_كومبريسيون_راتيو` | `bepo.idf_buckets.AdaptiveIDFBucketer.compression_ratio` | دالة |
| `بيبو_يدف_بوكيتس_بوكيت_برس` | `bepo.idf_buckets.bucket_prs` | دالة |
| `بيبو_يدف_بوكيتس_جلب_أزواج` | `bepo.idf_buckets.get_pairs` | دالة |
| `بيبو_يدف_بوكيتس_فيت_يدف` | `bepo.idf_buckets.fit_idf` | دالة |
| `بيبو_كلي_كولورس_BOLD` | `bepo.cli.Colors.BOLD` | ثابت |
| `بيبو_كلي_كولورس_CYAN` | `bepo.cli.Colors.CYAN` | ثابت |
| `بيبو_كلي_كولورس_DIM` | `bepo.cli.Colors.DIM` | ثابت |
| `بيبو_كلي_كولورس_GREEN` | `bepo.cli.Colors.GREEN` | ثابت |
| `بيبو_كلي_كولورس_RED` | `bepo.cli.Colors.RED` | ثابت |
| `بيبو_كلي_كولورس_RESET` | `bepo.cli.Colors.RESET` | ثابت |
| `بيبو_كلي_كولورس_يلو` | `bepo.cli.Colors.YELLOW` | ثابت |
| `بيبو_يدف_بوكيتس_MAX_DF_RATIO` | `bepo.idf_buckets.MAX_DF_RATIO` | ثابت |
| `بيبو_يدف_بوكيتس_MIN_DF_COUNT` | `bepo.idf_buckets.MIN_DF_COUNT` | ثابت |
| `بيبو_يدف_بوكيتس_MIN_DF_RATIO` | `bepo.idf_buckets.MIN_DF_RATIO` | ثابت |
| `بيبو_يدف_بوكيتس_MIN_كوربوس_افتراضي` | `bepo.idf_buckets.MIN_CORPUS_DEFAULT` | ثابت |
