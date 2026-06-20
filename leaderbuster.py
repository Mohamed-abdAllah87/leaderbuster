import queue
import requests
import threading
import sys

THREADS = 20
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0"

TARGET = input("[*] Enter Target URL (e.g., http://10.10.10.10) : ").strip().rstrip('/')
WORDLIST_PATH = input("[*] Enter Wordlist Path : ").strip()
EXTENSIONS_INPUT = input("[*] Enter Extensions to check (comma-separated, e.g: php,txt,bak) [Leave empty for none]: ").strip()

EXTENSIONS = []
if EXTENSIONS_INPUT:
    EXTENSIONS = [f".{ext.strip().lstrip('.')}" for ext in EXTENSIONS_INPUT.split(',')]

word_queue = queue.Queue()
results_queue = queue.Queue()

def build_leader_wordlist(wordlist_file):
    try:
        print("[*] Loading and parsing wordlist... Please wait.")
        with open(wordlist_file, "r", encoding="utf-8", errors="ignore") as f:
            raw_words = f.read().splitlines()

        for raw_word in raw_words:
            word = raw_word.strip()
            if not word or word.startswith("#"): 
                continue
            
            if not word.startswith("/"):
                word_queue.put(f"/{word}")
            else:
                word_queue.put(word)
                
            for ext in EXTENSIONS:
                if not word.startswith("/"):
                    word_queue.put(f"/{word}{ext}")
                else:
                    word_queue.put(f"{word}{ext}")

        print(f"[+] Wordlist loaded! Total generated paths to fuzz: {word_queue.qsize()}")
    
    except FileNotFoundError:
        print(f"[-] Error: Wordlist file '{wordlist_file}' not found!")
        sys.exit()

def leader_fuzzer():
    headers = {'User-Agent': USER_AGENT}
    
    while not word_queue.empty():
        try:
            path = word_queue.get(block=False)
            full_url = f"{TARGET}{path}"
            
            response = requests.get(full_url, headers=headers, timeout=5, allow_redirects=False)
            
            if response.status_code == 200:
                hit_text = f"[+] [200 OK] -> {full_url}"
                print(f"\n{hit_text}")
                results_queue.put(hit_text)
                
            elif response.status_code in [301, 302, 307, 308]:
                location = response.headers.get('Location', 'Unknown')
                hit_text = f"[!] [{response.status_code} Redirect] -> {full_url} => Redirects to: {location}"
                print(f"\n{hit_text}")
                results_queue.put(hit_text)
                
            elif response.status_code == 403:
                hit_text = f"[!] [403 Forbidden] -> {full_url} (Directory Exist!)"
                print(f"\n{hit_text}")
                results_queue.put(hit_text)
                
            else:
                print(f"[-] Fuzzing: {path} ...", end="\r")
                
            word_queue.task_done()
            
        except queue.Empty:
            break
        except requests.exceptions.RequestException:
            if 'path' in locals():
                word_queue.task_done()
            continue

if __name__ == "__main__":
    print("\n" + "="*50)
    print("      LeaderBuster v1.0 - The Pro Web Fuzzer 🔥")
    print("="*50)
    
    build_leader_wordlist(WORDLIST_PATH)
    
    print(f"[*] Target Site : {TARGET}")
    print(f"[*] Extensions  : {EXTENSIONS if EXTENSIONS else 'None'}")
    print(f"[*] Spawning {THREADS} Hyper-Threads...\n")
    print("[*] Hunting started... Hold on to your seat!\n")
    
    threads_list = []
    for i in range(THREADS):
        t = threading.Thread(target=leader_fuzzer)
        threads_list.append(t)
        t.start()
        
    for t in threads_list:
        t.join()
        
    print("\n\n" + "="*50)
    print(f"[+] LeaderBuster completed! Found {results_queue.qsize()} valid targets.")
    print("="*50)
    
    if not results_queue.empty():
        report_name = "leaderbuster_report.txt"
        with open(report_name, "w") as report:
            report.write(f"=== LeaderBuster Report for {TARGET} ===\n\n")
            while not results_queue.empty():
                report.write(results_queue.get() + "\n")
        print(f"[+] Comprehensive report compiled and saved to: {report_name} 📄")
    else:
        print("[-] No significant file locations or directories were discovered.")
