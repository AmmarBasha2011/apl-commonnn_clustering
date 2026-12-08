# مكتبة commonnn_clustering للغة APL

مكتبة commonnn للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `commonnn`.

## التثبيت

```
عمار مكتبة تحميل commonnn_clustering
```

أو من داخل مشروعك:

```apl
استورد commonnn
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `commonnn`، فلازم تكون متسطبة:

```
pip install commonnn-clustering
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 51، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كومون_بلوت_انوتات_بوينتس` | `commonnn.plot.annotate_points` | دالة |
| `كومون_بلوت_بلوت_جراف_سوجياما_ستريغت` | `commonnn.plot.plot_graph_sugiyama_straight` | دالة |
| `كومون_بلوت_بلوت_دوتس` | `commonnn.plot.plot_dots` | دالة |
| `كومون_بلوت_بلوت_سكاتير` | `commonnn.plot.plot_scatter` | دالة |
| `كومون_بلوت_بلوت_سوماري` | `commonnn.plot.plot_summary` | دالة |
| `كومون_بلوت_بلوت_كونتاور` | `commonnn.plot.plot_contour` | دالة |
| `كومون_بلوت_بلوت_كونتاورف` | `commonnn.plot.plot_contourf` | دالة |
| `كومون_بلوت_بلوت_هيستوجرام` | `commonnn.plot.plot_histogram` | دالة |
| `كومون_بلوت_بلوت_هيستوجرام_2_د` | `commonnn.plot.plot_histogram2d` | دالة |
| `كومون_بلوت_بي` | `commonnn.plot.pie` | دالة |
| `كومون_بلوت_ترافيرس_جراف_دفس_تشيلدرين_أول` | `commonnn.plot.traverse_graph_dfs_children_first` | دالة |
| `كومون_بلوت_جد_نود_بوسيتيونس_سوجياما_ستريغت` | `commonnn.plot.find_node_positions_sugiyama_straight` | دالة |
| `كومون_بلوت_جلب_بيسيس` | `commonnn.plot.get_pieces` | دالة |
| `كومون_بلوت_جلب_فري_ينيرجي` | `commonnn.plot.get_free_energy` | دالة |
| `كومون_بلوت_جلب_هيستوجرام_2_د` | `commonnn.plot.get_histogram2d` | دالة |
| `كومون_ريبورت_تيميد` | `commonnn.report.timed` | دالة |
| `كومون_ريبورت_ريكورد` | `commonnn.report.Record` | دالة |
| `كومون_ريبورت_ريكورد_إلى_قاموس` | `commonnn.report.Record.to_dict` | دالة |
| `كومون_ريبورت_ريكورد_فروم_بوندل` | `commonnn.report.Record.from_bundle` | دالة |
| `كومون_ريبورت_سوماري` | `commonnn.report.Summary` | دالة |
| `كومون_ريبورت_سوماري_أدرج` | `commonnn.report.Summary.insert` | دالة |
| `كومون_ريبورت_سوماري_إلى_بيانات_فرام` | `commonnn.report.Summary.to_DataFrame` | دالة |
| `كومون_ريبورت_كومون_NN_ريكورد` | `commonnn.report.CommonNNRecord` | دالة |
| `كومون_ريبورت_كومون_NN_ريكورد_فروم_بوندل` | `commonnn.report.CommonNNRecord.from_bundle` | دالة |
| `كومون_ريبورت_ماك_تيبيد_بيانات_فرام` | `commonnn.report.make_typed_DataFrame` | دالة |
| `كومون_ريسيبيس_بريبار_إلى_اري` | `commonnn.recipes.prepare_to_array` | دالة |
| `كومون_ريسيبيس_بريبار_باديد_نيغباورهودس_اري` | `commonnn.recipes.prepare_padded_neighbourhoods_array` | دالة |
| `كومون_ريسيبيس_بريبار_باس` | `commonnn.recipes.prepare_pass` | دالة |
| `كومون_ريسيبيس_بريبار_سكوار_اري_إلى_لينير` | `commonnn.recipes.prepare_square_array_to_linear` | دالة |
| `كومون_ريسيبيس_بريبار_كومبونينتس_اري_فروم_أجزاء` | `commonnn.recipes.prepare_components_array_from_parts` | دالة |
| `كومون_ريسيبيس_بويلدير` | `commonnn.recipes.Builder` | دالة |
| `كومون_ريسيبيس_بويلدير_افتراضي_بريباراتيون_هوك` | `commonnn.recipes.Builder.default_preparation_hook` | دالة |
| `كومون_ريسيبيس_بويلدير_ماك_كومبونينت` | `commonnn.recipes.Builder.make_component` | دالة |
| `كومون_ريسيبيس_بويلدير_ماك_ينبوت_بيانات` | `commonnn.recipes.Builder.make_input_data` | دالة |
| `كومون_ريسيبيس_جلب_ريجيستيريد_ريسيب` | `commonnn.recipes.get_registered_recipe` | دالة |
| `كومون_ريسيبيس_مرتب_نيغباورهودس_فروم_كورديناتيس` | `commonnn.recipes.sorted_neighbourhoods_from_coordinates` | دالة |
| `كومون_كلوستير_كلوستيرينج` | `commonnn.cluster.Clustering` | دالة |
| `كومون_كلوستير_كلوستيرينج_إلى_دتراجس` | `commonnn.cluster.Clustering.to_dtrajs` | دالة |
| `كومون_كلوستير_كلوستيرينج_إلى_نكس_دي_جراف` | `commonnn.cluster.Clustering.to_nx_DiGraph` | دالة |
| `كومون_كلوستير_كلوستيرينج_بريديكت` | `commonnn.cluster.Clustering.predict` | دالة |
| `كومون_كلوستير_كلوستيرينج_بي` | `commonnn.cluster.Clustering.pie` | دالة |
| `كومون_كلوستير_كلوستيرينج_تري` | `commonnn.cluster.Clustering.tree` | دالة |
| `كومون_كلوستير_كلوستيرينج_تريم` | `commonnn.cluster.Clustering.trim` | دالة |
| `كومون_كلوستير_كلوستيرينج_ريل` | `commonnn.cluster.Clustering.reel` | دالة |
| `كومون_كلوستير_كلوستيرينج_سوماريز` | `commonnn.cluster.Clustering.summarize` | دالة |
| `كومون_كلوستير_كلوستيرينج_فيت` | `commonnn.cluster.Clustering.fit` | دالة |
| `كومون_كلوستير_كلوستيرينج_فيت_هيرارتشيكال` | `commonnn.cluster.Clustering.fit_hierarchical` | دالة |
| `كومون_كلوستير_كلوستيرينج_يسولات` | `commonnn.cluster.Clustering.isolate` | دالة |
| `كومون_كلوستير_كلوستيرينج_يفالوات` | `commonnn.cluster.Clustering.evaluate` | دالة |
| `كومون_هيلبير_جلب_قاموس_اتريبوت` | `commonnn.helper.get_dict_attribute` | دالة |
| `كومون_هيلبير_ضبط_قاموس_اتريبوت` | `commonnn.helper.set_dict_attribute` | دالة |
| `كومون_بلوت_NX_FOUND` | `commonnn.plot.NX_FOUND` | ثابت |
| `كومون_بلوت_SCIPY_FOUND` | `commonnn.plot.SCIPY_FOUND` | ثابت |
| `كومون_ريبورت_بانداس_FOUND` | `commonnn.report.PANDAS_FOUND` | ثابت |
| `كومون_ريسيبيس_سكليرن_FOUND` | `commonnn.recipes.SKLEARN_FOUND` | ثابت |
| `كومون_كلوستير_MPL_FOUND` | `commonnn.cluster.MPL_FOUND` | ثابت |
| `كومون_كلوستير_NX_FOUND` | `commonnn.cluster.NX_FOUND` | ثابت |
| `كومون_كلوستير_بانداس_FOUND` | `commonnn.cluster.PANDAS_FOUND` | ثابت |
