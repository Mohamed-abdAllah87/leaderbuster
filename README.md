# LeaderBuster v1.0 🔥
> A High-Performance, Multi-Threaded Directory & File Brute-Forcing Tool Written in Python.

**LeaderBuster** is a lightweight, general-purpose web directory and file fuzzer designed for security researchers and penetration testers. Built entirely from scratch using Python's native `threading` and `queue` architectures, it enables aggressive, multi-threaded path discovery while seamlessly managing complex HTTP redirection mechanics.

---

## ✨ Features
* **Hyper-Threading Engine:** Spawns up to 20+ concurrent threads to defeat network latency without race conditions.
* **Dynamic Extension Generator:** Automatically appends and fuzzes multiple file extensions (`.php`, `.txt`, `.bak`, etc.) for every single wordlist entry.
* **Redirection Control (`allow_redirects=False`):** Strictly catches `301` and `302` responses to mapping hidden infrastructure without falling for Custom 404 traps.
* **Auto-Reporting System:** Automatically compiles all discovered endpoints into a clean, standalone log report (`leaderbuster_report.txt`).
* **Resource Efficient:** Minimal CPU/RAM footprint, utilizing non-blocking memory queues.

---

## 🚀 Installation & Setup

1. **Clone the repository:**
```bash
   git clone [https://github.com/yourusername/LeaderBuster.git](https://github.com/yourusername/LeaderBuster.git)
   cd LeaderBuster


   Activate your Virtual Environment (Recommended):
   source venv/bin/activate

   Install Dependencies:
    pip install requests

    💻 Usage
Run the script directly from your terminal:
python3 leaderbuster.py

Interactive Inputs:
When prompted, provide the following parameters:

Target URL: The base URL of the target (e.g., http://10.10.10.10 or https://example.com).

Wordlist Path: Absolute or relative path to your wordlist (e.g., /usr/share/seclists/Discovery/Web-Content/directory-list-2.3-medium.txt).

Extensions: Comma-separated list of extensions to fuzz (e.g., php,txt,bak). Leave empty to fuzz directories only.

📊 Sample Output
==================================================
      LeaderBuster v1.0 - The Pro Web Fuzzer 🔥
==================================================
[*] Loading and parsing wordlist... Please wait.
[+] Wordlist loaded! Total generated paths to fuzz: 880000
[*] Target Site : [https://example.com](https://example.com)
[*] Extensions  : ['.php', '.txt', '.bak']
[*] Spawning 20 Hyper-Threads...

[*] Hunting started... Hold on to your seat!

[+] [200 OK] -> [https://example.com/dl.php](https://example.com/dl.php)
[!] [302 Redirect] -> [https://example.com/dashboard](https://example.com/dashboard) => Redirects to: [https://example.com/wp-admin/](https://example.com/wp-admin/)
[!] [403 Forbidden] -> [https://example.com/thumb.php](https://example.com/thumb.php) (Directory Exist!)
[-] Fuzzing: /index ...

⚖️ License & Disclaimer
This tool is developed for educational purposes and authorized security testing only. The developer assumes no liability for any misuse or damage caused by this program. Always obtain proper authorization before testing target infrastructures.
