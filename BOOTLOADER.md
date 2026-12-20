> Historical research from v0.1. See the [v0.2 guide](INSTALL.md) for current files and lengths.

# From a restricted bootloader to OpenWrt

[العربية](BOOTLOADER.ar.md) | [Home](README.md)

A practical journey into router development and reverse engineering.

## 1. Our objective

We wanted to bring OpenWrt to the ZTE H188A V2,
giving old ISP routers a new life.

Our first objective was simple: run OpenWrt from
RAM without replacing the original firmware.

RAM is temporary working memory, whereas NAND
is permanent storage. Developing in RAM allows
us to experiment while reducing flash-writing risks.

## 2. The first obstacle: the bootloader

A bootloader is the program responsible for
initializing the hardware and starting the
operating system.

We connected to the router through UART,
a serial communication interface that allows
developers to communicate directly with the device.

Unfortunately, the help menu exposed very few
commands. The usual development functions were
not available through the normal interface.

We decided to investigate the existing bootloader
rather than replace it.

## 3. Obtaining the original bootloader

To understand the bootloader, we first needed
a copy of its compiled binary.

We investigated the original WE firmware's
configuration file and obtained root shell access
to its Linux operating system.

Root is the administrative account in Linux,
providing access to system resources and storage.

This allowed us to inspect the flash partition
layout and obtain read-only backups.

The bootloader backup was 256 KiB and was
transferred to our Ubuntu development machine.

Obtaining these backups may require different
approaches on different ISP firmware versions.

## 4. Understanding compiled software

We discovered that the bootloader contained
an LZMA-compressed second stage.

After decompression, we obtained a 188,608-byte
big-endian MIPS binary.

Disassembly converts machine instructions into
human-readable assembly instructions. It allows
developers to study compiled software even when
its original source code is unavailable.

We examined the command strings, command table,
internal functions and runtime memory layout.

A command table associates command names with
the functions responsible for performing them.

Our important discovery was that useful internal
functions still existed despite the limited
command interface.

## 5. Discovering serial file transfer

We still needed a way to transfer an operating
system into the router's RAM.

Our investigation identified an undocumented
XMODEM receiver that was absent from the help menu.

XMODEM is a serial file-transfer protocol that
divides files into packets and checks their integrity.

During testing, the bootloader reported:

    received error

However, subsequent experiments confirmed that
data had reached RAM despite this message.

The error message alone was therefore not sufficient
to establish whether a transfer had failed.

Further analysis identified:

- Standard 128-byte XMODEM packets.
- Support for 1024-byte packets.
- CRC-16 and legacy checksum validation.
- Packet sequence checking and retransmission.

XMODEM-128 was verified on hardware.
XMODEM-1K remains untested.

A native XMODEM sending function has not
yet been identified.

## 6. Making the bootloader useful

Transferring files into RAM was only part
of the problem. We also needed memory inspection
and execution capabilities.

Our analysis showed that relevant functionality
already existed internally.

Temporary command-table research allowed us
to evaluate these capabilities without permanently
replacing the original bootloader.

The following experimental files resulted
from this work:

| File | Purpose |
|---|---|
| h188a-ram02-read-dump-jump.bin | Temporary RAM command-table modification |
| h188a-ram03-return.bin | Minimal execution-and-return test |

Both files are 128 bytes.

The experiments established the foundation
for loading and running OpenWrt from RAM.

Different bootloader versions may have different
memory layouts. Matching version strings alone
do not establish patch compatibility.

## 7. The breakthrough: OpenWrt boots

We prepared an experimental OpenWrt initramfs
for the EcoNet EN751627 platform.

An initramfs is an initial filesystem loaded
into RAM. It allows Linux to start without
requiring a permanently installed root filesystem.

Our first image successfully booted into
Linux 6.18.52 and reached the OpenWrt console.

We subsequently reproduced the success on
a second physical H188A V2 router.

Both devices used the following bootloader:

    EN751627 at Wed Jul 29 18:29:54 CST 2020
    version 1.1 free bootbase

The original firmware and bootloader remained intact.

## 8. Where we are now

Version 0.1 is a proof of concept, not a
fully functional router operating system.

We confirmed:

- OpenWrt RAM boot on two physical devices.
- UART console and Linux userspace.
- Four logical CPU threads.
- 128 MiB RAM.
- USB controller detection.

Ethernet, Wi-Fi and internal flash support
were not enabled in this initial image.

[Download the experimental release](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/releases/tag/v0.1)

## 9. What comes next?

Having established a working development
environment, we can now focus on hardware support.

The next milestone is Ethernet support, followed
by Wi-Fi, USB storage, performance improvements
and safe permanent installation.

Our device-specific source code and build
configuration are available in the
[OpenWrt development section](openwrt/README.md).

We welcome developers investigating other ISP
variants and related EcoNet-based routers.

We hope the concepts and discoveries documented
here will also help other embedded Linux projects.

Original proprietary firmware dumps are not
distributed by this project.

## Experimental patch development

Our initial obstacle was that the stock bootloader
did not expose the memory inspection and execution
functionality required for OpenWrt development.

Analysis of the decompressed Stage 2 binary revealed
that these functions were already present internally.

Our 128-byte experimental RAM modification changed
six 32-bit words across three command-table entries.

This allowed us to investigate existing functionality
without adding new permanent bootloader functions.

The separate 128-byte return-test program was designed
to test execution and return to the bootloader.

XMODEM transfers sometimes reported "received error",
but subsequent hardware experiments demonstrated
successful data transfer and execution.

The first OpenWrt image was 5,634,854 bytes (0x55FB26).

No permanent NAND modification was performed.

## Successful OpenWrt boot

![H188A V2 running OpenWrt](images/H188a_openwrt_test.webp)

The screenshot shows our experimental OpenWrt image
running on the H188A V2, including the recognised
board name and MIPS 1004Kc processor.

## Original bootloader console

![H188A bootloader](images/h188a_bootloader.webp)

The original restricted command menu and XMODEM transfer
message observed during our investigation.
