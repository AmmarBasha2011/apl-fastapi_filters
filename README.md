# مكتبة fastapi_filters للغة APL

مكتبة fastapi_filters للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_filters`.

## التثبيت

```
عمار مكتبة تحميل fastapi_filters
```

أو من داخل مشروعك:

```apl
استورد fastapi_filters
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_filters`، فلازم تكون متسطبة:

```
pip install fastapi-filters
```

## الكلمات اللي بتضيفها

**77 عنصراً عربياً** (الدوال: 73، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_فيلتيرس_أنواع_سورتينج_ريسولفير` | `fastapi_filters.types.SortingResolver` | دالة |
| `فاستابي_فيلتيرس_أنواع_فيلتيرس_ريسولفير` | `fastapi_filters.types.FiltersResolver` | دالة |
| `فاستابي_فيلتيرس_إعداد_إعداد_فار` | `fastapi_filters.config.ConfigVar` | دالة |
| `فاستابي_فيلتيرس_إعداد_إعداد_فار_جلب` | `fastapi_filters.config.ConfigVar.get` | دالة |
| `فاستابي_فيلتيرس_إعداد_إعداد_فار_ديبيندينسي` | `fastapi_filters.config.ConfigVar.dependency` | دالة |
| `فاستابي_فيلتيرس_إعداد_إعداد_فار_ضبط` | `fastapi_filters.config.ConfigVar.set` | دالة |
| `فاستابي_فيلتيرس_دوكس_فيكس_دوكس` | `fastapi_filters.docs.fix_docs` | دالة |
| `فاستابي_فيلتيرس_ستشيماس_كسف_قائمة_فاليداتور` | `fastapi_filters.schemas.csv_list_validator` | دالة |
| `فاستابي_فيلتيرس_سورتيرس_إنشاء_سورتينج` | `fastapi_filters.sorters.create_sorting` | دالة |
| `فاستابي_فيلتيرس_سورتيرس_إنشاء_سورتينج_فروم_موديل` | `fastapi_filters.sorters.create_sorting_from_model` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_إنشاء_فيلتيرس_فروم_ضبط` | `fastapi_filters.filter_set.create_filters_from_set` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط` | `fastapi_filters.filter_set.FilterSet` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_إنشاء` | `fastapi_filters.filter_set.FilterSet.create` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_إنشاء_فروم_ريسولفير` | `fastapi_filters.filter_set.FilterSet.create_from_resolver` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_سوبسيت` | `fastapi_filters.filter_set.FilterSet.subset` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_فروم_وبس` | `fastapi_filters.filter_set.FilterSet.from_ops` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_موديل_بوست_ينيت` | `fastapi_filters.filter_set.FilterSet.model_post_init` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_يكستراكت` | `fastapi_filters.filter_set.FilterSet.extract` | دالة |
| `فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_ينيت_صفّي_ضبط` | `fastapi_filters.filter_set.FilterSet.init_filter_set` | دالة |
| `فاستابي_فيلتيرس_فيلتيرس_إنشاء_فيلتيرس` | `fastapi_filters.filters.create_filters` | دالة |
| `فاستابي_فيلتيرس_فيلتيرس_إنشاء_فيلتيرس_فروم_موديل` | `fastapi_filters.filters.create_filters_from_model` | دالة |
| `فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس` | `fastapi_filters.filters.FiltersCreateHooks` | دالة |
| `فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس_صفّي_فيلد_إلى_راو_فيلدس` | `fastapi_filters.filters.FiltersCreateHooks.filter_field_to_raw_fields` | دالة |
| `فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس_صفّي_فيلد_ادابت_نوع` | `fastapi_filters.filters.FiltersCreateHooks.filter_field_adapt_type` | دالة |
| `فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس_صفّي_فيلد_جينيرات_الياس` | `fastapi_filters.filters.FiltersCreateHooks.filter_field_generate_alias` | دالة |
| `فاستابي_فيلتيرس_فيلدس_صفّي_فيلد` | `fastapi_filters.fields.FilterField` | دالة |
| `فاستابي_فيلتيرس_فيلدس_صفّي_فيلد_ريبلاك` | `fastapi_filters.fields.FilterField.replace` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب` | `fastapi_filters.op.FilterOp` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير` | `fastapi_filters.op.FilterOpBuilder` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_جت` | `fastapi_filters.op.FilterOpBuilder.gt` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_جي` | `fastapi_filters.op.FilterOpBuilder.ge` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_لت` | `fastapi_filters.op.FilterOpBuilder.lt` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_لي` | `fastapi_filters.op.FilterOpBuilder.le` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_ليك` | `fastapi_filters.op.FilterOpBuilder.like` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_ليك` | `fastapi_filters.op.FilterOpBuilder.not_like` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_وفيرلابس` | `fastapi_filters.op.FilterOpBuilder.not_overlaps` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_يحتوي` | `fastapi_filters.op.FilterOpBuilder.not_contains` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_يليك` | `fastapi_filters.op.FilterOpBuilder.not_ilike` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_ين` | `fastapi_filters.op.FilterOpBuilder.not_in` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_ني` | `fastapi_filters.op.FilterOpBuilder.ne` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_هل_نول` | `fastapi_filters.op.FilterOpBuilder.is_null` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_وفيرلابس` | `fastapi_filters.op.FilterOpBuilder.overlaps` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_يحتوي` | `fastapi_filters.op.FilterOpBuilder.contains` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_يق` | `fastapi_filters.op.FilterOpBuilder.eq` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_يليك` | `fastapi_filters.op.FilterOpBuilder.ilike` | دالة |
| `فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_ين` | `fastapi_filters.op.FilterOpBuilder.in_` | دالة |
| `فاستابي_فيلتيرس_وبيراتورس_افتراضي_صفّي_وبيراتورس_جينيراتور` | `fastapi_filters.operators.default_filter_operators_generator` | دالة |
| `فاستابي_فيلتيرس_وبيراتورس_جلب_صفّي_وبيراتورس` | `fastapi_filters.operators.get_filter_operators` | دالة |
| `فاستابي_فيلتيرس_وبيراتورس_صفّي_وبيراتور` | `fastapi_filters.operators.FilterOperator` | دالة |
| `فاستابي_فيلتيرس_وتيلس_اسينك_ساف` | `fastapi_filters.utils.async_safe` | دالة |
| `فاستابي_فيلتيرس_وتيلس_فيلدس_تضمين_استثناء` | `fastapi_filters.utils.fields_include_exclude` | دالة |
| `فاستابي_فيلتيرس_وتيلس_هل_تسلسل` | `fastapi_filters.utils.is_seq` | دالة |
| `فاستابي_فيلتيرس_وتيلس_هل_كومبليكس_فيلد` | `fastapi_filters.utils.is_complex_field` | دالة |
| `فاستابي_فيلتيرس_وتيلس_هل_لاشيء_نوع` | `fastapi_filters.utils.is_none_type` | دالة |
| `فاستابي_فيلتيرس_وتيلس_هل_وبتيونال` | `fastapi_filters.utils.is_optional` | دالة |
| `فاستابي_فيلتيرس_وتيلس_ونوراب_انوتاتيد` | `fastapi_filters.utils.unwrap_annotated` | دالة |
| `فاستابي_فيلتيرس_وتيلس_ونوراب_تسلسل_نوع` | `fastapi_filters.utils.unwrap_seq_type` | دالة |
| `فاستابي_فيلتيرس_وتيلس_ونوراب_نوع` | `fastapi_filters.utils.unwrap_type` | دالة |
| `فاستابي_فيلتيرس_وتيلس_ونوراب_وبتيونال_نوع` | `fastapi_filters.utils.unwrap_optional_type` | دالة |
| `فاستابي_فيلتيرس_يرورس_فاست_API_فيلتيرس_خطأ` | `fastapi_filters.errors.FastAPIFiltersError` | دالة |
| `فاستابي_فيلتيرس_يرورس_ينفاليد_افتراضي_وبيراتور_خطأ` | `fastapi_filters.errors.InvalidDefaultOperatorError` | دالة |
| `فاستابي_فيلتيرس_يكست_راو_سقل_ابلي_سورتينج` | `fastapi_filters.ext.raw_sql.apply_sorting` | دالة |
| `فاستابي_فيلتيرس_يكست_راو_سقل_ابلي_فيلتيرس` | `fastapi_filters.ext.raw_sql.apply_filters` | دالة |
| `فاستابي_فيلتيرس_يكست_راو_سقل_ابلي_فيلتيرس_اند_سورتينج` | `fastapi_filters.ext.raw_sql.apply_filters_and_sorting` | دالة |
| `فاستابي_فيلتيرس_يكست_راو_سقل_كومبيليد_ستاتيمينت` | `fastapi_filters.ext.raw_sql.CompiledStatement` | دالة |
| `فاستابي_فيلتيرس_يكست_راو_سقل_كومبيليد_ستاتيمينت_ستمت` | `fastapi_filters.ext.raw_sql.CompiledStatement.stmt` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_إنشاء_سورتينج_فروم_ورم` | `fastapi_filters.ext.sqlalchemy.create_sorting_from_orm` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_إنشاء_فيلتيرس_فروم_ورم` | `fastapi_filters.ext.sqlalchemy.create_filters_from_orm` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_ابلي_سورتينج` | `fastapi_filters.ext.sqlalchemy.apply_sorting` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_ابلي_فيلتيرس` | `fastapi_filters.ext.sqlalchemy.apply_filters` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_ابلي_فيلتيرس_اند_سورتينج` | `fastapi_filters.ext.sqlalchemy.apply_filters_and_sorting` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_ادابت_سقلالتشيمي_كولومن_نوع` | `fastapi_filters.ext.sqlalchemy.adapt_sqlalchemy_column_type` | دالة |
| `فاستابي_فيلتيرس_يكست_سقلالتشيمي_جينيريك_شرط` | `fastapi_filters.ext.sqlalchemy.generic_condition` | دالة |
| `فاستابي_فيلتيرس_فيلدس_TYPE_تشيكينج` | `fastapi_filters.fields.TYPE_CHECKING` | ثابت |
| `فاستابي_فيلتيرس_وب_TYPE_تشيكينج` | `fastapi_filters.op.TYPE_CHECKING` | ثابت |
| `فاستابي_فيلتيرس_وبيراتورس_TYPE_تشيكينج` | `fastapi_filters.operators.TYPE_CHECKING` | ثابت |
| `فاستابي_فيلتيرس_يكست_راو_سقل_TYPE_تشيكينج` | `fastapi_filters.ext.raw_sql.TYPE_CHECKING` | ثابت |
