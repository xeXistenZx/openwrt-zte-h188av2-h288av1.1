# بناء v0.2 من السورس

استخدم لينكس مع متطلبات بناء OpenWrt وGit وPython 3 واتصال بالإنترنت. اشتغل بحساب عادي واختار مسار جديد من غير مسافات برّه مجلد السورس. اتأكد من المساحة المتاحة وحصة المستخدم قبل البناء.


```sh
git clone --single-branch -b source-v0.2 https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1.git h188a-source
cd h188a-source
python3 scripts/h188a/build.py build --work "$HOME/h188a-v02-build" -j 2
cd "$HOME/h188a-v02-build/candidates"
sha256sum -c SHA256SUMS
```

السكربت بيجهز نسخة منفصلة وبيختار خمس مستودعات بإصدارات محددة و٢٢ رابط للحزم، وبيفعّل إعدادات الجهاز والتعديلين الخاصين بقراءة NAND. في الآخر بيطلع النسختين.

[السورس الكامل](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/tree/source-v0.2) · [بصمات الملفات المنشورة](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/blob/main/openwrt/v0.2/SHA256SUMS)

ملفات الإعدادات هنا للمراجعة. ممكن تختلف بصمات البناء المحلي بسبب المفاتيح وبيانات الحزم ومسارات البناء. راجع ملفاتك بملف التحقق اللي طلع مع البناء.
