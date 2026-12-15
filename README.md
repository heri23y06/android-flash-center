# Android Flash Center v1.0.0

Aplikasi manajemen dan flashing perangkat Android berbasis Python yang aman, modular, serta mendukung PC (Linux/Windows) dan Termux Android (termasuk Android 14+ via USB OTG).

## Fitur Utama
- Arsitektur modular yang aman (menggunakan `subprocess.check_output` tanpa `shell=True`).
- Mendukung mode Fastboot & ADB.
- Kompatibel dengan Termux Android (mendukung `termux-usb` untuk Android 14+).

---

## 💻 Cara Instalasi di PC (Linux / Windows)

1. **Prasyarat**:
   - Pastikan **Python 3.8+** sudah terinstal.
   - Pastikan **ADB & Fastboot** sudah terinstal di sistem dan masuk dalam PATH.
2. **Unduh & Ekstrak**:
   - Unduh file `android-flash-center-v1.0.0.zip` dari halaman [GitHub Releases](https://github.com/heri23y06/android-flash-center/releases).
3. **Buka Terminal / Command Prompt** di dalam folder hasil ekstraksi.
4. **Instal Dependensi**:
   ```bash
   pip install -r requirements.txt
   ```
5. **Jalankan Aplikasi**:
   ```bash
   python main.py
   ```

---

## 📱 Cara Instalasi di Termux Android (Support Android 14+ via USB OTG)

1. **Prasyarat**:
   - Gunakan aplikasi **Termux** versi terbaru (disarankan dari F-Droid).
   - Kabel USB OTG dan perangkat Android target.
2. **Update & Instal Paket Dasar**:
   ```bash
   pkg update && pkg upgrade
   pkg install python git android-tools termux-api
   ```
3. **Unduh / Clone Repo**:
   ```bash
   cd ~/
   git clone https://github.com/heri23y06/android-flash-center.git
   cd android-flash-center
   ```
4. **Instal Dependensi Python**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
5. **Akses USB OTG (`termux-usb`)**:
   - Sambungkan perangkat target ke HP utama via USB OTG.
   - Jalankan perintah izin USB OTG di Termux:
     ```bash
     termux-usb
     ```
     *(Klik **Allow/Izinkan** pada pop-up izin USB yang muncul).*
6. **Jalankan Aplikasi**:
   ```bash
   python main.py
   ```
