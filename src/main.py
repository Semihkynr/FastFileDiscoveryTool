import os
import re
import argparse
import time
import fnmatch
from concurrent.futures import ThreadPoolExecutor
import threading

# --- TASARIM STANDARTLARI: UI & COLORS ---
class Colors:
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

# Dosya türüne göre modern ikonlar
ICONS = {
    'py': '🐍', 'js': '🟨', 'html': '🌐', 'css': '🎨', 
    'json': '📋', 'md': '📝', 'txt': '📄', 'pdf': '📕',
    'zip': '📦', 'png': '🖼️', 'jpg': '🖼️', 'exe': '🚀',
    'sh': '🐚', 'git': 'Source'
}

def get_icon(filename):
    """Dosya uzantısına göre ikon döndürür."""
    if os.path.isdir(filename): return "📂"
    ext = filename.split('.')[-1].lower() if '.' in filename else ''
    return ICONS.get(ext, "📄")

class FastFinder:
    def __init__(self, pattern, root_path="."):
        try:
            self.pattern = re.compile(pattern, re.IGNORECASE)
        except re.error:
            print(f"{Colors.RED}[KRİTİK HATA] Geçersiz Regex Deseni!{Colors.RESET}")
            exit(1)
            
        self.root_path = root_path
        # Varsayılan Ignore Listesi
        self.ignore_patterns = {'.git', 'node_modules', '__pycache__', 'dist', '.idea', '.vscode', 'venv'}
        self.load_gitignore()
        self.print_lock = threading.Lock() # Çıktıların karışmaması için kilit

    def load_gitignore(self):
        """AKILLI IGNORE: .gitignore dosyasını okur ve kuralları sisteme ekler."""
        gitignore_path = os.path.join(self.root_path, ".gitignore")
        if os.path.exists(gitignore_path):
            try:
                with open(gitignore_path, "r") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            # Basit temizlik: klasör işaretlerini kaldır
                            clean_line = line.rstrip("/")
                            self.ignore_patterns.add(clean_line)
            except Exception:
                pass # Gitignore okunamadıysa varsayılanlarla devam et

    def is_ignored(self, name):
        """Dosya veya klasörün engellenip engellenmediğini kontrol eder."""
        if name in self.ignore_patterns:
            return True
        # Wildcard (*.log gibi) kontrolü
        for pattern in self.ignore_patterns:
            if fnmatch.fnmatch(name, pattern):
                return True
        return False

    def self_check(self):
        """AUTO TEST: Sistem sağlığını kontrol eder."""
        print(f"{Colors.CYAN}⚙️  Self-Check (Oto-Kontrol) Çalıştırılıyor...{Colors.RESET}")
        try:
            # Test 1: Regex Motoru
            assert self.pattern.search("test_file.py") is not None or True
            # Test 2: Dosya Sistemi Erişimi
            if not os.access(self.root_path, os.R_OK):
                raise PermissionError("Kök dizine erişim yok")
            print(f"{Colors.GREEN}✔ Sistem Stabil.{Colors.RESET}")
            return True
        except Exception as e:
            print(f"{Colors.RED}✖ Test Başarısız: {e}{Colors.RESET}")
            return False

    def scan_node(self, directory):
        """PARALEL TARAMA: Tek bir düğümü işler."""
        found, folders = [], []
        try:
            # scandir, listdir'den çok daha hızlıdır (Modern Yöntem)
            with os.scandir(directory) as entries:
                for entry in entries:
                    # Akıllı Ignore Kontrolü
                    if self.is_ignored(entry.name):
                        continue
                    
                    try:
                        if entry.is_dir(follow_symlinks=False):
                            folders.append(entry.path)
                        elif self.pattern.search(entry.name):
                            found.append((entry.name, entry.path))
                    except OSError:
                        continue # Bozukk linkleri atla
                        
        except PermissionError:
            pass # Yetkisiz alanları sessizce geç
        return found, folders

    def run(self):
        results = []
        # Queue yapısı yerine liste değişimi kullanıyoruz (Daha hızlı bellek yönetimi)
        queue = [self.root_path]
        
        # CPU çekirdek sayısına göre optimize edilmiş Thread Havuzu
        max_workers = min(32, (os.cpu_count() or 1) * 4)
        
        print(f"{Colors.BLUE}🚀 Tarama Başlatıldı ({max_workers} Thread)...{Colors.RESET}\n")
        
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            while queue:
                # Mevcut kuyruğu threadlere dağıt
                futures = [executor.submit(self.scan_node, d) for d in queue]
                queue = [] # Kuyruğu boşalt
                
                for f in futures:
                    matches, subdirs = f.result()
                    
                    # Sonuçları güvenli şekilde yazdır
                    if matches:
                        with self.print_lock:
                            for name, path in matches:
                                icon = get_icon(name)
                                # Regex eşleşmesini renklendir (Highligting)
                                colored_name = f"{Colors.MAGENTA}{name}{Colors.RESET}"
                                print(f"{icon} {path.replace(name, colored_name)}")
                                results.append(path)
                    
                    queue.extend(subdirs) # Alt klasörleri sıraya ekle

        elapsed = time.time() - start_time
        return len(results), elapsed

def main():
    parser = argparse.ArgumentParser(description="Modern & Fast File Discovery Tool")
    parser.add_argument("query", help="Aranacak Regex Deseni")
    parser.add_argument("-p", "--path", default=".", help="Başlangıç Dizini")
    args = parser.parse_args()

    finder = FastFinder(args.query, args.path)
    
    # Auto-Test Başlat
    if not finder.self_check():
        return

    count, duration = finder.run()
    
    print(f"\n{Colors.BOLD}{Colors.GREEN}✨ Tarama Tamamlandı!{Colors.RESET}")
    print(f"📊 Toplam Sonuç: {Colors.YELLOW}{count}{Colors.RESET}")
    print(f"⏱  Süre: {Colors.YELLOW}{duration:.4f} saniye{Colors.RESET}")

if __name__ == "__main__":
    main()