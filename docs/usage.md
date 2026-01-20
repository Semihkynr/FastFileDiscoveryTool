# Kullanım Klavuzu

### Kurulum
Ek bir kütüphane kurulumuna gerek yoktur. Sadece Python yüklü olmalıdır.

### Çalıştırma
Temel arama:
`python src/main.py "rapor"`

Regex ile arama (Sadece PDF'ler):
`python src/main.py ".*\.pdf$"`

Belirli bir dizinde arama:
`python src/main.py "config" -p /etc`