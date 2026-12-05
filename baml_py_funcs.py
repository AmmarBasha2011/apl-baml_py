"""مولّد تلقائياً — مكتبة baml_py لـ APL.

مكتبة baml_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية baml_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BAML_PY_FUNCS = {
    "بامل_بي_بامل_بي_HTTP_ريكويست": "baml_py.baml_py.HTTPRequest",
    "بامل_بي_بامل_بي_LLM_استدعاء": "baml_py.baml_py.LLMCall",
    "بامل_بي_بامل_بي_LLM_تدفق_استدعاء": "baml_py.baml_py.LLMStreamCall",
    "بامل_بي_بامل_بي_LLM_تدفق_استدعاء_س_ريسبونسيس": "baml_py.baml_py.LLMStreamCall.sse_responses",
    "بامل_بي_بامل_بي_SSE_ريسبونس": "baml_py.baml_py.SSEResponse",
    "بامل_بي_بامل_بي_SSE_ريسبونس_جسون": "baml_py.baml_py.SSEResponse.json",
    "بامل_بي_بامل_بي_ابورت_كونترولير": "baml_py.baml_py.AbortController",
    "بامل_بي_بامل_بي_ابورت_كونترولير_ابورت": "baml_py.baml_py.AbortController.abort",
    "بامل_بي_بامل_بي_بامل_اوديو_بي": "baml_py.baml_py.BamlAudioPy",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_اس_أساس_64": "baml_py.baml_py.BamlAudioPy.as_base64",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_اس_ورل": "baml_py.baml_py.BamlAudioPy.as_url",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_بامل_ديسيرياليز": "baml_py.baml_py.BamlAudioPy.baml_deserialize",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_بامل_سيرياليز": "baml_py.baml_py.BamlAudioPy.baml_serialize",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_فروم_أساس_64": "baml_py.baml_py.BamlAudioPy.from_base64",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_فروم_ورل": "baml_py.baml_py.BamlAudioPy.from_url",
    "بامل_بي_بامل_بي_بامل_اوديو_بي_هل_ورل": "baml_py.baml_py.BamlAudioPy.is_url",
    "بامل_بي_بامل_بي_بامل_بدف_بي": "baml_py.baml_py.BamlPdfPy",
    "بامل_بي_بامل_بي_بامل_بدف_بي_اس_أساس_64": "baml_py.baml_py.BamlPdfPy.as_base64",
    "بامل_بي_بامل_بي_بامل_بدف_بي_اس_ورل": "baml_py.baml_py.BamlPdfPy.as_url",
    "بامل_بي_بامل_بي_بامل_بدف_بي_بامل_ديسيرياليز": "baml_py.baml_py.BamlPdfPy.baml_deserialize",
    "بامل_بي_بامل_بي_بامل_بدف_بي_بامل_سيرياليز": "baml_py.baml_py.BamlPdfPy.baml_serialize",
    "بامل_بي_بامل_بي_بامل_بدف_بي_فروم_أساس_64": "baml_py.baml_py.BamlPdfPy.from_base64",
    "بامل_بي_بامل_بي_بامل_بدف_بي_فروم_ورل": "baml_py.baml_py.BamlPdfPy.from_url",
    "بامل_بي_بامل_بي_بامل_بدف_بي_هل_ورل": "baml_py.baml_py.BamlPdfPy.is_url",
    "بامل_بي_بامل_بي_بامل_رونتيم": "baml_py.baml_py.BamlRuntime",
    "بامل_بي_بامل_بي_بامل_رونتيم_إنشاء_كونتيكست_ماناجير": "baml_py.baml_py.BamlRuntime.create_context_manager",
    "بامل_بي_بامل_بي_بامل_رونتيم_استدعاء_فونكتيون": "baml_py.baml_py.BamlRuntime.call_function",
    "بامل_بي_بامل_بي_بامل_رونتيم_استدعاء_فونكتيون_تزامن": "baml_py.baml_py.BamlRuntime.call_function_sync",
    "بامل_بي_بامل_بي_بامل_رونتيم_بارس_لم_ريسبونس": "baml_py.baml_py.BamlRuntime.parse_llm_response",
    "بامل_بي_بامل_بي_بامل_رونتيم_بويلد_ريكويست": "baml_py.baml_py.BamlRuntime.build_request",
    "بامل_بي_بامل_بي_بامل_رونتيم_بويلد_ريكويست_تزامن": "baml_py.baml_py.BamlRuntime.build_request_sync",
    "بامل_بي_بامل_بي_بامل_رونتيم_تدفق_فونكتيون": "baml_py.baml_py.BamlRuntime.stream_function",
    "بامل_بي_بامل_بي_بامل_رونتيم_تدفق_فونكتيون_تزامن": "baml_py.baml_py.BamlRuntime.stream_function_sync",
    "بامل_بي_بامل_بي_بامل_رونتيم_درين_إحصاءات": "baml_py.baml_py.BamlRuntime.drain_stats",
    "بامل_بي_بامل_بي_بامل_رونتيم_ديساسيمبل": "baml_py.baml_py.BamlRuntime.disassemble",
    "بامل_بي_بامل_بي_بامل_رونتيم_ريسيت": "baml_py.baml_py.BamlRuntime.reset",
    "بامل_بي_بامل_بي_بامل_رونتيم_ضبط_سجل_يفينت_رد_نداء": "baml_py.baml_py.BamlRuntime.set_log_event_callback",
    "بامل_بي_بامل_بي_بامل_رونتيم_فروم_ديريكتوري": "baml_py.baml_py.BamlRuntime.from_directory",
    "بامل_بي_بامل_بي_بامل_رونتيم_فروم_فيليس": "baml_py.baml_py.BamlRuntime.from_files",
    "بامل_بي_بامل_بي_بامل_رونتيم_فلوش": "baml_py.baml_py.BamlRuntime.flush",
    "بامل_بي_بامل_بي_بامل_سبان": "baml_py.baml_py.BamlSpan",
    "بامل_بي_بامل_بي_بامل_سبان_جديد": "baml_py.baml_py.BamlSpan.new",
    "بامل_بي_بامل_بي_بامل_سبان_فينيش": "baml_py.baml_py.BamlSpan.finish",
    "بامل_بي_بامل_بي_بامل_فيديو_بي": "baml_py.baml_py.BamlVideoPy",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_اس_أساس_64": "baml_py.baml_py.BamlVideoPy.as_base64",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_اس_ورل": "baml_py.baml_py.BamlVideoPy.as_url",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_بامل_ديسيرياليز": "baml_py.baml_py.BamlVideoPy.baml_deserialize",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_بامل_سيرياليز": "baml_py.baml_py.BamlVideoPy.baml_serialize",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_فروم_أساس_64": "baml_py.baml_py.BamlVideoPy.from_base64",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_فروم_ورل": "baml_py.baml_py.BamlVideoPy.from_url",
    "بامل_بي_بامل_بي_بامل_فيديو_بي_هل_ورل": "baml_py.baml_py.BamlVideoPy.is_url",
    "بامل_بي_بامل_بي_بامل_يماج_بي": "baml_py.baml_py.BamlImagePy",
    "بامل_بي_بامل_بي_بامل_يماج_بي_اس_أساس_64": "baml_py.baml_py.BamlImagePy.as_base64",
    "بامل_بي_بامل_بي_بامل_يماج_بي_اس_ورل": "baml_py.baml_py.BamlImagePy.as_url",
    "بامل_بي_بامل_بي_بامل_يماج_بي_بامل_ديسيرياليز": "baml_py.baml_py.BamlImagePy.baml_deserialize",
    "بامل_بي_بامل_بي_بامل_يماج_بي_بامل_سيرياليز": "baml_py.baml_py.BamlImagePy.baml_serialize",
    "بامل_بي_بامل_بي_بامل_يماج_بي_فروم_أساس_64": "baml_py.baml_py.BamlImagePy.from_base64",
    "بامل_بي_بامل_بي_بامل_يماج_بي_فروم_ورل": "baml_py.baml_py.BamlImagePy.from_url",
    "بامل_بي_بامل_بي_بامل_يماج_بي_هل_ورل": "baml_py.baml_py.BamlImagePy.is_url",
    "بامل_بي_بامل_بي_تدفق_تيمينج": "baml_py.baml_py.StreamTiming",
    "بامل_بي_بامل_بي_تزامن_فونكتيون_نتيجة_تدفق": "baml_py.baml_py.SyncFunctionResultStream",
    "بامل_بي_بامل_بي_تزامن_فونكتيون_نتيجة_تدفق_دون": "baml_py.baml_py.SyncFunctionResultStream.done",
    "بامل_بي_بامل_بي_تزامن_فونكتيون_نتيجة_تدفق_عند_يفينت": "baml_py.baml_py.SyncFunctionResultStream.on_event",
    "بامل_بي_بامل_بي_تيمينج": "baml_py.baml_py.Timing",
    "بامل_بي_بامل_بي_رونتيم_كونتيكست_ماناجير": "baml_py.baml_py.RuntimeContextManager",
    "بامل_بي_بامل_بي_رونتيم_كونتيكست_ماناجير_ديب_كلون": "baml_py.baml_py.RuntimeContextManager.deep_clone",
    "بامل_بي_بامل_بي_رونتيم_كونتيكست_ماناجير_كونتيكست_ديبث": "baml_py.baml_py.RuntimeContextManager.context_depth",
    "بامل_بي_بامل_بي_رونتيم_كونتيكست_ماناجير_وبسيرت_تاجس": "baml_py.baml_py.RuntimeContextManager.upsert_tags",
    "بامل_بي_بامل_بي_فونكتيون_سجل": "baml_py.baml_py.FunctionLog",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة": "baml_py.baml_py.FunctionResult",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة_تدفق": "baml_py.baml_py.FunctionResultStream",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة_تدفق_دون": "baml_py.baml_py.FunctionResultStream.done",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة_تدفق_عند_يفينت": "baml_py.baml_py.FunctionResultStream.on_event",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة_كاست_إلى": "baml_py.baml_py.FunctionResult.cast_to",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة_هل_وك": "baml_py.baml_py.FunctionResult.is_ok",
    "بامل_بي_بامل_بي_فونكتيون_نتيجة_ونستابل_ينتيرنال_ريبر": "baml_py.baml_py.FunctionResult.unstable_internal_repr",
    "بامل_بي_بامل_بي_فيلد_نوع": "baml_py.baml_py.FieldType",
    "بامل_بي_بامل_بي_فيلد_نوع_قائمة": "baml_py.baml_py.FieldType.list",
    "بامل_بي_بامل_بي_فيلد_نوع_وبتيونال": "baml_py.baml_py.FieldType.optional",
    "بامل_بي_بامل_بي_كلاس_بروبيرتي_بويلدير": "baml_py.baml_py.ClassPropertyBuilder",
    "بامل_بي_بامل_بي_كلاس_بروبيرتي_بويلدير_الياس": "baml_py.baml_py.ClassPropertyBuilder.alias",
    "بامل_بي_بامل_بي_كلاس_بروبيرتي_بويلدير_جلب_نوع": "baml_py.baml_py.ClassPropertyBuilder.get_type",
    "بامل_بي_بامل_بي_كلاس_بروبيرتي_بويلدير_ديسكريبتيون": "baml_py.baml_py.ClassPropertyBuilder.description",
    "بامل_بي_بامل_بي_كلاس_بروبيرتي_بويلدير_نوع": "baml_py.baml_py.ClassPropertyBuilder.type",
    "بامل_بي_بامل_بي_كلاس_بويلدير": "baml_py.baml_py.ClassBuilder",
    "بامل_بي_بامل_بي_كلاس_بويلدير_احذف_بروبيرتي": "baml_py.baml_py.ClassBuilder.remove_property",
    "بامل_بي_بامل_بي_كلاس_بويلدير_بروبيرتي": "baml_py.baml_py.ClassBuilder.property",
    "بامل_بي_بامل_بي_كلاس_بويلدير_ريسيت": "baml_py.baml_py.ClassBuilder.reset",
    "بامل_بي_بامل_بي_كلاس_بويلدير_فيلد": "baml_py.baml_py.ClassBuilder.field",
    "بامل_بي_بامل_بي_كلاس_بويلدير_قائمة_بروبيرتيس": "baml_py.baml_py.ClassBuilder.list_properties",
    "بامل_بي_بامل_بي_كلينت_ريجيستري": "baml_py.baml_py.ClientRegistry",
    "بامل_بي_بامل_بي_كلينت_ريجيستري_أضف_لم_كلينت": "baml_py.baml_py.ClientRegistry.add_llm_client",
    "بامل_بي_بامل_بي_كلينت_ريجيستري_ضبط_بريماري": "baml_py.baml_py.ClientRegistry.set_primary",
    "بامل_بي_بامل_بي_كوليكتور": "baml_py.baml_py.Collector",
    "بامل_بي_بامل_بي_كوليكتور_امسح": "baml_py.baml_py.Collector.clear",
    "بامل_بي_بامل_بي_كوليكتور_يد": "baml_py.baml_py.Collector.id",
    "بامل_بي_بامل_بي_نوع_بويلدير": "baml_py.baml_py.TypeBuilder",
    "بامل_بي_بامل_بي_نوع_بويلدير_أضف_بامل": "baml_py.baml_py.TypeBuilder.add_baml",
    "بامل_بي_بامل_بي_نوع_بويلدير_اتحاد": "baml_py.baml_py.TypeBuilder.union",
    "بامل_بي_بامل_بي_نوع_بويلدير_ريسيت": "baml_py.baml_py.TypeBuilder.reset",
    "بامل_بي_بامل_بي_نوع_بويلدير_صحيح": "baml_py.baml_py.TypeBuilder.int",
    "بامل_بي_بامل_بي_نوع_بويلدير_طبّق": "baml_py.baml_py.TypeBuilder.map",
    "بامل_بي_بامل_بي_نوع_بويلدير_عشري": "baml_py.baml_py.TypeBuilder.float",
    "بامل_بي_بامل_بي_نوع_بويلدير_قائمة": "baml_py.baml_py.TypeBuilder.list",
    "بامل_بي_بامل_بي_نوع_بويلدير_كلاس": "baml_py.baml_py.TypeBuilder.class_",
    "بامل_بي_بامل_بي_نوع_بويلدير_ليتيرال_صحيح": "baml_py.baml_py.TypeBuilder.literal_int",
    "بامل_بي_بامل_بي_نوع_بويلدير_ليتيرال_منطقي": "baml_py.baml_py.TypeBuilder.literal_bool",
    "بامل_بي_بامل_بي_نوع_بويلدير_ليتيرال_نص": "baml_py.baml_py.TypeBuilder.literal_string",
    "بامل_بي_بامل_بي_نوع_بويلدير_منطقي": "baml_py.baml_py.TypeBuilder.bool",
    "بامل_بي_بامل_بي_نوع_بويلدير_نص": "baml_py.baml_py.TypeBuilder.string",
    "بامل_بي_بامل_بي_نوع_بويلدير_نول": "baml_py.baml_py.TypeBuilder.null",
    "بامل_بي_بامل_بي_نوع_بويلدير_وبتيونال": "baml_py.baml_py.TypeBuilder.optional",
    "بامل_بي_بامل_بي_نوع_بويلدير_ينوم": "baml_py.baml_py.TypeBuilder.enum",
    "بامل_بي_بامل_بي_وساج": "baml_py.baml_py.Usage",
    "بامل_بي_بامل_بي_ينوم_بويلدير": "baml_py.baml_py.EnumBuilder",
    "بامل_بي_بامل_بي_ينوم_بويلدير_الياس": "baml_py.baml_py.EnumBuilder.alias",
    "بامل_بي_بامل_بي_ينوم_بويلدير_فيلد": "baml_py.baml_py.EnumBuilder.field",
    "بامل_بي_بامل_بي_ينوم_بويلدير_قيمة": "baml_py.baml_py.EnumBuilder.value",
    "بامل_بي_بامل_بي_ينوم_قيمة_بويلدير": "baml_py.baml_py.EnumValueBuilder",
    "بامل_بي_بامل_بي_ينوم_قيمة_بويلدير_الياس": "baml_py.baml_py.EnumValueBuilder.alias",
    "بامل_بي_بامل_بي_ينوم_قيمة_بويلدير_ديسكريبتيون": "baml_py.baml_py.EnumValueBuilder.description",
    "بامل_بي_بامل_بي_ينوم_قيمة_بويلدير_سكيب": "baml_py.baml_py.EnumValueBuilder.skip",
    "بامل_بي_تدفق_بامل_تدفق": "baml_py.stream.BamlStream",
    "بامل_بي_تدفق_بامل_تدفق_ثريدينج_تارجيت": "baml_py.stream.BamlStream.threading_target",
    "بامل_بي_تدفق_بامل_تدفق_جلب_فينال_ريسبونس": "baml_py.stream.BamlStream.get_final_response",
    "بامل_بي_تدفق_بامل_تزامن_تدفق": "baml_py.stream.BamlSyncStream",
    "بامل_بي_تدفق_بامل_تزامن_تدفق_جلب_فينال_ريسبونس": "baml_py.stream.BamlSyncStream.get_final_response",
    "بامل_بي_ساف_يمبورت_ينسور_بامل_بي_يمبورت": "baml_py.safe_import.EnsureBamlPyImport",
    "بامل_بي_ساف_يمبورت_ينسور_بامل_بي_يمبورت_ريس_فيرسيون_خطأ": "baml_py.safe_import.EnsureBamlPyImport.raise_version_error",
    "بامل_بي_ساف_يمبورت_ينسور_بامل_بي_يمبورت_ريس_يف_ينكومباتيبل_فيرسيون": "baml_py.safe_import.EnsureBamlPyImport.raise_if_incompatible_version",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير": "baml_py.ctx_manager.CtxManager",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_الو_ريسيت": "baml_py.ctx_manager.CtxManager.allow_reset",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_بدء_تراك_اسينك": "baml_py.ctx_manager.CtxManager.start_trace_async",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_بدء_تراك_تزامن": "baml_py.ctx_manager.CtxManager.start_trace_sync",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_تراك_فن": "baml_py.ctx_manager.CtxManager.trace_fn",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_جلب": "baml_py.ctx_manager.CtxManager.get",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_ريسيت": "baml_py.ctx_manager.CtxManager.reset",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_عند_سجل_يفينت": "baml_py.ctx_manager.CtxManager.on_log_event",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_فلوش": "baml_py.ctx_manager.CtxManager.flush",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_كلون_كونتيكست": "baml_py.ctx_manager.CtxManager.clone_context",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_نهاية_تراك": "baml_py.ctx_manager.CtxManager.end_trace",
    "بامل_بي_كتكس_ماناجير_كتكس_ماناجير_وبسيرت_تاجس": "baml_py.ctx_manager.CtxManager.upsert_tags",
    "بامل_بي_كتكس_ماناجير_كورينت_ثريد_يد": "baml_py.ctx_manager.current_thread_id",
    "بامل_بي_نوع_بويلدير_جديد_كلاس_بويلدير": "baml_py.type_builder.NewClassBuilder",
    "بامل_بي_نوع_بويلدير_جديد_كلاس_بويلدير_أضف_بروبيرتي": "baml_py.type_builder.NewClassBuilder.add_property",
    "بامل_بي_نوع_بويلدير_جديد_كلاس_بويلدير_احذف_بروبيرتي": "baml_py.type_builder.NewClassBuilder.remove_property",
    "بامل_بي_نوع_بويلدير_جديد_كلاس_بويلدير_ريسيت": "baml_py.type_builder.NewClassBuilder.reset",
    "بامل_بي_نوع_بويلدير_جديد_كلاس_بويلدير_قائمة_بروبيرتيس": "baml_py.type_builder.NewClassBuilder.list_properties",
    "بامل_بي_نوع_بويلدير_جديد_كلاس_بويلدير_نوع": "baml_py.type_builder.NewClassBuilder.type",
    "بامل_بي_نوع_بويلدير_جديد_ينوم_بويلدير": "baml_py.type_builder.NewEnumBuilder",
    "بامل_بي_نوع_بويلدير_جديد_ينوم_بويلدير_أضف_قيمة": "baml_py.type_builder.NewEnumBuilder.add_value",
    "بامل_بي_نوع_بويلدير_جديد_ينوم_بويلدير_قائمة_قيم": "baml_py.type_builder.NewEnumBuilder.list_values",
    "بامل_بي_نوع_بويلدير_جديد_ينوم_بويلدير_نوع": "baml_py.type_builder.NewEnumBuilder.type",
    "بامل_بي_نوع_بويلدير_جديد_ينوم_قيم": "baml_py.type_builder.NewEnumValues",
    "بامل_بي_نوع_بويلدير_كلاس_بروبيرتي_بويلدير": "baml_py.type_builder.ClassPropertyBuilder",
    "بامل_بي_نوع_بويلدير_كلاس_بروبيرتي_بويلدير_الياس": "baml_py.type_builder.ClassPropertyBuilder.alias",
    "بامل_بي_نوع_بويلدير_كلاس_بروبيرتي_بويلدير_ديسكريبتيون": "baml_py.type_builder.ClassPropertyBuilder.description",
    "بامل_بي_نوع_بويلدير_كلاس_بروبيرتي_فيوير": "baml_py.type_builder.ClassPropertyViewer",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير": "baml_py.type_builder.TypeBuilder",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_أضف_بامل": "baml_py.type_builder.TypeBuilder.add_baml",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_أضف_كلاس": "baml_py.type_builder.TypeBuilder.add_class",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_أضف_ينوم": "baml_py.type_builder.TypeBuilder.add_enum",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_اتحاد": "baml_py.type_builder.TypeBuilder.union",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_ريسيت": "baml_py.type_builder.TypeBuilder.reset",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_صحيح": "baml_py.type_builder.TypeBuilder.int",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_طبّق": "baml_py.type_builder.TypeBuilder.map",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_عشري": "baml_py.type_builder.TypeBuilder.float",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_قائمة": "baml_py.type_builder.TypeBuilder.list",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_ليتيرال_صحيح": "baml_py.type_builder.TypeBuilder.literal_int",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_ليتيرال_منطقي": "baml_py.type_builder.TypeBuilder.literal_bool",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_ليتيرال_نص": "baml_py.type_builder.TypeBuilder.literal_string",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_منطقي": "baml_py.type_builder.TypeBuilder.bool",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_نص": "baml_py.type_builder.TypeBuilder.string",
    "بامل_بي_نوع_بويلدير_نوع_بويلدير_نول": "baml_py.type_builder.TypeBuilder.null",
    "بامل_بي_نوع_بويلدير_ينوم_قيمة_فيوير": "baml_py.type_builder.EnumValueViewer",
    "بامل_بي_ينتيرنال_مونكيباتش_بامل_فاليداتيون_خطأ": "baml_py.internal_monkeypatch.BamlValidationError",
    "بامل_بي_ينتيرنال_مونكيباتش_بامل_كلينت_فينيش_ريسون_خطأ": "baml_py.internal_monkeypatch.BamlClientFinishReasonError",
    "بامل_بي_ينتيرنال_مونكيباتش_بامل_كلينت_هتب_خطأ": "baml_py.internal_monkeypatch.BamlClientHttpError",
    "بامل_بي_ينتيرنال_مونكيباتش_بامل_مهلة_خطأ": "baml_py.internal_monkeypatch.BamlTimeoutError",
}

BAML_PY_CONSTS = {
}

IMPORT_MODULES = ['baml_py', 'baml_py.baml_py', 'baml_py.ctx_manager', 'baml_py.internal_monkeypatch', 'baml_py.safe_import', 'baml_py.stream', 'baml_py.type_builder']
IMPORT_CHECK = r"(?<![\w.])(?:baml_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BAML_PY_HELP = [
    "# baml_py - مكتبة baml_py للغة APL",
]

_BAML_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _baml_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BAML_PY_CONSTS:
        return BAML_PY_CONSTS[word]
    if word in BAML_PY_FUNCS:
        return BAML_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BAML_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BAML_PY_TOKEN.sub(_baml_py_replace, text)
