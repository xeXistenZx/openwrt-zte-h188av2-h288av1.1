# Building OpenWrt v0.1

[Home](README.md)

The complete OpenWrt source is preserved in the
[source-v0.1 branch](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/tree/source-v0.1).

Install the standard OpenWrt build dependencies.

    git clone -b source-v0.1 --single-branch https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1.git h188a-source
    cd h188a-source
    cp configs/feeds-v0.1.conf feeds.conf
    ./scripts/feeds update -a
    ./scripts/feeds install -a
    cp configs/h188a-v0.1.config .config
    make defconfig
    make -j$(nproc)

Build output:

    bin/targets/econet/en751627/

The released image was tested on two physical devices.
An independent clean rebuild has not yet been verified.
