"""مولّد تلقائياً — مكتبة redducklabs_platform_observability_sdk لـ APL.

مكتبة platform_observability للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية platform_observability، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_FUNCS = {
    "بلاتفورم_وبسيرفابيليتي_كلي_مين": "platform_observability.cli.main",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت": "platform_observability.client.ObservabilityClient",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_أضف_إلى_باتش": "platform_observability.client.ObservabilityClient.add_to_batch",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_أغلق": "platform_observability.client.ObservabilityClient.close",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_إنشاء_ابي_مفتاح": "platform_observability.client.ObservabilityClient.create_api_key",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_احذف_ابي_مفتاح": "platform_observability.client.ObservabilityClient.delete_api_key",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_جلب_معدل_حد_معلومات": "platform_observability.client.ObservabilityClient.get_rate_limit_info",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_جلب_مفتاح_ميتريكس": "platform_observability.client.ObservabilityClient.get_key_metrics",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_جلب_وساج_اناليتيكس": "platform_observability.client.ObservabilityClient.get_usage_analytics",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_دوّر_ابي_مفتاح": "platform_observability.client.ObservabilityClient.rotate_api_key",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_ضبط_خطأ_رد_نداء": "platform_observability.client.ObservabilityClient.set_error_callback",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_فلوش_باتش": "platform_observability.client.ObservabilityClient.flush_batch",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_قائمة_ابي_مفاتيح": "platform_observability.client.ObservabilityClient.list_api_keys",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_هيلث_تشيك": "platform_observability.client.ObservabilityClient.health_check",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_ينجيست_سجل": "platform_observability.client.ObservabilityClient.ingest_log",
    "بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_ينجيست_لوجس": "platform_observability.client.ObservabilityClient.ingest_logs",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير": "platform_observability.logger.ObservabilityLogger",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_أضف_لابيلس": "platform_observability.logger.ObservabilityLogger.add_labels",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_أغلق": "platform_observability.logger.ObservabilityLogger.close",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_استثناء": "platform_observability.logger.ObservabilityLogger.exception",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_خطأ": "platform_observability.logger.ObservabilityLogger.error",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_ديبوج": "platform_observability.logger.ObservabilityLogger.debug",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_سجل": "platform_observability.logger.ObservabilityLogger.log",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_ضبط_ساورك": "platform_observability.logger.ObservabilityLogger.set_source",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_ضبط_ليفيل": "platform_observability.logger.ObservabilityLogger.set_level",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_فاتال": "platform_observability.logger.ObservabilityLogger.fatal",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_فلوش": "platform_observability.logger.ObservabilityLogger.flush",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_كريتيكال": "platform_observability.logger.ObservabilityLogger.critical",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_معلومات": "platform_observability.logger.ObservabilityLogger.info",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_وارن": "platform_observability.logger.ObservabilityLogger.warn",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_وارنينج": "platform_observability.logger.ObservabilityLogger.warning",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير": "platform_observability.logger.ObservabilityHandler",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير_أغلق": "platform_observability.logger.ObservabilityHandler.close",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير_فلوش": "platform_observability.logger.ObservabilityHandler.flush",
    "بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير_يميت": "platform_observability.logger.ObservabilityHandler.emit",
    "بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح": "platform_observability.models.APIKey",
    "بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_إلى_قاموس": "platform_observability.models.APIKey.to_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_فروم_قاموس": "platform_observability.models.APIKey.from_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_وساج": "platform_observability.models.APIKeyUsage",
    "بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_وساج_فروم_قاموس": "platform_observability.models.APIKeyUsage.from_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_ديلي_وساج_متري": "platform_observability.models.DailyUsageMetric",
    "بلاتفورم_وبسيرفابيليتي_موديلس_ديلي_وساج_متري_فروم_قاموس": "platform_observability.models.DailyUsageMetric.from_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ليفيل": "platform_observability.models.LogLevel",
    "بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري": "platform_observability.models.LogEntry",
    "بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_إلى_جسون": "platform_observability.models.LogEntry.to_json",
    "بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_إلى_قاموس": "platform_observability.models.LogEntry.to_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_فروم_جسون": "platform_observability.models.LogEntry.from_json",
    "بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_فروم_قاموس": "platform_observability.models.LogEntry.from_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_مفتاح_ميتريكس": "platform_observability.models.KeyMetrics",
    "بلاتفورم_وبسيرفابيليتي_موديلس_مفتاح_ميتريكس_فروم_قاموس": "platform_observability.models.KeyMetrics.from_dict",
    "بلاتفورم_وبسيرفابيليتي_موديلس_وساج_ميتريكس": "platform_observability.models.UsageMetrics",
    "بلاتفورم_وبسيرفابيليتي_موديلس_وساج_ميتريكس_فروم_قاموس": "platform_observability.models.UsageMetrics.from_dict",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_API_خطأ": "platform_observability.exceptions.APIError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_إعادة_محاولة_يكسهاوستيد_خطأ": "platform_observability.exceptions.RetryExhaustedError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_اوثينتيكاتيون_خطأ": "platform_observability.exceptions.AuthenticationError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_فاليداتيون_خطأ": "platform_observability.exceptions.ValidationError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_كونفيجوراتيون_خطأ": "platform_observability.exceptions.ConfigurationError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_كونيكتيون_خطأ": "platform_observability.exceptions.ConnectionError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_معدل_حد_خطأ": "platform_observability.exceptions.RateLimitError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_مهلة_خطأ": "platform_observability.exceptions.TimeoutError",
    "بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_وبسيرفابيليتي_خطأ": "platform_observability.exceptions.ObservabilityError",
}

REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_CONSTS = {
    "بلاتفورم_وبسيرفابيليتي_افتراضي_BASE_URL": "platform_observability.DEFAULT_BASE_URL",
    "بلاتفورم_وبسيرفابيليتي_افتراضي_BATCH_SIZE": "platform_observability.DEFAULT_BATCH_SIZE",
    "بلاتفورم_وبسيرفابيليتي_افتراضي_FLUSH_ينتيرفال": "platform_observability.DEFAULT_FLUSH_INTERVAL",
    "بلاتفورم_وبسيرفابيليتي_افتراضي_RETRY_محاولات": "platform_observability.DEFAULT_RETRY_ATTEMPTS",
    "بلاتفورم_وبسيرفابيليتي_افتراضي_مهلة": "platform_observability.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['platform_observability', 'platform_observability.cli', 'platform_observability.client', 'platform_observability.exceptions', 'platform_observability.logger', 'platform_observability.models']
IMPORT_CHECK = r"(?<![\w.])(?:platform_observability)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_HELP = [
    "# redducklabs_platform_observability_sdk - مكتبة platform_observability للغة APL",
]

_REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redducklabs_platform_observability_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_CONSTS:
        return REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_CONSTS[word]
    if word in REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_FUNCS:
        return REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDDUCKLABS_PLATFORM_OBSERVABILITY_SDK_TOKEN.sub(_redducklabs_platform_observability_sdk_replace, text)
