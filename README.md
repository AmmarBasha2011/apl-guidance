Last updated: 2026-12-02

# مكتبة guidance للغة APL

توجيه مخرجات النماذج اللغوية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `guidance`.

## التثبيت

```
عمار مكتبة تحميل guidance
```

أو من داخل مشروعك:

```apl
استورد guidance
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `guidance`، فلازم تكون متسطبة:

```
pip install guidance
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 43، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إرشاد_تشات_تشات_ML_تيمبلات` | `guidance.chat.ChatMLTemplate` | دالة |
| `إرشاد_تشات_تشات_ML_تيمبلات_جلب_رول_بدء` | `guidance.chat.ChatMLTemplate.get_role_start` | دالة |
| `إرشاد_تشات_تشات_ML_تيمبلات_جلب_رول_نهاية` | `guidance.chat.ChatMLTemplate.get_role_end` | دالة |
| `إرشاد_تشات_تشات_تيمبلات` | `guidance.chat.ChatTemplate` | دالة |
| `إرشاد_تشات_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.ChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.ChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_تشات_تيمبلات_ذاكرة_مؤقتة` | `guidance.chat.ChatTemplateCache` | دالة |
| `إرشاد_تشات_جيما_29_B_ينستروكت_تشات_تيمبلات` | `guidance.chat.Gemma29BInstructChatTemplate` | دالة |
| `إرشاد_تشات_جيما_29_B_ينستروكت_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Gemma29BInstructChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_جيما_29_B_ينستروكت_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Gemma29BInstructChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_حمّل_تيمبلات_كلاس` | `guidance.chat.load_template_class` | دالة |
| `إرشاد_تشات_في_3_سمال_ميديوم_تشات_تيمبلات` | `guidance.chat.Phi3SmallMediumChatTemplate` | دالة |
| `إرشاد_تشات_في_3_سمال_ميديوم_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Phi3SmallMediumChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_في_3_سمال_ميديوم_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Phi3SmallMediumChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_في_3_ميني_تشات_تيمبلات` | `guidance.chat.Phi3MiniChatTemplate` | دالة |
| `إرشاد_تشات_في_3_ميني_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Phi3MiniChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_في_3_ميني_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Phi3MiniChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_في_4_ميني_تشات_تيمبلات` | `guidance.chat.Phi4MiniChatTemplate` | دالة |
| `إرشاد_تشات_في_4_ميني_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Phi4MiniChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_في_4_ميني_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Phi4MiniChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_قوين_2_دوت_5_تشات_تيمبلات` | `guidance.chat.Qwen2dot5ChatTemplate` | دالة |
| `إرشاد_تشات_قوين_2_دوت_5_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Qwen2dot5ChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_قوين_2_دوت_5_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Qwen2dot5ChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_قوين_3_تشات_تيمبلات` | `guidance.chat.Qwen3ChatTemplate` | دالة |
| `إرشاد_تشات_قوين_3_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Qwen3ChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_قوين_3_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Qwen3ChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_لاما_2_تشات_تيمبلات` | `guidance.chat.Llama2ChatTemplate` | دالة |
| `إرشاد_تشات_لاما_2_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Llama2ChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_لاما_2_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Llama2ChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_لاما_3_تشات_تيمبلات` | `guidance.chat.Llama3ChatTemplate` | دالة |
| `إرشاد_تشات_لاما_3_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Llama3ChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_لاما_3_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Llama3ChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_لاما_3_دوت_2_تشات_تيمبلات` | `guidance.chat.Llama3dot2ChatTemplate` | دالة |
| `إرشاد_تشات_لاما_3_دوت_2_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Llama3dot2ChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_لاما_3_دوت_2_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Llama3dot2ChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_ميسترال_7_B_ينستروكت_تشات_تيمبلات` | `guidance.chat.Mistral7BInstructChatTemplate` | دالة |
| `إرشاد_تشات_ميسترال_7_B_ينستروكت_تشات_تيمبلات_جلب_رول_بدء` | `guidance.chat.Mistral7BInstructChatTemplate.get_role_start` | دالة |
| `إرشاد_تشات_ميسترال_7_B_ينستروكت_تشات_تيمبلات_جلب_رول_نهاية` | `guidance.chat.Mistral7BInstructChatTemplate.get_role_end` | دالة |
| `إرشاد_تشات_ونسوبورتيد_رول_استثناء` | `guidance.chat.UnsupportedRoleException` | دالة |
| `إرشاد_ديبوج_امسح_ويدجيت_ديبوج` | `guidance.debug.clear_widget_debug` | دالة |
| `إرشاد_ديبوج_فرّغ_ويدجيت_ديبوج` | `guidance.debug.dump_widget_debug` | دالة |
| `إرشاد_ديبوج_ويدجيت_ديبوج_معلومات` | `guidance.debug.widget_debug_info` | دالة |
| `إرشاد_ديبوج_ينابل_ويدجيت_ديبوج` | `guidance.debug.enable_widget_debug` | دالة |
