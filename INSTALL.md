# Boot v0.2 on the H188A V2

[العربية](INSTALL.ar.md) · [Home](README.md) · [Downloads](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/releases/tag/v0.2)

Use only the tested H188A V2 hardware and compatible stock bootloader. Read the [bootloader notes](BOOTLOADER.md) first. Verify UART voltage and pinout, cross TX and RX, connect ground and leave VCC disconnected. Use 115200 baud, 8N1 and XMODEM-128.

## 1. Verify the download

Download SHA256SUMS and your edition's files into one folder. Run this in that folder. Require an OK for each selected file, including the USB archive when applicable.

```sh
sha256sum --ignore-missing -c SHA256SUMS
```

| File | Bytes | XMODEM (hex) |
|---|---:|---|
| `H188A-V2-v0.2-RAM.bin` | 8,033,092 | `7A9344` |
| `H188A-V2-v0.2-USB.bin` | 4,231,860 | `4092B4` |
| `H188A-V2-v0.2-rootfs.tar.gz` | 6,276,713 | — |

## 2. Prepare storage for USB only

RAM users skip to step 3. Back up your USB drive. On Linux, mount an empty ext4 partition from that drive at `/mnt/h188a`. Use `lsblk -f` and `findmnt /mnt/h188a` to confirm the destination. The commands below do not format a drive. Stop on any error.

```sh
(
set -eu
dest=/mnt/h188a
mountpoint -q "$dest"
test "$(findmnt -n -o FSTYPE -M "$dest")" = ext4
test -z "$(sudo find "$dest" -mindepth 1 -maxdepth 1 ! -name lost+found -print -quit)"
sudo tar --numeric-owner -xzpf H188A-V2-v0.2-rootfs.tar.gz -C "$dest"
sudo test -s "$dest/etc/h188a-usbroot-id"
sudo test -x "$dest/etc/preinit"
sync
sudo umount "$dest"
)
```

Connect the unmounted drive to the router before boot. Keep it attached while running.

## 3. Boot the selected kernel

Follow the [documented RAM boot procedure](BOOTLOADER.md) for your bootloader. At the kernel transfer step use address `80020000` and the exact hexadecimal length above. Send only the selected .bin. The archive stays on USB. Do not reuse the v0.1 length or continue after an uncertain transfer.

## 4. First sign-in

Connect a computer to LAN, obtain an address by DHCP and open [LuCI](http://192.168.1.1). Set the root password. Choose your actual country, configure protected Wi-Fi and enable the desired networks. Connect the Ethernet uplink to WAN.

For USB, check that `mount | grep ' on / '` reports a writable ext4 root. Save a setting and repeat the serial boot to verify persistence. To return to stock, reboot normally without interrupting startup. Never remove a mounted USB root.

[Historical v0.1 instructions](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/blob/a47868a3aee5635226568a48b6417a345b496e6e/INSTALL.md)
