"""مولّد تلقائياً — مكتبة shiny لـ APL.

مكتبة shiny للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shiny، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHINY_FUNCS = {
    "شيني_أنواع_اكتيون_بوتون_قيمة": "shiny.types.ActionButtonValue",
    "شيني_أنواع_بروش_معلومات": "shiny.types.BrushInfo",
    "شيني_أنواع_بلوتنين_ثيم": "shiny.types.PlotnineTheme",
    "شيني_أنواع_بلوتنين_ثيميبل": "shiny.types.PlotnineThemeable",
    "شيني_أنواع_بلوتنين_ثيميبليس": "shiny.types.PlotnineThemeables",
    "شيني_أنواع_بلوتنين_فيجور": "shiny.types.PlotnineFigure",
    "شيني_أنواع_بلوتنين_فيجور_دراو": "shiny.types.PlotnineFigure.draw",
    "شيني_أنواع_بلوتنين_فيجور_ساف": "shiny.types.PlotnineFigure.save",
    "شيني_أنواع_ساف_استثناء": "shiny.types.SafeException",
    "شيني_أنواع_سيلينت_استثناء": "shiny.types.SilentException",
    "شيني_أنواع_سيلينت_كانسيل_اوتبوت_استثناء": "shiny.types.SilentCancelOutputException",
    "شيني_أنواع_سيلينت_وبيراتيون_ين_بروجريس_استثناء": "shiny.types.SilentOperationInProgressException",
    "شيني_أنواع_كورد_XY": "shiny.types.CoordXY",
    "شيني_أنواع_كورد_معلومات": "shiny.types.CoordInfo",
    "شيني_أنواع_كوردماب": "shiny.types.Coordmap",
    "شيني_أنواع_كوردماب_بانيل": "shiny.types.CoordmapPanel",
    "شيني_أنواع_كوردماب_بانيل_دومين": "shiny.types.CoordmapPanelDomain",
    "شيني_أنواع_كوردماب_بانيل_سجل": "shiny.types.CoordmapPanelLog",
    "شيني_أنواع_كوردماب_بانيل_مابينج": "shiny.types.CoordmapPanelMapping",
    "شيني_أنواع_كوردماب_بانيل_مدى": "shiny.types.CoordmapPanelRange",
    "شيني_أنواع_كوردماب_بانيلفار_قيم": "shiny.types.CoordmapPanelvarValues",
    "شيني_أنواع_كوردماب_ديمس": "shiny.types.CoordmapDims",
    "شيني_أنواع_ملف_معلومات": "shiny.types.FileInfo",
    "شيني_أنواع_ميسينج_TYPE": "shiny.types.MISSING_TYPE",
    "شيني_أنواع_ناف_ضبط_ارج": "shiny.types.NavSetArg",
    "شيني_أنواع_ناف_ضبط_ارج_جلب_قيمة": "shiny.types.NavSetArg.get_value",
    "شيني_أنواع_ناف_ضبط_ارج_ريسولف": "shiny.types.NavSetArg.resolve",
    "شيني_أنواع_نوتيفي_استثناء": "shiny.types.NotifyException",
    "شيني_أنواع_يمج_بيانات": "shiny.types.ImgData",
    "شيني_بلوتوتيلس_إلى_عشري": "shiny.plotutils.to_float",
    "شيني_بلوتوتيلس_بروشيد_بوينتس": "shiny.plotutils.brushed_points",
    "شيني_بلوتوتيلس_سكال_1_د": "shiny.plotutils.scale_1d",
    "شيني_بلوتوتيلس_سكال_كوردس": "shiny.plotutils.scale_coords",
    "شيني_بلوتوتيلس_سيريس_عشري_XY": "shiny.plotutils.SeriesFloatXY",
    "شيني_بلوتوتيلس_طبّق_لينير": "shiny.plotutils.map_linear",
    "شيني_بلوتوتيلس_نير_بوينتس": "shiny.plotutils.near_points",
    "شيني_بلوتوتيلس_ويثين_بروش": "shiny.plotutils.within_brush",
    "شيني_تيستمود_سنابشوت_بريبروسيس_ينبوت": "shiny.testmode.snapshot_preprocess_input",
    "شيني_تيستمود_يكسبورت_تيست_قيم": "shiny.testmode.export_test_values",
    "شيني_كوارتو_بلاسيهولدير_ديب": "shiny.quarto.placeholder_dep",
    "شيني_كوارتو_جلب_شيني_ديبس": "shiny.quarto.get_shiny_deps",
    "شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور": "shiny.quarto.DetectImportStarVisitor",
    "شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور_جينيريك_فيسيت": "shiny.quarto.DetectImportStarVisitor.generic_visit",
    "شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور_فيسيت_مودول": "shiny.quarto.DetectImportStarVisitor.visit_Module",
    "شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور_فيسيت_يمبورت_فروم": "shiny.quarto.DetectImportStarVisitor.visit_ImportFrom",
    "شيني_كوارتو_فاليدات_كود_يملك_نو_ستار_يمبورت": "shiny.quarto.validate_code_has_no_star_import",
    "شيني_كوارتو_كوارتو_شيني_كود_سيل": "shiny.quarto.QuartoShinyCodeCell",
    "شيني_كوارتو_كوارتو_شيني_كود_سيلس": "shiny.quarto.QuartoShinyCodeCells",
    "شيني_كوارتو_كوارتو_هتمل_ديب_سيرفيسيوركير_عنصر": "shiny.quarto.QuartoHtmlDepServiceworkerItem",
    "شيني_كوارتو_كوارتو_هتمل_ديب_عنصر": "shiny.quarto.QuartoHtmlDepItem",
    "شيني_كوارتو_كوارتو_هتمل_ديبيندينسي": "shiny.quarto.QuartoHtmlDependency",
    "شيني_كوارتو_كود_يملك_ستار_يمبورت": "shiny.quarto.code_has_star_import",
    "شيني_كوارتو_كونفيرت_كود_سيلس_إلى_اب_بي": "shiny.quarto.convert_code_cells_to_app_py",
    "شيني_مودول_سيرفير": "shiny.module.server",
    "شيني_مودول_وي": "shiny.module.ui",
    "شيني_هتب_ستاتيكفيليس_ستاتيك_فيليس": "shiny.http_staticfiles.StaticFiles",
    "شيني_هتب_ستاتيكفيليس_ستاتيك_فيليس_ملف_ريسبونس": "shiny.http_staticfiles.StaticFiles.file_response",
    "شيني_هتمل_ديبيندينسيس_جكويري_ديبس": "shiny.html_dependencies.jquery_deps",
    "شيني_هتمل_ديبيندينسيس_ريكوير_ديبس": "shiny.html_dependencies.require_deps",
    "شيني_هتمل_ديبيندينسيس_شيني_ديبس": "shiny.html_dependencies.shiny_deps",
    "شيني_وي_بوسي_ينديكاتورس_بولس_خيارات": "shiny.ui.busy_indicators.pulse_options",
    "شيني_وي_بوسي_ينديكاتورس_خيارات": "shiny.ui.busy_indicators.options",
    "شيني_وي_بوسي_ينديكاتورس_سبينير_خيارات": "shiny.ui.busy_indicators.spinner_options",
    "شيني_وي_بوسي_ينديكاتورس_فاد_خيارات": "shiny.ui.busy_indicators.fade_options",
    "شيني_وي_بوسي_ينديكاتورس_وس": "shiny.ui.busy_indicators.use",
}

SHINY_CONSTS = {
    "شيني_أنواع_TYPE_تشيكينج": "shiny.types.TYPE_CHECKING",
    "شيني_بلوتوتيلس_TYPE_تشيكينج": "shiny.plotutils.TYPE_CHECKING",
    "شيني_مودول_TYPE_تشيكينج": "shiny.module.TYPE_CHECKING",
    "شيني_ينبوت_هاندلير_TYPE_تشيكينج": "shiny.input_handler.TYPE_CHECKING",
}

IMPORT_MODULES = ['shiny', 'shiny.html_dependencies', 'shiny.http_staticfiles', 'shiny.input_handler', 'shiny.module', 'shiny.plotutils', 'shiny.quarto', 'shiny.testmode', 'shiny.types', 'shiny.ui.busy_indicators']
IMPORT_CHECK = r"(?<![\w.])(?:shiny)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHINY_HELP = [
    "# shiny - مكتبة shiny للغة APL",
]

_SHINY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shiny_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHINY_CONSTS:
        return SHINY_CONSTS[word]
    if word in SHINY_FUNCS:
        return SHINY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHINY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHINY_TOKEN.sub(_shiny_replace, text)
