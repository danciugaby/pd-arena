"""Extrage listările C++ din index.html, le compilează cu g++ -std=c++17 și verifică ieșirile."""
import html, pathlib, re, subprocess, sys, tempfile

EXPECT = {
    "fib": ["12586269025 12586269025 12586269025"],
    "kadane": ["suma maxima 6 pe pozitiile 0..2"],
    "rucsac": ["Valoare maxima: 16", "Obiecte alese: 2 1", "Varianta O(W) memorie: 16"],
    "drum": ["Cost minim: 7", "(2,2) (1,2) (1,1) (1,0) (0,0)"],
    "lcs": ["CAR"],
    "paranteze": ["Cost minim: 220", "Parantezare: ((A1(A2A3))(A4A5))"],
    "triang": ["Greutate minima: 220", "triunghi (0, 3, 5)", "triunghi (3, 4, 5)"],
}

page = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html").read_text(encoding="utf-8")
codes = dict(re.findall(r'<script type="text/plain" id="code-([a-z]+)">(.*?)</script>', page, re.S))
fail = 0
with tempfile.TemporaryDirectory() as d:
    for name, want in EXPECT.items():
        if name not in codes:
            print(f"LIPSĂ {name}"); fail += 1; continue
        src = pathlib.Path(d, name + ".cpp"); src.write_text(codes[name], encoding="utf-8")
        exe = pathlib.Path(d, name)
        c = subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-O2", str(src), "-o", str(exe)], capture_output=True, text=True)
        if c.returncode:
            print(f"EROARE de compilare {name}\n{c.stderr}"); fail += 1; continue
        out = subprocess.run([str(exe)], capture_output=True, text=True, timeout=20).stdout
        miss = [w for w in want if w not in out]
        print(("OK   " if not miss else "GREȘIT ") + name + (f" (lipsește: {miss})" if miss else "") + ("  [avertismente]" if c.stderr else ""))
        fail += bool(miss)
sys.exit(1 if fail else 0)
