"""مولّد تلقائياً — مكتبة bepo لـ APL.

مكتبة bepo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bepo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEPO_FUNCS = {
    "بيبو_فينجيربرينت_جد_دوبليكاتيس": "bepo.fingerprint.find_duplicates",
    "بيبو_فينجيربرينت_دوبليكات": "bepo.fingerprint.Duplicate",
    "بيبو_فينجيربرينت_فينجيربرينت": "bepo.fingerprint.Fingerprint",
    "بيبو_فينجيربرينت_فينجيربرينت_بر": "bepo.fingerprint.fingerprint_pr",
    "بيبو_فينجيربرينت_فينجيربرينت_سيميلاريتي": "bepo.fingerprint.Fingerprint.similarity",
    "بيبو_كلي_برينت_بروجريس": "bepo.cli.print_progress",
    "بيبو_كلي_تشيك_غ_ينستاليد": "bepo.cli.check_gh_installed",
    "بيبو_كلي_جلب_ذاكرة_مؤقتة_دير": "bepo.cli.get_cache_dir",
    "بيبو_كلي_جلب_ذاكرة_مؤقتة_مفتاح": "bepo.cli.get_cache_key",
    "بيبو_كلي_جلب_كوميت_ذاكرة_مؤقتة_مفتاح": "bepo.cli.get_commit_cache_key",
    "بيبو_كلي_حمّل_مخزّن_ديف": "bepo.cli.load_cached_diff",
    "بيبو_كلي_حمّل_مخزّن_كوميت_ديف": "bepo.cli.load_cached_commit_diff",
    "بيبو_كلي_ساف_مخزّن_ديف": "bepo.cli.save_cached_diff",
    "بيبو_كلي_ساف_مخزّن_كوميت_ديف": "bepo.cli.save_cached_commit_diff",
    "بيبو_كلي_شغّل_امسح_ذاكرة_مؤقتة": "bepo.cli.run_clear_cache",
    "بيبو_كلي_شغّل_تشيك": "bepo.cli.run_check",
    "بيبو_كلي_شغّل_تشيك_بر": "bepo.cli.run_check_pr",
    "بيبو_كلي_شغّل_تشيك_كوميت": "bepo.cli.run_check_commit",
    "بيبو_كلي_فيتش_بر_معلومات": "bepo.cli.fetch_pr_info",
    "بيبو_كلي_فيتش_برس": "bepo.cli.fetch_prs",
    "بيبو_كلي_فيتش_ديف": "bepo.cli.fetch_diff",
    "بيبو_كلي_فيتش_ريسينت_كوميتس": "bepo.cli.fetch_recent_commits",
    "بيبو_كلي_فيتش_كوميت_ديف": "bepo.cli.fetch_commit_diff",
    "بيبو_كلي_فيتش_كوميت_معلومات": "bepo.cli.fetch_commit_info",
    "بيبو_كلي_كولورس": "bepo.cli.Colors",
    "بيبو_كلي_كولورس_ديسابل": "bepo.cli.Colors.disable",
    "بيبو_كلي_مين": "bepo.cli.main",
    "بيبو_يدف_بوكيتس_IDF_موديل": "bepo.idf_buckets.IDFModel",
    "بيبو_يدف_بوكيتس_IDF_موديل_توب_تيرمس": "bepo.idf_buckets.IDFModel.top_terms",
    "بيبو_يدف_بوكيتس_IDF_موديل_سكور_بر": "bepo.idf_buckets.IDFModel.score_pr",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير": "bepo.idf_buckets.AdaptiveIDFBucketer",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_إحصاءات": "bepo.idf_buckets.AdaptiveIDFBucketer.stats",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_بوكيت_سوماري": "bepo.idf_buckets.AdaptiveIDFBucketer.bucket_summary",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_توب_بوكيت_تيرمس": "bepo.idf_buckets.AdaptiveIDFBucketer.top_bucket_terms",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_جلب_أزواج": "bepo.idf_buckets.AdaptiveIDFBucketer.get_pairs",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_فيت": "bepo.idf_buckets.AdaptiveIDFBucketer.fit",
    "بيبو_يدف_بوكيتس_ادابتيف_IDF_بوكيتير_كومبريسيون_راتيو": "bepo.idf_buckets.AdaptiveIDFBucketer.compression_ratio",
    "بيبو_يدف_بوكيتس_بوكيت_برس": "bepo.idf_buckets.bucket_prs",
    "بيبو_يدف_بوكيتس_جلب_أزواج": "bepo.idf_buckets.get_pairs",
    "بيبو_يدف_بوكيتس_فيت_يدف": "bepo.idf_buckets.fit_idf",
}

BEPO_CONSTS = {
    "بيبو_كلي_كولورس_BOLD": "bepo.cli.Colors.BOLD",
    "بيبو_كلي_كولورس_CYAN": "bepo.cli.Colors.CYAN",
    "بيبو_كلي_كولورس_DIM": "bepo.cli.Colors.DIM",
    "بيبو_كلي_كولورس_GREEN": "bepo.cli.Colors.GREEN",
    "بيبو_كلي_كولورس_RED": "bepo.cli.Colors.RED",
    "بيبو_كلي_كولورس_RESET": "bepo.cli.Colors.RESET",
    "بيبو_كلي_كولورس_يلو": "bepo.cli.Colors.YELLOW",
    "بيبو_يدف_بوكيتس_MAX_DF_RATIO": "bepo.idf_buckets.MAX_DF_RATIO",
    "بيبو_يدف_بوكيتس_MIN_DF_COUNT": "bepo.idf_buckets.MIN_DF_COUNT",
    "بيبو_يدف_بوكيتس_MIN_DF_RATIO": "bepo.idf_buckets.MIN_DF_RATIO",
    "بيبو_يدف_بوكيتس_MIN_كوربوس_افتراضي": "bepo.idf_buckets.MIN_CORPUS_DEFAULT",
}

IMPORT_MODULES = ['bepo', 'bepo.cli', 'bepo.fingerprint', 'bepo.idf_buckets']
IMPORT_CHECK = r"(?<![\w.])(?:bepo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEPO_HELP = [
    "# bepo - مكتبة bepo للغة APL",
]

_BEPO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bepo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEPO_CONSTS:
        return BEPO_CONSTS[word]
    if word in BEPO_FUNCS:
        return BEPO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEPO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEPO_TOKEN.sub(_bepo_replace, text)
