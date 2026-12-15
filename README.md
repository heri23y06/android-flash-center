# Android Flash Center v2

Tool flashing Android cross-platform yang dirancang untuk **PC (Linux/Windows/Mac)** dan **Termux Android 14+** via USB OTG.

## Fitur v2:
- 🔌 **USB Host Detection**: Dukungan Termux Android 14 (`termux-usb`) & PC.
- ⚡ **ADB & Fastboot OTG**: Eksekusi command langsung via OTG tanpa root penuh (opsional root).
- 🔍 **Auto-Detection MTK & QCOM**: Deteksi otomatis mode Preloader/BROM (0e8d) dan EDL 9008.
- 📱 **Model & Chipset ID**: Identifikasi hardware secara presisi.
- 🛡️ **Firmware Pre-Check**: Validasi integritas file (`scatter.txt`, `rawprogram.xml`, dll.) sebelum flash.
- 🛠️ **Modular Recovery**: Struktur modular untuk kemudahan kustomisasi profil perangkat.

## Cara Penggunaan:
```bash
python3 main.py
```
