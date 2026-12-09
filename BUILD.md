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

## Device-specific changes

The H188A-specific changes are also available as
a compact reference patch in the main branch:

- source/h188a-v0.1.patch
- source/h188a-v0.1.config
- source/feeds-v0.1.conf

The device tree describes the H188A V2 hardware
and disables the SPI controller for RAM-only
development.

The image profile produces a kernel with an
appended device tree and an initramfs.

The full source branch already incorporates
these changes. Do not apply the patch again
when building that branch.

This configuration is intended for further
development, not permanent flash installation.
