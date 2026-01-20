# Teknik Araştırma: Dosya Tarama Algoritmaları

## Paralel Dizin Gezintisi
Klasik `find` komutu senkron çalışırken, bu projede kullanılan **Parallel Directory Traversal** yöntemi I/O işlemlerini eşzamanlı yürüterek bekleme sürelerini azaltır.

## os.scandir() Performansı
Python 3.5+ ile gelen `os.scandir()`, dizin içeriğini bir iterator olarak döndürür ve dosya türü bilgilerini (is_dir, is_file) sistem çağrısı yapmadan getirir. Bu, performansı geleneksel yöntemlere göre %2-20 kat artırır.

## Akıllı Filtreleme
Gereksiz düğümlerin (node_modules vb.) ağaç yapısından elenmesi, toplam tarama süresini dramatik şekilde düşürür.