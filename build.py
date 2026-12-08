#!/usr/bin/env python3
"""Wbudowuje strona.html w worker.js (stała HTML). Uruchom po każdej zmianie strony."""
import json, pathlib
d = pathlib.Path(__file__).parent
html = (d / "strona.html").read_text().replace("<script>", "<script>window.MSZ_SAME=1;", 1)
w = (d / "worker.js").read_text()
i = w.index("const HTML = "); j = w.index(";\nconst J = ")
w = w[:i] + "const HTML = " + json.dumps(html, ensure_ascii=False).replace("</", "<\\/") + w[j:]
(d / "worker.js").write_text(w)
print("worker.js zaktualizowany")
