"""مولّد تلقائياً — مكتبة commonnn_clustering لـ APL.

مكتبة commonnn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية commonnn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMMONNN_CLUSTERING_FUNCS = {
    "كومون_بلوت_انوتات_بوينتس": "commonnn.plot.annotate_points",
    "كومون_بلوت_بلوت_جراف_سوجياما_ستريغت": "commonnn.plot.plot_graph_sugiyama_straight",
    "كومون_بلوت_بلوت_دوتس": "commonnn.plot.plot_dots",
    "كومون_بلوت_بلوت_سكاتير": "commonnn.plot.plot_scatter",
    "كومون_بلوت_بلوت_سوماري": "commonnn.plot.plot_summary",
    "كومون_بلوت_بلوت_كونتاور": "commonnn.plot.plot_contour",
    "كومون_بلوت_بلوت_كونتاورف": "commonnn.plot.plot_contourf",
    "كومون_بلوت_بلوت_هيستوجرام": "commonnn.plot.plot_histogram",
    "كومون_بلوت_بلوت_هيستوجرام_2_د": "commonnn.plot.plot_histogram2d",
    "كومون_بلوت_بي": "commonnn.plot.pie",
    "كومون_بلوت_ترافيرس_جراف_دفس_تشيلدرين_أول": "commonnn.plot.traverse_graph_dfs_children_first",
    "كومون_بلوت_جد_نود_بوسيتيونس_سوجياما_ستريغت": "commonnn.plot.find_node_positions_sugiyama_straight",
    "كومون_بلوت_جلب_بيسيس": "commonnn.plot.get_pieces",
    "كومون_بلوت_جلب_فري_ينيرجي": "commonnn.plot.get_free_energy",
    "كومون_بلوت_جلب_هيستوجرام_2_د": "commonnn.plot.get_histogram2d",
    "كومون_ريبورت_تيميد": "commonnn.report.timed",
    "كومون_ريبورت_ريكورد": "commonnn.report.Record",
    "كومون_ريبورت_ريكورد_إلى_قاموس": "commonnn.report.Record.to_dict",
    "كومون_ريبورت_ريكورد_فروم_بوندل": "commonnn.report.Record.from_bundle",
    "كومون_ريبورت_سوماري": "commonnn.report.Summary",
    "كومون_ريبورت_سوماري_أدرج": "commonnn.report.Summary.insert",
    "كومون_ريبورت_سوماري_إلى_بيانات_فرام": "commonnn.report.Summary.to_DataFrame",
    "كومون_ريبورت_كومون_NN_ريكورد": "commonnn.report.CommonNNRecord",
    "كومون_ريبورت_كومون_NN_ريكورد_فروم_بوندل": "commonnn.report.CommonNNRecord.from_bundle",
    "كومون_ريبورت_ماك_تيبيد_بيانات_فرام": "commonnn.report.make_typed_DataFrame",
    "كومون_ريسيبيس_بريبار_إلى_اري": "commonnn.recipes.prepare_to_array",
    "كومون_ريسيبيس_بريبار_باديد_نيغباورهودس_اري": "commonnn.recipes.prepare_padded_neighbourhoods_array",
    "كومون_ريسيبيس_بريبار_باس": "commonnn.recipes.prepare_pass",
    "كومون_ريسيبيس_بريبار_سكوار_اري_إلى_لينير": "commonnn.recipes.prepare_square_array_to_linear",
    "كومون_ريسيبيس_بريبار_كومبونينتس_اري_فروم_أجزاء": "commonnn.recipes.prepare_components_array_from_parts",
    "كومون_ريسيبيس_بويلدير": "commonnn.recipes.Builder",
    "كومون_ريسيبيس_بويلدير_افتراضي_بريباراتيون_هوك": "commonnn.recipes.Builder.default_preparation_hook",
    "كومون_ريسيبيس_بويلدير_ماك_كومبونينت": "commonnn.recipes.Builder.make_component",
    "كومون_ريسيبيس_بويلدير_ماك_ينبوت_بيانات": "commonnn.recipes.Builder.make_input_data",
    "كومون_ريسيبيس_جلب_ريجيستيريد_ريسيب": "commonnn.recipes.get_registered_recipe",
    "كومون_ريسيبيس_مرتب_نيغباورهودس_فروم_كورديناتيس": "commonnn.recipes.sorted_neighbourhoods_from_coordinates",
    "كومون_كلوستير_كلوستيرينج": "commonnn.cluster.Clustering",
    "كومون_كلوستير_كلوستيرينج_إلى_دتراجس": "commonnn.cluster.Clustering.to_dtrajs",
    "كومون_كلوستير_كلوستيرينج_إلى_نكس_دي_جراف": "commonnn.cluster.Clustering.to_nx_DiGraph",
    "كومون_كلوستير_كلوستيرينج_بريديكت": "commonnn.cluster.Clustering.predict",
    "كومون_كلوستير_كلوستيرينج_بي": "commonnn.cluster.Clustering.pie",
    "كومون_كلوستير_كلوستيرينج_تري": "commonnn.cluster.Clustering.tree",
    "كومون_كلوستير_كلوستيرينج_تريم": "commonnn.cluster.Clustering.trim",
    "كومون_كلوستير_كلوستيرينج_ريل": "commonnn.cluster.Clustering.reel",
    "كومون_كلوستير_كلوستيرينج_سوماريز": "commonnn.cluster.Clustering.summarize",
    "كومون_كلوستير_كلوستيرينج_فيت": "commonnn.cluster.Clustering.fit",
    "كومون_كلوستير_كلوستيرينج_فيت_هيرارتشيكال": "commonnn.cluster.Clustering.fit_hierarchical",
    "كومون_كلوستير_كلوستيرينج_يسولات": "commonnn.cluster.Clustering.isolate",
    "كومون_كلوستير_كلوستيرينج_يفالوات": "commonnn.cluster.Clustering.evaluate",
    "كومون_هيلبير_جلب_قاموس_اتريبوت": "commonnn.helper.get_dict_attribute",
    "كومون_هيلبير_ضبط_قاموس_اتريبوت": "commonnn.helper.set_dict_attribute",
}

COMMONNN_CLUSTERING_CONSTS = {
    "كومون_بلوت_NX_FOUND": "commonnn.plot.NX_FOUND",
    "كومون_بلوت_SCIPY_FOUND": "commonnn.plot.SCIPY_FOUND",
    "كومون_ريبورت_بانداس_FOUND": "commonnn.report.PANDAS_FOUND",
    "كومون_ريسيبيس_سكليرن_FOUND": "commonnn.recipes.SKLEARN_FOUND",
    "كومون_كلوستير_MPL_FOUND": "commonnn.cluster.MPL_FOUND",
    "كومون_كلوستير_NX_FOUND": "commonnn.cluster.NX_FOUND",
    "كومون_كلوستير_بانداس_FOUND": "commonnn.cluster.PANDAS_FOUND",
}

IMPORT_MODULES = ['commonnn', 'commonnn.cluster', 'commonnn.helper', 'commonnn.plot', 'commonnn.recipes', 'commonnn.report']
IMPORT_CHECK = r"(?<![\w.])(?:commonnn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMMONNN_CLUSTERING_HELP = [
    "# commonnn_clustering - مكتبة commonnn للغة APL",
]

_COMMONNN_CLUSTERING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _commonnn_clustering_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMMONNN_CLUSTERING_CONSTS:
        return COMMONNN_CLUSTERING_CONSTS[word]
    if word in COMMONNN_CLUSTERING_FUNCS:
        return COMMONNN_CLUSTERING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMMONNN_CLUSTERING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMMONNN_CLUSTERING_TOKEN.sub(_commonnn_clustering_replace, text)
