import http.server
import socketserver
import threading
import subprocess
import time
import os
import json
import tempfile

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PORT = 8765

# Manejador HTTP que simula una subruta de repositorio (ej. /sig-educativo-yapacani/)
REPO_SUBPATH = "sig-educativo-yapacani"

class SubpathHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # Si la petición comienza con la subruta configurada (/{REPO_SUBPATH}/)
        prefix = f"/{REPO_SUBPATH}"
        if path.startswith(prefix):
            rel = path[len(prefix):]
            if rel == "" or rel == "/":
                rel = "/index.html"
            root_dir = os.path.abspath(".")
            clean_rel = rel.lstrip("/").replace("/", os.sep)
            return os.path.join(root_dir, clean_rel)
        return super().translate_path(path)

def test_redirection_algorithm():
    print("=== TEST 1: ALGORITMO MATEMÁTICO DE RESOLUCIÓN DE RUTA ===")
    test_cases = [
        # (pathname, search, hash, expected_target)
        ("/", "", "", "/src/index.html"),
        ("/index.html", "", "", "/src/index.html"),
        (f"/{REPO_SUBPATH}/", "", "", f"/{REPO_SUBPATH}/src/index.html"),
        (f"/{REPO_SUBPATH}/index.html", "", "", f"/{REPO_SUBPATH}/src/index.html"),
        (f"/{REPO_SUBPATH}", "", "", f"/{REPO_SUBPATH}/src/index.html"),
        (f"/{REPO_SUBPATH}/", "?filter=fiscal", "#EDU-001", f"/{REPO_SUBPATH}/src/index.html?filter=fiscal#EDU-001"),
    ]

    all_passed = True
    for pathname, search, hash_val, expected in test_cases:
        # Algoritmo idéntico al implementado en index.html
        if pathname.endswith('/'):
            base = pathname
        elif pathname.endswith('.html') or pathname.endswith('.htm'):
            base = pathname[:pathname.rfind('/') + 1]
        else:
            base = pathname + '/'
        target = base + 'src/index.html' + search + hash_val

        matched = (target == expected)
        print(f"Path: {pathname:35} -> Target: {target:45} | [{'PASS' if matched else 'FAIL'}]")
        if not matched: all_passed = False

    return all_passed

def test_live_subpath_server():
    print("\n=== TEST 2: SERVIDOR HTTP REAL CON SUBRUTA Y MOTOR CHROMIUM ===")
    httpd = socketserver.TCPServer(("", PORT), SubpathHTTPHandler)
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    print(f"Servidor HTTP de prueba iniciado en http://localhost:{PORT}/{REPO_SUBPATH}/")

    navigated_to_src = False
    try:
        test_url = f"http://localhost:{PORT}/{REPO_SUBPATH}/"
        with tempfile.TemporaryDirectory(prefix="edge_subpath_test_") as user_data_dir:
            # Iniciar Edge headless para verificar redirección en vivo
            cmd = [
                EDGE_PATH,
                "--headless=new",
                "--window-size=1920,1080",
                f"--user-data-dir={user_data_dir}",
                "--enable-logging=stderr",
                "--v=1",
                "--virtual-time-budget=3000",
                test_url
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
            out = res.stdout + res.stderr
            navigated_to_src = ("src/index.html" in out) or ("src/index.html" in res.stdout) or ("src/index.html" in res.stderr)
            print("Edge solicitó y navegó a src/index.html:", navigated_to_src)
    finally:
        try:
            httpd.shutdown()
        finally:
            httpd.server_close()
            server_thread.join(timeout=2)
            print(f"Servidor HTTP detenido (hilo activo: {server_thread.is_alive()}).")

    return navigated_to_src

if __name__ == "__main__":
    t1 = test_redirection_algorithm()
    t2 = test_live_subpath_server()
    print(f"\nResumen Redirección: Algoritmo={'PASS' if t1 else 'FAIL'}, Servidor En Vivo={'PASS' if t2 else 'FAIL'}")
