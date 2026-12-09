# بناء OpenWrt v0.1 من السورس

[English](../en/build.md) | [الرئيسية](../../../README.ar.md)

ثبت أدوات البناء المطلوبة لـ OpenWrt على لينكس.

من داخل فولدر السورس نفذ الأوامر دي:

    cp configs/feeds-v0.1.conf feeds.conf
    ./scripts/feeds update -a
    ./scripts/feeds install -a
    cp configs/h188a-v0.1.config .config
    make defconfig
    make -j$(nproc)

المفروض تلاقي النسخة الناتجة في:

    bin/targets/econet/en751627/

إعدادات البناء الأصلية والـ checksums موجودة في
research/buildinfo/v0.1/.

النسخة المنشورة اتجربت بنجاح على جهازين.
إعادة البناء من السورس لسه محتاجة اختبار مستقل.
