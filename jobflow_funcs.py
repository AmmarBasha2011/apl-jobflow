"""مولّد تلقائياً — مكتبة jobflow لـ APL.

مكتبة jobflow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jobflow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JOBFLOW_FUNCS = {
    "جوبفلو_سيتينجس_جوبفلو_سيتينجس": "jobflow.settings.JobflowSettings",
    "جوبفلو_سيتينجس_جوبفلو_سيتينجس_حمّل_افتراضي_سيتينجس": "jobflow.settings.JobflowSettings.load_default_settings",
    "جوبفلو_كور_جوب_ابلي_ستشيما": "jobflow.core.job.apply_schema",
    "جوبفلو_كور_جوب_باس_ماناجير_إعداد": "jobflow.core.job.pass_manager_config",
    "جوبفلو_كور_جوب_بريبار_ريبلاك": "jobflow.core.job.prepare_replace",
    "جوبفلو_كور_جوب_جوب": "jobflow.core.job.Job",
    "جوبفلو_كور_جوب_جوب_2": "jobflow.core.job.job",
    "جوبفلو_كور_جوب_جوب_أضف_هوستس_ويدس": "jobflow.core.job.Job.add_hosts_uuids",
    "جوبفلو_كور_جوب_جوب_ألحق_اسم": "jobflow.core.job.Job.append_name",
    "جوبفلو_كور_جوب_جوب_إعداد": "jobflow.core.job.JobConfig",
    "جوبفلو_كور_جوب_جوب_اس_قاموس": "jobflow.core.job.Job.as_dict",
    "جوبفلو_كور_جوب_جوب_حدّث_إعداد": "jobflow.core.job.Job.update_config",
    "جوبفلو_كور_جوب_جوب_حدّث_كوارجس": "jobflow.core.job.Job.update_kwargs",
    "جوبفلو_كور_جوب_جوب_حدّث_ماكير_كوارجس": "jobflow.core.job.Job.update_maker_kwargs",
    "جوبفلو_كور_جوب_جوب_حدّث_ميتاداتا": "jobflow.core.job.Job.update_metadata",
    "جوبفلو_كور_جوب_جوب_ريسولف_ارجس": "jobflow.core.job.Job.resolve_args",
    "جوبفلو_كور_جوب_جوب_شغّل": "jobflow.core.job.Job.run",
    "جوبفلو_كور_جوب_جوب_ضبط_ويد": "jobflow.core.job.Job.set_uuid",
    "جوبفلو_كور_جوب_ريسبونس": "jobflow.core.job.Response",
    "جوبفلو_كور_جوب_ريسبونس_فروم_جوب_ريتورنس": "jobflow.core.job.Response.from_job_returns",
    "جوبفلو_كور_جوب_ستور_ينبوتس": "jobflow.core.job.store_inputs",
    "جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك": "jobflow.core.reference.OutputReference",
    "جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك_اس_قاموس": "jobflow.core.reference.OutputReference.as_dict",
    "جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك_ريسولف": "jobflow.core.reference.OutputReference.resolve",
    "جوبفلو_كور_ريفيرينك_اوتبوت_ريفيرينك_ضبط_ويد": "jobflow.core.reference.OutputReference.set_uuid",
    "جوبفلو_كور_ريفيرينك_جد_اند_جلب_ريفيرينسيس": "jobflow.core.reference.find_and_get_references",
    "جوبفلو_كور_ريفيرينك_جد_اند_ريسولف_ريفيرينسيس": "jobflow.core.reference.find_and_resolve_references",
    "جوبفلو_كور_ريفيرينك_ريسولف_ريفيرينسيس": "jobflow.core.reference.resolve_references",
    "جوبفلو_كور_ريفيرينك_ريسولفيد_ريفيرينك": "jobflow.core.reference.ResolvedReference",
    "جوبفلو_كور_ريفيرينك_عند_ميسينج": "jobflow.core.reference.OnMissing",
    "جوبفلو_كور_ريفيرينك_فاليدات_ستشيما_اكسيس": "jobflow.core.reference.validate_schema_access",
    "جوبفلو_كور_ريفيرينك_يملك_بروبيرتي_ليك": "jobflow.core.reference.has_property_like",
    "جوبفلو_كور_ستشيماس_جوب_ستور_دوكومينت": "jobflow.core.schemas.JobStoreDocument",
    "جوبفلو_كور_ستور_جوب_ستور": "jobflow.core.store.JobStore",
    "جوبفلو_كور_ستور_جوب_ستور_أغلق": "jobflow.core.store.JobStore.close",
    "جوبفلو_كور_ستور_جوب_ستور_احذف_دوكس": "jobflow.core.store.JobStore.remove_docs",
    "جوبفلو_كور_ستور_جوب_ستور_جراوبي": "jobflow.core.store.JobStore.groupby",
    "جوبفلو_كور_ستور_جوب_ستور_جلب_اوتبوت": "jobflow.core.store.JobStore.get_output",
    "جوبفلو_كور_ستور_جوب_ستور_حدّث": "jobflow.core.store.JobStore.update",
    "جوبفلو_كور_ستور_جوب_ستور_عدد": "jobflow.core.store.JobStore.count",
    "جوبفلو_كور_ستور_جوب_ستور_فروم_قاموس_سبيك": "jobflow.core.store.JobStore.from_dict_spec",
    "جوبفلو_كور_ستور_جوب_ستور_فروم_ملف": "jobflow.core.store.JobStore.from_file",
    "جوبفلو_كور_ستور_جوب_ستور_كونيكت": "jobflow.core.store.JobStore.connect",
    "جوبفلو_كور_ستور_جوب_ستور_كويري": "jobflow.core.store.JobStore.query",
    "جوبفلو_كور_ستور_جوب_ستور_كويري_واحد": "jobflow.core.store.JobStore.query_one",
    "جوبفلو_كور_ستور_جوب_ستور_ينسور_فهرس": "jobflow.core.store.JobStore.ensure_index",
    "جوبفلو_كور_فلو_جلب_فلو": "jobflow.core.flow.get_flow",
    "جوبفلو_كور_فلو_جوب_وردير": "jobflow.core.flow.JobOrder",
    "جوبفلو_كور_فلو_ديكوراتيد_فلو": "jobflow.core.flow.DecoratedFlow",
    "جوبفلو_كور_فلو_فلو": "jobflow.core.flow.Flow",
    "جوبفلو_كور_فلو_فلو_2": "jobflow.core.flow.flow",
    "جوبفلو_كور_فلو_فلو_أضف_جوبس": "jobflow.core.flow.Flow.add_jobs",
    "جوبفلو_كور_فلو_فلو_أضف_هوستس_ويدس": "jobflow.core.flow.Flow.add_hosts_uuids",
    "جوبفلو_كور_فلو_فلو_ألحق_اسم": "jobflow.core.flow.Flow.append_name",
    "جوبفلو_كور_فلو_فلو_احذف_جوبس": "jobflow.core.flow.Flow.remove_jobs",
    "جوبفلو_كور_فلو_فلو_بويلد_كونتيكست": "jobflow.core.flow.flow_build_context",
    "جوبفلو_كور_فلو_فلو_حدّث_إعداد": "jobflow.core.flow.Flow.update_config",
    "جوبفلو_كور_فلو_فلو_حدّث_كوارجس": "jobflow.core.flow.Flow.update_kwargs",
    "جوبفلو_كور_فلو_فلو_حدّث_ماكير_كوارجس": "jobflow.core.flow.Flow.update_maker_kwargs",
    "جوبفلو_كور_فلو_فلو_حدّث_ميتاداتا": "jobflow.core.flow.Flow.update_metadata",
    "جوبفلو_كور_فلو_فلو_دراو_جراف": "jobflow.core.flow.Flow.draw_graph",
    "جوبفلو_كور_فلو_فلو_يتيرفلو": "jobflow.core.flow.Flow.iterflow",
    "جوبفلو_كور_ماكير_ريكورسيف_استدعاء": "jobflow.core.maker.recursive_call",
    "جوبفلو_كور_ماكير_ماكير": "jobflow.core.maker.Maker",
    "جوبفلو_كور_ماكير_ماكير_حدّث_كوارجس": "jobflow.core.maker.Maker.update_kwargs",
    "جوبفلو_كور_ماكير_ماكير_ماك": "jobflow.core.maker.Maker.make",
    "جوبفلو_ماناجيرس_لوكال_شغّل_لوكالي": "jobflow.managers.local.run_locally",
    "جوبفلو_وتيلس_أنواع_لينينت_يسوبكلاس": "jobflow.utils.types.lenient_issubclass",
    "جوبفلو_وتيلس_جد_جد_مفتاح": "jobflow.utils.find.find_key",
    "جوبفلو_وتيلس_جد_جد_مفتاح_قيمة": "jobflow.utils.find.find_key_value",
    "جوبفلو_وتيلس_جد_جلب_روت_لوكاتيونس": "jobflow.utils.find.get_root_locations",
    "جوبفلو_وتيلس_جد_حدّث_ين_ديكتيوناري": "jobflow.utils.find.update_in_dictionary",
    "جوبفلو_وتيلس_جد_ريبلاك_جوب_ور_فلو_ويث_اوتبوت": "jobflow.utils.find.replace_job_or_flow_with_output",
    "جوبفلو_وتيلس_جد_يحتوي_فلو_ور_جوب": "jobflow.utils.find.contains_flow_or_job",
    "جوبفلو_وتيلس_جراف_إلى_بيدوت": "jobflow.utils.graph.to_pydot",
    "جوبفلو_وتيلس_جراف_إلى_ميرميد": "jobflow.utils.graph.to_mermaid",
    "جوبفلو_وتيلس_جراف_دراو_جراف": "jobflow.utils.graph.draw_graph",
    "جوبفلو_وتيلس_جراف_يتيرجراف": "jobflow.utils.graph.itergraph",
    "جوبفلو_وتيلس_سجل_ينيتياليز_لوجير": "jobflow.utils.log.initialize_logger",
    "جوبفلو_وتيلس_قاموس_مودس_ابلي_مود": "jobflow.utils.dict_mods.apply_mod",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس": "jobflow.utils.dict_mods.DictMods",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_أضف_إلى_ضبط": "jobflow.utils.dict_mods.DictMods.add_to_set",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_اسحب": "jobflow.utils.dict_mods.DictMods.pop",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بوش": "jobflow.utils.dict_mods.DictMods.push",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بوش_كل": "jobflow.utils.dict_mods.DictMods.push_all",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بول": "jobflow.utils.dict_mods.DictMods.pull",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_بول_كل": "jobflow.utils.dict_mods.DictMods.pull_all",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_رينام": "jobflow.utils.dict_mods.DictMods.rename",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_ضبط": "jobflow.utils.dict_mods.DictMods.set",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_ونسيت": "jobflow.utils.dict_mods.DictMods.unset",
    "جوبفلو_وتيلس_قاموس_مودس_قاموس_مودس_ينك": "jobflow.utils.dict_mods.DictMods.inc",
    "جوبفلو_وتيلس_ويد_جلب_تيميستامب_فروم_ويد": "jobflow.utils.uid.get_timestamp_from_uid",
    "جوبفلو_وتيلس_ويد_سويد": "jobflow.utils.uid.suid",
    "جوبفلو_وتيلس_ويد_سويد_2": "jobflow.utils.uuid.suuid",
    "جوبفلو_وتيلس_ينوم_قيمة_ينوم": "jobflow.utils.enum.ValueEnum",
    "جوبفلو_وتيلس_ينوم_قيمة_ينوم_اس_قاموس": "jobflow.utils.enum.ValueEnum.as_dict",
}

JOBFLOW_CONSTS = {
    "جوبفلو_سيتينجس_افتراضي_LOG_فورمات": "jobflow.settings.DEFAULT_LOG_FORMAT",
    "جوبفلو_سيتينجس_افتراضي_إعداد_FILE_PATH": "jobflow.settings.DEFAULT_CONFIG_FILE_PATH",
    "جوبفلو_سيتينجس_افتراضي_ديريكتوري_فورمات": "jobflow.settings.DEFAULT_DIRECTORY_FORMAT",
    "جوبفلو_كور_فلو_TYPE_تشيكينج": "jobflow.core.flow.TYPE_CHECKING",
}

IMPORT_MODULES = ['jobflow', 'jobflow.core.flow', 'jobflow.core.job', 'jobflow.core.maker', 'jobflow.core.reference', 'jobflow.core.schemas', 'jobflow.core.store', 'jobflow.managers.local', 'jobflow.settings', 'jobflow.utils.dict_mods', 'jobflow.utils.enum', 'jobflow.utils.find', 'jobflow.utils.graph', 'jobflow.utils.log', 'jobflow.utils.types', 'jobflow.utils.uid', 'jobflow.utils.uuid']
IMPORT_CHECK = r"(?<![\w.])(?:jobflow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JOBFLOW_HELP = [
    "# jobflow - مكتبة jobflow للغة APL",
]

_JOBFLOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jobflow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JOBFLOW_CONSTS:
        return JOBFLOW_CONSTS[word]
    if word in JOBFLOW_FUNCS:
        return JOBFLOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JOBFLOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JOBFLOW_TOKEN.sub(_jobflow_replace, text)
