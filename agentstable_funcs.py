"""مولّد تلقائياً — مكتبة agentstable لـ APL.

مكتبة agentstable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentstable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTSTABLE_FUNCS = {
    "اجينتستابل_اكتيون_جينيراتور_اجينتس_جسون_ستشيما_فاليداتور": "agentstable.action_generator.agents_json_schema_validator",
    "اجينتستابل_اكتيون_جينيراتور_افتح_AI_اكتيون_جينيراتور": "agentstable.action_generator.OpenAIActionGenerator",
    "اجينتستابل_اكتيون_جينيراتور_افتح_AI_اكتيون_جينيراتور_جينيرات_فروم_كويري": "agentstable.action_generator.OpenAIActionGenerator.generate_from_query",
    "اجينتستابل_اكتيون_جينيراتور_افتح_AI_اكتيون_جينيراتور_كلاريفي_كويري": "agentstable.action_generator.OpenAIActionGenerator.clarify_query",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور": "agentstable.action_generator.ActionGenerator",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_تراك_وساج": "agentstable.action_generator.ActionGenerator.track_usage",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_جينيرات_فروم_كويري": "agentstable.action_generator.ActionGenerator.generate_from_query",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_جينيرات_ويث_كلاريفيكاتيون": "agentstable.action_generator.ActionGenerator.generate_with_clarification",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_ريبير_ستشيما_يف_نيديد": "agentstable.action_generator.ActionGenerator.repair_schema_if_needed",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_فاليدات_ستشيما": "agentstable.action_generator.ActionGenerator.validate_schema",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_فورمات_ستشيما": "agentstable.action_generator.ActionGenerator.format_schema",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_كلاريفي_كويري": "agentstable.action_generator.ActionGenerator.clarify_query",
    "اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_كونفيرت_إلى_اكتيون_سيرفيك": "agentstable.action_generator.ActionGenerator.convert_to_action_service",
    "اجينتستابل_اكتيون_جينيراتور_انثروبيك_اكتيون_جينيراتور": "agentstable.action_generator.AnthropicActionGenerator",
    "اجينتستابل_اكتيون_جينيراتور_انثروبيك_اكتيون_جينيراتور_جينيرات_فروم_كويري": "agentstable.action_generator.AnthropicActionGenerator.generate_from_query",
    "اجينتستابل_اكتيون_جينيراتور_انثروبيك_اكتيون_جينيراتور_كلاريفي_كويري": "agentstable.action_generator.AnthropicActionGenerator.clarify_query",
    "اجينتستابل_اكتيون_جينيراتور_جلب_ستشيما_فاليداتيون_يرورس": "agentstable.action_generator.get_schema_validation_errors",
    "اجينتستابل_اكتيون_جينيراتور_ريبير_ستشيما": "agentstable.action_generator.repair_schema",
    "اجينتستابل_اكتيون_جينيراتور_كونفيرت_إلى_اكتيون_سيرفيك_فورمات": "agentstable.action_generator.convert_to_action_service_format",
    "اجينتستابل_انثروبيك_تولس_بارس_انثروبيك_ارجومينتس": "agentstable.anthropic_tools.parse_anthropic_arguments",
    "اجينتستابل_انثروبيك_تولس_جلب_انثروبيك_تولس": "agentstable.anthropic_tools.get_anthropic_tools",
    "اجينتستابل_انثروبيك_تولس_يكستراكت_انثروبيك_تول_كالس": "agentstable.anthropic_tools.extract_anthropic_tool_calls",
    "اجينتستابل_اوث_ابي_مفتاح_اوث": "agentstable.auth.ApiKeyAuth",
    "اجينتستابل_اوث_ابي_مفتاح_اوث_جلب_هيديرس": "agentstable.auth.ApiKeyAuth.get_headers",
    "اجينتستابل_اوث_اوث": "agentstable.auth.Auth",
    "اجينتستابل_اوث_اوث_جلب_هيديرس": "agentstable.auth.Auth.get_headers",
    "اجينتستابل_اوث_باسيك_اوث": "agentstable.auth.BasicAuth",
    "اجينتستابل_اوث_باسيك_اوث_جلب_هيديرس": "agentstable.auth.BasicAuth.get_headers",
    "اجينتستابل_اوث_بيرير_اوث": "agentstable.auth.BearerAuth",
    "اجينتستابل_اوث_بيرير_اوث_جلب_هيديرس": "agentstable.auth.BearerAuth.get_headers",
    "اجينتستابل_اوث_نو_اوث": "agentstable.auth.NoAuth",
    "اجينتستابل_اوث_نو_اوث_جلب_هيديرس": "agentstable.auth.NoAuth.get_headers",
    "اجينتستابل_باراليل_يكسيكوت_اكتيونس_باراليل": "agentstable.parallel.execute_actions_parallel",
    "اجينتستابل_باراليل_يكسيكوت_تاسكس_باراليل": "agentstable.parallel.execute_tasks_parallel",
    "اجينتستابل_باراليل_يكسيكوت_فلوس_باراليل": "agentstable.parallel.execute_flows_parallel",
    "اجينتستابل_تولس_جلب_تولس": "agentstable.tools.get_tools",
    "اجينتستابل_تولس_يكستراكت_تول_كالس": "agentstable.tools.extract_tool_calls",
    "اجينتستابل_جينيرات_اكتيون_ستشيما_انثروبيك": "agentstable.generate_action_schema_anthropic",
    "اجينتستابل_جينيرات_اكتيون_ستشيما_وبيني": "agentstable.generate_action_schema_openai",
    "اجينتستابل_ستريمينج_تدفق_انثروبيك": "agentstable.streaming.stream_anthropic",
    "اجينتستابل_ستريمينج_تدفق_وبيني": "agentstable.streaming.stream_openai",
    "اجينتستابل_كلاريفي_اند_جينيرات_انثروبيك": "agentstable.clarify_and_generate_anthropic",
    "اجينتستابل_كلاريفي_اند_جينيرات_وبيني": "agentstable.clarify_and_generate_openai",
    "اجينتستابل_كومبونينت_ديسكوفيري_جلب_كومبونينت": "agentstable.component_discovery.get_component",
    "اجينتستابل_كومبونينت_ديسكوفيري_جلب_كومبونينت_كوليكتيونس": "agentstable.component_discovery.get_component_collections",
    "اجينتستابل_كومبونينت_ديسكوفيري_سيرتش_كومبونينتس": "agentstable.component_discovery.search_components",
    "اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت": "agentstable.component_discovery.ComponentDiscoveryClient",
    "اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت_جلب_كوليكتيونس": "agentstable.component_discovery.ComponentDiscoveryClient.get_collections",
    "اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت_جلب_كومبونينت": "agentstable.component_discovery.ComponentDiscoveryClient.get_component",
    "اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت_سيرتش_كومبونينتس": "agentstable.component_discovery.ComponentDiscoveryClient.search_components",
    "اجينتستابل_كومبونينتس_جلب_كل_كوليكتيونس": "agentstable.components.get_all_collections",
    "اجينتستابل_كومبونينتس_جلب_كل_كومبونينت_كوليكتيونس": "agentstable.components.get_all_component_collections",
    "اجينتستابل_كومبونينتس_جلب_كومبونينت_حسب_يد": "agentstable.components.get_component_by_id",
    "اجينتستابل_كومبونينتس_جلب_كومبونينتس": "agentstable.components.get_components",
    "اجينتستابل_كومبونينتس_سيرتش": "agentstable.components.search",
    "اجينتستابل_كومبونينتس_سيرتش_اند_فورمات": "agentstable.components.search_and_format",
    "اجينتستابل_كومبونينتس_سيرتش_اند_فورمات_كومبونينتس": "agentstable.components.search_and_format_components",
    "اجينتستابل_كومبونينتس_فورمات_كومبونينت_فور_ديسبلي": "agentstable.components.format_component_for_display",
    "اجينتستابل_ميموري_إنشاء_سيسيون": "agentstable.memory.create_session",
    "اجينتستابل_ميموري_جلب_سيسيون": "agentstable.memory.get_session",
    "اجينتستابل_ميموري_ريديس_ميموري": "agentstable.memory.RedisMemory",
    "اجينتستابل_ميموري_ريديس_ميموري_امسح": "agentstable.memory.RedisMemory.clear",
    "اجينتستابل_ميموري_ريديس_ميموري_جلب": "agentstable.memory.RedisMemory.get",
    "اجينتستابل_ميموري_ريديس_ميموري_جلب_كل": "agentstable.memory.RedisMemory.get_all",
    "اجينتستابل_ميموري_ريديس_ميموري_ضبط": "agentstable.memory.RedisMemory.set",
    "اجينتستابل_ميموري_سيسيون": "agentstable.memory.Session",
    "اجينتستابل_ميموري_سيسيون_أضف_إلى_هيستوري": "agentstable.memory.Session.add_to_history",
    "اجينتستابل_ميموري_سيسيون_امسح_كونتيكست": "agentstable.memory.Session.clear_context",
    "اجينتستابل_ميموري_سيسيون_امسح_هيستوري": "agentstable.memory.Session.clear_history",
    "اجينتستابل_ميموري_سيسيون_جلب_كل_كونتيكست": "agentstable.memory.Session.get_all_context",
    "اجينتستابل_ميموري_سيسيون_جلب_كونتيكست": "agentstable.memory.Session.get_context",
    "اجينتستابل_ميموري_سيسيون_جلب_هيستوري": "agentstable.memory.Session.get_history",
    "اجينتستابل_ميموري_سيسيون_ضبط_كونتيكست": "agentstable.memory.Session.set_context",
    "اجينتستابل_ميموري_ميموري": "agentstable.memory.Memory",
    "اجينتستابل_ميموري_ميموري_امسح": "agentstable.memory.Memory.clear",
    "اجينتستابل_ميموري_ميموري_جلب": "agentstable.memory.Memory.get",
    "اجينتستابل_ميموري_ميموري_جلب_كل": "agentstable.memory.Memory.get_all",
    "اجينتستابل_ميموري_ميموري_ضبط": "agentstable.memory.Memory.set",
    "اجينتستابل_وساج_جلب_وساج_تراكير": "agentstable.usage.get_usage_tracker",
    "اجينتستابل_وساج_وساج_تراكير": "agentstable.usage.UsageTracker",
    "اجينتستابل_وساج_وساج_تراكير_أضف_ريكورد": "agentstable.usage.UsageTracker.add_record",
    "اجينتستابل_وساج_وساج_تراكير_أضف_ريكورد_فروم_ريسبونس": "agentstable.usage.UsageTracker.add_record_from_response",
    "اجينتستابل_وساج_وساج_تراكير_امسح_ريكوردس": "agentstable.usage.UsageTracker.clear_records",
    "اجينتستابل_وساج_وساج_تراكير_برينت_سوماري": "agentstable.usage.UsageTracker.print_summary",
    "اجينتستابل_وساج_وساج_تراكير_جلب_ريكوردس": "agentstable.usage.UsageTracker.get_records",
    "اجينتستابل_وساج_وساج_تراكير_جلب_وساج_سوماري": "agentstable.usage.UsageTracker.get_usage_summary",
    "اجينتستابل_وساج_وساج_تراكير_يكسبورت_ريكوردس": "agentstable.usage.UsageTracker.export_records",
    "اجينتستابل_وساج_وساج_ريكورد": "agentstable.usage.UsageRecord",
    "اجينتستابل_وساج_وساج_ريكورد_إلى_قاموس": "agentstable.usage.UsageRecord.to_dict",
    "اجينتستابل_وساج_وساج_ريكورد_فروم_قاموس": "agentstable.usage.UsageRecord.from_dict",
}

AGENTSTABLE_CONSTS = {
    "اجينتستابل_ميموري_REDIS_افيلابل": "agentstable.memory.REDIS_AVAILABLE",
}

IMPORT_MODULES = ['agentstable', 'agentstable.action_generator', 'agentstable.anthropic_tools', 'agentstable.auth', 'agentstable.component_discovery', 'agentstable.components', 'agentstable.execute', 'agentstable.memory', 'agentstable.parallel', 'agentstable.search', 'agentstable.streaming', 'agentstable.tools', 'agentstable.usage']
IMPORT_CHECK = r"(?<![\w.])(?:agentstable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTSTABLE_HELP = [
    "# agentstable - مكتبة agentstable للغة APL",
]

_AGENTSTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentstable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTSTABLE_CONSTS:
        return AGENTSTABLE_CONSTS[word]
    if word in AGENTSTABLE_FUNCS:
        return AGENTSTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTSTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTSTABLE_TOKEN.sub(_agentstable_replace, text)
