# 🚀 Fast File Discovery Tool (FastFD)

**Fast File Discovery Tool**, Unix mimarisine dayalı, modern ve yüksek performanslı bir dosya arama aracıdır. Python'un çoklu iş parçacığı (multi-threading) yeteneklerini kullanarak dosya sistemini paralel bir şekilde tarar ve klasik `find` komutuna göre yüksek hız avantajı sağlar.

[![Python Version](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![Category](https://img.shields.io/badge/Category-OSOP-green.svg)](https://qline.tech/osop/)
[![Project-Status](https://img.shields.io/badge/Status-Completed-success.svg)]()

---

## 📖 Proje Özeti
Bu proje, **QLine OSOP (Okul Sonu Otomasyon Programı)** ve **İleri Sızma** dersi final ödevi kapsamında geliştirilmiştir. Milyonlarca dosya içeren dizinlerde, siber güvenlik araştırmacıları ve sistem yöneticileri için hızlı bir keşif (discovery) aracı olarak tasarlanmıştır.

### Anahtar Özellikler:
* **Parallel Directory Traversal:** `ThreadPoolExecutor` ile CPU çekirdeklerini tam kapasite kullanarak eşzamanlı tarama yapar.
* **Gelişmiş Regex Desteği:** Dosya isimlerinde karmaşık düzenli ifadeler (Regular Expressions) ile hassas arama imkanı sunar.
* **Akıllı Filtreleme (Smart Ignore):** `node_modules`, `.git`, `__pycache__` gibi sistem yükü yaratan ve arama sonuçlarını kirleten klasörleri otomatik olarak atlar.
* **Auto-Test (Self-Check):** Uygulama her çalıştığında sistem yetkilerini ve bağımlılıklarını kontrol eden dahili öz-denetim mekanizmasına sahiptir.
* **Vibrant CLI UI:** ANSI renk kodları kullanılarak tasarlanmış, okunabilirliği yüksek kullanıcı arayüzü.

---

## 🛠️ Teknik Mimari

Proje, dosya sistemini bir **Ağaç (Tree)** yapısı olarak ele alır. I/O bloklanmalarını önlemek için her bir alt dizin taraması ayrı bir "worker thread" tarafından yönetilir.



---

## 📂 Klasör Yapısı (QLine Standard)

```text
├── researchs/      # AI (Gemini) destekli teknik araştırmalar ve promptlar
├── specs/          # Teknik gereksinimler, standartlar ve proje analizleri
├── src/            # Uygulama kaynak kodları ve otomasyon scriptleri
├── docs/           # Modern HTML sunumu ve kullanım dokümantasyonu
├── project_info.json # Projenin standartlaştırılmış meta verileri
└── README.md       # Ana dökümantasyon (Bu dosya)

## Kurulum 

git clone [https://github.com/semkaynar/FastFileDiscoveryTool.git](https://github.com/semkaynar/FastFileDiscoveryTool.git)
cd FastFileDiscoveryTool

# 1. Mevcut dizinde 'config' kelimesini içeren dosyaları ara:
python3 src/main.py "config"

# 2. Belirli bir dizinde sadece PDF dosyalarını regex ile ara:
python3 src/main.py ".*\.pdf$" -p "/home/user/documents"

# 3. Otomatik test (Self-Check) scriptini çalıştır:
bash src/run_tests.sh