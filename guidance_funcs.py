"""مولّد تلقائياً — مكتبة guidance لـ APL.

توجيه مخرجات النماذج اللغوية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية guidance، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GUIDANCE_FUNCS = {
    "إرشاد_تشات_تشات_ML_تيمبلات": "guidance.chat.ChatMLTemplate",
    "إرشاد_تشات_تشات_ML_تيمبلات_جلب_رول_بدء": "guidance.chat.ChatMLTemplate.get_role_start",
    "إرشاد_تشات_تشات_ML_تيمبلات_جلب_رول_نهاية": "guidance.chat.ChatMLTemplate.get_role_end",
    "إرشاد_تشات_تشات_تيمبلات": "guidance.chat.ChatTemplate",
    "إرشاد_تشات_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.ChatTemplate.get_role_start",
    "إرشاد_تشات_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.ChatTemplate.get_role_end",
    "إرشاد_تشات_تشات_تيمبلات_ذاكرة_مؤقتة": "guidance.chat.ChatTemplateCache",
    "إرشاد_تشات_جيما_29_B_ينستروكت_تشات_تيمبلات": "guidance.chat.Gemma29BInstructChatTemplate",
    "إرشاد_تشات_جيما_29_B_ينستروكت_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Gemma29BInstructChatTemplate.get_role_start",
    "إرشاد_تشات_جيما_29_B_ينستروكت_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Gemma29BInstructChatTemplate.get_role_end",
    "إرشاد_تشات_حمّل_تيمبلات_كلاس": "guidance.chat.load_template_class",
    "إرشاد_تشات_في_3_سمال_ميديوم_تشات_تيمبلات": "guidance.chat.Phi3SmallMediumChatTemplate",
    "إرشاد_تشات_في_3_سمال_ميديوم_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Phi3SmallMediumChatTemplate.get_role_start",
    "إرشاد_تشات_في_3_سمال_ميديوم_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Phi3SmallMediumChatTemplate.get_role_end",
    "إرشاد_تشات_في_3_ميني_تشات_تيمبلات": "guidance.chat.Phi3MiniChatTemplate",
    "إرشاد_تشات_في_3_ميني_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Phi3MiniChatTemplate.get_role_start",
    "إرشاد_تشات_في_3_ميني_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Phi3MiniChatTemplate.get_role_end",
    "إرشاد_تشات_في_4_ميني_تشات_تيمبلات": "guidance.chat.Phi4MiniChatTemplate",
    "إرشاد_تشات_في_4_ميني_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Phi4MiniChatTemplate.get_role_start",
    "إرشاد_تشات_في_4_ميني_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Phi4MiniChatTemplate.get_role_end",
    "إرشاد_تشات_قوين_2_دوت_5_تشات_تيمبلات": "guidance.chat.Qwen2dot5ChatTemplate",
    "إرشاد_تشات_قوين_2_دوت_5_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Qwen2dot5ChatTemplate.get_role_start",
    "إرشاد_تشات_قوين_2_دوت_5_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Qwen2dot5ChatTemplate.get_role_end",
    "إرشاد_تشات_قوين_3_تشات_تيمبلات": "guidance.chat.Qwen3ChatTemplate",
    "إرشاد_تشات_قوين_3_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Qwen3ChatTemplate.get_role_start",
    "إرشاد_تشات_قوين_3_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Qwen3ChatTemplate.get_role_end",
    "إرشاد_تشات_لاما_2_تشات_تيمبلات": "guidance.chat.Llama2ChatTemplate",
    "إرشاد_تشات_لاما_2_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Llama2ChatTemplate.get_role_start",
    "إرشاد_تشات_لاما_2_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Llama2ChatTemplate.get_role_end",
    "إرشاد_تشات_لاما_3_تشات_تيمبلات": "guidance.chat.Llama3ChatTemplate",
    "إرشاد_تشات_لاما_3_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Llama3ChatTemplate.get_role_start",
    "إرشاد_تشات_لاما_3_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Llama3ChatTemplate.get_role_end",
    "إرشاد_تشات_لاما_3_دوت_2_تشات_تيمبلات": "guidance.chat.Llama3dot2ChatTemplate",
    "إرشاد_تشات_لاما_3_دوت_2_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Llama3dot2ChatTemplate.get_role_start",
    "إرشاد_تشات_لاما_3_دوت_2_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Llama3dot2ChatTemplate.get_role_end",
    "إرشاد_تشات_ميسترال_7_B_ينستروكت_تشات_تيمبلات": "guidance.chat.Mistral7BInstructChatTemplate",
    "إرشاد_تشات_ميسترال_7_B_ينستروكت_تشات_تيمبلات_جلب_رول_بدء": "guidance.chat.Mistral7BInstructChatTemplate.get_role_start",
    "إرشاد_تشات_ميسترال_7_B_ينستروكت_تشات_تيمبلات_جلب_رول_نهاية": "guidance.chat.Mistral7BInstructChatTemplate.get_role_end",
    "إرشاد_تشات_ونسوبورتيد_رول_استثناء": "guidance.chat.UnsupportedRoleException",
    "إرشاد_ديبوج_امسح_ويدجيت_ديبوج": "guidance.debug.clear_widget_debug",
    "إرشاد_ديبوج_فرّغ_ويدجيت_ديبوج": "guidance.debug.dump_widget_debug",
    "إرشاد_ديبوج_ويدجيت_ديبوج_معلومات": "guidance.debug.widget_debug_info",
    "إرشاد_ديبوج_ينابل_ويدجيت_ديبوج": "guidance.debug.enable_widget_debug",
}

GUIDANCE_CONSTS = {
}

IMPORT_MODULES = ['guidance', 'guidance.chat', 'guidance.debug']
IMPORT_CHECK = r"(?<![\w.])(?:guidance)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GUIDANCE_HELP = [
    "# guidance - توجيه مخرجات النماذج اللغوية",
]

_GUIDANCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _guidance_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GUIDANCE_CONSTS:
        return GUIDANCE_CONSTS[word]
    if word in GUIDANCE_FUNCS:
        return GUIDANCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GUIDANCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GUIDANCE_TOKEN.sub(_guidance_replace, text)
