Last updated: 2026-12-05

# مكتبة shiny للغة APL

مكتبة shiny للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `shiny`.

## التثبيت

```
عمار مكتبة تحميل shiny
```

أو من داخل مشروعك:

```apl
استورد shiny
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `shiny`، فلازم تكون متسطبة:

```
pip install shiny
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 65، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شيني_أنواع_اكتيون_بوتون_قيمة` | `shiny.types.ActionButtonValue` | دالة |
| `شيني_أنواع_بروش_معلومات` | `shiny.types.BrushInfo` | دالة |
| `شيني_أنواع_بلوتنين_ثيم` | `shiny.types.PlotnineTheme` | دالة |
| `شيني_أنواع_بلوتنين_ثيميبل` | `shiny.types.PlotnineThemeable` | دالة |
| `شيني_أنواع_بلوتنين_ثيميبليس` | `shiny.types.PlotnineThemeables` | دالة |
| `شيني_أنواع_بلوتنين_فيجور` | `shiny.types.PlotnineFigure` | دالة |
| `شيني_أنواع_بلوتنين_فيجور_دراو` | `shiny.types.PlotnineFigure.draw` | دالة |
| `شيني_أنواع_بلوتنين_فيجور_ساف` | `shiny.types.PlotnineFigure.save` | دالة |
| `شيني_أنواع_ساف_استثناء` | `shiny.types.SafeException` | دالة |
| `شيني_أنواع_سيلينت_استثناء` | `shiny.types.SilentException` | دالة |
| `شيني_أنواع_سيلينت_كانسيل_اوتبوت_استثناء` | `shiny.types.SilentCancelOutputException` | دالة |
| `شيني_أنواع_سيلينت_وبيراتيون_ين_بروجريس_استثناء` | `shiny.types.SilentOperationInProgressException` | دالة |
| `شيني_أنواع_كورد_XY` | `shiny.types.CoordXY` | دالة |
| `شيني_أنواع_كورد_معلومات` | `shiny.types.CoordInfo` | دالة |
| `شيني_أنواع_كوردماب` | `shiny.types.Coordmap` | دالة |
| `شيني_أنواع_كوردماب_بانيل` | `shiny.types.CoordmapPanel` | دالة |
| `شيني_أنواع_كوردماب_بانيل_دومين` | `shiny.types.CoordmapPanelDomain` | دالة |
| `شيني_أنواع_كوردماب_بانيل_سجل` | `shiny.types.CoordmapPanelLog` | دالة |
| `شيني_أنواع_كوردماب_بانيل_مابينج` | `shiny.types.CoordmapPanelMapping` | دالة |
| `شيني_أنواع_كوردماب_بانيل_مدى` | `shiny.types.CoordmapPanelRange` | دالة |
| `شيني_أنواع_كوردماب_بانيلفار_قيم` | `shiny.types.CoordmapPanelvarValues` | دالة |
| `شيني_أنواع_كوردماب_ديمس` | `shiny.types.CoordmapDims` | دالة |
| `شيني_أنواع_ملف_معلومات` | `shiny.types.FileInfo` | دالة |
| `شيني_أنواع_ميسينج_TYPE` | `shiny.types.MISSING_TYPE` | دالة |
| `شيني_أنواع_ناف_ضبط_ارج` | `shiny.types.NavSetArg` | دالة |
| `شيني_أنواع_ناف_ضبط_ارج_جلب_قيمة` | `shiny.types.NavSetArg.get_value` | دالة |
| `شيني_أنواع_ناف_ضبط_ارج_ريسولف` | `shiny.types.NavSetArg.resolve` | دالة |
| `شيني_أنواع_نوتيفي_استثناء` | `shiny.types.NotifyException` | دالة |
| `شيني_أنواع_يمج_بيانات` | `shiny.types.ImgData` | دالة |
| `شيني_بلوتوتيلس_إلى_عشري` | `shiny.plotutils.to_float` | دالة |
| `شيني_بلوتوتيلس_بروشيد_بوينتس` | `shiny.plotutils.brushed_points` | دالة |
| `شيني_بلوتوتيلس_سكال_1_د` | `shiny.plotutils.scale_1d` | دالة |
| `شيني_بلوتوتيلس_سكال_كوردس` | `shiny.plotutils.scale_coords` | دالة |
| `شيني_بلوتوتيلس_سيريس_عشري_XY` | `shiny.plotutils.SeriesFloatXY` | دالة |
| `شيني_بلوتوتيلس_طبّق_لينير` | `shiny.plotutils.map_linear` | دالة |
| `شيني_بلوتوتيلس_نير_بوينتس` | `shiny.plotutils.near_points` | دالة |
| `شيني_بلوتوتيلس_ويثين_بروش` | `shiny.plotutils.within_brush` | دالة |
| `شيني_تيستمود_سنابشوت_بريبروسيس_ينبوت` | `shiny.testmode.snapshot_preprocess_input` | دالة |
| `شيني_تيستمود_يكسبورت_تيست_قيم` | `shiny.testmode.export_test_values` | دالة |
| `شيني_كوارتو_بلاسيهولدير_ديب` | `shiny.quarto.placeholder_dep` | دالة |
| `شيني_كوارتو_جلب_شيني_ديبس` | `shiny.quarto.get_shiny_deps` | دالة |
| `شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور` | `shiny.quarto.DetectImportStarVisitor` | دالة |
| `شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور_جينيريك_فيسيت` | `shiny.quarto.DetectImportStarVisitor.generic_visit` | دالة |
| `شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور_فيسيت_مودول` | `shiny.quarto.DetectImportStarVisitor.visit_Module` | دالة |
| `شيني_كوارتو_ديتيكت_يمبورت_ستار_فيسيتور_فيسيت_يمبورت_فروم` | `shiny.quarto.DetectImportStarVisitor.visit_ImportFrom` | دالة |
| `شيني_كوارتو_فاليدات_كود_يملك_نو_ستار_يمبورت` | `shiny.quarto.validate_code_has_no_star_import` | دالة |
| `شيني_كوارتو_كوارتو_شيني_كود_سيل` | `shiny.quarto.QuartoShinyCodeCell` | دالة |
| `شيني_كوارتو_كوارتو_شيني_كود_سيلس` | `shiny.quarto.QuartoShinyCodeCells` | دالة |
| `شيني_كوارتو_كوارتو_هتمل_ديب_سيرفيسيوركير_عنصر` | `shiny.quarto.QuartoHtmlDepServiceworkerItem` | دالة |
| `شيني_كوارتو_كوارتو_هتمل_ديب_عنصر` | `shiny.quarto.QuartoHtmlDepItem` | دالة |
| `شيني_كوارتو_كوارتو_هتمل_ديبيندينسي` | `shiny.quarto.QuartoHtmlDependency` | دالة |
| `شيني_كوارتو_كود_يملك_ستار_يمبورت` | `shiny.quarto.code_has_star_import` | دالة |
| `شيني_كوارتو_كونفيرت_كود_سيلس_إلى_اب_بي` | `shiny.quarto.convert_code_cells_to_app_py` | دالة |
| `شيني_مودول_سيرفير` | `shiny.module.server` | دالة |
| `شيني_مودول_وي` | `shiny.module.ui` | دالة |
| `شيني_هتب_ستاتيكفيليس_ستاتيك_فيليس` | `shiny.http_staticfiles.StaticFiles` | دالة |
| `شيني_هتب_ستاتيكفيليس_ستاتيك_فيليس_ملف_ريسبونس` | `shiny.http_staticfiles.StaticFiles.file_response` | دالة |
| `شيني_هتمل_ديبيندينسيس_جكويري_ديبس` | `shiny.html_dependencies.jquery_deps` | دالة |
| `شيني_هتمل_ديبيندينسيس_ريكوير_ديبس` | `shiny.html_dependencies.require_deps` | دالة |
| `شيني_هتمل_ديبيندينسيس_شيني_ديبس` | `shiny.html_dependencies.shiny_deps` | دالة |
| `شيني_وي_بوسي_ينديكاتورس_بولس_خيارات` | `shiny.ui.busy_indicators.pulse_options` | دالة |
| `شيني_وي_بوسي_ينديكاتورس_خيارات` | `shiny.ui.busy_indicators.options` | دالة |
| `شيني_وي_بوسي_ينديكاتورس_سبينير_خيارات` | `shiny.ui.busy_indicators.spinner_options` | دالة |
| `شيني_وي_بوسي_ينديكاتورس_فاد_خيارات` | `shiny.ui.busy_indicators.fade_options` | دالة |
| `شيني_وي_بوسي_ينديكاتورس_وس` | `shiny.ui.busy_indicators.use` | دالة |
| `شيني_أنواع_TYPE_تشيكينج` | `shiny.types.TYPE_CHECKING` | ثابت |
| `شيني_بلوتوتيلس_TYPE_تشيكينج` | `shiny.plotutils.TYPE_CHECKING` | ثابت |
| `شيني_مودول_TYPE_تشيكينج` | `shiny.module.TYPE_CHECKING` | ثابت |
| `شيني_ينبوت_هاندلير_TYPE_تشيكينج` | `shiny.input_handler.TYPE_CHECKING` | ثابت |
