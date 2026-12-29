Last updated: 2026-12-04

# مكتبة jobflow للغة APL

مكتبة jobflow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jobflow`.

## التثبيت

```
عمار مكتبة تحميل jobflow
```

أو من داخل مشروعك:

```apl
استورد jobflow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jobflow`، فلازم تكون متسطبة:

```
pip install jobflow
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 96، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوبفلو_سيتينجس_جوبفلو_سيتينجس` | `jobflow.settings.JobflowSettings` | دالة |
| `جوبفلو_سيتينجس_جوبفلو_سيتينجس_حمّل_افتراضي_سيتينجس` | `jobflow.settings.JobflowSettings.load_default_settings` | دالة |
| `جوبفلو_كور_جوب_ابلي_ستشيما` | `jobflow.core.job.apply_schema` | دالة |
| `جوبفلو_كور_جوب_باس_ماناجير_إعداد` | `jobflow.core.job.pass_manager_config` | دالة |
| `جوبفلو_كور_جوب_بريبار_ريبلاك` | `jobflow.core.job.prepare_replace` | دالة |
| `جوبفلو_كور_جوب_جوب` | `jobflow.core.job.Job` | دالة |
| `جوبفلو_كور_جوب_جوب_2` | `jobflow.core.job.job` | دالة |
| `جوبفلو_كور_جوب_جوب_أضف_هوستس_ويدس` | `jobflow.core.job.Job.add_hosts_uuids` | دالة |
| `جوبفلو_كور_جوب_جوب_ألحق_اسم` | `jobflow.core.job.Job.append_name` | دالة |
| `جوبفلو_كور_جوب_جوب_إعداد` | `jobflow.core.job.JobConfig` | دالة |
| `جوبفلو_كور_جوب_جوب_اس_قاموس` | `jobflow.core.job.Job.as_dict` | دالة |
| `جوبفلو_كور_جوب_جوب_حدّث_إعداد` | `jobflow.core.job.Job.update_config` | دالة |
| `جوبفلو_كور_جوب_جوب_حدّث_كوارجس` | `jobflow.core.job.Job.update_kwargs` | دالة |
| `جوبفلو_كور_جوب_جوب_حدّث_ماكير_كوارجس` | `jobflow.core.job.Job.update_maker_kwargs` | دالة |
| `جوبفلو_كور_جوب_جوب_حدّث_ميتاداتا` | `jobflow.core.job.Job.update_metadata` | دالة |
| `جوبفلو_كور_جوب_جوب_ريسولف_ارجس` | `jobflow.core.job.Job.resolve_args` | دالة |
| `جوبفلو_كور_جوب_جوب_شغّل` | `jobflow.core.job.Job.run` | دالة |
| `جوبفلو_كور_جوب_جوب_ضبط_ويد` | `jobflow.core.job.Job.set_uuid` | دالة |
| `جوبفلو_كور_جوب_ريسبونس` | `jobflow.core.job.Response` | دالة |
| `جوبفلو_كور_جوب_ريسبونس_فروم_جوب_ريتورنس` | `jobflow.core.job.Response.from_job_returns` | دالة |
| `جوبفلو_كور_جوب_ستور_ينبوتس` | `jobflow.core.job.store_inputs` | دالة |
| `جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك` | `jobflow.core.reference.OutputReference` | دالة |
| `جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك_اس_قاموس` | `jobflow.core.reference.OutputReference.as_dict` | دالة |
| `جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك_ريسولف` | `jobflow.core.reference.OutputReference.resolve` | دالة |
| `جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك_ضبط_ويد` | `jobflow.core.reference.OutputReference.set_uuid` | دالة |
| `جوبفلو_كور_ريفيرينك_جد_اند_جلب_ريفيرينسيس` | `jobflow.core.reference.find_and_get_references` | دالة |
| `جوبفلو_كور_ريفيرينك_جد_اند_ريسولف_ريفيرينسيس` | `jobflow.core.reference.find_and_resolve_references` | دالة |
| `جوبفلو_كور_ريفيرينك_ريسولف_ريفيرينسيس` | `jobflow.core.reference.resolve_references` | دالة |
| `جوبفلو_كور_ريفيرينك_ريسولفيد_ريفيرينك` | `jobflow.core.reference.ResolvedReference` | دالة |
| `جوبفلو_كور_ريفيرينك_عند_ميسينج` | `jobflow.core.reference.OnMissing` | دالة |
| `جوبفلو_كور_ريفيرينك_فاليدات_ستشيما_اكسيس` | `jobflow.core.reference.validate_schema_access` | دالة |
| `جوبفلو_كور_ريفيرينك_يملك_بروبيرتي_ليك` | `jobflow.core.reference.has_property_like` | دالة |
| `جوبفلو_كور_ستشيماس_جوب_ستور_دوكومينت` | `jobflow.core.schemas.JobStoreDocument` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور` | `jobflow.core.store.JobStore` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_أغلق` | `jobflow.core.store.JobStore.close` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_احذف_دوكس` | `jobflow.core.store.JobStore.remove_docs` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_جراوبي` | `jobflow.core.store.JobStore.groupby` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_جلب_اوتبوت` | `jobflow.core.store.JobStore.get_output` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_حدّث` | `jobflow.core.store.JobStore.update` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_عدد` | `jobflow.core.store.JobStore.count` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_فروم_قاموس_سبيك` | `jobflow.core.store.JobStore.from_dict_spec` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_فروم_ملف` | `jobflow.core.store.JobStore.from_file` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_كونيكت` | `jobflow.core.store.JobStore.connect` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_كويري` | `jobflow.core.store.JobStore.query` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_كويري_واحد` | `jobflow.core.store.JobStore.query_one` | دالة |
| `جوبفلو_كور_ستور_جوب_ستور_ينسور_فهرس` | `jobflow.core.store.JobStore.ensure_index` | دالة |
| `جوبفلو_كور_فلو_جلب_فلو` | `jobflow.core.flow.get_flow` | دالة |
| `جوبفلو_كور_فلو_جوب_وردير` | `jobflow.core.flow.JobOrder` | دالة |
| `جوبفلو_كور_فلو_ديكوراتيد_فلو` | `jobflow.core.flow.DecoratedFlow` | دالة |
| `جوبفلو_كور_فلو_فلو` | `jobflow.core.flow.Flow` | دالة |
| `جوبفلو_كور_فلو_فلو_2` | `jobflow.core.flow.flow` | دالة |
| `جوبفلو_كور_فلو_فلو_أضف_جوبس` | `jobflow.core.flow.Flow.add_jobs` | دالة |
| `جوبفلو_كور_فلو_فلو_أضف_هوستس_ويدس` | `jobflow.core.flow.Flow.add_hosts_uuids` | دالة |
| `جوبفلو_كور_فلو_فلو_ألحق_اسم` | `jobflow.core.flow.Flow.append_name` | دالة |
| `جوبفلو_كور_فلو_فلو_احذف_جوبس` | `jobflow.core.flow.Flow.remove_jobs` | دالة |
| `جوبفلو_كور_فلو_فلو_بويلد_كونتيكست` | `jobflow.core.flow.flow_build_context` | دالة |
| `جوبفلو_كور_فلو_فلو_حدّث_إعداد` | `jobflow.core.flow.Flow.update_config` | دالة |
| `جوبفلو_كور_فلو_فلو_حدّث_كوارجس` | `jobflow.core.flow.Flow.update_kwargs` | دالة |
| `جوبفلو_كور_فلو_فلو_حدّث_ماكير_كوارجس` | `jobflow.core.flow.Flow.update_maker_kwargs` | دالة |
| `جوبفلو_كور_فلو_فلو_حدّث_ميتاداتا` | `jobflow.core.flow.Flow.update_metadata` | دالة |
| `جوبفلو_كور_فلو_فلو_دراو_جراف` | `jobflow.core.flow.Flow.draw_graph` | دالة |
| `جوبفلو_كور_فلو_فلو_يتيرفلو` | `jobflow.core.flow.Flow.iterflow` | دالة |
| `جوبفلو_كور_ماكير_ريكورسيف_استدعاء` | `jobflow.core.maker.recursive_call` | دالة |
| `جوبفلو_كور_ماكير_ماكير` | `jobflow.core.maker.Maker` | دالة |
| `جوبفلو_كور_ماكير_ماكير_حدّث_كوارجس` | `jobflow.core.maker.Maker.update_kwargs` | دالة |
| `جوبفلو_كور_ماكير_ماكير_ماك` | `jobflow.core.maker.Maker.make` | دالة |
| `جوبفلو_ماناجيرس_لوكال_شغّل_لوكالي` | `jobflow.managers.local.run_locally` | دالة |
| `جوبفلو_وتيلس_أنواع_لينينت_يسوبكلاس` | `jobflow.utils.types.lenient_issubclass` | دالة |
| `جوبفلو_وتيلس_جد_جد_مفتاح` | `jobflow.utils.find.find_key` | دالة |
| `جوبفلو_وتيلس_جد_جد_مفتاح_قيمة` | `jobflow.utils.find.find_key_value` | دالة |
| `جوبفلو_وتيلس_جد_جلب_روت_لوكاتيونس` | `jobflow.utils.find.get_root_locations` | دالة |
| `جوبفلو_وتيلس_جد_حدّث_ين_ديكتيوناري` | `jobflow.utils.find.update_in_dictionary` | دالة |
| `جوبفلو_وتيلس_جد_ريبلاك_جوب_ور_فلو_ويث_اوتبوت` | `jobflow.utils.find.replace_job_or_flow_with_output` | دالة |
| `جوبفلو_وتيلس_جد_يحتوي_فلو_ور_جوب` | `jobflow.utils.find.contains_flow_or_job` | دالة |
| `جوبفلو_وتيلس_جراف_إلى_بيدوت` | `jobflow.utils.graph.to_pydot` | دالة |
| `جوبفلو_وتيلس_جراف_إلى_ميرميد` | `jobflow.utils.graph.to_mermaid` | دالة |
| `جوبفلو_وتيلس_جراف_دراو_جراف` | `jobflow.utils.graph.draw_graph` | دالة |
| `جوبفلو_وتيلس_جراف_يتيرجراف` | `jobflow.utils.graph.itergraph` | دالة |
| `جوبفلو_وتيلس_سجل_ينيتياليز_لوجير` | `jobflow.utils.log.initialize_logger` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_ابلي_مود` | `jobflow.utils.dict_mods.apply_mod` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس` | `jobflow.utils.dict_mods.DictMods` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_أضف_إلى_ضبط` | `jobflow.utils.dict_mods.DictMods.add_to_set` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_اسحب` | `jobflow.utils.dict_mods.DictMods.pop` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بوش` | `jobflow.utils.dict_mods.DictMods.push` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بوش_كل` | `jobflow.utils.dict_mods.DictMods.push_all` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بول` | `jobflow.utils.dict_mods.DictMods.pull` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بول_كل` | `jobflow.utils.dict_mods.DictMods.pull_all` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_رينام` | `jobflow.utils.dict_mods.DictMods.rename` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_ضبط` | `jobflow.utils.dict_mods.DictMods.set` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_ونسيت` | `jobflow.utils.dict_mods.DictMods.unset` | دالة |
| `جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_ينك` | `jobflow.utils.dict_mods.DictMods.inc` | دالة |
| `جوبفلو_وتيلس_ويد_جلب_تيميستامب_فروم_ويد` | `jobflow.utils.uid.get_timestamp_from_uid` | دالة |
| `جوبفلو_وتيلس_ويد_سويد` | `jobflow.utils.uid.suid` | دالة |
| `جوبفلو_وتيلس_ويد_سويد_2` | `jobflow.utils.uuid.suuid` | دالة |
| `جوبفلو_وتيلس_ينوم_قيمة_ينوم` | `jobflow.utils.enum.ValueEnum` | دالة |
| `جوبفلو_وتيلس_ينوم_قيمة_ينوم_اس_قاموس` | `jobflow.utils.enum.ValueEnum.as_dict` | دالة |
| `جوبفلو_سيتينجس_افتراضي_LOG_فورمات` | `jobflow.settings.DEFAULT_LOG_FORMAT` | ثابت |
| `جوبفلو_سيتينجس_افتراضي_إعداد_FILE_PATH` | `jobflow.settings.DEFAULT_CONFIG_FILE_PATH` | ثابت |
| `جوبفلو_سيتينجس_افتراضي_ديريكتوري_فورمات` | `jobflow.settings.DEFAULT_DIRECTORY_FORMAT` | ثابت |
| `جوبفلو_كور_فلو_TYPE_تشيكينج` | `jobflow.core.flow.TYPE_CHECKING` | ثابت |
