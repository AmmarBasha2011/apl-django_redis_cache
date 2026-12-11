"""مولّد تلقائياً — مكتبة django_redis_cache لـ APL.

مكتبة redis_cache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redis_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_REDIS_CACHE_FUNCS = {
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة": "redis_cache.backends.base.BaseRedisCache",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_أضف": "redis_cache.backends.base.BaseRedisCache.add",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_إنشاء_كلينت": "redis_cache.backends.base.BaseRedisCache.create_client",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف": "redis_cache.backends.base.BaseRedisCache.delete",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف_باتيرن": "redis_cache.backends.base.BaseRedisCache.delete_pattern",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_احذف_كثير": "redis_cache.backends.base.BaseRedisCache.delete_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_امسح": "redis_cache.backends.base.BaseRedisCache.clear",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_بريب_قيمة": "redis_cache.backends.base.BaseRedisCache.prep_value",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_بيرسيست": "redis_cache.backends.base.BaseRedisCache.persist",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_تاوتش": "redis_cache.backends.base.BaseRedisCache.touch",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب": "redis_cache.backends.base.BaseRedisCache.get",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_بارسير_كلاس": "redis_cache.backends.base.BaseRedisCache.get_parser_class",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_باسورد": "redis_cache.backends.base.BaseRedisCache.get_password",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_بيكل_فيرسيون": "redis_cache.backends.base.BaseRedisCache.get_pickle_version",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_دب": "redis_cache.backends.base.BaseRedisCache.get_db",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_سوكيت_كونيكت_مهلة": "redis_cache.backends.base.BaseRedisCache.get_socket_connect_timeout",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_سوكيت_مهلة": "redis_cache.backends.base.BaseRedisCache.get_socket_timeout",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_سيرياليزير_كلاس": "redis_cache.backends.base.BaseRedisCache.get_serializer_class",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_سيرياليزير_كلاس_كوارجس": "redis_cache.backends.base.BaseRedisCache.get_serializer_class_kwargs",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_قيمة": "redis_cache.backends.base.BaseRedisCache.get_value",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كثير": "redis_cache.backends.base.BaseRedisCache.get_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كومبريسور_كلاس": "redis_cache.backends.base.BaseRedisCache.get_compressor_class",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كومبريسور_كلاس_كوارجس": "redis_cache.backends.base.BaseRedisCache.get_compressor_class_kwargs",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كونيكتيون_بول_كلاس": "redis_cache.backends.base.BaseRedisCache.get_connection_pool_class",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_كونيكتيون_بول_كلاس_كوارجس": "redis_cache.backends.base.BaseRedisCache.get_connection_pool_class_kwargs",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_ماستير_كلينت": "redis_cache.backends.base.BaseRedisCache.get_master_client",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_مهلة": "redis_cache.backends.base.BaseRedisCache.get_timeout",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_جلب_ور_ضبط": "redis_cache.backends.base.BaseRedisCache.get_or_set",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ديسيرياليز": "redis_cache.backends.base.BaseRedisCache.deserialize",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ديكومبريس": "redis_cache.backends.base.BaseRedisCache.decompress",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_رينسيرت_مفاتيح": "redis_cache.backends.base.BaseRedisCache.reinsert_keys",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_سيرياليز": "redis_cache.backends.base.BaseRedisCache.serialize",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ضبط": "redis_cache.backends.base.BaseRedisCache.set",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ضبط_كثير": "redis_cache.backends.base.BaseRedisCache.set_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_قفل": "redis_cache.backends.base.BaseRedisCache.lock",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_كومبريس": "redis_cache.backends.base.BaseRedisCache.compress",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ماك_مفاتيح": "redis_cache.backends.base.BaseRedisCache.make_keys",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_مدة_حياة": "redis_cache.backends.base.BaseRedisCache.ttl",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_يملك_مفتاح": "redis_cache.backends.base.BaseRedisCache.has_key",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ينكر": "redis_cache.backends.base.BaseRedisCache.incr",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_أساس_ريديس_ذاكرة_مؤقتة_ينكر_فيرسيون": "redis_cache.backends.base.BaseRedisCache.incr_version",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_جلب_كلينت": "redis_cache.backends.base.get_client",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة": "redis_cache.backends.dummy.RedisDummyCache",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة_احذف_باتيرن": "redis_cache.backends.dummy.RedisDummyCache.delete_pattern",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة_انتهاء": "redis_cache.backends.dummy.RedisDummyCache.expire",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة_بيرسيست": "redis_cache.backends.dummy.RedisDummyCache.persist",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة_جلب_ور_ضبط": "redis_cache.backends.dummy.RedisDummyCache.get_or_set",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة_رينسيرت_مفاتيح": "redis_cache.backends.dummy.RedisDummyCache.reinsert_keys",
    "ريديس_ذاكرة_مؤقتة_باكيندس_دومي_ريديس_دومي_ذاكرة_مؤقتة_مدة_حياة": "redis_cache.backends.dummy.RedisDummyCache.ttl",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة": "redis_cache.backends.single.RedisCache",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_احذف_باتيرن": "redis_cache.backends.single.RedisCache.delete_pattern",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_احذف_كثير": "redis_cache.backends.single.RedisCache.delete_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_امسح": "redis_cache.backends.single.RedisCache.clear",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_جلب_كثير": "redis_cache.backends.single.RedisCache.get_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_جلب_كلينت": "redis_cache.backends.single.RedisCache.get_client",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_رينسيرت_مفاتيح": "redis_cache.backends.single.RedisCache.reinsert_keys",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_ضبط_كثير": "redis_cache.backends.single.RedisCache.set_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_سينجل_ريديس_ذاكرة_مؤقتة_ينكر_فيرسيون": "redis_cache.backends.single.RedisCache.incr_version",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة": "redis_cache.backends.multiple.ShardedRedisCache",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_احذف_باتيرن": "redis_cache.backends.multiple.ShardedRedisCache.delete_pattern",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_احذف_كثير": "redis_cache.backends.multiple.ShardedRedisCache.delete_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_امسح": "redis_cache.backends.multiple.ShardedRedisCache.clear",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_جلب_كثير": "redis_cache.backends.multiple.ShardedRedisCache.get_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_جلب_كلينت": "redis_cache.backends.multiple.ShardedRedisCache.get_client",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_رينسيرت_مفاتيح": "redis_cache.backends.multiple.ShardedRedisCache.reinsert_keys",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_شارد": "redis_cache.backends.multiple.ShardedRedisCache.shard",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_ضبط_كثير": "redis_cache.backends.multiple.ShardedRedisCache.set_many",
    "ريديس_ذاكرة_مؤقتة_باكيندس_مولتيبل_شارديد_ريديس_ذاكرة_مؤقتة_ينكر_فيرسيون": "redis_cache.backends.multiple.ShardedRedisCache.incr_version",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_JSON_سيرياليزير": "redis_cache.serializers.JSONSerializer",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_JSON_سيرياليزير_ديسيرياليز": "redis_cache.serializers.JSONSerializer.deserialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_JSON_سيرياليزير_سيرياليز": "redis_cache.serializers.JSONSerializer.serialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_MSG_باك_سيرياليزير": "redis_cache.serializers.MSGPackSerializer",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_MSG_باك_سيرياليزير_ديسيرياليز": "redis_cache.serializers.MSGPackSerializer.deserialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_MSG_باك_سيرياليزير_سيرياليز": "redis_cache.serializers.MSGPackSerializer.serialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_YAML_سيرياليزير": "redis_cache.serializers.YAMLSerializer",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_YAML_سيرياليزير_ديسيرياليز": "redis_cache.serializers.YAMLSerializer.deserialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_YAML_سيرياليزير_سيرياليز": "redis_cache.serializers.YAMLSerializer.serialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_أساس_سيرياليزير": "redis_cache.serializers.BaseSerializer",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_أساس_سيرياليزير_ديسيرياليز": "redis_cache.serializers.BaseSerializer.deserialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_أساس_سيرياليزير_سيرياليز": "redis_cache.serializers.BaseSerializer.serialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير": "redis_cache.serializers.PickleSerializer",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير_ديسيرياليز": "redis_cache.serializers.PickleSerializer.deserialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_بيكل_سيرياليزير_سيرياليز": "redis_cache.serializers.PickleSerializer.serialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_دومي_سيرياليزير": "redis_cache.serializers.DummySerializer",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_دومي_سيرياليزير_ديسيرياليز": "redis_cache.serializers.DummySerializer.deserialize",
    "ريديس_ذاكرة_مؤقتة_سيرياليزيرس_دومي_سيرياليزير_سيرياليز": "redis_cache.serializers.DummySerializer.serialize",
    "ريديس_ذاكرة_مؤقتة_شاردير_جلب_سلوت": "redis_cache.sharder.get_slot",
    "ريديس_ذاكرة_مؤقتة_شاردير_نود": "redis_cache.sharder.Node",
    "ريديس_ذاكرة_مؤقتة_شاردير_هاش_رينج": "redis_cache.sharder.HashRing",
    "ريديس_ذاكرة_مؤقتة_شاردير_هاش_رينج_أضف": "redis_cache.sharder.HashRing.add",
    "ريديس_ذاكرة_مؤقتة_شاردير_هاش_رينج_احذف": "redis_cache.sharder.HashRing.remove",
    "ريديس_ذاكرة_مؤقتة_شاردير_هاش_رينج_جلب_نود": "redis_cache.sharder.HashRing.get_node",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_B_اضمم_2_كومبريسور": "redis_cache.compressors.BZip2Compressor",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_B_اضمم_2_كومبريسور_ديكومبريس": "redis_cache.compressors.BZip2Compressor.decompress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_B_اضمم_2_كومبريسور_كومبريس": "redis_cache.compressors.BZip2Compressor.compress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_Z_ليب_كومبريسور": "redis_cache.compressors.ZLibCompressor",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_Z_ليب_كومبريسور_ديكومبريس": "redis_cache.compressors.ZLibCompressor.decompress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_Z_ليب_كومبريسور_كومبريس": "redis_cache.compressors.ZLibCompressor.compress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_أساس_كومبريسور": "redis_cache.compressors.BaseCompressor",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_أساس_كومبريسور_ديكومبريس": "redis_cache.compressors.BaseCompressor.decompress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_أساس_كومبريسور_كومبريس": "redis_cache.compressors.BaseCompressor.compress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_نوب_كومبريسور": "redis_cache.compressors.NoopCompressor",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_نوب_كومبريسور_ديكومبريس": "redis_cache.compressors.NoopCompressor.decompress",
    "ريديس_ذاكرة_مؤقتة_كومبريسورس_نوب_كومبريسور_كومبريس": "redis_cache.compressors.NoopCompressor.compress",
    "ريديس_ذاكرة_مؤقتة_كونيكتيون_ذاكرة_مؤقتة_كونيكتيون_بول": "redis_cache.connection.CacheConnectionPool",
    "ريديس_ذاكرة_مؤقتة_كونيكتيون_ذاكرة_مؤقتة_كونيكتيون_بول_جلب_كونيكتيون_بول": "redis_cache.connection.CacheConnectionPool.get_connection_pool",
    "ريديس_ذاكرة_مؤقتة_كونيكتيون_ذاكرة_مؤقتة_كونيكتيون_بول_ريسيت": "redis_cache.connection.CacheConnectionPool.reset",
    "ريديس_ذاكرة_مؤقتة_وتيلس_بارس_كونيكتيون_كوارجس": "redis_cache.utils.parse_connection_kwargs",
    "ريديس_ذاكرة_مؤقتة_وتيلس_جلب_سيرفيرس": "redis_cache.utils.get_servers",
    "ريديس_ذاكرة_مؤقتة_وتيلس_يمبورت_كلاس": "redis_cache.utils.import_class",
}

DJANGO_REDIS_CACHE_CONSTS = {
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_KEY_NON_فولاتيل": "redis_cache.backends.base.KEY_NON_VOLATILE",
    "ريديس_ذاكرة_مؤقتة_باكيندس_أساس_KEY_منتهي": "redis_cache.backends.base.KEY_EXPIRED",
    "ريديس_ذاكرة_مؤقتة_شاردير_ديجيتس": "redis_cache.sharder.DIGITS",
    "ريديس_ذاكرة_مؤقتة_كونستانتس_KEY_NON_فولاتيل": "redis_cache.constants.KEY_NON_VOLATILE",
    "ريديس_ذاكرة_مؤقتة_كونستانتس_KEY_منتهي": "redis_cache.constants.KEY_EXPIRED",
}

IMPORT_MODULES = ['redis_cache', 'redis_cache.backends.base', 'redis_cache.backends.dummy', 'redis_cache.backends.multiple', 'redis_cache.backends.single', 'redis_cache.compressors', 'redis_cache.connection', 'redis_cache.constants', 'redis_cache.serializers', 'redis_cache.sharder', 'redis_cache.utils']
IMPORT_CHECK = r"(?<![\w.])(?:redis_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_REDIS_CACHE_HELP = [
    "# django_redis_cache - مكتبة redis_cache للغة APL",
]

_DJANGO_REDIS_CACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_redis_cache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_REDIS_CACHE_CONSTS:
        return DJANGO_REDIS_CACHE_CONSTS[word]
    if word in DJANGO_REDIS_CACHE_FUNCS:
        return DJANGO_REDIS_CACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_REDIS_CACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_REDIS_CACHE_TOKEN.sub(_django_redis_cache_replace, text)
