# Research Result for gemini-fast
# Araştırma Sonucu
Modern arama araçları I/O darboğazını aşmak için Parallel Directory Traversal kullanır. 
Python `scandir` metodu, `os.listdir`'e göre %2-20 kat daha hızlı sonuç üretir.

## Infographic (Mermaid)
```mermaid
graph LR
    User-->Regex_Engine
    Regex_Engine-->Parallel_Scanner
    Parallel_Scanner-->Threads
    Threads-->Disk_IO
    Disk_IO-->Smart_Ignore
    Smart_Ignore-->Result_UI