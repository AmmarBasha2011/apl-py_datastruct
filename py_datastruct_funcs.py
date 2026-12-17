"""مولّد تلقائياً — مكتبة py_datastruct لـ APL.

مكتبة py_datastruct للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datastruct، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_DATASTRUCT_FUNCS = {
    "داتاستروكت_أنواع_IO_هوك": "datastruct.types.IOHook",
    "داتاستروكت_أنواع_IO_هوك_ابحث": "datastruct.types.IOHook.seek",
    "داتاستروكت_أنواع_IO_هوك_اقرأ": "datastruct.types.IOHook.read",
    "داتاستروكت_أنواع_IO_هوك_اكتب": "datastruct.types.IOHook.write",
    "داتاستروكت_أنواع_IO_هوك_تيل": "datastruct.types.IOHook.tell",
    "داتاستروكت_أنواع_IO_هوك_نهاية": "datastruct.types.IOHook.end",
    "داتاستروكت_أنواع_IO_هوك_ينيت": "datastruct.types.IOHook.init",
    "داتاستروكت_أنواع_إعداد": "datastruct.types.Config",
    "داتاستروكت_أنواع_ادابتير": "datastruct.types.Adapter",
    "داتاستروكت_أنواع_ادابتير_ديكود": "datastruct.types.Adapter.decode",
    "داتاستروكت_أنواع_ادابتير_ينكود": "datastruct.types.Adapter.encode",
    "داتاستروكت_أنواع_فيلد_ميتا": "datastruct.types.FieldMeta",
    "داتاستروكت_أنواع_فيلد_نوع": "datastruct.types.FieldType",
    "داتاستروكت_أنواع_كونتيكست": "datastruct.types.Context",
    "داتاستروكت_أنواع_كونتينير": "datastruct.types.Container",
    "داتاستروكت_أنواع_هوك": "datastruct.types.Hook",
    "داتاستروكت_أنواع_هوك_اقرأ": "datastruct.types.Hook.read",
    "داتاستروكت_أنواع_هوك_اكتب": "datastruct.types.Hook.write",
    "داتاستروكت_أنواع_هوك_حدّث": "datastruct.types.Hook.update",
    "داتاستروكت_أنواع_هوك_نهاية": "datastruct.types.Hook.end",
    "داتاستروكت_أنواع_هوك_ينيت": "datastruct.types.Hook.init",
    "داتاستروكت_أنواع_ينديانيس": "datastruct.types.Endianness",
    "داتاستروكت_إعداد_داتاستروكت": "datastruct.config.datastruct",
    "داتاستروكت_إعداد_داتاستروكت_إعداد": "datastruct.config.datastruct_config",
    "داتاستروكت_إعداد_داتاستروكت_جلب_إعداد": "datastruct.config.datastruct_get_config",
    "داتاستروكت_فيلدس_سبيسيال_ابحث": "datastruct.fields.special.seek",
    "داتاستروكت_فيلدس_سبيسيال_اكتيون": "datastruct.fields.special.action",
    "داتاستروكت_فيلدس_سبيسيال_اليجن": "datastruct.fields.special.align",
    "داتاستروكت_فيلدس_سبيسيال_اليجنتو": "datastruct.fields.special.alignto",
    "داتاستروكت_فيلدس_سبيسيال_بادينج": "datastruct.fields.special.padding",
    "داتاستروكت_فيلدس_سبيسيال_سكيب": "datastruct.fields.special.skip",
    "داتاستروكت_فيلدس_سبيسيال_هوك": "datastruct.fields.special.hook",
    "داتاستروكت_فيلدس_سبيسيال_هوك_نهاية": "datastruct.fields.special.hook_end",
    "داتاستروكت_فيلدس_سبيسيال_يو": "datastruct.fields.special.io",
    "داتاستروكت_فيلدس_سبيسيال_يو_نهاية": "datastruct.fields.special.io_end",
    "داتاستروكت_فيلدس_ستاندارد_بويلت": "datastruct.fields.standard.built",
    "داتاستروكت_فيلدس_ستاندارد_سوبفيلد": "datastruct.fields.standard.subfield",
    "داتاستروكت_فيلدس_ستاندارد_فيلد": "datastruct.fields.standard.field",
    "داتاستروكت_فيلدس_غلاف_ادابتير": "datastruct.fields.wrapper.adapter",
    "داتاستروكت_فيلدس_غلاف_سويتش": "datastruct.fields.wrapper.switch",
    "داتاستروكت_فيلدس_غلاف_كرر": "datastruct.fields.wrapper.repeat",
    "داتاستروكت_فيلدس_غلاف_كوند": "datastruct.fields.wrapper.cond",
    "داتاستروكت_فيلدس_هيلبير_باكينج": "datastruct.fields.helper.packing",
    "داتاستروكت_فيلدس_هيلبير_بروب": "datastruct.fields.helper.probe",
    "داتاستروكت_فيلدس_هيلبير_بوفير_بدء": "datastruct.fields.helper.buffer_start",
    "داتاستروكت_فيلدس_هيلبير_بوفير_نهاية": "datastruct.fields.helper.buffer_end",
    "داتاستروكت_فيلدس_هيلبير_بيتفيلد": "datastruct.fields.helper.bitfield",
    "داتاستروكت_فيلدس_هيلبير_بيتيستر": "datastruct.fields.helper.bytestr",
    "داتاستروكت_فيلدس_هيلبير_تشيكسوم_بدء": "datastruct.fields.helper.checksum_start",
    "داتاستروكت_فيلدس_هيلبير_تشيكسوم_فيلد": "datastruct.fields.helper.checksum_field",
    "داتاستروكت_فيلدس_هيلبير_تشيكسوم_نهاية": "datastruct.fields.helper.checksum_end",
    "داتاستروكت_فيلدس_هيلبير_تيل": "datastruct.fields.helper.tell",
    "داتاستروكت_فيلدس_هيلبير_تيل_ينتو": "datastruct.fields.helper.tell_into",
    "داتاستروكت_فيلدس_هيلبير_فاربيتيس": "datastruct.fields.helper.varbytes",
    "داتاستروكت_فيلدس_هيلبير_فارتيكست": "datastruct.fields.helper.vartext",
    "داتاستروكت_فيلدس_هيلبير_فارليست": "datastruct.fields.helper.varlist",
    "داتاستروكت_فيلدس_هيلبير_فاليدات": "datastruct.fields.helper.validate",
    "داتاستروكت_فيلدس_هيلبير_فيرتوال": "datastruct.fields.helper.virtual",
    "داتاستروكت_فيلدس_هيلبير_كريبت": "datastruct.fields.helper.crypt",
    "داتاستروكت_فيلدس_هيلبير_كريبت_نهاية": "datastruct.fields.helper.crypt_end",
    "داتاستروكت_فيلدس_هيلبير_كونست": "datastruct.fields.helper.const",
    "داتاستروكت_فيلدس_هيلبير_كونست_ينتو": "datastruct.fields.helper.const_into",
    "داتاستروكت_فيلدس_هيلبير_نص": "datastruct.fields.helper.text",
    "داتاستروكت_فيلدس_هيلبير_ونباكينج": "datastruct.fields.helper.unpacking",
    "داتاستروكت_فيلدس_هيلبير_يفال_ينتو": "datastruct.fields.helper.eval_into",
    "داتاستروكت_مين_بيانات_ستروكت": "datastruct.main.DataStruct",
    "داتاستروكت_مين_بيانات_ستروكت_إعداد": "datastruct.main.DataStruct.config",
    "داتاستروكت_مين_بيانات_ستروكت_اسديكت": "datastruct.main.DataStruct.asdict",
    "داتاستروكت_مين_بيانات_ستروكت_باك": "datastruct.main.DataStruct.pack",
    "داتاستروكت_مين_بيانات_ستروكت_سيزيوف": "datastruct.main.DataStruct.sizeof",
    "داتاستروكت_مين_بيانات_ستروكت_فيلدس": "datastruct.main.DataStruct.fields",
    "داتاستروكت_مين_بيانات_ستروكت_كلاسفيلدس": "datastruct.main.DataStruct.classfields",
    "داتاستروكت_مين_بيانات_ستروكت_ونباك": "datastruct.main.DataStruct.unpack",
    "داتاستروكت_مين_سيزيوف": "datastruct.main.sizeof",
    "داتاستروكت_وتيلس_أنواع_تشيك_أنواع_طابق": "datastruct.utils.types.check_types_match",
    "داتاستروكت_وتيلس_أنواع_تشيك_قيمة_نوع": "datastruct.utils.types.check_value_type",
    "داتاستروكت_وتيلس_أنواع_تشيك_كلاس_نوع": "datastruct.utils.types.check_class_type",
    "داتاستروكت_وتيلس_أنواع_ديكود_نوع": "datastruct.utils.types.decode_type",
    "داتاستروكت_وتيلس_فاليداتيون_فاليد_نوع": "datastruct.utils.validation.ValidType",
    "داتاستروكت_وتيلس_فاليداتيون_فيلد_فاليدات": "datastruct.utils.validation.field_validate",
    "داتاستروكت_وتيلس_فمت_فمت_تشيك": "datastruct.utils.fmt.fmt_check",
    "داتاستروكت_وتيلس_فمت_فمت_يفالوات": "datastruct.utils.fmt.fmt_evaluate",
    "داتاستروكت_وتيلس_فيلدس_فيلد_جلب_أساس": "datastruct.utils.fields.field_get_base",
    "داتاستروكت_وتيلس_فيلدس_فيلد_جلب_افتراضي": "datastruct.utils.fields.field_get_default",
    "داتاستروكت_وتيلس_فيلدس_فيلد_جلب_بادينج": "datastruct.utils.fields.field_get_padding",
    "داتاستروكت_وتيلس_فيلدس_فيلد_جلب_ميتا": "datastruct.utils.fields.field_get_meta",
    "داتاستروكت_وتيلس_فيلدس_فيلد_دو_ابحث": "datastruct.utils.fields.field_do_seek",
    "داتاستروكت_وتيلس_فيلدس_فيلد_ديكود": "datastruct.utils.fields.field_decode",
    "داتاستروكت_وتيلس_فيلدس_فيلد_سويتش_أساس": "datastruct.utils.fields.field_switch_base",
    "داتاستروكت_وتيلس_فيلدس_فيلد_ينكود": "datastruct.utils.fields.field_encode",
    "داتاستروكت_وتيلس_كونتيكست_بويلد_جلوبال_كونتيكست": "datastruct.utils.context.build_global_context",
    "داتاستروكت_وتيلس_كونتيكست_بويلد_كونتيكست": "datastruct.utils.context.build_context",
    "داتاستروكت_وتيلس_كونتيكست_كتكس_اقرأ": "datastruct.utils.context.ctx_read",
    "داتاستروكت_وتيلس_كونتيكست_كتكس_اكتب": "datastruct.utils.context.ctx_write",
    "داتاستروكت_وتيلس_كونتيكست_هوك_ابلي": "datastruct.utils.context.hook_apply",
    "داتاستروكت_وتيلس_كونتيكست_هوك_دو": "datastruct.utils.context.hook_do",
    "داتاستروكت_وتيلس_كونتيكست_يفالوات": "datastruct.utils.context.evaluate",
    "داتاستروكت_وتيلس_كونتيكست_يو_ابلي": "datastruct.utils.context.io_apply",
    "داتاستروكت_وتيلس_ميسك_حشو_وب": "datastruct.utils.misc.pad_up",
    "داتاستروكت_وتيلس_ميسك_ريبستر": "datastruct.utils.misc.repstr",
    "داتاستروكت_وتيلس_ميسك_سيزينج_IO": "datastruct.utils.misc.SizingIO",
    "داتاستروكت_وتيلس_ميسك_سيزينج_IO_أضف": "datastruct.utils.misc.SizingIO.add",
    "داتاستروكت_وتيلس_ميسك_سيزينج_IO_ابحث": "datastruct.utils.misc.SizingIO.seek",
    "داتاستروكت_وتيلس_ميسك_سيزينج_IO_اكتب": "datastruct.utils.misc.SizingIO.write",
    "داتاستروكت_وتيلس_ميسك_سيزينج_IO_تيل": "datastruct.utils.misc.SizingIO.tell",
    "داتاستروكت_وتيلس_ميسك_قاموس_2_نص": "datastruct.utils.misc.dict2str",
    "داتاستروكت_وتيلس_ميسك_ميموري_IO": "datastruct.utils.misc.MemoryIO",
    "داتاستروكت_وتيلس_ميسك_ميموري_IO_ابحث": "datastruct.utils.misc.MemoryIO.seek",
    "داتاستروكت_وتيلس_ميسك_ميموري_IO_اقرأ": "datastruct.utils.misc.MemoryIO.read",
    "داتاستروكت_وتيلس_ميسك_ميموري_IO_تيل": "datastruct.utils.misc.MemoryIO.tell",
}

PY_DATASTRUCT_CONSTS = {
    "داتاستروكت_فيلدس_سبيسيال_SEEK_CUR": "datastruct.fields.special.SEEK_CUR",
    "داتاستروكت_فيلدس_سبيسيال_SEEK_SET": "datastruct.fields.special.SEEK_SET",
    "داتاستروكت_وتيلس_فمت_FMT_SPEC": "datastruct.utils.fmt.FMT_SPEC",
    "داتاستروكت_وتيلس_فمت_FMT_ينديان": "datastruct.utils.fmt.FMT_ENDIAN",
    "داتاستروكت_وتيلس_فيلدس_SEEK_CUR": "datastruct.utils.fields.SEEK_CUR",
    "داتاستروكت_وتيلس_كونتيكست_SEEK_CUR": "datastruct.utils.context.SEEK_CUR",
    "داتاستروكت_وتيلس_كونتيكست_SEEK_SET": "datastruct.utils.context.SEEK_SET",
    "داتاستروكت_وتيلس_ميسك_SEEK_CUR": "datastruct.utils.misc.SEEK_CUR",
    "داتاستروكت_وتيلس_ميسك_SEEK_END": "datastruct.utils.misc.SEEK_END",
    "داتاستروكت_وتيلس_ميسك_SEEK_SET": "datastruct.utils.misc.SEEK_SET",
}

IMPORT_MODULES = ['datastruct', 'datastruct.config', 'datastruct.fields.helper', 'datastruct.fields.special', 'datastruct.fields.standard', 'datastruct.fields.wrapper', 'datastruct.main', 'datastruct.types', 'datastruct.utils.context', 'datastruct.utils.fields', 'datastruct.utils.fmt', 'datastruct.utils.misc', 'datastruct.utils.types', 'datastruct.utils.validation']
IMPORT_CHECK = r"(?<![\w.])(?:datastruct)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_DATASTRUCT_HELP = [
    "# py_datastruct - مكتبة py_datastruct للغة APL",
]

_PY_DATASTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_datastruct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_DATASTRUCT_CONSTS:
        return PY_DATASTRUCT_CONSTS[word]
    if word in PY_DATASTRUCT_FUNCS:
        return PY_DATASTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_DATASTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_DATASTRUCT_TOKEN.sub(_py_datastruct_replace, text)
