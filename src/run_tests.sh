#!/bin/bash
# Auto Test Mechanism
echo "Uygulama doğrulanıyor..."
python3 main.py "test" -p . > /dev/null
if [ $? -eq 0 ]; then
    echo "Self-Check BAŞARILI."
else
    echo "HATA: Uygulama başlatılamadı."
fi