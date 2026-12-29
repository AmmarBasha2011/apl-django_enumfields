Last updated: 2026-12-05

# مكتبة django_enumfields للغة APL

مكتبة enumfields للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `enumfields`.

## التثبيت

```
عمار مكتبة تحميل django_enumfields
```

أو من داخل مشروعك:

```apl
استورد enumfields
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `enumfields`، فلازم تكون متسطبة:

```
pip install django-enumfields
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 33، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينومفيلدس_ادمين_ينوم_فيلد_قائمة_صفّي` | `enumfields.admin.EnumFieldListFilter` | دالة |
| `ينومفيلدس_ادمين_ينوم_فيلد_قائمة_صفّي_تشويسيس` | `enumfields.admin.EnumFieldListFilter.choices` | دالة |
| `ينومفيلدس_ادمين_ينوم_فيلد_قائمة_صفّي_كويريسيت` | `enumfields.admin.EnumFieldListFilter.queryset` | دالة |
| `ينومفيلدس_درف_سيرياليزيرس_ينوم_سوبورت_سيرياليزير_ميكسين` | `enumfields.drf.serializers.EnumSupportSerializerMixin` | دالة |
| `ينومفيلدس_درف_سيرياليزيرس_ينوم_سوبورت_سيرياليزير_ميكسين_بويلد_ستاندارد_فيلد` | `enumfields.drf.serializers.EnumSupportSerializerMixin.build_standard_field` | دالة |
| `ينومفيلدس_درف_فيلدس_ينوم_فيلد` | `enumfields.drf.fields.EnumField` | دالة |
| `ينومفيلدس_درف_فيلدس_ينوم_فيلد_إلى_ريبريسينتاتيون` | `enumfields.drf.fields.EnumField.to_representation` | دالة |
| `ينومفيلدس_درف_فيلدس_ينوم_فيلد_إلى_ينتيرنال_قيمة` | `enumfields.drf.fields.EnumField.to_internal_value` | دالة |
| `ينومفيلدس_فورمس_ينوم_تشويك_فيلد` | `enumfields.forms.EnumChoiceField` | دالة |
| `ينومفيلدس_فورمس_ينوم_تشويك_فيلد_ميكسين` | `enumfields.forms.EnumChoiceFieldMixin` | دالة |
| `ينومفيلدس_فورمس_ينوم_تشويك_فيلد_ميكسين_إلى_بيثون` | `enumfields.forms.EnumChoiceFieldMixin.to_python` | دالة |
| `ينومفيلدس_فورمس_ينوم_تشويك_فيلد_ميكسين_بريبار_قيمة` | `enumfields.forms.EnumChoiceFieldMixin.prepare_value` | دالة |
| `ينومفيلدس_فورمس_ينوم_مولتيبل_تشويك_فيلد` | `enumfields.forms.EnumMultipleChoiceField` | دالة |
| `ينومفيلدس_فيلدس_كاست_عند_اسيجن_ديسكريبتور` | `enumfields.fields.CastOnAssignDescriptor` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد` | `enumfields.fields.EnumField` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_تشيك` | `enumfields.fields.EnumField.check` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين` | `enumfields.fields.EnumFieldMixin` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_إلى_بيثون` | `enumfields.fields.EnumFieldMixin.to_python` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_جلب_افتراضي` | `enumfields.fields.EnumFieldMixin.get_default` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_جلب_بريب_قيمة` | `enumfields.fields.EnumFieldMixin.get_prep_value` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_جلب_تشويسيس` | `enumfields.fields.EnumFieldMixin.get_choices` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_ديكونستروكت` | `enumfields.fields.EnumFieldMixin.deconstruct` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_فروم_دب_قيمة` | `enumfields.fields.EnumFieldMixin.from_db_value` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_فورمفيلد` | `enumfields.fields.EnumFieldMixin.formfield` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_قيمة_إلى_نص` | `enumfields.fields.EnumFieldMixin.value_to_string` | دالة |
| `ينومفيلدس_فيلدس_ينوم_فيلد_ميكسين_كونتريبوت_إلى_كلاس` | `enumfields.fields.EnumFieldMixin.contribute_to_class` | دالة |
| `ينومفيلدس_فيلدس_ينوم_ينتيجير_فيلد` | `enumfields.fields.EnumIntegerField` | دالة |
| `ينومفيلدس_فيلدس_ينوم_ينتيجير_فيلد_جلب_بريب_قيمة` | `enumfields.fields.EnumIntegerField.get_prep_value` | دالة |
| `ينومفيلدس_فيلدس_ينوم_ينتيجير_فيلد_فاليداتورس` | `enumfields.fields.EnumIntegerField.validators` | دالة |
| `ينومفيلدس_ينومس_صحيح_ينوم` | `enumfields.enums.IntEnum` | دالة |
| `ينومفيلدس_ينومس_ينوم` | `enumfields.enums.Enum` | دالة |
| `ينومفيلدس_ينومس_ينوم_تشويسيس` | `enumfields.enums.Enum.choices` | دالة |
| `ينومفيلدس_ينومس_ينوم_ميتا` | `enumfields.enums.EnumMeta` | دالة |
