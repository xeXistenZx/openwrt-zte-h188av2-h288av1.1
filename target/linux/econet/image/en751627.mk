TRX_ENDIAN := be

define Device/zyxel_ex3301-t0
  DEVICE_VENDOR := Zyxel
  DEVICE_MODEL := EX3301-T0
  DEVICE_DTS := en751627_zyxel_ex3301-t0
  IMAGES := tclinux.trx
  IMAGE/tclinux.trx := append-kernel | lzma | tclinux-trx
  DEVICE_PACKAGES := kmod-usb3 kmod-mt7915e kmod-mt7915-firmware
endef
TARGET_DEVICES += zyxel_ex3301-t0

# ZTE ZXHN H188A V2 - experimental RAM-only development
define Device/zte_h188a-v2
  DEVICE_VENDOR := ZTE
  DEVICE_MODEL := ZXHN H188A
  DEVICE_VARIANT := V2
  DEVICE_DTS := en751627_zte_h188a-v2
  DEVICE_DESCRIPTION := Experimental RAM-only OpenWrt development
  IMAGES :=
  KERNEL_INITRAMFS := kernel-bin | append-dtb
endef
TARGET_DEVICES += zte_h188a-v2
