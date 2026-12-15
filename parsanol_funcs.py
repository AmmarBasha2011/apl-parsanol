"""مولّد تلقائياً — مكتبة parsanol لـ APL.

مكتبة parsanol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parsanol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARSANOL_FUNCS = {
    "بارسانول_ارتيفاكت_ابلي_بيندينجس": "parsanol.artifact.apply_bindings",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت": "parsanol.artifact.PargArtifact",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_أغلق": "parsanol.artifact.PargArtifact.close",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_إلى_بايتات": "parsanol.artifact.PargArtifact.to_bytes",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس": "parsanol.artifact.PargArtifact.parse",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_اند_بيند": "parsanol.artifact.PargArtifact.parse_and_bind",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_ريكوفيرينج": "parsanol.artifact.PargArtifact.parse_recovering",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_ويث_كومباتيبيليتي": "parsanol.artifact.PargArtifact.parse_with_compatibility",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_وير": "parsanol.artifact.PargArtifact.parse_wire",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_باك": "parsanol.artifact.PargArtifact.pack",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_بيند_افيلابل": "parsanol.artifact.PargArtifact.bind_available",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_جينيرات": "parsanol.artifact.PargArtifact.generate",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_ريكوفيري_سوبورتيد": "parsanol.artifact.PargArtifact.recovery_supported",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_ريندير_تيمبلاتيس": "parsanol.artifact.PargArtifact.render_templates",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_شغّل_تيستس": "parsanol.artifact.PargArtifact.run_tests",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_فروم_بايتات": "parsanol.artifact.PargArtifact.from_bytes",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_فروم_مسار": "parsanol.artifact.PargArtifact.from_path",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_كانونيكال_افيلابل": "parsanol.artifact.PargArtifact.canonical_available",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_كانونيكال_جسون": "parsanol.artifact.PargArtifact.canonical_json",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_كانونيكال_شا_256": "parsanol.artifact.PargArtifact.canonical_sha256",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_يكسبورت": "parsanol.artifact.PargArtifact.export",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_يكسبورت_نص": "parsanol.artifact.PargArtifact.export_text",
    "بارسانول_ارتيفاكت_بارج_ارتيفاكت_ينتري_ناميس": "parsanol.artifact.PargArtifact.entry_names",
    "بارسانول_ارتيفاكت_بارس_فيليد": "parsanol.artifact.ParseFailed",
    "بارسانول_ارتيفاكت_ريدوك_سليسيس": "parsanol.artifact.reduce_slices",
    "بارسانول_بيندينجس_إلى_روبي_نص": "parsanol.bindings.to_ruby_string",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت": "parsanol.bindings_artifact.BindingsArtifact",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_ابلي": "parsanol.bindings_artifact.BindingsArtifact.apply",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_بيندينجس": "parsanol.bindings_artifact.BindingsArtifact.bindings",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_خطأ": "parsanol.bindings_artifact.BindingsArtifactError",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_فروم_جسون": "parsanol.bindings_artifact.BindingsArtifact.from_json",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_فيريفي": "parsanol.bindings_artifact.BindingsArtifact.verify",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_فيريفي_تارجيت": "parsanol.bindings_artifact.BindingsArtifact.verify_target",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ينفيلوب": "parsanol.bindings_artifact.bindings_envelope",
    "بارسانول_بيندينجس_بيندينجس": "parsanol.bindings.Bindings",
    "بارسانول_بيندينجس_بيندينجس_ابلي": "parsanol.bindings.Bindings.apply",
    "بارسانول_بيندينجس_بيندينجس_خطأ": "parsanol.bindings.BindingsError",
    "بارسانول_بيندينجس_كاست": "parsanol.bindings.cast",
    "بارسانول_بيندينجس_كاست_عشري": "parsanol.bindings.cast_float",
    "بارسانول_بيندينجس_كاست_ينتيجير": "parsanol.bindings.cast_integer",
    "بارسانول_بيندينجس_كانونيكال": "parsanol.bindings.canonical",
    "بارسانول_بيندينجس_كوليكت_كابتوريس": "parsanol.bindings.collect_captures",
    "بارسانول_بيندينجس_ليف_سكالار": "parsanol.bindings.leaf_scalar",
    "بارسانول_بيندينجس_ماث_فينيت": "parsanol.bindings.math_finite",
    "بارسانول_بيندينجس_نص_ساف": "parsanol.bindings.text_safe",
    "بارسانول_بيندينجس_هل_ليف": "parsanol.bindings.is_leaf",
    "بارسانول_تيست_شغّل_تيست_شغّل": "parsanol.test_run.TestRun",
    "بارسانول_كانونيكال_تشيكسوم_هيكس": "parsanol.canonical.checksum_hex",
    "بارسانول_كانونيكال_جات_كانونيكال_جسون": "parsanol.canonical_gate.canonical_json",
    "بارسانول_كانونيكال_جات_كانونيكال_شا_256": "parsanol.canonical_gate.canonical_sha256",
    "بارسانول_كانونيكال_روبي_جسون_عشري": "parsanol.canonical.ruby_json_float",
    "بارسانول_كانونيكال_فيريفي_تشيكسوم": "parsanol.canonical.verify_checksum",
    "بارسانول_كانونيكال_كانونيكال_جسون": "parsanol.canonical.canonical_json",
    "بارسانول_كانونيكال_كانونيكال_فروم_جسون_نص": "parsanol.canonical.canonical_from_json_text",
    "بارسانول_كانونيكال_نورماليز_يديتيون": "parsanol.canonical.normalize_edition",
    "بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور": "parsanol.contrib.vllm.ParsanolLogitsProcessor",
    "بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_أغلق": "parsanol.contrib.vllm.ParsanolLogitsProcessor.close",
    "بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_ابلي_ماسك": "parsanol.contrib.vllm.ParsanolLogitsProcessor.apply_mask",
    "بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_بريفيكس_نص": "parsanol.contrib.vllm.ParsanolLogitsProcessor.prefix_text",
    "بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_ماسك_سكوريس": "parsanol.contrib.vllm.ParsanolLogitsProcessor.mask_scores",
    "بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_ماسك_فور": "parsanol.contrib.vllm.ParsanolLogitsProcessor.mask_for",
    "بارسانول_وريتير_ريندير_تيمبلاتيس": "parsanol.writer.render_templates",
}

PARSANOL_CONSTS = {
    "بارسانول_بيندينجس_TYPE_تشيكينج": "parsanol.bindings.TYPE_CHECKING",
    "بارسانول_بيندينجس_ارتيفاكت_KIND": "parsanol.BINDINGS_ARTIFACT_KIND",
    "بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_KIND": "parsanol.bindings_artifact.BINDINGS_ARTIFACT_KIND",
    "بارسانول_بيندينجس_ارتيفاكت_سوبورتيد_بيندينج_فيرسيون": "parsanol.bindings_artifact.SUPPORTED_BINDING_VERSION",
    "بارسانول_سوبورتيد_بيندينج_فيرسيون": "parsanol.SUPPORTED_BINDING_VERSION",
}

IMPORT_MODULES = ['parsanol', 'parsanol.artifact', 'parsanol.bindings', 'parsanol.bindings_artifact', 'parsanol.canonical', 'parsanol.canonical_gate', 'parsanol.contrib.vllm', 'parsanol.test_run', 'parsanol.writer']
IMPORT_CHECK = r"(?<![\w.])(?:parsanol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARSANOL_HELP = [
    "# parsanol - مكتبة parsanol للغة APL",
]

_PARSANOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parsanol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARSANOL_CONSTS:
        return PARSANOL_CONSTS[word]
    if word in PARSANOL_FUNCS:
        return PARSANOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARSANOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARSANOL_TOKEN.sub(_parsanol_replace, text)
