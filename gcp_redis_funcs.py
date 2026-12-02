"""مولّد تلقائياً — مكتبة gcp_redis لـ APL.

ريديس جوجل.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google.cloud.redis_v1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GCP_REDIS_FUNCS = {
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_إنشاء_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.CreateInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_احذف_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.DeleteInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_اوتبوت_إعداد": "google.cloud.redis_v1.types.cloud_redis.OutputConfig",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_بيرسيستينك_إعداد": "google.cloud.redis_v1.types.cloud_redis.PersistenceConfig",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_تلس_سيرتيفيكات": "google.cloud.redis_v1.types.cloud_redis.TlsCertificate",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_جكس_ديستيناتيون": "google.cloud.redis_v1.types.cloud_redis.GcsDestination",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_جكس_ساورك": "google.cloud.redis_v1.types.cloud_redis.GcsSource",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_جلب_ينستانك_اوث_نص_ريكويست": "google.cloud.redis_v1.types.cloud_redis.GetInstanceAuthStringRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_جلب_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.GetInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_حدّث_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.UpdateInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_ريستشيدول_مينتينانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.RescheduleMaintenanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_زون_ميتاداتا": "google.cloud.redis_v1.types.cloud_redis.ZoneMetadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_فيلوفير_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.FailoverInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_قائمة_ينستانسيس_ريسبونس": "google.cloud.redis_v1.types.cloud_redis.ListInstancesResponse",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_قائمة_ينستانسيس_ريكويست": "google.cloud.redis_v1.types.cloud_redis.ListInstancesRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_لوكاتيون_ميتاداتا": "google.cloud.redis_v1.types.cloud_redis.LocationMetadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_مينتينانك_بوليسي": "google.cloud.redis_v1.types.cloud_redis.MaintenancePolicy",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_مينتينانك_ستشيدول": "google.cloud.redis_v1.types.cloud_redis.MaintenanceSchedule",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_نود_معلومات": "google.cloud.redis_v1.types.cloud_redis.NodeInfo",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_وبجراد_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.UpgradeInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_وبيراتيون_ميتاداتا": "google.cloud.redis_v1.types.cloud_redis.OperationMetadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_ويكلي_مينتينانك_نافذة": "google.cloud.redis_v1.types.cloud_redis.WeeklyMaintenanceWindow",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_يكسبورت_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.ExportInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_يمبورت_ينستانك_ريكويست": "google.cloud.redis_v1.types.cloud_redis.ImportInstanceRequest",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_ينبوت_إعداد": "google.cloud.redis_v1.types.cloud_redis.InputConfig",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_ينستانك": "google.cloud.redis_v1.types.cloud_redis.Instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_أنواع_كلاود_ريديس_ينستانك_اوث_نص": "google.cloud.redis_v1.types.cloud_redis.InstanceAuthString",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_إنشاء_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.create_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_احذف_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.delete_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_احذف_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.delete_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_بارس_كومون_بروجيكت_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.parse_common_project_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_بارس_كومون_بيلينج_اكاونت_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.parse_common_billing_account_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_بارس_كومون_فولدير_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.parse_common_folder_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_بارس_كومون_لوكاتيون_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.parse_common_location_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_بارس_كومون_ورجانيزاتيون_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.parse_common_organization_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_بارس_ينستانك_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.parse_instance_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_جلب_لوكاتيون": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.get_location",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_جلب_متلس_يندبوينت_اند_سيرت_ساورك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.get_mtls_endpoint_and_cert_source",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_جلب_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.get_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_جلب_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.get_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_جلب_ينستانك_اوث_نص": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.get_instance_auth_string",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_حدّث_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.update_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_ريستشيدول_مينتينانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.reschedule_maintenance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_فروم_سيرفيك_اكاونت_معلومات": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.from_service_account_info",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.from_service_account_file",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_فيلوفير_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.failover_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_قائمة_لوكاتيونس": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.list_locations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_قائمة_وبيراتيونس": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.list_operations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_قائمة_ينستانسيس": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.list_instances",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_كانسيل_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.cancel_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_كومون_بروجيكت_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.common_project_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_كومون_بيلينج_اكاونت_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.common_billing_account_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_كومون_فولدير_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.common_folder_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_كومون_لوكاتيون_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.common_location_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_كومون_ورجانيزاتيون_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.common_organization_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_وبجراد_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.upgrade_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_يكسبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.export_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_يمبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.import_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_ينستانك_مسار": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.instance_path",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_باجيرس_قائمة_ينستانسيس_اسينك_باجير": "google.cloud.redis_v1.services.cloud_redis.pagers.ListInstancesAsyncPager",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_باجيرس_قائمة_ينستانسيس_باجير": "google.cloud.redis_v1.services.cloud_redis.pagers.ListInstancesPager",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_أساس_كلاود_ريديس_ترانسبورت": "google.cloud.redis_v1.services.cloud_redis.transports.base.CloudRedisTransport",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_أساس_كلاود_ريديس_ترانسبورت_أغلق": "google.cloud.redis_v1.services.cloud_redis.transports.base.CloudRedisTransport.close",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_اسينسيو_كلاود_ريديس_جربك_اسينك_IO_ترانسبورت": "google.cloud.redis_v1.services.cloud_redis.transports.grpc_asyncio.CloudRedisGrpcAsyncIOTransport",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_اسينسيو_كلاود_ريديس_جربك_اسينك_IO_ترانسبورت_أغلق": "google.cloud.redis_v1.services.cloud_redis.transports.grpc_asyncio.CloudRedisGrpcAsyncIOTransport.close",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_اسينسيو_كلاود_ريديس_جربك_اسينك_IO_ترانسبورت_إنشاء_تشانيل": "google.cloud.redis_v1.services.cloud_redis.transports.grpc_asyncio.CloudRedisGrpcAsyncIOTransport.create_channel",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_كلاود_ريديس_جربك_ترانسبورت": "google.cloud.redis_v1.services.cloud_redis.transports.grpc.CloudRedisGrpcTransport",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_كلاود_ريديس_جربك_ترانسبورت_أغلق": "google.cloud.redis_v1.services.cloud_redis.transports.grpc.CloudRedisGrpcTransport.close",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_كلاود_ريديس_جربك_ترانسبورت_إنشاء_تشانيل": "google.cloud.redis_v1.services.cloud_redis.transports.grpc.CloudRedisGrpcTransport.create_channel",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ترانسبورت": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestTransport",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ترانسبورت_أغلق": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestTransport.close",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ستوب": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestStub",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_إنشاء_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_create_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_احذف_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_delete_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_احذف_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_delete_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_جلب_لوكاتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_get_location",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_جلب_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_get_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_جلب_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_get_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_جلب_ينستانك_اوث_نص": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_get_instance_auth_string",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_حدّث_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_update_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_ريستشيدول_مينتينانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_reschedule_maintenance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_فيلوفير_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_failover_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_قائمة_لوكاتيونس": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_list_locations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_قائمة_وبيراتيونس": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_list_operations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_قائمة_ينستانسيس": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_list_instances",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_كانسيل_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_cancel_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_وبجراد_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_upgrade_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_يكسبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_export_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بر_يمبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.pre_import_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_إنشاء_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_create_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_إنشاء_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_create_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_احذف_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_delete_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_احذف_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_delete_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_احذف_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_delete_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_جلب_لوكاتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_get_location",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_جلب_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_get_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_جلب_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_get_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_جلب_ينستانك_اوث_نص": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_get_instance_auth_string",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_جلب_ينستانك_اوث_نص_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_get_instance_auth_string_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_جلب_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_get_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_حدّث_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_update_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_حدّث_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_update_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_ريستشيدول_مينتينانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_reschedule_maintenance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_ريستشيدول_مينتينانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_reschedule_maintenance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_فيلوفير_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_failover_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_فيلوفير_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_failover_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_قائمة_لوكاتيونس": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_list_locations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_قائمة_وبيراتيونس": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_list_operations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_قائمة_ينستانسيس": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_list_instances",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_قائمة_ينستانسيس_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_list_instances_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_كانسيل_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_cancel_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_وبجراد_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_upgrade_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_وبجراد_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_upgrade_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_يكسبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_export_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_يكسبورت_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_export_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_يمبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_import_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلاود_ريديس_ريست_ينتيرسيبتور_بوست_يمبورت_ينستانك_ويث_ميتاداتا": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CloudRedisRestInterceptor.post_import_instance_with_metadata",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_إنشاء_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.create_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_احذف_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.delete_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_احذف_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.delete_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_جلب_لوكاتيون": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.get_location",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_جلب_متلس_يندبوينت_اند_سيرت_ساورك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.get_mtls_endpoint_and_cert_source",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_جلب_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.get_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_جلب_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.get_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_جلب_ينستانك_اوث_نص": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.get_instance_auth_string",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_حدّث_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.update_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_ريستشيدول_مينتينانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.reschedule_maintenance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_فروم_سيرفيك_اكاونت_معلومات": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.from_service_account_info",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_فروم_سيرفيك_اكاونت_ملف": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.from_service_account_file",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_فيلوفير_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.failover_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_قائمة_لوكاتيونس": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.list_locations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_قائمة_وبيراتيونس": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.list_operations",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_قائمة_ينستانسيس": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.list_instances",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_كانسيل_وبيراتيون": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.cancel_operation",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_ميتا": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClientMeta",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_ميتا_جلب_ترانسبورت_كلاس": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClientMeta.get_transport_class",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_وبجراد_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.upgrade_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_يكسبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.export_instance",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_يمبورت_ينستانك": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.import_instance",
}

GCP_REDIS_CONSTS = {
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_افتراضي_MTLS_يندبوينت": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.DEFAULT_MTLS_ENDPOINT",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلاود_ريديس_اسينك_كلينت_افتراضي_يندبوينت": "google.cloud.redis_v1.services.cloud_redis.async_client.CloudRedisAsyncClient.DEFAULT_ENDPOINT",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_اسينك_كلينت_كلينت_تسجيل_سوبورتيد": "google.cloud.redis_v1.services.cloud_redis.async_client.CLIENT_LOGGING_SUPPORTED",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_أساس_كلاود_ريديس_ترانسبورت_افتراضي_HOST": "google.cloud.redis_v1.services.cloud_redis.transports.base.CloudRedisTransport.DEFAULT_HOST",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_اسينسيو_كلينت_تسجيل_سوبورتيد": "google.cloud.redis_v1.services.cloud_redis.transports.grpc_asyncio.CLIENT_LOGGING_SUPPORTED",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_جربك_كلينت_تسجيل_سوبورتيد": "google.cloud.redis_v1.services.cloud_redis.transports.grpc.CLIENT_LOGGING_SUPPORTED",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_ترانسبورتس_ريست_كلينت_تسجيل_سوبورتيد": "google.cloud.redis_v1.services.cloud_redis.transports.rest.CLIENT_LOGGING_SUPPORTED",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_افتراضي_MTLS_يندبوينت": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.DEFAULT_MTLS_ENDPOINT",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلاود_ريديس_كلينت_افتراضي_يندبوينت": "google.cloud.redis_v1.services.cloud_redis.client.CloudRedisClient.DEFAULT_ENDPOINT",
    "جوجل_ريديس_كلاود_ريديس_ف_1_سيرفيسيس_كلاود_ريديس_كلينت_كلينت_تسجيل_سوبورتيد": "google.cloud.redis_v1.services.cloud_redis.client.CLIENT_LOGGING_SUPPORTED",
}

IMPORT_MODULES = ['google.cloud.redis_v1', 'google.cloud.redis_v1.services.cloud_redis.async_client', 'google.cloud.redis_v1.services.cloud_redis.client', 'google.cloud.redis_v1.services.cloud_redis.pagers', 'google.cloud.redis_v1.services.cloud_redis.transports.base', 'google.cloud.redis_v1.services.cloud_redis.transports.grpc', 'google.cloud.redis_v1.services.cloud_redis.transports.grpc_asyncio', 'google.cloud.redis_v1.services.cloud_redis.transports.rest', 'google.cloud.redis_v1.types.cloud_redis']
IMPORT_CHECK = r"(?<![\w.])(?:google.cloud.redis_v1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GCP_REDIS_HELP = [
    "# gcp_redis - ريديس جوجل",
]

_GCP_REDIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gcp_redis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GCP_REDIS_CONSTS:
        return GCP_REDIS_CONSTS[word]
    if word in GCP_REDIS_FUNCS:
        return GCP_REDIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GCP_REDIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GCP_REDIS_TOKEN.sub(_gcp_redis_replace, text)
