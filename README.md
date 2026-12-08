# مكتبة agentstable للغة APL

مكتبة agentstable للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentstable`.

## التثبيت

```
عمار مكتبة تحميل agentstable
```

أو من داخل مشروعك:

```apl
استورد agentstable
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentstable`، فلازم تكون متسطبة:

```
pip install agentstable
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 90، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتستابل_اكتيون_جينيراتور_اجينتس_جسون_ستشيما_فاليداتور` | `agentstable.action_generator.agents_json_schema_validator` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_افتح_AI_اكتيون_جينيراتور` | `agentstable.action_generator.OpenAIActionGenerator` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_افتح_AI_اكتيون_جينيراتور_جينيرات_فروم_كويري` | `agentstable.action_generator.OpenAIActionGenerator.generate_from_query` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_افتح_AI_اكتيون_جينيراتور_كلاريفي_كويري` | `agentstable.action_generator.OpenAIActionGenerator.clarify_query` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور` | `agentstable.action_generator.ActionGenerator` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_تراك_وساج` | `agentstable.action_generator.ActionGenerator.track_usage` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_جينيرات_فروم_كويري` | `agentstable.action_generator.ActionGenerator.generate_from_query` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_جينيرات_ويث_كلاريفيكاتيون` | `agentstable.action_generator.ActionGenerator.generate_with_clarification` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_ريبير_ستشيما_يف_نيديد` | `agentstable.action_generator.ActionGenerator.repair_schema_if_needed` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_فاليدات_ستشيما` | `agentstable.action_generator.ActionGenerator.validate_schema` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_فورمات_ستشيما` | `agentstable.action_generator.ActionGenerator.format_schema` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_كلاريفي_كويري` | `agentstable.action_generator.ActionGenerator.clarify_query` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_اكتيون_جينيراتور_كونفيرت_إلى_اكتيون_سيرفيك` | `agentstable.action_generator.ActionGenerator.convert_to_action_service` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_انثروبيك_اكتيون_جينيراتور` | `agentstable.action_generator.AnthropicActionGenerator` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_انثروبيك_اكتيون_جينيراتور_جينيرات_فروم_كويري` | `agentstable.action_generator.AnthropicActionGenerator.generate_from_query` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_انثروبيك_اكتيون_جينيراتور_كلاريفي_كويري` | `agentstable.action_generator.AnthropicActionGenerator.clarify_query` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_جلب_ستشيما_فاليداتيون_يرورس` | `agentstable.action_generator.get_schema_validation_errors` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_ريبير_ستشيما` | `agentstable.action_generator.repair_schema` | دالة |
| `اجينتستابل_اكتيون_جينيراتور_كونفيرت_إلى_اكتيون_سيرفيك_فورمات` | `agentstable.action_generator.convert_to_action_service_format` | دالة |
| `اجينتستابل_انثروبيك_تولس_بارس_انثروبيك_ارجومينتس` | `agentstable.anthropic_tools.parse_anthropic_arguments` | دالة |
| `اجينتستابل_انثروبيك_تولس_جلب_انثروبيك_تولس` | `agentstable.anthropic_tools.get_anthropic_tools` | دالة |
| `اجينتستابل_انثروبيك_تولس_يكستراكت_انثروبيك_تول_كالس` | `agentstable.anthropic_tools.extract_anthropic_tool_calls` | دالة |
| `اجينتستابل_اوث_ابي_مفتاح_اوث` | `agentstable.auth.ApiKeyAuth` | دالة |
| `اجينتستابل_اوث_ابي_مفتاح_اوث_جلب_هيديرس` | `agentstable.auth.ApiKeyAuth.get_headers` | دالة |
| `اجينتستابل_اوث_اوث` | `agentstable.auth.Auth` | دالة |
| `اجينتستابل_اوث_اوث_جلب_هيديرس` | `agentstable.auth.Auth.get_headers` | دالة |
| `اجينتستابل_اوث_باسيك_اوث` | `agentstable.auth.BasicAuth` | دالة |
| `اجينتستابل_اوث_باسيك_اوث_جلب_هيديرس` | `agentstable.auth.BasicAuth.get_headers` | دالة |
| `اجينتستابل_اوث_بيرير_اوث` | `agentstable.auth.BearerAuth` | دالة |
| `اجينتستابل_اوث_بيرير_اوث_جلب_هيديرس` | `agentstable.auth.BearerAuth.get_headers` | دالة |
| `اجينتستابل_اوث_نو_اوث` | `agentstable.auth.NoAuth` | دالة |
| `اجينتستابل_اوث_نو_اوث_جلب_هيديرس` | `agentstable.auth.NoAuth.get_headers` | دالة |
| `اجينتستابل_باراليل_يكسيكوت_اكتيونس_باراليل` | `agentstable.parallel.execute_actions_parallel` | دالة |
| `اجينتستابل_باراليل_يكسيكوت_تاسكس_باراليل` | `agentstable.parallel.execute_tasks_parallel` | دالة |
| `اجينتستابل_باراليل_يكسيكوت_فلوس_باراليل` | `agentstable.parallel.execute_flows_parallel` | دالة |
| `اجينتستابل_تولس_جلب_تولس` | `agentstable.tools.get_tools` | دالة |
| `اجينتستابل_تولس_يكستراكت_تول_كالس` | `agentstable.tools.extract_tool_calls` | دالة |
| `اجينتستابل_جينيرات_اكتيون_ستشيما_انثروبيك` | `agentstable.generate_action_schema_anthropic` | دالة |
| `اجينتستابل_جينيرات_اكتيون_ستشيما_وبيني` | `agentstable.generate_action_schema_openai` | دالة |
| `اجينتستابل_ستريمينج_تدفق_انثروبيك` | `agentstable.streaming.stream_anthropic` | دالة |
| `اجينتستابل_ستريمينج_تدفق_وبيني` | `agentstable.streaming.stream_openai` | دالة |
| `اجينتستابل_كلاريفي_اند_جينيرات_انثروبيك` | `agentstable.clarify_and_generate_anthropic` | دالة |
| `اجينتستابل_كلاريفي_اند_جينيرات_وبيني` | `agentstable.clarify_and_generate_openai` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_جلب_كومبونينت` | `agentstable.component_discovery.get_component` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_جلب_كومبونينت_كوليكتيونس` | `agentstable.component_discovery.get_component_collections` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_سيرتش_كومبونينتس` | `agentstable.component_discovery.search_components` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت` | `agentstable.component_discovery.ComponentDiscoveryClient` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت_جلب_كوليكتيونس` | `agentstable.component_discovery.ComponentDiscoveryClient.get_collections` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت_جلب_كومبونينت` | `agentstable.component_discovery.ComponentDiscoveryClient.get_component` | دالة |
| `اجينتستابل_كومبونينت_ديسكوفيري_كومبونينت_ديسكوفيري_كلينت_سيرتش_كومبونينتس` | `agentstable.component_discovery.ComponentDiscoveryClient.search_components` | دالة |
| `اجينتستابل_كومبونينتس_جلب_كل_كوليكتيونس` | `agentstable.components.get_all_collections` | دالة |
| `اجينتستابل_كومبونينتس_جلب_كل_كومبونينت_كوليكتيونس` | `agentstable.components.get_all_component_collections` | دالة |
| `اجينتستابل_كومبونينتس_جلب_كومبونينت_حسب_يد` | `agentstable.components.get_component_by_id` | دالة |
| `اجينتستابل_كومبونينتس_جلب_كومبونينتس` | `agentstable.components.get_components` | دالة |
| `اجينتستابل_كومبونينتس_سيرتش` | `agentstable.components.search` | دالة |
| `اجينتستابل_كومبونينتس_سيرتش_اند_فورمات` | `agentstable.components.search_and_format` | دالة |
| `اجينتستابل_كومبونينتس_سيرتش_اند_فورمات_كومبونينتس` | `agentstable.components.search_and_format_components` | دالة |
| `اجينتستابل_كومبونينتس_فورمات_كومبونينت_فور_ديسبلي` | `agentstable.components.format_component_for_display` | دالة |
| `اجينتستابل_ميموري_إنشاء_سيسيون` | `agentstable.memory.create_session` | دالة |
| `اجينتستابل_ميموري_جلب_سيسيون` | `agentstable.memory.get_session` | دالة |
| `اجينتستابل_ميموري_ريديس_ميموري` | `agentstable.memory.RedisMemory` | دالة |
| `اجينتستابل_ميموري_ريديس_ميموري_امسح` | `agentstable.memory.RedisMemory.clear` | دالة |
| `اجينتستابل_ميموري_ريديس_ميموري_جلب` | `agentstable.memory.RedisMemory.get` | دالة |
| `اجينتستابل_ميموري_ريديس_ميموري_جلب_كل` | `agentstable.memory.RedisMemory.get_all` | دالة |
| `اجينتستابل_ميموري_ريديس_ميموري_ضبط` | `agentstable.memory.RedisMemory.set` | دالة |
| `اجينتستابل_ميموري_سيسيون` | `agentstable.memory.Session` | دالة |
| `اجينتستابل_ميموري_سيسيون_أضف_إلى_هيستوري` | `agentstable.memory.Session.add_to_history` | دالة |
| `اجينتستابل_ميموري_سيسيون_امسح_كونتيكست` | `agentstable.memory.Session.clear_context` | دالة |
| `اجينتستابل_ميموري_سيسيون_امسح_هيستوري` | `agentstable.memory.Session.clear_history` | دالة |
| `اجينتستابل_ميموري_سيسيون_جلب_كل_كونتيكست` | `agentstable.memory.Session.get_all_context` | دالة |
| `اجينتستابل_ميموري_سيسيون_جلب_كونتيكست` | `agentstable.memory.Session.get_context` | دالة |
| `اجينتستابل_ميموري_سيسيون_جلب_هيستوري` | `agentstable.memory.Session.get_history` | دالة |
| `اجينتستابل_ميموري_سيسيون_ضبط_كونتيكست` | `agentstable.memory.Session.set_context` | دالة |
| `اجينتستابل_ميموري_ميموري` | `agentstable.memory.Memory` | دالة |
| `اجينتستابل_ميموري_ميموري_امسح` | `agentstable.memory.Memory.clear` | دالة |
| `اجينتستابل_ميموري_ميموري_جلب` | `agentstable.memory.Memory.get` | دالة |
| `اجينتستابل_ميموري_ميموري_جلب_كل` | `agentstable.memory.Memory.get_all` | دالة |
| `اجينتستابل_ميموري_ميموري_ضبط` | `agentstable.memory.Memory.set` | دالة |
| `اجينتستابل_وساج_جلب_وساج_تراكير` | `agentstable.usage.get_usage_tracker` | دالة |
| `اجينتستابل_وساج_وساج_تراكير` | `agentstable.usage.UsageTracker` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_أضف_ريكورد` | `agentstable.usage.UsageTracker.add_record` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_أضف_ريكورد_فروم_ريسبونس` | `agentstable.usage.UsageTracker.add_record_from_response` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_امسح_ريكوردس` | `agentstable.usage.UsageTracker.clear_records` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_برينت_سوماري` | `agentstable.usage.UsageTracker.print_summary` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_جلب_ريكوردس` | `agentstable.usage.UsageTracker.get_records` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_جلب_وساج_سوماري` | `agentstable.usage.UsageTracker.get_usage_summary` | دالة |
| `اجينتستابل_وساج_وساج_تراكير_يكسبورت_ريكوردس` | `agentstable.usage.UsageTracker.export_records` | دالة |
| `اجينتستابل_وساج_وساج_ريكورد` | `agentstable.usage.UsageRecord` | دالة |
| `اجينتستابل_وساج_وساج_ريكورد_إلى_قاموس` | `agentstable.usage.UsageRecord.to_dict` | دالة |
| `اجينتستابل_وساج_وساج_ريكورد_فروم_قاموس` | `agentstable.usage.UsageRecord.from_dict` | دالة |
| `اجينتستابل_ميموري_REDIS_افيلابل` | `agentstable.memory.REDIS_AVAILABLE` | ثابت |
