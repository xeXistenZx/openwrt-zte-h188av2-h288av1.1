# ZTE ZXHN H188A V2 - experimental RAM-only development
define Device/zte_h188a-v2
  DEVICE_VENDOR := ZTE
  DEVICE_MODEL := ZXHN H188A
  DEVICE_VARIANT := V2
  DEVICE_DTS := en751627_zte_h188a-v2
  DEVICE_PACKAGES := kmod-econet-eth
  DEVICE_DESCRIPTION := Experimental RAM-only OpenWrt development
  IMAGES :=
  KERNEL_INITRAMFS := kernel-bin | append-dtb
endef
TARGET_DEVICES += zte_h188a-v2
