# OpenWrt development

[Project home](../README.md)

## v0.1 — Proof of concept

The first release was deliberately minimal.

Our objective was to establish that OpenWrt could
run on the ZTE H188A V2 without modifying the
original firmware or internal NAND.

Ethernet, Wi-Fi and internal flash support were
not enabled in this initial image.

The successful boot provides the foundation
for further OpenWrt development.

## Source files

| File | Purpose |
|---|---|
| en751627_zte_h188a-v2.dts | Device tree |
| h188a-v0.1.patch | Device-specific source changes |
| h188a-v0.1.config | Original build configuration |
| feeds-v0.1.conf | Pinned feed revisions |

The standalone DTS is also included in the patch
and is provided for convenient inspection.

## Building

Install the standard OpenWrt build dependencies.

    git clone -b source-v0.1 --single-branch https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1.git h188a-source
    cd h188a-source
    cp configs/feeds-v0.1.conf feeds.conf
    ./scripts/feeds update -a
    ./scripts/feeds install -a
    cp configs/h188a-v0.1.config .config
    make defconfig
    make -j$(nproc)

The full source branch already includes the patch.

Build output:

    bin/targets/econet/en751627/

An independent clean rebuild remains unverified.

## Future development

- v0.2: Ethernet MAC, switch and DSA support.
- Wi-Fi and USB storage.
- LEDs and buttons.
- Performance and stability.
- NAND support and safe permanent installation.
- Stock firmware recovery.
- Upstream OpenWrt integration.

This directory will become the main development
area of the project as hardware support progresses.
