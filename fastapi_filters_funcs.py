"""مولّد تلقائياً — مكتبة fastapi_filters لـ APL.

مكتبة fastapi_filters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_filters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_FILTERS_FUNCS = {
    "فاستابي_فيلتيرس_أنواع_سورتينج_ريسولفير": "fastapi_filters.types.SortingResolver",
    "فاستابي_فيلتيرس_أنواع_فيلتيرس_ريسولفير": "fastapi_filters.types.FiltersResolver",
    "فاستابي_فيلتيرس_إعداد_إعداد_فار": "fastapi_filters.config.ConfigVar",
    "فاستابي_فيلتيرس_إعداد_إعداد_فار_جلب": "fastapi_filters.config.ConfigVar.get",
    "فاستابي_فيلتيرس_إعداد_إعداد_فار_ديبيندينسي": "fastapi_filters.config.ConfigVar.dependency",
    "فاستابي_فيلتيرس_إعداد_إعداد_فار_ضبط": "fastapi_filters.config.ConfigVar.set",
    "فاستابي_فيلتيرس_دوكس_فيكس_دوكس": "fastapi_filters.docs.fix_docs",
    "فاستابي_فيلتيرس_ستشيماس_كسف_قائمة_فاليداتور": "fastapi_filters.schemas.csv_list_validator",
    "فاستابي_فيلتيرس_سورتيرس_إنشاء_سورتينج": "fastapi_filters.sorters.create_sorting",
    "فاستابي_فيلتيرس_سورتيرس_إنشاء_سورتينج_فروم_موديل": "fastapi_filters.sorters.create_sorting_from_model",
    "فاستابي_فيلتيرس_صفّي_ضبط_إنشاء_فيلتيرس_فروم_ضبط": "fastapi_filters.filter_set.create_filters_from_set",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط": "fastapi_filters.filter_set.FilterSet",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_إنشاء": "fastapi_filters.filter_set.FilterSet.create",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_إنشاء_فروم_ريسولفير": "fastapi_filters.filter_set.FilterSet.create_from_resolver",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_سوبسيت": "fastapi_filters.filter_set.FilterSet.subset",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_فروم_وبس": "fastapi_filters.filter_set.FilterSet.from_ops",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_موديل_بوست_ينيت": "fastapi_filters.filter_set.FilterSet.model_post_init",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_يكستراكت": "fastapi_filters.filter_set.FilterSet.extract",
    "فاستابي_فيلتيرس_صفّي_ضبط_صفّي_ضبط_ينيت_صفّي_ضبط": "fastapi_filters.filter_set.FilterSet.init_filter_set",
    "فاستابي_فيلتيرس_فيلتيرس_إنشاء_فيلتيرس": "fastapi_filters.filters.create_filters",
    "فاستابي_فيلتيرس_فيلتيرس_إنشاء_فيلتيرس_فروم_موديل": "fastapi_filters.filters.create_filters_from_model",
    "فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس": "fastapi_filters.filters.FiltersCreateHooks",
    "فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس_صفّي_فيلد_إلى_راو_فيلدس": "fastapi_filters.filters.FiltersCreateHooks.filter_field_to_raw_fields",
    "فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس_صفّي_فيلد_ادابت_نوع": "fastapi_filters.filters.FiltersCreateHooks.filter_field_adapt_type",
    "فاستابي_فيلتيرس_فيلتيرس_فيلتيرس_إنشاء_هوكس_صفّي_فيلد_جينيرات_الياس": "fastapi_filters.filters.FiltersCreateHooks.filter_field_generate_alias",
    "فاستابي_فيلتيرس_فيلدس_صفّي_فيلد": "fastapi_filters.fields.FilterField",
    "فاستابي_فيلتيرس_فيلدس_صفّي_فيلد_ريبلاك": "fastapi_filters.fields.FilterField.replace",
    "فاستابي_فيلتيرس_وب_صفّي_وب": "fastapi_filters.op.FilterOp",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير": "fastapi_filters.op.FilterOpBuilder",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_جت": "fastapi_filters.op.FilterOpBuilder.gt",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_جي": "fastapi_filters.op.FilterOpBuilder.ge",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_لت": "fastapi_filters.op.FilterOpBuilder.lt",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_لي": "fastapi_filters.op.FilterOpBuilder.le",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_ليك": "fastapi_filters.op.FilterOpBuilder.like",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_ليك": "fastapi_filters.op.FilterOpBuilder.not_like",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_وفيرلابس": "fastapi_filters.op.FilterOpBuilder.not_overlaps",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_يحتوي": "fastapi_filters.op.FilterOpBuilder.not_contains",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_يليك": "fastapi_filters.op.FilterOpBuilder.not_ilike",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_نوت_ين": "fastapi_filters.op.FilterOpBuilder.not_in",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_ني": "fastapi_filters.op.FilterOpBuilder.ne",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_هل_نول": "fastapi_filters.op.FilterOpBuilder.is_null",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_وفيرلابس": "fastapi_filters.op.FilterOpBuilder.overlaps",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_يحتوي": "fastapi_filters.op.FilterOpBuilder.contains",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_يق": "fastapi_filters.op.FilterOpBuilder.eq",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_يليك": "fastapi_filters.op.FilterOpBuilder.ilike",
    "فاستابي_فيلتيرس_وب_صفّي_وب_بويلدير_ين": "fastapi_filters.op.FilterOpBuilder.in_",
    "فاستابي_فيلتيرس_وبيراتورس_افتراضي_صفّي_وبيراتورس_جينيراتور": "fastapi_filters.operators.default_filter_operators_generator",
    "فاستابي_فيلتيرس_وبيراتورس_جلب_صفّي_وبيراتورس": "fastapi_filters.operators.get_filter_operators",
    "فاستابي_فيلتيرس_وبيراتورس_صفّي_وبيراتور": "fastapi_filters.operators.FilterOperator",
    "فاستابي_فيلتيرس_وتيلس_اسينك_ساف": "fastapi_filters.utils.async_safe",
    "فاستابي_فيلتيرس_وتيلس_فيلدس_تضمين_استثناء": "fastapi_filters.utils.fields_include_exclude",
    "فاستابي_فيلتيرس_وتيلس_هل_تسلسل": "fastapi_filters.utils.is_seq",
    "فاستابي_فيلتيرس_وتيلس_هل_كومبليكس_فيلد": "fastapi_filters.utils.is_complex_field",
    "فاستابي_فيلتيرس_وتيلس_هل_لاشيء_نوع": "fastapi_filters.utils.is_none_type",
    "فاستابي_فيلتيرس_وتيلس_هل_وبتيونال": "fastapi_filters.utils.is_optional",
    "فاستابي_فيلتيرس_وتيلس_ونوراب_انوتاتيد": "fastapi_filters.utils.unwrap_annotated",
    "فاستابي_فيلتيرس_وتيلس_ونوراب_تسلسل_نوع": "fastapi_filters.utils.unwrap_seq_type",
    "فاستابي_فيلتيرس_وتيلس_ونوراب_نوع": "fastapi_filters.utils.unwrap_type",
    "فاستابي_فيلتيرس_وتيلس_ونوراب_وبتيونال_نوع": "fastapi_filters.utils.unwrap_optional_type",
    "فاستابي_فيلتيرس_يرورس_فاست_API_فيلتيرس_خطأ": "fastapi_filters.errors.FastAPIFiltersError",
    "فاستابي_فيلتيرس_يرورس_ينفاليد_افتراضي_وبيراتور_خطأ": "fastapi_filters.errors.InvalidDefaultOperatorError",
    "فاستابي_فيلتيرس_يكست_راو_سقل_ابلي_سورتينج": "fastapi_filters.ext.raw_sql.apply_sorting",
    "فاستابي_فيلتيرس_يكست_راو_سقل_ابلي_فيلتيرس": "fastapi_filters.ext.raw_sql.apply_filters",
    "فاستابي_فيلتيرس_يكست_راو_سقل_ابلي_فيلتيرس_اند_سورتينج": "fastapi_filters.ext.raw_sql.apply_filters_and_sorting",
    "فاستابي_فيلتيرس_يكست_راو_سقل_كومبيليد_ستاتيمينت": "fastapi_filters.ext.raw_sql.CompiledStatement",
    "فاستابي_فيلتيرس_يكست_راو_سقل_كومبيليد_ستاتيمينت_ستمت": "fastapi_filters.ext.raw_sql.CompiledStatement.stmt",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_إنشاء_سورتينج_فروم_ورم": "fastapi_filters.ext.sqlalchemy.create_sorting_from_orm",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_إنشاء_فيلتيرس_فروم_ورم": "fastapi_filters.ext.sqlalchemy.create_filters_from_orm",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_ابلي_سورتينج": "fastapi_filters.ext.sqlalchemy.apply_sorting",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_ابلي_فيلتيرس": "fastapi_filters.ext.sqlalchemy.apply_filters",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_ابلي_فيلتيرس_اند_سورتينج": "fastapi_filters.ext.sqlalchemy.apply_filters_and_sorting",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_ادابت_سقلالتشيمي_كولومن_نوع": "fastapi_filters.ext.sqlalchemy.adapt_sqlalchemy_column_type",
    "فاستابي_فيلتيرس_يكست_سقلالتشيمي_جينيريك_شرط": "fastapi_filters.ext.sqlalchemy.generic_condition",
}

FASTAPI_FILTERS_CONSTS = {
    "فاستابي_فيلتيرس_فيلدس_TYPE_تشيكينج": "fastapi_filters.fields.TYPE_CHECKING",
    "فاستابي_فيلتيرس_وب_TYPE_تشيكينج": "fastapi_filters.op.TYPE_CHECKING",
    "فاستابي_فيلتيرس_وبيراتورس_TYPE_تشيكينج": "fastapi_filters.operators.TYPE_CHECKING",
    "فاستابي_فيلتيرس_يكست_راو_سقل_TYPE_تشيكينج": "fastapi_filters.ext.raw_sql.TYPE_CHECKING",
}

IMPORT_MODULES = ['fastapi_filters', 'fastapi_filters.config', 'fastapi_filters.docs', 'fastapi_filters.errors', 'fastapi_filters.ext.raw_sql', 'fastapi_filters.ext.sqlalchemy', 'fastapi_filters.fields', 'fastapi_filters.filter_set', 'fastapi_filters.filters', 'fastapi_filters.op', 'fastapi_filters.operators', 'fastapi_filters.schemas', 'fastapi_filters.sorters', 'fastapi_filters.types', 'fastapi_filters.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_filters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_FILTERS_HELP = [
    "# fastapi_filters - مكتبة fastapi_filters للغة APL",
]

_FASTAPI_FILTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_filters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_FILTERS_CONSTS:
        return FASTAPI_FILTERS_CONSTS[word]
    if word in FASTAPI_FILTERS_FUNCS:
        return FASTAPI_FILTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_FILTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_FILTERS_TOKEN.sub(_fastapi_filters_replace, text)
