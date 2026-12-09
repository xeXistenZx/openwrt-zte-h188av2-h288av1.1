# Building OpenWrt v0.1

[العربية](../ar/build.md) | [Home](../../../README.md)

Install the standard OpenWrt build dependencies for Linux.

From the repository root, run:

    cp configs/feeds-v0.1.conf feeds.conf
    ./scripts/feeds update -a
    ./scripts/feeds install -a
    cp configs/h188a-v0.1.config .config
    make defconfig
    make -j$(nproc)

The resulting image should be in:

    bin/targets/econet/en751627/

The original build configuration, feed revisions and checksums
are available in research/buildinfo/v0.1/.

The released image was tested on two devices.
An independent clean rebuild is still pending verification.
