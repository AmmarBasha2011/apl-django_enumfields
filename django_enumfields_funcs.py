"""مولّد تلقائياً — مكتبة django_enumfields لـ APL.

مكتبة enumfields للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية enumfields، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ENUMFIELDS_FUNCS = {
    "ينومفيلدس_ادمين_ينوم_فيلد_قائمة_صفّي": "enumfields.admin.EnumFieldListFilter",
    "ينومفيلدس_ادمين_ينوم_فيلد_قائمة_صفّي_تشويسيس": "enumfields.admin.EnumFieldListFilter.choices",
    "ينومفيلدس_ادمين_ينوم_فيلد_قائمة_صفّي_كويريسيت": "enumfields.admin.EnumFieldListFilter.queryset",
    "ينومفيلدس_درف_سيرياليزيرس_ينوم_سوبورت_سيرياليزير_ميكسين": "enumfields.drf.serializers.EnumSupportSerializerMixin",
    "ينومفيلدس_درف_سيرياليزيرس_ينوم_سوبورت_سيرياليزير_ميكسين_بويلد_ستاندارد_فيلد": "enumfields.drf.serializers.EnumSupportSerializerMixin.build_standard_field",
    "ينومفيلدس_درف_فيلدس_ينوم_فيلد": "enumfields.drf.fields.EnumField",
    "ينومفيلدس_درف_فيلدس_ينوم_فيلد_إلى_ريبريسينتاتيون": "enumfields.drf.fields.EnumField.to_representation",
    "ينومفيلدس_درف_فيلدس_ينوم_فيلد_إلى_ينتيرنال_قيمة": "enumfields.drf.fields.EnumField.to_internal_value",
    "ينومفيلدس_فورمس_ينوم_تشويك_فيلد": "enumfields.forms.EnumChoiceField",
    "ينومفيلدس_فورمس_ينوم_تشويك_فيلد_ميكسين": "enumfields.forms.EnumChoiceFieldMixin",
    "ينومفيلدس_فورمس_ينوم_تشويك_فيلد_ميكسين_إلى_بيثون": "enumfields.forms.EnumChoiceFieldMixin.to_python",
    "ينومفيلدس_فورمس_ينوم_تشويك_فيلد_ميكسين_بريبار_قيمة": "enumfields.forms.EnumChoiceFieldMixin.prepare_value",
    "ينومفيلدس_فورمس_ينوم_مولتيبل_تشويك_فيلد": "enumfields.forms.EnumMultipleChoiceField",
    "ينومفيلدس_فيلدس_كاست_عند_اسيجن_ديسكريبتور": "enumfields.fields.CastOnAssignDescriptor",
    "ينومفيلدس_فيلدس_ينوم_فيلد": "enumfields.fields.EnumField",
    "ينومفيلدس_فيلدس_ينوم_فيلد_تشيك": "enumfields.fields.EnumField.check",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين": "enumfields.fields.EnumFieldMixin",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_إلى_بيثون": "enumfields.fields.EnumFieldMixin.to_python",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_جلب_افتراضي": "enumfields.fields.EnumFieldMixin.get_default",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_جلب_بريب_قيمة": "enumfields.fields.EnumFieldMixin.get_prep_value",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_جلب_تشويسيس": "enumfields.fields.EnumFieldMixin.get_choices",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_ديكونستروكت": "enumfields.fields.EnumFieldMixin.deconstruct",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_فروم_دب_قيمة": "enumfields.fields.EnumFieldMixin.from_db_value",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_فورمفيلد": "enumfields.fields.EnumFieldMixin.formfield",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_قيمة_إلى_نص": "enumfields.fields.EnumFieldMixin.value_to_string",
    "ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_كونتريبوت_إلى_كلاس": "enumfields.fields.EnumFieldMixin.contribute_to_class",
    "ينومفيلدس_فيلدس_ينوم_ينتيجير_فيلد": "enumfields.fields.EnumIntegerField",
    "ينومفيلدس_فيلدس_ينوم_ينتيجير_فيلد_جلب_بريب_قيمة": "enumfields.fields.EnumIntegerField.get_prep_value",
    "ينومفيلدس_فيلدس_ينوم_ينتيجير_فيلد_فاليداتورس": "enumfields.fields.EnumIntegerField.validators",
    "ينومفيلدس_ينومس_صحيح_ينوم": "enumfields.enums.IntEnum",
    "ينومفيلدس_ينومس_ينوم": "enumfields.enums.Enum",
    "ينومفيلدس_ينومس_ينوم_تشويسيس": "enumfields.enums.Enum.choices",
    "ينومفيلدس_ينومس_ينوم_ميتا": "enumfields.enums.EnumMeta",
}

DJANGO_ENUMFIELDS_CONSTS = {
}

IMPORT_MODULES = ['enumfields', 'enumfields.admin', 'enumfields.drf.fields', 'enumfields.drf.serializers', 'enumfields.enums', 'enumfields.fields', 'enumfields.forms']
IMPORT_CHECK = r"(?<![\w.])(?:enumfields)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ENUMFIELDS_HELP = [
    "# django_enumfields - مكتبة enumfields للغة APL",
]

_DJANGO_ENUMFIELDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_enumfields_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ENUMFIELDS_CONSTS:
        return DJANGO_ENUMFIELDS_CONSTS[word]
    if word in DJANGO_ENUMFIELDS_FUNCS:
        return DJANGO_ENUMFIELDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ENUMFIELDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ENUMFIELDS_TOKEN.sub(_django_enumfields_replace, text)
