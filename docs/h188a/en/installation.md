# Running OpenWrt from RAM

[العربية](../ar/installation.md) | [Home](../../../README.md)

## Before starting

This experimental release is for RAM boot only.
Do not flash the initramfs to NAND.

Use only the verified WE H188A V2 hardware and
matching bootloader described in hardware.md.

Download the v0.1 files from GitHub Releases.

Verify their integrity:

    sha256sum -c SHA256SUMS

## Boot procedure

Connect the UART adapter and enter the stock
bootloader console using your authorized boot password.

The release uses a temporary RAM command-table patch
to enable memory inspection and execution.

Follow the bootloader research documentation for
compatibility checks before attempting RAM boot.

An XMODEM transfer may report "received error"
despite transferring data successfully.

The expected successful result is:

    root@OpenWrt:~#

## Returning to stock firmware

Power-cycle the router and allow normal boot.

This release does not install OpenWrt permanently.
Ethernet and Wi-Fi are not yet supported.

RAM-only operation reduces flashing risks but does
not guarantee that every incompatible patch is safe.
