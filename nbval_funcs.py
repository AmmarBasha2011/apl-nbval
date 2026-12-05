"""مولّد تلقائياً — مكتبة nbval لـ APL.

مكتبة nbval للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nbval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NBVAL_FUNCS = {
    "نبفال_بلوجين_I_بي_نب_سيل": "nbval.plugin.IPyNbCell",
    "نبفال_بلوجين_I_بي_نب_سيل_رونتيست": "nbval.plugin.IPyNbCell.runtest",
    "نبفال_بلوجين_I_بي_نب_سيل_ريبر_فيلور": "nbval.plugin.IPyNbCell.repr_failure",
    "نبفال_بلوجين_I_بي_نب_سيل_ريبورتينفو": "nbval.plugin.IPyNbCell.reportinfo",
    "نبفال_بلوجين_I_بي_نب_سيل_ريس_سيل_خطأ": "nbval.plugin.IPyNbCell.raise_cell_error",
    "نبفال_بلوجين_I_بي_نب_سيل_سانيتيز": "nbval.plugin.IPyNbCell.sanitize",
    "نبفال_بلوجين_I_بي_نب_سيل_سانيتيز_اوتبوتس": "nbval.plugin.IPyNbCell.sanitize_outputs",
    "نبفال_بلوجين_I_بي_نب_سيل_سيتوب": "nbval.plugin.IPyNbCell.setup",
    "نبفال_بلوجين_I_بي_نب_سيل_فورمات_اوتبوت_كومبار": "nbval.plugin.IPyNbCell.format_output_compare",
    "نبفال_بلوجين_I_بي_نب_سيل_كومبار_اوتبوتس": "nbval.plugin.IPyNbCell.compare_outputs",
    "نبفال_بلوجين_I_بي_نب_ملف": "nbval.plugin.IPyNbFile",
    "نبفال_بلوجين_I_بي_نب_ملف_تيردون": "nbval.plugin.IPyNbFile.teardown",
    "نبفال_بلوجين_I_بي_نب_ملف_جلب_سانيتيز_فيليس": "nbval.plugin.IPyNbFile.get_sanitize_files",
    "نبفال_بلوجين_I_بي_نب_ملف_جلب_كيرنيل_ميساج": "nbval.plugin.IPyNbFile.get_kernel_message",
    "نبفال_بلوجين_I_بي_نب_ملف_سيتوب": "nbval.plugin.IPyNbFile.setup",
    "نبفال_بلوجين_I_بي_نب_ملف_سيتوب_سانيتيز_فيليس": "nbval.plugin.IPyNbFile.setup_sanitize_files",
    "نبفال_بلوجين_I_بي_نب_ملف_كوليكت": "nbval.plugin.IPyNbFile.collect",
    "نبفال_بلوجين_بكولورس": "nbval.plugin.bcolors",
    "نبفال_بلوجين_بيتيست_ادوبتيون": "nbval.plugin.pytest_addoption",
    "نبفال_بلوجين_بيتيست_كوليكت_ملف": "nbval.plugin.pytest_collect_file",
    "نبفال_بلوجين_بيتيست_كونفيجور": "nbval.plugin.pytest_configure",
    "نبفال_بلوجين_ترانسفورم_ستريمس_فور_كومباريسون": "nbval.plugin.transform_streams_for_comparison",
    "نبفال_بلوجين_جد_كومينت_ماركيرس": "nbval.plugin.find_comment_markers",
    "نبفال_بلوجين_جد_ميتاداتا_تاجس": "nbval.plugin.find_metadata_tags",
    "نبفال_بلوجين_جلب_سانيتيز_باتيرنس": "nbval.plugin.get_sanitize_patterns",
    "نبفال_بلوجين_دومي": "nbval.plugin.Dummy",
    "نبفال_بلوجين_كوليسك_ستريمس": "nbval.plugin.coalesce_streams",
    "نبفال_بلوجين_نب_سيل_خطأ": "nbval.plugin.NbCellError",
    "نبفال_بلوجين_نوكولورس": "nbval.plugin.nocolors",
    "نبفال_بلوجين_هاش_نص": "nbval.plugin.hash_string",
    "نبفال_كيرنيل_بدء_جديد_كيرنيل": "nbval.kernel.start_new_kernel",
    "نبفال_كيرنيل_رونينج_كيرنيل": "nbval.kernel.RunningKernel",
    "نبفال_كيرنيل_رونينج_كيرنيل_إيقاف": "nbval.kernel.RunningKernel.stop",
    "نبفال_كيرنيل_رونينج_كيرنيل_اويت_ريبلي": "nbval.kernel.RunningKernel.await_reply",
    "نبفال_كيرنيل_رونينج_كيرنيل_اويت_يدل": "nbval.kernel.RunningKernel.await_idle",
    "نبفال_كيرنيل_رونينج_كيرنيل_جلب_ميساج": "nbval.kernel.RunningKernel.get_message",
    "نبفال_كيرنيل_رونينج_كيرنيل_ريستارت": "nbval.kernel.RunningKernel.restart",
    "نبفال_كيرنيل_رونينج_كيرنيل_هل_اليف": "nbval.kernel.RunningKernel.is_alive",
    "نبفال_كيرنيل_رونينج_كيرنيل_يكسيكوت_سيل_ينبوت": "nbval.kernel.RunningKernel.execute_cell_input",
    "نبفال_كيرنيل_رونينج_كيرنيل_ينتيروبت": "nbval.kernel.RunningKernel.interrupt",
    "نبفال_كيرنيل_نبفال_كيرنيلسبيك_ماناجير": "nbval.kernel.NbvalKernelspecManager",
    "نبفال_كيرنيل_نبفال_كيرنيلسبيك_ماناجير_جلب_كيرنيل_سبيك": "nbval.kernel.NbvalKernelspecManager.get_kernel_spec",
}

NBVAL_CONSTS = {
    "نبفال_بلوجين_بكولورس_ENDC": "nbval.plugin.bcolors.ENDC",
    "نبفال_بلوجين_بكولورس_FAIL": "nbval.plugin.bcolors.FAIL",
    "نبفال_بلوجين_بكولورس_هيدير": "nbval.plugin.bcolors.HEADER",
    "نبفال_بلوجين_بكولورس_وارنينج": "nbval.plugin.bcolors.WARNING",
    "نبفال_بلوجين_بكولورس_وكبلوي": "nbval.plugin.bcolors.OKBLUE",
    "نبفال_بلوجين_بكولورس_وكجرين": "nbval.plugin.bcolors.OKGREEN",
    "نبفال_بلوجين_كورينت_ENV_كيرنيل_NAME": "nbval.plugin.CURRENT_ENV_KERNEL_NAME",
    "نبفال_بلوجين_نوكولورس_ENDC": "nbval.plugin.nocolors.ENDC",
    "نبفال_بلوجين_نوكولورس_FAIL": "nbval.plugin.nocolors.FAIL",
    "نبفال_بلوجين_نوكولورس_هيدير": "nbval.plugin.nocolors.HEADER",
    "نبفال_بلوجين_نوكولورس_وارنينج": "nbval.plugin.nocolors.WARNING",
    "نبفال_بلوجين_نوكولورس_وكبلوي": "nbval.plugin.nocolors.OKBLUE",
    "نبفال_بلوجين_نوكولورس_وكجرين": "nbval.plugin.nocolors.OKGREEN",
    "نبفال_كيرنيل_كورينت_ENV_كيرنيل_NAME": "nbval.kernel.CURRENT_ENV_KERNEL_NAME",
}

IMPORT_MODULES = ['nbval', 'nbval.kernel', 'nbval.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:nbval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NBVAL_HELP = [
    "# nbval - مكتبة nbval للغة APL",
]

_NBVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nbval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NBVAL_CONSTS:
        return NBVAL_CONSTS[word]
    if word in NBVAL_FUNCS:
        return NBVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NBVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NBVAL_TOKEN.sub(_nbval_replace, text)
