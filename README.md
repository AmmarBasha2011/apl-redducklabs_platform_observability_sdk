Last updated: 2026-12-08

# مكتبة redducklabs_platform_observability_sdk للغة APL

مكتبة platform_observability للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `platform_observability`.

## التثبيت

```
عمار مكتبة تحميل redducklabs_platform_observability_sdk
```

أو من داخل مشروعك:

```apl
استورد platform_observability
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `platform_observability`، فلازم تكون متسطبة:

```
pip install redducklabs-platform-observability-sdk
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 61، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلاتفورم_وبسيرفابيليتي_كلي_مين` | `platform_observability.cli.main` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت` | `platform_observability.client.ObservabilityClient` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_أضف_إلى_باتش` | `platform_observability.client.ObservabilityClient.add_to_batch` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_أغلق` | `platform_observability.client.ObservabilityClient.close` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_إنشاء_ابي_مفتاح` | `platform_observability.client.ObservabilityClient.create_api_key` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_احذف_ابي_مفتاح` | `platform_observability.client.ObservabilityClient.delete_api_key` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_جلب_معدل_حد_معلومات` | `platform_observability.client.ObservabilityClient.get_rate_limit_info` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_جلب_مفتاح_ميتريكس` | `platform_observability.client.ObservabilityClient.get_key_metrics` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_جلب_وساج_اناليتيكس` | `platform_observability.client.ObservabilityClient.get_usage_analytics` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_دوّر_ابي_مفتاح` | `platform_observability.client.ObservabilityClient.rotate_api_key` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_ضبط_خطأ_رد_نداء` | `platform_observability.client.ObservabilityClient.set_error_callback` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_فلوش_باتش` | `platform_observability.client.ObservabilityClient.flush_batch` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_قائمة_ابي_مفاتيح` | `platform_observability.client.ObservabilityClient.list_api_keys` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_هيلث_تشيك` | `platform_observability.client.ObservabilityClient.health_check` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_ينجيست_سجل` | `platform_observability.client.ObservabilityClient.ingest_log` | دالة |
| `بلاتفورم_وبسيرفابيليتي_كلينت_وبسيرفابيليتي_كلينت_ينجيست_لوجس` | `platform_observability.client.ObservabilityClient.ingest_logs` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير` | `platform_observability.logger.ObservabilityLogger` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_أضف_لابيلس` | `platform_observability.logger.ObservabilityLogger.add_labels` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_أغلق` | `platform_observability.logger.ObservabilityLogger.close` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_استثناء` | `platform_observability.logger.ObservabilityLogger.exception` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_خطأ` | `platform_observability.logger.ObservabilityLogger.error` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_ديبوج` | `platform_observability.logger.ObservabilityLogger.debug` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_سجل` | `platform_observability.logger.ObservabilityLogger.log` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_ضبط_ساورك` | `platform_observability.logger.ObservabilityLogger.set_source` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_ضبط_ليفيل` | `platform_observability.logger.ObservabilityLogger.set_level` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_فاتال` | `platform_observability.logger.ObservabilityLogger.fatal` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_فلوش` | `platform_observability.logger.ObservabilityLogger.flush` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_كريتيكال` | `platform_observability.logger.ObservabilityLogger.critical` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_معلومات` | `platform_observability.logger.ObservabilityLogger.info` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_وارن` | `platform_observability.logger.ObservabilityLogger.warn` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_لوجير_وارنينج` | `platform_observability.logger.ObservabilityLogger.warning` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير` | `platform_observability.logger.ObservabilityHandler` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير_أغلق` | `platform_observability.logger.ObservabilityHandler.close` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير_فلوش` | `platform_observability.logger.ObservabilityHandler.flush` | دالة |
| `بلاتفورم_وبسيرفابيليتي_لوجير_وبسيرفابيليتي_هاندلير_يميت` | `platform_observability.logger.ObservabilityHandler.emit` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح` | `platform_observability.models.APIKey` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_إلى_قاموس` | `platform_observability.models.APIKey.to_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_فروم_قاموس` | `platform_observability.models.APIKey.from_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_وساج` | `platform_observability.models.APIKeyUsage` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_API_مفتاح_وساج_فروم_قاموس` | `platform_observability.models.APIKeyUsage.from_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_ديلي_وساج_متري` | `platform_observability.models.DailyUsageMetric` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_ديلي_وساج_متري_فروم_قاموس` | `platform_observability.models.DailyUsageMetric.from_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ليفيل` | `platform_observability.models.LogLevel` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري` | `platform_observability.models.LogEntry` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_إلى_جسون` | `platform_observability.models.LogEntry.to_json` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_إلى_قاموس` | `platform_observability.models.LogEntry.to_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_فروم_جسون` | `platform_observability.models.LogEntry.from_json` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_سجل_ينتري_فروم_قاموس` | `platform_observability.models.LogEntry.from_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_مفتاح_ميتريكس` | `platform_observability.models.KeyMetrics` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_مفتاح_ميتريكس_فروم_قاموس` | `platform_observability.models.KeyMetrics.from_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_وساج_ميتريكس` | `platform_observability.models.UsageMetrics` | دالة |
| `بلاتفورم_وبسيرفابيليتي_موديلس_وساج_ميتريكس_فروم_قاموس` | `platform_observability.models.UsageMetrics.from_dict` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_API_خطأ` | `platform_observability.exceptions.APIError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_إعادة_محاولة_يكسهاوستيد_خطأ` | `platform_observability.exceptions.RetryExhaustedError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `platform_observability.exceptions.AuthenticationError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_فاليداتيون_خطأ` | `platform_observability.exceptions.ValidationError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_كونفيجوراتيون_خطأ` | `platform_observability.exceptions.ConfigurationError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_كونيكتيون_خطأ` | `platform_observability.exceptions.ConnectionError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_معدل_حد_خطأ` | `platform_observability.exceptions.RateLimitError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_مهلة_خطأ` | `platform_observability.exceptions.TimeoutError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_يكسيبتيونس_وبسيرفابيليتي_خطأ` | `platform_observability.exceptions.ObservabilityError` | دالة |
| `بلاتفورم_وبسيرفابيليتي_افتراضي_BASE_URL` | `platform_observability.DEFAULT_BASE_URL` | ثابت |
| `بلاتفورم_وبسيرفابيليتي_افتراضي_BATCH_SIZE` | `platform_observability.DEFAULT_BATCH_SIZE` | ثابت |
| `بلاتفورم_وبسيرفابيليتي_افتراضي_FLUSH_ينتيرفال` | `platform_observability.DEFAULT_FLUSH_INTERVAL` | ثابت |
| `بلاتفورم_وبسيرفابيليتي_افتراضي_RETRY_محاولات` | `platform_observability.DEFAULT_RETRY_ATTEMPTS` | ثابت |
| `بلاتفورم_وبسيرفابيليتي_افتراضي_مهلة` | `platform_observability.DEFAULT_TIMEOUT` | ثابت |
