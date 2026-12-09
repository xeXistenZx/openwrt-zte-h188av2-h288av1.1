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

## Exact RAM boot commands

These commands were successfully tested on the two WE
H188A V2 devices described in hardware.md.

Do not use them on an unverified bootloader.

Expected bootloader identification:

    EN751627 at Wed Jul 29 18:29:54 CST 2020 version 1.1 free bootbase

### Step 1: Temporary bootloader patch

At the bootloader console, enter:

    xmdm 83FD7300 80

Send the following file using XMODEM-128:

    h188a-ram02-read-dump-jump.bin

This modifies the command table in RAM only.

### Step 2: Upload OpenWrt

Enter:

    xmdm A0020000 55FB26

Send the following file using XMODEM-128:

    openwrt-econet-en751627-zte_h188a-v2-initramfs-kernel.bin

The image size is exactly 5634854 bytes.

### Step 3: Boot OpenWrt

Enter:

    httpd 80020000

Linux should start booting, followed by OpenWrt.

Press Enter when prompted to activate the console.

### Additional notes

The ram03-return binary is an optional research payload
and is not required for normal OpenWrt RAM boot.

If commands stop responding, power-cycle the router.
Do not proceed with NAND flashing or firmware upgrades.

The addresses and transfer lengths above are specific
to this release and the verified bootloader layout.
