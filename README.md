# مكتبة parsanol للغة APL

مكتبة parsanol للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `parsanol`.

## التثبيت

```
عمار مكتبة تحميل parsanol
```

أو من داخل مشروعك:

```apl
استورد parsanol
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `parsanol`، فلازم تكون متسطبة:

```
pip install parsanol
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 62، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بارسانول_ارتيفاكت_ابلي_بيندينجس` | `parsanol.artifact.apply_bindings` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت` | `parsanol.artifact.PargArtifact` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_أغلق` | `parsanol.artifact.PargArtifact.close` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_إلى_بايتات` | `parsanol.artifact.PargArtifact.to_bytes` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس` | `parsanol.artifact.PargArtifact.parse` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_اند_بيند` | `parsanol.artifact.PargArtifact.parse_and_bind` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_ريكوفيرينج` | `parsanol.artifact.PargArtifact.parse_recovering` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_ويث_كومباتيبيليتي` | `parsanol.artifact.PargArtifact.parse_with_compatibility` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_بارس_وير` | `parsanol.artifact.PargArtifact.parse_wire` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_باك` | `parsanol.artifact.PargArtifact.pack` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_بيند_افيلابل` | `parsanol.artifact.PargArtifact.bind_available` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_جينيرات` | `parsanol.artifact.PargArtifact.generate` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_ريكوفيري_سوبورتيد` | `parsanol.artifact.PargArtifact.recovery_supported` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_ريندير_تيمبلاتيس` | `parsanol.artifact.PargArtifact.render_templates` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_شغّل_تيستس` | `parsanol.artifact.PargArtifact.run_tests` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_فروم_بايتات` | `parsanol.artifact.PargArtifact.from_bytes` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_فروم_مسار` | `parsanol.artifact.PargArtifact.from_path` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_كانونيكال_افيلابل` | `parsanol.artifact.PargArtifact.canonical_available` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_كانونيكال_جسون` | `parsanol.artifact.PargArtifact.canonical_json` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_كانونيكال_شا_256` | `parsanol.artifact.PargArtifact.canonical_sha256` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_يكسبورت` | `parsanol.artifact.PargArtifact.export` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_يكسبورت_نص` | `parsanol.artifact.PargArtifact.export_text` | دالة |
| `بارسانول_ارتيفاكت_بارج_ارتيفاكت_ينتري_ناميس` | `parsanol.artifact.PargArtifact.entry_names` | دالة |
| `بارسانول_ارتيفاكت_بارس_فيليد` | `parsanol.artifact.ParseFailed` | دالة |
| `بارسانول_ارتيفاكت_ريدوك_سليسيس` | `parsanol.artifact.reduce_slices` | دالة |
| `بارسانول_بيندينجس_إلى_روبي_نص` | `parsanol.bindings.to_ruby_string` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت` | `parsanol.bindings_artifact.BindingsArtifact` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_ابلي` | `parsanol.bindings_artifact.BindingsArtifact.apply` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_بيندينجس` | `parsanol.bindings_artifact.BindingsArtifact.bindings` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_خطأ` | `parsanol.bindings_artifact.BindingsArtifactError` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_فروم_جسون` | `parsanol.bindings_artifact.BindingsArtifact.from_json` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_فيريفي` | `parsanol.bindings_artifact.BindingsArtifact.verify` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_فيريفي_تارجيت` | `parsanol.bindings_artifact.BindingsArtifact.verify_target` | دالة |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ينفيلوب` | `parsanol.bindings_artifact.bindings_envelope` | دالة |
| `بارسانول_بيندينجس_بيندينجس` | `parsanol.bindings.Bindings` | دالة |
| `بارسانول_بيندينجس_بيندينجس_ابلي` | `parsanol.bindings.Bindings.apply` | دالة |
| `بارسانول_بيندينجس_بيندينجس_خطأ` | `parsanol.bindings.BindingsError` | دالة |
| `بارسانول_بيندينجس_كاست` | `parsanol.bindings.cast` | دالة |
| `بارسانول_بيندينجس_كاست_عشري` | `parsanol.bindings.cast_float` | دالة |
| `بارسانول_بيندينجس_كاست_ينتيجير` | `parsanol.bindings.cast_integer` | دالة |
| `بارسانول_بيندينجس_كانونيكال` | `parsanol.bindings.canonical` | دالة |
| `بارسانول_بيندينجس_كوليكت_كابتوريس` | `parsanol.bindings.collect_captures` | دالة |
| `بارسانول_بيندينجس_ليف_سكالار` | `parsanol.bindings.leaf_scalar` | دالة |
| `بارسانول_بيندينجس_ماث_فينيت` | `parsanol.bindings.math_finite` | دالة |
| `بارسانول_بيندينجس_نص_ساف` | `parsanol.bindings.text_safe` | دالة |
| `بارسانول_بيندينجس_هل_ليف` | `parsanol.bindings.is_leaf` | دالة |
| `بارسانول_تيست_شغّل_تيست_شغّل` | `parsanol.test_run.TestRun` | دالة |
| `بارسانول_كانونيكال_تشيكسوم_هيكس` | `parsanol.canonical.checksum_hex` | دالة |
| `بارسانول_كانونيكال_جات_كانونيكال_جسون` | `parsanol.canonical_gate.canonical_json` | دالة |
| `بارسانول_كانونيكال_جات_كانونيكال_شا_256` | `parsanol.canonical_gate.canonical_sha256` | دالة |
| `بارسانول_كانونيكال_روبي_جسون_عشري` | `parsanol.canonical.ruby_json_float` | دالة |
| `بارسانول_كانونيكال_فيريفي_تشيكسوم` | `parsanol.canonical.verify_checksum` | دالة |
| `بارسانول_كانونيكال_كانونيكال_جسون` | `parsanol.canonical.canonical_json` | دالة |
| `بارسانول_كانونيكال_كانونيكال_فروم_جسون_نص` | `parsanol.canonical.canonical_from_json_text` | دالة |
| `بارسانول_كانونيكال_نورماليز_يديتيون` | `parsanol.canonical.normalize_edition` | دالة |
| `بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور` | `parsanol.contrib.vllm.ParsanolLogitsProcessor` | دالة |
| `بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_أغلق` | `parsanol.contrib.vllm.ParsanolLogitsProcessor.close` | دالة |
| `بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_ابلي_ماسك` | `parsanol.contrib.vllm.ParsanolLogitsProcessor.apply_mask` | دالة |
| `بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_بريفيكس_نص` | `parsanol.contrib.vllm.ParsanolLogitsProcessor.prefix_text` | دالة |
| `بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_ماسك_سكوريس` | `parsanol.contrib.vllm.ParsanolLogitsProcessor.mask_scores` | دالة |
| `بارسانول_كونتريب_فلم_بارسانول_لوجيتس_بروسيسور_ماسك_فور` | `parsanol.contrib.vllm.ParsanolLogitsProcessor.mask_for` | دالة |
| `بارسانول_وريتير_ريندير_تيمبلاتيس` | `parsanol.writer.render_templates` | دالة |
| `بارسانول_بيندينجس_TYPE_تشيكينج` | `parsanol.bindings.TYPE_CHECKING` | ثابت |
| `بارسانول_بيندينجس_ارتيفاكت_KIND` | `parsanol.BINDINGS_ARTIFACT_KIND` | ثابت |
| `بارسانول_بيندينجس_ارتيفاكت_بيندينجس_ارتيفاكت_KIND` | `parsanol.bindings_artifact.BINDINGS_ARTIFACT_KIND` | ثابت |
| `بارسانول_بيندينجس_ارتيفاكت_سوبورتيد_بيندينج_فيرسيون` | `parsanol.bindings_artifact.SUPPORTED_BINDING_VERSION` | ثابت |
| `بارسانول_سوبورتيد_بيندينج_فيرسيون` | `parsanol.SUPPORTED_BINDING_VERSION` | ثابت |
