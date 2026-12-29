Last updated: 2026-12-17

# مكتبة datastruct للغة APL

مكتبة datastruct للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datastruct`.

## التثبيت

```
عمار مكتبة تحميل datastruct
```

أو من داخل مشروعك:

```apl
استورد datastruct
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datastruct`، فلازم تكون متسطبة:

```
pip install py-datastruct
```

## الكلمات اللي بتضيفها

**120 عنصراً عربياً** (الدوال: 110، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتاستروكت_أنواع_IO_هوك` | `datastruct.types.IOHook` | دالة |
| `داتاستروكت_أنواع_IO_هوك_ابحث` | `datastruct.types.IOHook.seek` | دالة |
| `داتاستروكت_أنواع_IO_هوك_اقرأ` | `datastruct.types.IOHook.read` | دالة |
| `داتاستروكت_أنواع_IO_هوك_اكتب` | `datastruct.types.IOHook.write` | دالة |
| `داتاستروكت_أنواع_IO_هوك_تيل` | `datastruct.types.IOHook.tell` | دالة |
| `داتاستروكت_أنواع_IO_هوك_نهاية` | `datastruct.types.IOHook.end` | دالة |
| `داتاستروكت_أنواع_IO_هوك_ينيت` | `datastruct.types.IOHook.init` | دالة |
| `داتاستروكت_أنواع_إعداد` | `datastruct.types.Config` | دالة |
| `داتاستروكت_أنواع_ادابتير` | `datastruct.types.Adapter` | دالة |
| `داتاستروكت_أنواع_ادابتير_ديكود` | `datastruct.types.Adapter.decode` | دالة |
| `داتاستروكت_أنواع_ادابتير_ينكود` | `datastruct.types.Adapter.encode` | دالة |
| `داتاستروكت_أنواع_فيلد_ميتا` | `datastruct.types.FieldMeta` | دالة |
| `داتاستروكت_أنواع_فيلد_نوع` | `datastruct.types.FieldType` | دالة |
| `داتاستروكت_أنواع_كونتيكست` | `datastruct.types.Context` | دالة |
| `داتاستروكت_أنواع_كونتينير` | `datastruct.types.Container` | دالة |
| `داتاستروكت_أنواع_هوك` | `datastruct.types.Hook` | دالة |
| `داتاستروكت_أنواع_هوك_اقرأ` | `datastruct.types.Hook.read` | دالة |
| `داتاستروكت_أنواع_هوك_اكتب` | `datastruct.types.Hook.write` | دالة |
| `داتاستروكت_أنواع_هوك_حدّث` | `datastruct.types.Hook.update` | دالة |
| `داتاستروكت_أنواع_هوك_نهاية` | `datastruct.types.Hook.end` | دالة |
| `داتاستروكت_أنواع_هوك_ينيت` | `datastruct.types.Hook.init` | دالة |
| `داتاستروكت_أنواع_ينديانيس` | `datastruct.types.Endianness` | دالة |
| `داتاستروكت_إعداد_داتاستروكت` | `datastruct.config.datastruct` | دالة |
| `داتاستروكت_إعداد_داتاستروكت_إعداد` | `datastruct.config.datastruct_config` | دالة |
| `داتاستروكت_إعداد_داتاستروكت_جلب_إعداد` | `datastruct.config.datastruct_get_config` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_ابحث` | `datastruct.fields.special.seek` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_اكتيون` | `datastruct.fields.special.action` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_اليجن` | `datastruct.fields.special.align` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_اليجنتو` | `datastruct.fields.special.alignto` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_بادينج` | `datastruct.fields.special.padding` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_سكيب` | `datastruct.fields.special.skip` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_هوك` | `datastruct.fields.special.hook` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_هوك_نهاية` | `datastruct.fields.special.hook_end` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_يو` | `datastruct.fields.special.io` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_يو_نهاية` | `datastruct.fields.special.io_end` | دالة |
| `داتاستروكت_فيلدس_ستاندارد_بويلت` | `datastruct.fields.standard.built` | دالة |
| `داتاستروكت_فيلدس_ستاندارد_سوبفيلد` | `datastruct.fields.standard.subfield` | دالة |
| `داتاستروكت_فيلدس_ستاندارد_فيلد` | `datastruct.fields.standard.field` | دالة |
| `داتاستروكت_فيلدس_غلاف_ادابتير` | `datastruct.fields.wrapper.adapter` | دالة |
| `داتاستروكت_فيلدس_غلاف_سويتش` | `datastruct.fields.wrapper.switch` | دالة |
| `داتاستروكت_فيلدس_غلاف_كرر` | `datastruct.fields.wrapper.repeat` | دالة |
| `داتاستروكت_فيلدس_غلاف_كوند` | `datastruct.fields.wrapper.cond` | دالة |
| `داتاستروكت_فيلدس_هيلبير_باكينج` | `datastruct.fields.helper.packing` | دالة |
| `داتاستروكت_فيلدس_هيلبير_بروب` | `datastruct.fields.helper.probe` | دالة |
| `داتاستروكت_فيلدس_هيلبير_بوفير_بدء` | `datastruct.fields.helper.buffer_start` | دالة |
| `داتاستروكت_فيلدس_هيلبير_بوفير_نهاية` | `datastruct.fields.helper.buffer_end` | دالة |
| `داتاستروكت_فيلدس_هيلبير_بيتفيلد` | `datastruct.fields.helper.bitfield` | دالة |
| `داتاستروكت_فيلدس_هيلبير_بيتيستر` | `datastruct.fields.helper.bytestr` | دالة |
| `داتاستروكت_فيلدس_هيلبير_تشيكسوم_بدء` | `datastruct.fields.helper.checksum_start` | دالة |
| `داتاستروكت_فيلدس_هيلبير_تشيكسوم_فيلد` | `datastruct.fields.helper.checksum_field` | دالة |
| `داتاستروكت_فيلدس_هيلبير_تشيكسوم_نهاية` | `datastruct.fields.helper.checksum_end` | دالة |
| `داتاستروكت_فيلدس_هيلبير_تيل` | `datastruct.fields.helper.tell` | دالة |
| `داتاستروكت_فيلدس_هيلبير_تيل_ينتو` | `datastruct.fields.helper.tell_into` | دالة |
| `داتاستروكت_فيلدس_هيلبير_فاربيتيس` | `datastruct.fields.helper.varbytes` | دالة |
| `داتاستروكت_فيلدس_هيلبير_فارتيكست` | `datastruct.fields.helper.vartext` | دالة |
| `داتاستروكت_فيلدس_هيلبير_فارليست` | `datastruct.fields.helper.varlist` | دالة |
| `داتاستروكت_فيلدس_هيلبير_فاليدات` | `datastruct.fields.helper.validate` | دالة |
| `داتاستروكت_فيلدس_هيلبير_فيرتوال` | `datastruct.fields.helper.virtual` | دالة |
| `داتاستروكت_فيلدس_هيلبير_كريبت` | `datastruct.fields.helper.crypt` | دالة |
| `داتاستروكت_فيلدس_هيلبير_كريبت_نهاية` | `datastruct.fields.helper.crypt_end` | دالة |
| `داتاستروكت_فيلدس_هيلبير_كونست` | `datastruct.fields.helper.const` | دالة |
| `داتاستروكت_فيلدس_هيلبير_كونست_ينتو` | `datastruct.fields.helper.const_into` | دالة |
| `داتاستروكت_فيلدس_هيلبير_نص` | `datastruct.fields.helper.text` | دالة |
| `داتاستروكت_فيلدس_هيلبير_ونباكينج` | `datastruct.fields.helper.unpacking` | دالة |
| `داتاستروكت_فيلدس_هيلبير_يفال_ينتو` | `datastruct.fields.helper.eval_into` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت` | `datastruct.main.DataStruct` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_إعداد` | `datastruct.main.DataStruct.config` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_اسديكت` | `datastruct.main.DataStruct.asdict` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_باك` | `datastruct.main.DataStruct.pack` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_سيزيوف` | `datastruct.main.DataStruct.sizeof` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_فيلدس` | `datastruct.main.DataStruct.fields` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_كلاسفيلدس` | `datastruct.main.DataStruct.classfields` | دالة |
| `داتاستروكت_مين_بيانات_ستروكت_ونباك` | `datastruct.main.DataStruct.unpack` | دالة |
| `داتاستروكت_مين_سيزيوف` | `datastruct.main.sizeof` | دالة |
| `داتاستروكت_وتيلس_أنواع_تشيك_أنواع_طابق` | `datastruct.utils.types.check_types_match` | دالة |
| `داتاستروكت_وتيلس_أنواع_تشيك_قيمة_نوع` | `datastruct.utils.types.check_value_type` | دالة |
| `داتاستروكت_وتيلس_أنواع_تشيك_كلاس_نوع` | `datastruct.utils.types.check_class_type` | دالة |
| `داتاستروكت_وتيلس_أنواع_ديكود_نوع` | `datastruct.utils.types.decode_type` | دالة |
| `داتاستروكت_وتيلس_فاليداتيون_فاليد_نوع` | `datastruct.utils.validation.ValidType` | دالة |
| `داتاستروكت_وتيلس_فاليداتيون_فيلد_فاليدات` | `datastruct.utils.validation.field_validate` | دالة |
| `داتاستروكت_وتيلس_فمت_فمت_تشيك` | `datastruct.utils.fmt.fmt_check` | دالة |
| `داتاستروكت_وتيلس_فمت_فمت_يفالوات` | `datastruct.utils.fmt.fmt_evaluate` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_جلب_أساس` | `datastruct.utils.fields.field_get_base` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_جلب_افتراضي` | `datastruct.utils.fields.field_get_default` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_جلب_بادينج` | `datastruct.utils.fields.field_get_padding` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_جلب_ميتا` | `datastruct.utils.fields.field_get_meta` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_دو_ابحث` | `datastruct.utils.fields.field_do_seek` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_ديكود` | `datastruct.utils.fields.field_decode` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_سويتش_أساس` | `datastruct.utils.fields.field_switch_base` | دالة |
| `داتاستروكت_وتيلس_فيلدس_فيلد_ينكود` | `datastruct.utils.fields.field_encode` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_بويلد_جلوبال_كونتيكست` | `datastruct.utils.context.build_global_context` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_بويلد_كونتيكست` | `datastruct.utils.context.build_context` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_كتكس_اقرأ` | `datastruct.utils.context.ctx_read` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_كتكس_اكتب` | `datastruct.utils.context.ctx_write` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_هوك_ابلي` | `datastruct.utils.context.hook_apply` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_هوك_دو` | `datastruct.utils.context.hook_do` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_يفالوات` | `datastruct.utils.context.evaluate` | دالة |
| `داتاستروكت_وتيلس_كونتيكست_يو_ابلي` | `datastruct.utils.context.io_apply` | دالة |
| `داتاستروكت_وتيلس_ميسك_حشو_وب` | `datastruct.utils.misc.pad_up` | دالة |
| `داتاستروكت_وتيلس_ميسك_ريبستر` | `datastruct.utils.misc.repstr` | دالة |
| `داتاستروكت_وتيلس_ميسك_سيزينج_IO` | `datastruct.utils.misc.SizingIO` | دالة |
| `داتاستروكت_وتيلس_ميسك_سيزينج_IO_أضف` | `datastruct.utils.misc.SizingIO.add` | دالة |
| `داتاستروكت_وتيلس_ميسك_سيزينج_IO_ابحث` | `datastruct.utils.misc.SizingIO.seek` | دالة |
| `داتاستروكت_وتيلس_ميسك_سيزينج_IO_اكتب` | `datastruct.utils.misc.SizingIO.write` | دالة |
| `داتاستروكت_وتيلس_ميسك_سيزينج_IO_تيل` | `datastruct.utils.misc.SizingIO.tell` | دالة |
| `داتاستروكت_وتيلس_ميسك_قاموس_2_نص` | `datastruct.utils.misc.dict2str` | دالة |
| `داتاستروكت_وتيلس_ميسك_ميموري_IO` | `datastruct.utils.misc.MemoryIO` | دالة |
| `داتاستروكت_وتيلس_ميسك_ميموري_IO_ابحث` | `datastruct.utils.misc.MemoryIO.seek` | دالة |
| `داتاستروكت_وتيلس_ميسك_ميموري_IO_اقرأ` | `datastruct.utils.misc.MemoryIO.read` | دالة |
| `داتاستروكت_وتيلس_ميسك_ميموري_IO_تيل` | `datastruct.utils.misc.MemoryIO.tell` | دالة |
| `داتاستروكت_فيلدس_سبيسيال_SEEK_CUR` | `datastruct.fields.special.SEEK_CUR` | ثابت |
| `داتاستروكت_فيلدس_سبيسيال_SEEK_SET` | `datastruct.fields.special.SEEK_SET` | ثابت |
| `داتاستروكت_وتيلس_فمت_FMT_SPEC` | `datastruct.utils.fmt.FMT_SPEC` | ثابت |
| `داتاستروكت_وتيلس_فمت_FMT_ينديان` | `datastruct.utils.fmt.FMT_ENDIAN` | ثابت |
| `داتاستروكت_وتيلس_فيلدس_SEEK_CUR` | `datastruct.utils.fields.SEEK_CUR` | ثابت |
| `داتاستروكت_وتيلس_كونتيكست_SEEK_CUR` | `datastruct.utils.context.SEEK_CUR` | ثابت |
| `داتاستروكت_وتيلس_كونتيكست_SEEK_SET` | `datastruct.utils.context.SEEK_SET` | ثابت |
| `داتاستروكت_وتيلس_ميسك_SEEK_CUR` | `datastruct.utils.misc.SEEK_CUR` | ثابت |
| `داتاستروكت_وتيلس_ميسك_SEEK_END` | `datastruct.utils.misc.SEEK_END` | ثابت |
| `داتاستروكت_وتيلس_ميسك_SEEK_SET` | `datastruct.utils.misc.SEEK_SET` | ثابت |
