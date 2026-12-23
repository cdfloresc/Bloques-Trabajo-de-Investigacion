"""
manifest.py
===========
Genera el manifiesto de integridad SHA-256 (manifest.json / manifest.txt) de la carpeta
de evidencias para la entrega final del Examen Integrador SIS233.

Uso:
    python -I manifest.py .
"""

import sys
import os
import json
import hashlib
from datetime import datetime


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    target = os.path.abspath(target)
    entries = []
    skip_files = {
        "manifest.json",
        "manifest.txt",
        "GUIA_QUE_FALTA_Y_FOTOS.md",
        "Examen_SIS233_Estudiante_LaTeX.pdf",
        "B1_matriz_antecedentes.xlsx",
    }
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in sorted(dirs) if d not in (".git", ".venv", "__pycache__")]
        for fn in sorted(files):
            if fn in skip_files or fn.endswith(".zip"):
                continue
            fp = os.path.join(root, fn)
            rel = os.path.relpath(fp, target).replace("\\", "/")
            entries.append({
                "archivo": rel,
                "bytes": os.path.getsize(fp),
                "sha256": sha256_file(fp),
            })

    manifest = {
        "generado_en": datetime.now().isoformat(timespec="seconds"),
        "carpeta": target,
        "total_archivos": len(entries),
        "archivos": entries,
    }
    out_json = os.path.join(target, "manifest.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"[+] Manifiesto generado: {out_json} ({len(entries)} archivos)")


if __name__ == "__main__":
    main()
