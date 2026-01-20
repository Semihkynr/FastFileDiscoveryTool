## 📊 Proje Çalışma Mantığı İnfografiği

Aşağıdaki şema, Fast File Discovery Tool'un (FastFD) paralel mimarisini ve karar mekanizmasını özetlemektedir:

```mermaid
graph TD
    A([🏁 Başlat: Kullanıcı Girdisi]) --> B{Regex Geçerli mi?}
    B -- Hayır --> Z[❌ Hata ve Çıkış]
    B -- Evet --> C[⚙️ ThreadPoolExecutor Oluştur]
    
    C --> D[🧵 Worker Thread 1]
    C --> E[🧵 Worker Thread 2]
    C --> F[🧵 Worker Thread 3]
    
    D & E & F --> G{📂 Dizin Kontrolü}
    
    G -- .git / node_modules --> H[⛔ Akıllı Ignore: Atla]
    G -- Normal Klasör --> I[🔁 Kuyruğa Ekle]
    G -- Dosya --> J{Regex Eşleşiyor mu?}
    
    J -- Evet --> K[✅ Sonuç Listesine Ekle]
    J -- Hayır --> L[⏭️ Devam Et]
    
    K --> M[🎨 Renkli UI Çıktısı]