# مكتبة nbval للغة APL

مكتبة nbval للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nbval`.

## التثبيت

```
عمار مكتبة تحميل nbval
```

أو من داخل مشروعك:

```apl
استورد nbval
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nbval`، فلازم تكون متسطبة:

```
pip install nbval
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 42، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نبفال_بلوجين_I_بي_نب_سيل` | `nbval.plugin.IPyNbCell` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_رونتيست` | `nbval.plugin.IPyNbCell.runtest` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_ريبر_فيلور` | `nbval.plugin.IPyNbCell.repr_failure` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_ريبورتينفو` | `nbval.plugin.IPyNbCell.reportinfo` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_ريس_سيل_خطأ` | `nbval.plugin.IPyNbCell.raise_cell_error` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_سانيتيز` | `nbval.plugin.IPyNbCell.sanitize` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_سانيتيز_اوتبوتس` | `nbval.plugin.IPyNbCell.sanitize_outputs` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_سيتوب` | `nbval.plugin.IPyNbCell.setup` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_فورمات_اوتبوت_كومبار` | `nbval.plugin.IPyNbCell.format_output_compare` | دالة |
| `نبفال_بلوجين_I_بي_نب_سيل_كومبار_اوتبوتس` | `nbval.plugin.IPyNbCell.compare_outputs` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف` | `nbval.plugin.IPyNbFile` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف_تيردون` | `nbval.plugin.IPyNbFile.teardown` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف_جلب_سانيتيز_فيليس` | `nbval.plugin.IPyNbFile.get_sanitize_files` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف_جلب_كيرنيل_ميساج` | `nbval.plugin.IPyNbFile.get_kernel_message` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف_سيتوب` | `nbval.plugin.IPyNbFile.setup` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف_سيتوب_سانيتيز_فيليس` | `nbval.plugin.IPyNbFile.setup_sanitize_files` | دالة |
| `نبفال_بلوجين_I_بي_نب_ملف_كوليكت` | `nbval.plugin.IPyNbFile.collect` | دالة |
| `نبفال_بلوجين_بكولورس` | `nbval.plugin.bcolors` | دالة |
| `نبفال_بلوجين_بيتيست_ادوبتيون` | `nbval.plugin.pytest_addoption` | دالة |
| `نبفال_بلوجين_بيتيست_كوليكت_ملف` | `nbval.plugin.pytest_collect_file` | دالة |
| `نبفال_بلوجين_بيتيست_كونفيجور` | `nbval.plugin.pytest_configure` | دالة |
| `نبفال_بلوجين_ترانسفورم_ستريمس_فور_كومباريسون` | `nbval.plugin.transform_streams_for_comparison` | دالة |
| `نبفال_بلوجين_جد_كومينت_ماركيرس` | `nbval.plugin.find_comment_markers` | دالة |
| `نبفال_بلوجين_جد_ميتاداتا_تاجس` | `nbval.plugin.find_metadata_tags` | دالة |
| `نبفال_بلوجين_جلب_سانيتيز_باتيرنس` | `nbval.plugin.get_sanitize_patterns` | دالة |
| `نبفال_بلوجين_دومي` | `nbval.plugin.Dummy` | دالة |
| `نبفال_بلوجين_كوليسك_ستريمس` | `nbval.plugin.coalesce_streams` | دالة |
| `نبفال_بلوجين_نب_سيل_خطأ` | `nbval.plugin.NbCellError` | دالة |
| `نبفال_بلوجين_نوكولورس` | `nbval.plugin.nocolors` | دالة |
| `نبفال_بلوجين_هاش_نص` | `nbval.plugin.hash_string` | دالة |
| `نبفال_كيرنيل_بدء_جديد_كيرنيل` | `nbval.kernel.start_new_kernel` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل` | `nbval.kernel.RunningKernel` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_إيقاف` | `nbval.kernel.RunningKernel.stop` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_اويت_ريبلي` | `nbval.kernel.RunningKernel.await_reply` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_اويت_يدل` | `nbval.kernel.RunningKernel.await_idle` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_جلب_ميساج` | `nbval.kernel.RunningKernel.get_message` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_ريستارت` | `nbval.kernel.RunningKernel.restart` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_هل_اليف` | `nbval.kernel.RunningKernel.is_alive` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_يكسيكوت_سيل_ينبوت` | `nbval.kernel.RunningKernel.execute_cell_input` | دالة |
| `نبفال_كيرنيل_رونينج_كيرنيل_ينتيروبت` | `nbval.kernel.RunningKernel.interrupt` | دالة |
| `نبفال_كيرنيل_نبفال_كيرنيلسبيك_ماناجير` | `nbval.kernel.NbvalKernelspecManager` | دالة |
| `نبفال_كيرنيل_نبفال_كيرنيلسبيك_ماناجير_جلب_كيرنيل_سبيك` | `nbval.kernel.NbvalKernelspecManager.get_kernel_spec` | دالة |
| `نبفال_بلوجين_بكولورس_ENDC` | `nbval.plugin.bcolors.ENDC` | ثابت |
| `نبفال_بلوجين_بكولورس_FAIL` | `nbval.plugin.bcolors.FAIL` | ثابت |
| `نبفال_بلوجين_بكولورس_هيدير` | `nbval.plugin.bcolors.HEADER` | ثابت |
| `نبفال_بلوجين_بكولورس_وارنينج` | `nbval.plugin.bcolors.WARNING` | ثابت |
| `نبفال_بلوجين_بكولورس_وكبلوي` | `nbval.plugin.bcolors.OKBLUE` | ثابت |
| `نبفال_بلوجين_بكولورس_وكجرين` | `nbval.plugin.bcolors.OKGREEN` | ثابت |
| `نبفال_بلوجين_كورينت_ENV_كيرنيل_NAME` | `nbval.plugin.CURRENT_ENV_KERNEL_NAME` | ثابت |
| `نبفال_بلوجين_نوكولورس_ENDC` | `nbval.plugin.nocolors.ENDC` | ثابت |
| `نبفال_بلوجين_نوكولورس_FAIL` | `nbval.plugin.nocolors.FAIL` | ثابت |
| `نبفال_بلوجين_نوكولورس_هيدير` | `nbval.plugin.nocolors.HEADER` | ثابت |
| `نبفال_بلوجين_نوكولورس_وارنينج` | `nbval.plugin.nocolors.WARNING` | ثابت |
| `نبفال_بلوجين_نوكولورس_وكبلوي` | `nbval.plugin.nocolors.OKBLUE` | ثابت |
| `نبفال_بلوجين_نوكولورس_وكجرين` | `nbval.plugin.nocolors.OKGREEN` | ثابت |
| `نبفال_كيرنيل_كورينت_ENV_كيرنيل_NAME` | `nbval.kernel.CURRENT_ENV_KERNEL_NAME` | ثابت |
