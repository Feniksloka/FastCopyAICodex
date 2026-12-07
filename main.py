import os
import re
import ast
import json
from datetime import datetime
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

CONFIG_FILE = os.path.expanduser("~/.ai_bridge_projects.json")
CHANGES_LOG_FILE = "AI_CHANGES_LOG.md"
IGNORE_FILES = {'apply.py', 'copy_code.py', 'ai_bridge_app.py', CHANGES_LOG_FILE}
IGNORE_DIRS = {'.git', '.venv', 'venv', '__pycache__', '.idea', '.vscode', '.vs', 'bin', 'obj', 'node_modules', 'dist', 'build', 'lib'}
CODE_EXTS = ('.py', '.cs', '.cshtml', '.razor', '.xaml', '.csproj', '.xml', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx', '.html', '.css', '.scss', '.json', '.sql', '.md')
MAX_FILE_SIZE = 350_000  # Не читаем огромные минифицированные бандлы

AI_CHEATSHEET = """===================================================================
🤖 ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ (СКОПИРУЙ И ВСТАВЬ В AI STUDIO)
===================================================================
Начиная с этого момента, НЕ пиши файлы целиком (если не прошу).
ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок SEARCH/REPLACE в тройные кавычки (```код```), чтобы Markdown не ломал разметку!

(новые строчки кода)
=======
(новые строчки кода)
>>>>>>> REPLACE
```
СПОСОБ Б (Умная замена целого класса / функции):
=======
• Создать новый файл: оставь блок между SEARCH и ======= пустым.
• Удалить код: оставь блок между ======= и REPLACE пустым.

СПОСОБ Б (Умная замена целого класса / функции):

=======
СПОСОБ Б (Умная замена целого класса / функции):
Просто напиши обновленный класс (class Name...) или функцию (def name...) целиком в блоке кода — программа сама найдет нужный файл проекта и заменит этот класс!
===================================================================
Мое задание: """

BROWSER_JS_SCRIPT = """// ==UserScript==
// @name         AI Studio -> AutoReplacer Bridge
// @namespace    http://tampermonkey.net/
// @version      1.2
// @description  Автоматически отправляет блоки SEARCH/REPLACE из Google AI Studio напрямую в программу AI Bridge
// @match        https://aistudio.google.com/*
// @grant        none
// ==/UserScript==

(function() {
    'use strict';
    let lastSentHash = "";
    let idleTimer = null;

    function showToast(msg, color = "#0e639c") {
        let t = document.createElement("div");
        t.textContent = msg;
        t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);transition:opacity 0.3s;`;
        document.body.appendChild(t);
        setTimeout(() => t.remove(), 3500);
    }

    function pushToApp(force = false) {
        const turns = Array.from(document.querySelectorAll("ms-chat-turn"));
        if (!turns.length) return;
        const sLineRx = /^[ \\t]*<{5,12}[ \\t]*SEARCH[ \\t]*$/gm;
        const rLineRx = /^[ \\t]*>{5,12}[ \\t]*REPLACE[ \\t]*$/gm;
        let fullText = "";
        for (let i = turns.length - 1; i >= 0; i--) {
            const txt = (turns[i].innerText || "").replace(/\\r\\n/g, "\\n");
            if (/^[ \\t]*<{5,12}[ \\t]*SEARCH[ \\t]*$/m.test(txt)) {
                fullText = txt;
                break;
            }
        }
        if (!fullText) {
            if (force) showToast("⚠️ В ответах не найдено блоков SEARCH/REPLACE", "#a86e20");
            return;
        }
        const sMatches = [...fullText.matchAll(sLineRx)];
        const rMatches = [...fullText.matchAll(rLineRx)];
        if (rMatches.length === 0) {
            if (force) showToast("⏳ ИИ ещё печатает первый блок...", "#a86e20");
            return;
        }
        const lastS = sMatches[sMatches.length - 1].index;
        const lastR = rMatches[rMatches.length - 1].index;
        if (!force && (rMatches.length < sMatches.length || lastR < lastS)) return;
        if (!force && fullText === lastSentHash) return;
        lastSentHash = fullText;

        const payload = force ? (fullText + `\\n<!-- push_${Date.now()} -->`) : fullText;
        const ta = document.createElement("textarea");
        ta.value = payload;
        ta.style.position = "fixed";
        ta.style.left = "-9999px";
        document.body.appendChild(ta);
        ta.focus();
        ta.select();
        const ok = document.execCommand("copy");
        ta.remove();
        if (ok) {
            showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
        } else if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(payload).then(() => {
                showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
            });
        }
    }

    // Добавляем удобную кнопку в правый нижний угол AI Studio
    const oldBtn = document.getElementById("ai-bridge-push-btn");
    if (oldBtn) oldBtn.remove();
    const btn = document.createElement("button");
    btn.id = "ai-bridge-push-btn";
    btn.textContent = "⚡ Отправить в AI Bridge";
    btn.style = "position:fixed;bottom:18px;right:20px;background:#0e639c;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
    btn.onclick = () => pushToApp(true);
    document.body.appendChild(btn);

    const observer = new MutationObserver(() => {
        clearTimeout(idleTimer);
        idleTimer = setTimeout(() => pushToApp(false), 1200);
    });
    observer.observe(document.body, { childList: true, subtree: true, characterData: true });
    showToast("🟢 Мост с AI Bridge активирован!");
})();"""

BROWSER_JS_GUIDE = f"""===========================================================================
🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ АВТО-ОТПРАВКУ ИЗ БРАУЗЕРА В ПРОГРАММУ
===========================================================================
✅ САМ JS-СКРИПТ УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)

Этот скрипт соединяет вкладку Google AI Studio с вашей программой напрямую
через локальный порт http://127.0.0.1:17321/apply.
Как только ИИ допишет ответ с блоками SEARCH/REPLACE — браузер САМ через
1 секунду перешлет код в программу, и файлы обновятся вообще без нажатия Copy!

Также в правом нижнем углу сайта AI Studio появится синяя кнопка:
[⚡ Отправить в AI Bridge] — на случай, если захотите отправить ответ вручную.

---------------------------------------------------------------------------
ВАРИАНТ 1 (ЛУЧШИЙ — НАСТРОИТЬ ОДИН РАЗ НАВСЕГДА ЧЕРЕЗ TAMPERMONKEY):
---------------------------------------------------------------------------
1. Установите в браузер (Chrome / Edge / Яндекс / Opera) бесплатное расширение
   «Tampermonkey» из магазина расширений.
2. Нажмите на иконку Tampermonkey в браузере -> «Создать новый скрипт...».
3. Удалите всё, что там написано (`Ctrl + A` -> `Delete`).
4. Нажмите `Ctrl + V` (скрипт уже в вашем буфере обмена!).
5. Нажмите `Ctrl + S` (Сохранить) и обновите вкладку Google AI Studio (`F5`).
   Готово! Теперь мост включается сам при каждом открытии AI Studio.

---------------------------------------------------------------------------
ВАРИАНТ 2 (БЫСТРЫЙ — БЕЗ РАСШИРЕНИЙ ЧЕРЕЗ КОНСОЛЬ F12):
---------------------------------------------------------------------------
1. На открытой вкладке Google AI Studio нажмите клавишу `F12` (откроется панель
   разработчика) и перейдите на вкладку «Console» (Консоль).
2. (Если вставляете впервые и браузер просит подтвердить вставку — напишите в
   консоли `allow pasting` или `разрешить вставку` и нажмите Enter).
3. Нажмите `Ctrl + V` и `Enter`.
   В углу экрана появится зеленая надпись «🟢 Мост с AI Bridge активирован!».

===========================================================================
👇 ТЕКСТ САМОГО СКРИПТА (УЖЕ В БУФЕРЕ ОБМЕНА):
===========================================================================

{BROWSER_JS_SCRIPT}
"""

def find_indent_block_end(lines: list[str], start_idx: int) -> int:
    base_indent = len(lines[start_idx]) - len(lines[start_idx].lstrip())
    last_valid = start_idx
    for i in range(start_idx + 1, len(lines)):
        if not lines[i].strip():
            continue
        if (len(lines[i]) - len(lines[i].lstrip())) <= base_indent:
            break
        last_valid = i
    return last_valid + 1


def find_brace_block_end(lines: list[str], start_idx: int) -> int:
    depth = 0
    found_open = False
    for i in range(start_idx, len(lines)):
        code_part = lines[i].split('//')[0]
        for ch in code_part:
            if ch == '{':
                depth += 1
                found_open = True
            elif ch == '}':
                depth -= 1
                if found_open and depth == 0:
                    return i + 1
    return min(start_idx + 1, len(lines))


def parse_code_structure(code_str: str, ext: str):
    """Парсит классы и методы (Python, C#, C++, Java, JS/TS)."""
    items = []
    if ext == '.py':
        try:
            tree = ast.parse(code_str)
            for node in tree.body:
                if isinstance(node, ast.ClassDef):
                    end_ln = getattr(node, 'end_lineno', node.lineno + 5)
                    cls_item = {'name': f"📦 {node.name}", 'raw_name': node.name, 'kind': 'class', 'start': node.lineno, 'end': end_ln, 'children': []}
                    for sub in node.body:
                        if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            sub_end = getattr(sub, 'end_lineno', sub.lineno + 3)
                            cls_item['children'].append({'name': f"🔧 {sub.name}()", 'raw_name': sub.name, 'kind': 'func', 'start': sub.lineno, 'end': sub_end})
                    items.append(cls_item)
                elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    end_ln = getattr(node, 'end_lineno', node.lineno + 5)
                    items.append({'name': f"🔧 {node.name}()", 'raw_name': node.name, 'kind': 'func', 'start': node.lineno, 'end': end_ln, 'children': []})
            return items
        except Exception:
            pass

    lines = code_str.split('\n')
    cls_rx = re.compile(r'^\s*(?:(?:public|private|protected|internal|static|sealed|abstract|partial|export|default)\s+)*(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)')
    fn_rx = re.compile(r'^\s*(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new)\s+)+(?:[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\s]*\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(')

    for idx, line in enumerate(lines, 1):
        m_cls = cls_rx.match(line)
        if m_cls:
            end_ln = find_brace_block_end(lines, idx - 1) if ext != '.py' else find_indent_block_end(lines, idx - 1)
            cls_item = {'name': f"📦 {m_cls.group(1)}", 'raw_name': m_cls.group(1), 'kind': 'class', 'start': idx, 'end': end_ln, 'children': []}
            if ext != '.py':
                for m_idx in range(idx + 1, min(end_ln, len(lines) + 1)):
                    m_fn = fn_rx.match(lines[m_idx - 1])
                    if m_fn and m_fn.group(1) not in ('if', 'for', 'foreach', 'while', 'switch', 'catch', 'using', 'lock'):
                        cls_item['children'].append({'name': f"🔧 {m_fn.group(1)}()", 'raw_name': m_fn.group(1), 'kind': 'func', 'start': m_idx, 'end': find_brace_block_end(lines, m_idx - 1)})
            items.append(cls_item)
    return items


def make_flexible_regex(s: str):
    lines = [line.strip() for line in s.strip().split('\n') if line.strip() != '']
    return r'[ \t]*\n(?:[ \t]*\n)*[ \t]*'.join(re.escape(line) for line in lines) if lines else ''


def extract_code_blocks_from_text(raw_text: str) -> list[str]:
    fenced = re.findall(r'```[a-zA-Z0-9_+#-]*\n(.*?)```', raw_text, re.DOTALL)
    return [b.strip('\n') for b in fenced if b.strip()] if fenced else ([raw_text.strip('\n')] if raw_text.strip() else [])


def extract_definitions_from_snippet(snippet: str) -> list[dict]:
    defs, lines = [], snippet.split('\n')
    try:
        tree = ast.parse(snippet)
        for node in tree.body:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                has_dec = bool(getattr(node, 'decorator_list', []))
                start_ln = node.decorator_list[0].lineno if has_dec else node.lineno
                end_ln = getattr(node, 'end_lineno', len(lines))
                defs.append({'kind': 'class' if isinstance(node, ast.ClassDef) else 'func', 'name': node.name, 'has_decorators': has_dec, 'code': '\n'.join(lines[start_ln - 1:end_ln])})
        if defs:
            return defs
    except Exception:
        pass

    i = 0
    while i < len(lines):
        m = re.match(r'^\s*(?:(?:public|private|protected|internal|static|sealed|abstract|partial|export|default)\s+)*(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)', lines[i])
        if m:
            start_i = i
            while start_i > 0 and lines[start_i - 1].strip().startswith(('[', '@')):
                start_i -= 1
            end_ln = find_brace_block_end(lines, i)
            defs.append({'kind': 'class', 'name': m.group(1), 'has_decorators': start_i < i, 'code': '\n'.join(lines[start_i:end_ln])})
            i = max(end_ln, i + 1)
            continue
        i += 1
    return defs


def reindent_code(code_block: str, target_indent: str) -> str:
    raw = code_block.split('\n')
    non_empty = [l for l in raw if l.strip()]
    if not non_empty:
        return code_block
    min_ind = min(len(l) - len(l.lstrip()) for l in non_empty)
    return '\n'.join((target_indent + l[min_ind:]) if l.strip() else "" for l in raw)


class AIBridgeApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("⚡ AI Studio Bridge — Visual Studio Edition")
        self.geometry("1460x860")
        self.configure(bg="#1e1e1e")

        self.projects = []
        self.active_project = None
        self.files_cache = {}       # Кэш файлов проекта для мгновенного поиска
        self.struct_cache = {}      # Кэш классов проекта
        self.modified_methods = {}
        self.modified_files = set()
        self.last_backups = {}
        self.file_diffs = {}

        self.auto_apply_var = tk.BooleanVar(value=True)
        self.search_var = tk.StringVar()
        self.search_case_var = tk.BooleanVar(value=False)
        self.search_whole_var = tk.BooleanVar(value=False)
        self.smart_search_var = tk.BooleanVar(value=True)
        self._search_after_id = None
        self._last_seen_clipboard = ""
        self.current_file = None
        self.current_line = 1
        self.nav_history = []
        self.sticky_target_line = None
        self._code_start_ed_line = 1
        self._saved_layout = {}
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()
        self._processed_signatures = set()

        self._setup_styles()
        self._build_ui()
        self._load_config()

        # Автосохранение галочек при любом переключении
        for var in (self.auto_apply_var, self.search_case_var, self.search_whole_var, self.smart_search_var):
            var.trace_add("write", lambda *_: self._save_config())

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self._last_seen_clipboard = self.get_clipboard()
        self._start_browser_bridge_server()
        self.after(500, self._watch_clipboard)

    def get_clipboard(self) -> str:
        try:
            return self.clipboard_get()
        except Exception:
            return ""

    def set_clipboard(self, text: str):
        self._last_seen_clipboard = text
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update()

    def _start_browser_bridge_server(self):
        """Локальный HTTP-мост (127.0.0.1:17321): принимает код напрямую из браузера без буфера обмена!"""
        app_ref = self

        class BridgeHandler(BaseHTTPRequestHandler):
            def _send_cors(self, code=200):
                self.send_response(code)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
                self.send_header("Access-Control-Allow-Headers", "Content-Type")
                self.end_headers()

            def do_OPTIONS(self):
                self._send_cors(200)

            def do_POST(self):
                if self.path == "/apply":
                    length = int(self.headers.get("Content-Length", 0))
                    body = self.rfile.read(length).decode("utf-8", errors="replace")
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    if body.strip():
                        app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
                else:
                    self._send_cors(404)

            def log_message(self, format, *args):
                pass

        def run_srv():
            try:
                srv = HTTPServer(("127.0.0.1", 17321), BridgeHandler)
                srv.serve_forever()
            except Exception:
                pass

        threading.Thread(target=run_srv, daemon=True).start()

    def _apply_from_browser_push(self, text: str):
        if not self.auto_apply_var.get():
            return
        self.set_clipboard(text)
        self.apply_from_clipboard()
        if self.modified_files:
            self.bell()
            self.status_var.set("🌐 [НАПРЯМУЮ ИЗ БРАУЗЕРА] " + self.status_var.get())

    def _get_blocks_signature(self, text: str) -> str:
        """Возвращает уникальный отпечаток блоков SEARCH/REPLACE, игнорируя мусор вокруг них."""
        norm = text.replace('\r\n', '\n')
        rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
        pairs = [(m.group(1).strip(), m.group(2).strip()) for m in rx.finditer(norm)]
        if not pairs:
            return ""
        return json.dumps(pairs, ensure_ascii=False)

    def _read_project_files_quick(self, proj_path: str) -> dict:
        res = {}
        if not proj_path or not os.path.isdir(proj_path):
            return res
        for root, dirs, files in os.walk(proj_path):
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
            for file in files:
                if file in IGNORE_FILES or not file.endswith(CODE_EXTS):
                    continue
                abs_p = os.path.join(root, file)
                try:
                    if os.path.getsize(abs_p) > MAX_FILE_SIZE:
                        continue
                    rel_p = os.path.relpath(abs_p, proj_path).replace('\\', '/')
                    with open(abs_p, 'r', encoding='utf-8') as f:
                        res[rel_p] = f.read().replace('\r\n', '\n')
                except Exception:
                    pass
        return res

    def _auto_select_matching_project(self, blocks: list) -> str | None:
        """Если открыта не та вкладка проекта — автоматически находит нужный проект среди вкладок и переключается на него!"""
        if len(self.projects) <= 1 or not blocks:
            return None

        def score_project(proj_path: str, p_files: dict) -> int:
            score = 0
            p_name = os.path.basename(proj_path.rstrip("/\\")).casefold()
            for hint_file, search_body, replace_body in blocks:
                s_c, r_c = search_body.strip(), replace_body.strip()
                h_c = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('/').casefold() if hint_file else ""
                if s_c and any(s_c in content or re.search(make_flexible_regex(s_c), content) for content in p_files.values()):
                    score += 20
                    continue
                if h_c and any(k.casefold() == h_c or k.casefold().endswith("/" + h_c) for k in p_files):
                    score += 10
                    continue
                if r_c and any(r_c in content for content in p_files.values()):
                    score += 5
                    continue
                if p_name and (p_name in h_c or f"namespace {p_name}" in r_c.casefold()):
                    score += 8
            return score

        active_score = score_project(self.active_project, self.files_cache)
        # Если все блоки идеально нашлись в текущем проекте — никуда не переключаемся
        if active_score >= 20 * len(blocks):
            return None

        best_proj = self.active_project
        best_score = active_score
        for proj_path in self.projects:
            if proj_path == self.active_project:
                continue
            p_files = self._read_project_files_quick(proj_path)
            sc = score_project(proj_path, p_files)
            if sc > best_score:
                best_score = sc
                best_proj = proj_path

        if best_proj != self.active_project and best_score > active_score:
            self.switch_project(best_proj)
            return os.path.basename(best_proj.rstrip("/\\"))
        return None

    def _watch_clipboard(self):
        if self.auto_apply_var.get():
            clip = self.get_clipboard()
            if clip and clip != self._last_seen_clipboard:
                self._last_seen_clipboard = clip
                norm = clip.replace('\r\n', '\n')
                if "ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ" not in norm:
                    sig = self._get_blocks_signature(norm)
                    # Применяем ТОЛЬКО если такой набор блоков ещё не применялся!
                    if sig and sig not in self._processed_signatures:
                        self._processed_signatures.add(sig)
                        self.apply_from_clipboard(is_auto=True)
                        if self.modified_files:
                            self.bell()
                            self.status_var.set("🟢 [АВТО-ПРИМЕНЕНИЕ] " + self.status_var.get())
        self.after(500, self._watch_clipboard)

    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview", background="#1f1f22", foreground="#dcdcdc", fieldbackground="#1f1f22", rowheight=24, borderwidth=0, font=("Segoe UI", 9))
        style.map("Treeview", background=[("selected", "#264f78")], foreground=[("selected", "#ffffff")])
        style.configure("Search.Treeview", background="#252526", foreground="#e0e0e0", fieldbackground="#252526", rowheight=28, borderwidth=0, font=("Consolas", 9))
        style.map("Search.Treeview", background=[("selected", "#094771")], foreground=[("selected", "#ffffff")])

    def _build_ui(self):
        # 1. ВКЛАДКИ ПРОЕКТОВ (СВЕРХУ КАК В FORK)
        top_frame = tk.Frame(self, bg="#181818", height=40)
        top_frame.pack(side=tk.TOP, fill=tk.X)
        self.tabs_container = tk.Frame(top_frame, bg="#181818")
        self.tabs_container.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=4)
        tk.Button(top_frame, text="➕ Открыть проект", bg="#2d2d2d", fg="#ffffff", activebackground="#3e3e42", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=12, pady=4, command=self.add_project_dialog, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)

        # 2. ПАНЕЛЬ КНОПОК
        toolbar = tk.Frame(self, bg="#252526", pady=7, padx=10)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}

        tk.Button(toolbar, text="⚡ ПРИМЕНИТЬ ИЗ БУФЕРА", bg="#0e639c", fg="white", activebackground="#1177bb", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 6))
        tk.Checkbutton(toolbar, text="🟢 Авто-применение", variable=self.auto_apply_var, bg="#252526", fg="#4ec9b0", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(2, 8))
        tk.Button(toolbar, text="📄 Копировать файл/класс", bg="#68217a", fg="white", activebackground="#823099", command=self.copy_selected_item, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="📋 Весь проект + Шпаргалка", bg="#2ea043", fg="white", activebackground="#3fb950", command=self.copy_project_with_prompt, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)

        # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
        main_paned = tk.PanedWindow(self, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.main_paned = main_paned
        main_paned.pack(fill=tk.BOTH, expand=True)
        main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))

        # --- КОЛОНКА 1 (СЛЕВА): ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ VISUAL STUDIO ---
        left_frame = tk.Frame(main_paned, bg="#1f1f22")
        main_paned.add(left_frame, minsize=250, width=310)

        tk.Label(left_frame, text="Обозреватель решений", bg="#2d2d30", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)

        tree_scroll = ttk.Scrollbar(left_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree = ttk.Treeview(left_frame, yscrollcommand=tree_scroll.set, show="tree")
        self.tree.pack(fill=tk.BOTH, expand=True)
        tree_scroll.config(command=self.tree.yview)

        self.tree.tag_configure("root_sln", foreground="#ffffff", font=("Segoe UI", 9, "bold"))
        self.tree.tag_configure("folder", foreground="#dcb67a", font=("Segoe UI", 9))
        self.tree.tag_configure("file_cs", foreground="#86c691", font=("Segoe UI", 9))
        self.tree.tag_configure("file_other", foreground="#dcdcdc", font=("Segoe UI", 9))
        self.tree.tag_configure("file_mod", foreground="#4ec9b0", font=("Segoe UI", 9, "bold"))
        self.tree.tag_configure("class_node", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
        self.tree.tag_configure("method", foreground="#dcdcaa", font=("Consolas", 9))
        self.tree.tag_configure("method_mod", foreground="#ffb86c", background="#3b2e1e", font=("Consolas", 9, "bold"))

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        self.tree.bind("<Button-3>", self.on_tree_right_click)

        self.tree_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        self.tree_menu.add_command(label="📄 Копировать весь файл (Путь + Код)", command=lambda: self.copy_selected_item(force_whole_file=True))
        self.tree_menu.add_command(label="📦 Копировать выбранный класс / метод", command=lambda: self.copy_selected_item(force_whole_file=False))
        self.tree_menu.add_separator()
        self.tree_menu.add_command(label="📋 Копировать файл + Шпаргалку ИИ", command=self.copy_selected_file_with_cheatsheet)

        # --- КОЛОНКА 2 (ЦЕНТР): РЕДАКТОР КОДА С ПОДСВЕТКОЙ VS + НИЖНИЙ ЛОГ ---
        center_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.center_paned = center_paned
        main_paned.add(center_paned, minsize=450, width=780)
        center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))

        editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
        center_paned.add(editor_frame, minsize=260, height=520)

        ed_top = tk.Frame(editor_frame, bg="#252526")
        ed_top.pack(side=tk.TOP, fill=tk.X)
        tk.Button(ed_top, text="◀ Назад", bg="#333337", fg="#dcdcdc", activebackground="#45454a", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.navigate_back, cursor="hand2").pack(side=tk.LEFT, padx=(6, 2), pady=4)
        tk.Button(ed_top, text="➡️ К реализации (F12)", bg="#0e639c", fg="#ffffff", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.goto_definition_at_cursor, cursor="hand2").pack(side=tk.LEFT, padx=(2, 6), pady=4)
        self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 9, "bold"), padx=6, pady=6)
        self.view_mode_lbl.pack(side=tk.LEFT)
        tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)

        # Одна прилипающая строка сверху (Sticky Line как в PyCharm: цикл -> метод -> класс)
        self.sticky_var = tk.StringVar(value="")
        self.sticky_btn = tk.Button(
            editor_frame, textvariable=self.sticky_var,
            bg="#26262a", fg="#dcdcaa", activebackground="#33333a", activeforeground="#ffffff",
            relief=tk.FLAT, anchor="w", font=("Consolas", 9, "bold"),
            padx=12, pady=3, cursor="hand2", command=self.on_sticky_click
        )
        self.sticky_btn.pack(side=tk.TOP, fill=tk.X)
        tk.Frame(editor_frame, bg="#38383d", height=1).pack(side=tk.TOP, fill=tk.X)

        ed_scroll_y = ttk.Scrollbar(editor_frame)
        ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.ed_scroll_y = ed_scroll_y
        ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
        ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=self._on_editor_yscroll, xscrollcommand=ed_scroll_x.set, wrap=tk.NONE)
        self.editor.pack(fill=tk.BOTH, expand=True)
        ed_scroll_y.config(command=self.editor.yview)
        ed_scroll_x.config(command=self.editor.xview)

        self.editor.bind("<Control-Button-1>", self.on_editor_ctrl_click)
        self.editor.bind("<Double-Button-1>", self.on_editor_double_click)
        self.editor.bind("<Control-KeyPress>", self.on_editor_ctrl_key)
        self.editor.bind("<F12>", self.on_editor_f12)
        self.editor.bind("<Button-3>", self.on_editor_right_click)
        self.bind("<Alt-Left>", lambda e: self.navigate_back())

        self.editor_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        self.editor_menu.add_command(label="➡️ Перейти к реализации (Ctrl+Клик / F12)", command=self.goto_definition_at_cursor)
        self.editor_menu.add_command(label="◀ Назад (Alt+←)", command=self.navigate_back)
        self.editor_menu.add_separator()
        self.editor_menu.add_command(label="📋 Копировать выделенное (чистый код)", command=self.copy_editor_selection)

        # ВАЖНО: порядок tag_configure в Tkinter определяет приоритет подсветки (снизу = самый высокий приоритет!)
        self.editor.tag_configure("highlight_line", background="#264f78")
        self.editor.tag_configure("diff_add", background="#1e3a29", foreground="#7ee787")
        self.editor.tag_configure("diff_del", background="#442326", foreground="#ffa198")
        self.editor.tag_configure("header", foreground="#569cd6", font=("Consolas", 11, "bold"))
        self.editor.tag_configure("syn_linenum", foreground="#858585")
        self.editor.tag_configure("syn_type", foreground="#4ec9b0")     # Бирюзовые классы (News, Controller)
        self.editor.tag_configure("syn_struct", foreground="#86c691")   # Салатовые структуры (DateTime, IPAddress)
        self.editor.tag_configure("syn_method", foreground="#dcdcaa")   # Желтые методы (Index(), ToString())
        self.editor.tag_configure("syn_attr", foreground="#9cdcfe")     # Голубые атрибуты [Area] / @router
        self.editor.tag_configure("syn_kw", foreground="#569cd6")       # Синие ключевые слова (using, public, class)
        self.editor.tag_configure("syn_ctrl", foreground="#d8a0df")     # Фиолетовые (if, return, await, foreach)
        self.editor.tag_configure("syn_str", foreground="#d69d85")      # Оранжевые строки "..."
        self.editor.tag_configure("syn_comment", foreground="#57a64a")  # Зеленые комментарии // и #
        self.editor.tag_configure("search_hit", background="#7a5b14", foreground="#ffffff")

        # Нижняя панель логов
        log_frame = tk.Frame(center_paned, bg="#181818")
        center_paned.add(log_frame, minsize=130, height=210)

        log_top = tk.Frame(log_frame, bg="#2d2d2d")
        log_top.pack(side=tk.TOP, fill=tk.X)
        tk.Label(log_top, text="📊 ЛОГ ИЗМЕНЕНИЙ (Что изменилось / Причины ошибок) -> пишется в AI_CHANGES_LOG.md", bg="#2d2d2d", fg="#e0e0e0", font=("Segoe UI", 9, "bold"), padx=10, pady=4).pack(side=tk.LEFT)
        tk.Button(log_top, text="🧹 Очистить", bg="#3a3d41", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=2, command=self.clear_log, cursor="hand2").pack(side=tk.RIGHT, padx=6, pady=2)

        log_scroll = ttk.Scrollbar(log_frame)
        log_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_box = tk.Text(log_frame, bg="#181818", fg="#cccccc", font=("Consolas", 9), relief=tk.FLAT, padx=10, pady=6, yscrollcommand=log_scroll.set, wrap=tk.WORD)
        self.log_box.pack(fill=tk.BOTH, expand=True)
        log_scroll.config(command=self.log_box.yview)

        self.log_box.tag_configure("log_head", foreground="#569cd6", font=("Consolas", 9, "bold"))
        self.log_box.tag_configure("log_ok", foreground="#4ec9b0")
        self.log_box.tag_configure("log_info", foreground="#9cdcfe")
        self.log_box.tag_configure("log_err", foreground="#f48771", font=("Consolas", 9, "bold"))
        self.log_box.tag_configure("log_reason", foreground="#dcdcaa")

        # --- КОЛОНКА 3 (СПРАВА): ПОИСК ПО КЛАССАМ (ВЫВОДЯТСЯ ТОЛЬКО КЛАССЫ СО СЛОВОМ) ---
        right_frame = tk.Frame(main_paned, bg="#252526")
        main_paned.add(right_frame, minsize=260, width=340)

        tk.Label(right_frame, text="🔍 ПОИСК ПО КЛАССАМ", bg="#2d2d30", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)

        s_box = tk.Frame(right_frame, bg="#252526", padx=8, pady=8)
        s_box.pack(side=tk.TOP, fill=tk.X)

        self.search_entry = tk.Entry(s_box, textvariable=self.search_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Segoe UI", 10))
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 4))
        self.search_var.trace_add("write", lambda *_: self.schedule_class_search())

        tk.Button(s_box, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=lambda: self.search_var.set(""), cursor="hand2").pack(side=tk.RIGHT)

        # Панель опций поиска: Регистр / Слово целиком / Умный поиск (2x клик)
        opt_frame = tk.Frame(right_frame, bg="#252526", padx=6, pady=2)
        opt_frame.pack(side=tk.TOP, fill=tk.X)
        cb_st = {"bg": "#252526", "selectcolor": "#1e1e1e", "activebackground": "#252526", "font": ("Segoe UI", 8, "bold"), "cursor": "hand2"}

        tk.Checkbutton(opt_frame, text="Aa Регистр", variable=self.search_case_var, fg="#9cdcfe", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st).pack(side=tk.LEFT, padx=(0, 4))
        tk.Checkbutton(opt_frame, text="Слово целиком", variable=self.search_whole_var, fg="#dcdcaa", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st).pack(side=tk.LEFT, padx=4)
        tk.Checkbutton(opt_frame, text="✨ Умный поиск", variable=self.smart_search_var, fg="#4ec9b0", activeforeground="#7ee787", **cb_st).pack(side=tk.LEFT, padx=4)

        self.search_count_lbl = tk.Label(right_frame, text="Введите слово или 2x клик по слову в коде", bg="#252526", fg="#999999", font=("Segoe UI", 8), anchor="w", padx=10)
        self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(2, 4))

        s_scroll = ttk.Scrollbar(right_frame)
        s_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.search_tree = ttk.Treeview(right_frame, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
        self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=4)
        s_scroll.config(command=self.search_tree.yview)

        self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
        self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
        self.search_tree.tag_configure("cls_group", foreground="#dcdcaa", font=("Segoe UI", 8, "bold"))
        self.search_tree.tag_configure("cls_link", foreground="#9cdcfe", font=("Consolas", 8))
        self.search_tree.bind("<<TreeviewSelect>>", self.on_search_class_click)

        tk.Button(right_frame, text="📋 Копировать выбранный класс (для ИИ)", bg="#0e639c", fg="white", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), pady=7, command=self.copy_selected_search_class, cursor="hand2").pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=8)

        # Статус-бар
        self.status_var = tk.StringVar(value="Готов к работе! Вводите слово в поиске справа, чтобы найти нужные классы.")
        tk.Label(self, textvariable=self.status_var, bg="#007acc", fg="white", font=("Segoe UI", 9), anchor="w", padx=10, pady=3).pack(side=tk.BOTTOM, fill=tk.X)

        self.show_cheatsheet_in_editor()

    # ================= КЭШ И ПЕРЕЗАГРУЗКА ПРОЕКТА =================
    def reload_project(self):
        self.files_cache.clear()
        self.struct_cache.clear()
        if self.active_project and os.path.isdir(self.active_project):
            for root, dirs, files in os.walk(self.active_project):
                dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
                for file in sorted(files):
                    if file in IGNORE_FILES or not file.endswith(CODE_EXTS):
                        continue
                    abs_p = os.path.join(root, file)
                    try:
                        if os.path.getsize(abs_p) > MAX_FILE_SIZE:
                            continue
                        rel_p = os.path.relpath(abs_p, self.active_project).replace('\\', '/')
                        with open(abs_p, 'r', encoding='utf-8') as f:
                            content = f.read().replace('\r\n', '\n')
                        self.files_cache[rel_p] = content
                        ext = os.path.splitext(rel_p)[1].lower()
                        if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
                            self.struct_cache[rel_p] = parse_code_structure(content, ext)
                    except Exception:
                        pass
        self.refresh_tree()
        self.run_class_search()

    # ================= ПРАВАЯ ПАНЕЛЬ: ПОИСК ПО КЛАССАМ =================
    def schedule_class_search(self):
        if self._search_after_id:
            self.after_cancel(self._search_after_id)
        self._search_after_id = self.after(180, self.run_class_search)

    def _build_search_regex(self, query: str):
        if not query:
            return None
        esc = re.escape(query)
        if self.search_whole_var.get():
            esc = rf'(?<![A-Za-z0-9_А-Яа-яЁё]){esc}(?![A-Za-z0-9_А-Яа-яЁё])'
        flags = 0 if self.search_case_var.get() else re.IGNORECASE
        return re.compile(esc, flags)

    def on_search_options_changed(self):
        self.run_class_search()
        self._refresh_editor_search_highlights()

    def _refresh_editor_search_highlights(self):
        self.editor.tag_remove("search_hit", "1.0", tk.END)
        q_rx = self._build_search_regex(self.search_var.get().strip())
        if not q_rx:
            return
        for ln, line in enumerate(self.editor.get("1.0", tk.END).split('\n'), 1):
            m_num = re.match(r'^(\s*\d+\s*\|)', line)
            col0 = m_num.end() if m_num else 0
            for m in q_rx.finditer(line[col0:]):
                self.editor.tag_add("search_hit", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")

    def on_editor_double_click(self, event):
        """Выделяет строго одно чистое слово (без точек, скобок и кавычек) и при Умном поиске сразу ищет его."""
        idx = self.editor.index(f"@{event.x},{event.y}")
        line_no_str, col_str = idx.split('.')
        col = int(col_str)
        line_text = self.editor.get(f"{line_no_str}.0", f"{line_no_str}.end")

        word_ch = re.compile(r'[A-Za-z0-9_А-Яа-яЁё]')
        if col >= len(line_text) or not word_ch.match(line_text[col]):
            if col > 0 and word_ch.match(line_text[col - 1]):
                col -= 1
            else:
                return "break"

        left, right = col, col
        while left > 0 and word_ch.match(line_text[left - 1]):
            left -= 1
        while right < len(line_text) and word_ch.match(line_text[right]):
            right += 1

        word = line_text[left:right]
        if not word:
            return "break"

        self.editor.tag_remove("sel", "1.0", tk.END)
        self.editor.tag_add("sel", f"{line_no_str}.{left}", f"{line_no_str}.{right}")
        self.editor.mark_set("insert", f"{line_no_str}.{right}")

        if self.smart_search_var.get() and not word.isdigit():
            self.search_var.set(word)
            if self._search_after_id:
                self.after_cancel(self._search_after_id)
                self._search_after_id = None
            self.run_class_search()
            self._refresh_editor_search_highlights()
            self.status_var.set(f"✨ Умный поиск по слову: «{word}»")

        return "break"

    def run_class_search(self):
        self.search_tree.delete(*self.search_tree.get_children())
        query = self.search_var.get().strip()
        q_rx = self._build_search_regex(query)
        found_count = 0

        for rel_path, classes in self.struct_cache.items():
            content = self.files_cache.get(rel_path, "")
            if q_rx and not q_rx.search(content) and not q_rx.search(rel_path):
                continue
            lines = content.split('\n')
            short_file = os.path.basename(rel_path)

            for cls in classes:
                cls_code = "\n".join(lines[cls['start'] - 1:cls['end']])
                hit_lines = []
                if not q_rx:
                    first_hit_ln = cls['start']
                else:
                    if not q_rx.search(cls['raw_name']) and not q_rx.search(cls_code):
                        continue
                    hit_lines = [
                        (ln, lines[ln - 1].strip())
                        for ln in range(cls['start'], min(cls['end'] + 1, len(lines) + 1))
                        if q_rx.search(lines[ln - 1])
                    ]
                    first_hit_ln = hit_lines[0][0] if hit_lines else cls['start']

                found_count += 1
                badge = f" ({len(hit_lines)} совп.)" if q_rx and hit_lines else ""

                # Все классы по умолчанию СВЕРНУТЫ (open=False); клик открывает файл на 1-м совпадении
                cls_node = self.search_tree.insert(
                    "", tk.END,
                    text=f"📦 {cls['raw_name']}{badge} — {short_file}",
                    values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                    open=False, tags=("cls_hit",)
                )
                # Строка файла внутри раскрытого класса (клик также открывает 1-е совпадение)
                self.search_tree.insert(
                    cls_node, tk.END,
                    text=f"📄 {rel_path} (стр. {cls['start']}-{cls['end']})",
                    values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                    tags=("cls_path",)
                )

                # Если ссылок больше 4 — прячем их в отдельный выпадающий список (свернут по умолчанию)
                if hit_lines:
                    if len(hit_lines) > 4:
                        links_parent = self.search_tree.insert(
                            cls_node, tk.END,
                            text=f"📂 Ссылки в классе ({len(hit_lines)} шт.)",
                            values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                            open=False, tags=("cls_group",)
                        )
                    else:
                        links_parent = cls_node

                    for ln, snippet in hit_lines:
                        short_snip = snippet if len(snippet) <= 46 else snippet[:43] + "..."
                        self.search_tree.insert(
                            links_parent, tk.END,
                            text=f"🔗 стр. {ln}: {short_snip}",
                            values=(rel_path, cls['start'], cls['end'], ln, cls['raw_name']),
                            tags=("cls_link",)
                        )

        if query:
            self.search_count_lbl.config(text=f"Найдено классов с «{query}»: {found_count} шт.", fg="#4ec9b0" if found_count else "#f48771")
        else:
            self.search_count_lbl.config(text=f"Все классы проекта: {found_count} шт. (введите слово или 2x клик)", fg="#999999")

    def on_search_class_click(self, event):
        sel = self.search_tree.selection()
        if not sel:
            return
        vals = self.search_tree.item(sel[0], "values")
        if not vals:
            return
        rel_path, first_hit_ln = vals[0], int(vals[3])
        self._open_file_in_editor(rel_path, target_line=first_hit_ln)

    def copy_selected_search_class(self):
        sel = self.search_tree.selection()
        if not sel:
            messagebox.showinfo("Выбор класса", "Сначала выберите класс в списке поиска справа!")
            return
        vals = self.search_tree.item(sel[0], "values")
        if not vals:
            return
        rel_path, start_ln, end_ln, _, cls_name = vals[0], int(vals[1]), int(vals[2]), int(vals[3]), vals[4]
        lines = self.files_cache.get(rel_path, "").split('\n')
        snippet = '\n'.join(lines[start_ln - 1:end_ln])
        self.set_clipboard(f"FILE: {rel_path} (class {cls_name}, строки {start_ln}-{end_ln})\n```\n{snippet}\n```")
        self.status_var.set(f"📦 Класс [{cls_name}] из [{rel_path}] скопирован в буфер обмена!")

    # ================= ЛЕВАЯ ПАНЕЛЬ: ДЕРЕВО VISUAL STUDIO (ПАПКИ СВЕРХУ, ФАЙЛЫ СНИЗУ) =================
    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        if not self.active_project:
            return

        proj_name = os.path.basename(self.active_project.rstrip("/\\")) or self.active_project
        root_node = self.tree.insert("", tk.END, text=f"🌐 {proj_name}", open=True, tags=("root_sln",))

        # Строим честное иерархическое дерево словарей
        dir_tree = {"__files__": []}
        for rel_path in self.files_cache.keys():
            parts = rel_path.split('/')
            curr = dir_tree
            for folder in parts[:-1]:
                if folder not in curr:
                    curr[folder] = {"__files__": []}
                curr = curr[folder]
            curr["__files__"].append((parts[-1], rel_path))

        def insert_branch(parent_node, node_dict):
            # 1. Сначала ВСЕ ПАПКИ по алфавиту (как в Visual Studio)
            subfolders = sorted([k for k in node_dict.keys() if k != "__files__"], key=str.casefold)
            for fname in subfolders:
                has_mod_inside = any(
                    mf.startswith(fname + "/") or ("/" + fname + "/") in mf
                    for mf in self.modified_files
                )
                f_node = self.tree.insert(parent_node, tk.END, text=f"📁 {fname}", open=has_mod_inside, tags=("folder",))
                insert_branch(f_node, node_dict[fname])

            # 2. Затем ФАЙЛЫ этой папки по алфавиту
            for file_name, rel_path in sorted(node_dict["__files__"], key=lambda x: x[0].casefold()):
                ext = os.path.splitext(file_name)[1].lower()
                is_mod = rel_path in self.modified_files
                prefix = "C#" if ext == ".cs" else ("PY" if ext == ".py" else ("<>" if ext in (".cshtml", ".html", ".razor") else "📄"))
                label = f"{prefix}  {file_name}  ⚡ [ИЗМЕНЕН]" if is_mod else f"{prefix}  {file_name}"
                tag = "file_mod" if is_mod else ("file_cs" if ext == ".cs" else "file_other")

                total_lines = self.files_cache[rel_path].count('\n') + 1
                file_node = self.tree.insert(parent_node, tk.END, text=label, values=(rel_path, 1, total_lines, "file"), open=is_mod, tags=(tag,))

                mod_set = self.modified_methods.get(rel_path, set())
                for cls in self.struct_cache.get(rel_path, []):
                    is_c_mod = cls['raw_name'] in mod_set
                    c_lbl = f"{cls['name']} 🔥" if is_c_mod else cls['name']
                    c_tag = "method_mod" if is_c_mod else ("class_node" if cls['kind'] == 'class' else "method")
                    c_node = self.tree.insert(file_node, tk.END, text=c_lbl, values=(rel_path, cls['start'], cls['end'], cls['kind']), open=is_c_mod, tags=(c_tag,))
                    for sub in cls.get('children', []):
                        is_s_mod = sub['raw_name'] in mod_set
                        s_lbl = f"{sub['name']} 🔥" if is_s_mod else sub['name']
                        self.tree.insert(c_node, tk.END, text=s_lbl, values=(rel_path, sub['start'], sub['end'], sub['kind']), tags=("method_mod" if is_s_mod else "method",))

        insert_branch(root_node, dir_tree)

    # ================= ПОДСВЕТКА КОДА (VISUAL STUDIO 2022 DARK) =================
    def _highlight_code_in_editor(self, start_line: int = 1):
        lines = self.editor.get(f"{start_line}.0", tk.END).split('\n')

        kw_rx = re.compile(r'\b(using|namespace|public|private|protected|internal|readonly|static|partial|sealed|abstract|virtual|override|class|struct|interface|record|void|int|long|string|bool|double|float|decimal|var|new|async|def|import|from|True|False|None|null|true|false|get|set|this|base|object)\b')
        ctrl_rx = re.compile(r'\b(return|await|yield|if|else|elif|for|foreach|in|while|switch|case|break|continue|try|catch|finally|except|raise|throw)\b')
        struct_rx = re.compile(r'\b(DateTime|TimeSpan|Guid|IPAddress|Task|CancellationToken|Path|Directory|File)\b')
        type_rx = re.compile(r'\b([A-Z][A-Za-z0-9_]*)\b')
        method_rx = re.compile(r'\b([A-Za-z_][A-Za-z0-9_]*)\s*(?=\()')
        str_rx = re.compile(r'("[^"\n]*"|\'[^\'\n]*\')')
        q_rx = self._build_search_regex(self.search_var.get().strip())

        for offset, line in enumerate(lines):
            ln = start_line + offset
            m_num = re.match(r'^(\s*\d+\s*\|)', line)
            col0 = m_num.end() if m_num else 0
            if m_num:
                self.editor.tag_add("syn_linenum", f"{ln}.0", f"{ln}.{col0}")

            code = line[col0:]
            if not code:
                continue

            m_attr = re.match(r'^\s*(\[[^\]]+\]|@[A-Za-z0-9_\.]+)', code)
            if m_attr:
                self.editor.tag_add("syn_attr", f"{ln}.{col0 + m_attr.start(1)}", f"{ln}.{col0 + m_attr.end(1)}")

            for m in type_rx.finditer(code):
                self.editor.tag_add("syn_type", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")
            for m in struct_rx.finditer(code):
                self.editor.tag_add("syn_struct", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")
            for m in method_rx.finditer(code):
                self.editor.tag_add("syn_method", f"{ln}.{col0 + m.start(1)}", f"{ln}.{col0 + m.end(1)}")
            for m in kw_rx.finditer(code):
                self.editor.tag_add("syn_kw", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")
            for m in ctrl_rx.finditer(code):
                self.editor.tag_add("syn_ctrl", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")
            for m in str_rx.finditer(code):
                self.editor.tag_add("syn_str", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")

            c_idx = code.find('//')
            if c_idx == -1 and '#' in code and not code.strip().startswith('#region'):
                c_idx = code.find('#')
            if c_idx != -1:
                self.editor.tag_add("syn_comment", f"{ln}.{col0 + c_idx}", f"{ln}.{len(line)}")

            if q_rx:
                for m in q_rx.finditer(code):
                    self.editor.tag_add("search_hit", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")

    def _open_file_in_editor(self, rel_path: str, target_line: int = 1, save_history: bool = True):
        content = self.files_cache.get(rel_path)
        if content is None:
            abs_p = os.path.join(self.active_project, rel_path)
            if not os.path.exists(abs_p):
                return
            with open(abs_p, "r", encoding="utf-8") as f:
                content = f.read().replace('\r\n', '\n')

        if save_history and self.current_file and (self.current_file != rel_path or self.current_line != target_line):
            self.nav_history.append((self.current_file, self.current_line))
            if len(self.nav_history) > 50:
                self.nav_history.pop(0)

        self.current_file = rel_path
        self.current_line = target_line

        self.editor.delete("1.0", tk.END)
        if rel_path in self.file_diffs and self.file_diffs[rel_path]:
            self.view_mode_lbl.config(text=f"⚡ Diff + Код: {rel_path} (стр. {target_line})")
            self.editor.insert(tk.END, f"=== ⚡ ПОСЛЕДНИЕ ИЗМЕНЕНИЯ В {rel_path} ===\n", "header")
            for idx, (s_blk, r_blk) in enumerate(self.file_diffs[rel_path], 1):
                self.editor.insert(tk.END, f"--- Блок #{idx} ---\n", "header")
                for l in s_blk.split('\n'):
                    if l:
                        self.editor.insert(tk.END, f"- {l}\n", "diff_del")
                for l in r_blk.split('\n'):
                    if l:
                        self.editor.insert(tk.END, f"+ {l}\n", "diff_add")
            self.editor.insert(tk.END, f"\n{'='*70}\n=== 📄 КОД ФАЙЛА: {rel_path} ===\n\n", "header")
        else:
            self.view_mode_lbl.config(text=f"📄 {rel_path} (стр. {target_line})  |  Ctrl+Клик по методу — к реализации")

        start_hl = int(self.editor.index("end-1c").split('.')[0])
        self._code_start_ed_line = start_hl
        target_idx = f"{start_hl}.0"
        for i, l in enumerate(content.split('\n'), 1):
            curr = self.editor.index("end-1c")
            if i == target_line:
                target_idx = curr
                self.editor.insert(tk.END, f"{i:4d} | {l}\n", "highlight_line")
            else:
                self.editor.insert(tk.END, f"{i:4d} | {l}\n")

        self._highlight_code_in_editor(start_line=start_hl)
        t_ln = int(target_idx.split('.')[0])
        self.editor.see(f"{max(1, t_ln - 6)}.0")
        self.editor.see(f"{t_ln + 8}.0")
        self.editor.see(target_idx)
        self.after(20, self._update_sticky_line)

    # ================= ЧИСТОЕ КОПИРОВАНИЕ ВЫДЕЛЕНИЯ И STICKY-СТРОКА =================
    def on_editor_ctrl_key(self, event):
        # Работает и на английской, и на русской раскладке! (keycode 67 = C/С, 65 = A/Ф)
        if event.keycode == 67:
            return self.copy_editor_selection()
        if event.keycode == 65:
            self.editor.tag_add("sel", "1.0", "end-1c")
            return "break"

    def copy_editor_selection(self, event=None):
        try:
            raw_sel = self.editor.get("sel.first", "sel.last")
        except tk.TclError:
            return "break"
        if not raw_sel:
            return "break"
        # Убираем префиксы номеров строк "  23 | ", чтобы копировался идеально чистый код
        cleaned_lines = [re.sub(r'^\s*\d+\s*\|\s?', '', ln) for ln in raw_sel.split('\n')]
        clean_text = '\n'.join(cleaned_lines)
        self.set_clipboard(clean_text)
        self.status_var.set(f"📋 Скопирован выделенный код ({len(cleaned_lines)} стр.) — без номеров строк!")
        return "break"

    def _on_editor_yscroll(self, first, last):
        self.ed_scroll_y.set(first, last)
        self._update_sticky_line()

    def _update_sticky_line(self):
        """Показывает 1 строку родительского блока (цикл -> условие -> метод -> класс) над видимой областью."""
        if not self.current_file or self.current_file not in self.files_cache:
            self.sticky_target_line = None
            self.sticky_var.set("")
            return

        top_ed_ln = int(self.editor.index("@0,2").split('.')[0])
        top_text = self.editor.get(f"{top_ed_ln}.0", f"{top_ed_ln}.end")
        m_num = re.match(r'^\s*(\d+)\s*\|', top_text)
        if not m_num:
            self.sticky_target_line = None
            self.sticky_var.set("")
            return

        file_ln = int(m_num.group(1))
        lines = self.files_cache[self.current_file].split('\n')
        if file_ln < 1 or file_ln > len(lines):
            return

        cur_line = lines[file_ln - 1]
        cur_strip = cur_line.strip()
        if cur_strip == "{":
            cur_indent = len(cur_line) - len(cur_line.lstrip()) + 1
        elif not cur_strip or cur_strip == "}":
            cur_indent = 999
            for j in range(file_ln, min(len(lines), file_ln + 12)):
                if lines[j].strip() and lines[j].strip() not in ("{", "}"):
                    cur_indent = len(lines[j]) - len(lines[j].lstrip())
                    break
        else:
            cur_indent = len(cur_line) - len(cur_line.lstrip())

        header_rx = re.compile(
            r'^(?:namespace|class|struct|interface|record|def|async\s+def|if|elif|else|for|foreach|while|switch|try|catch|finally|except|with|using\s*\(|'
            r'(?:public|private|protected|internal|static|partial|virtual|override|async|sealed)\b)'
        )

        found_ln = None
        for idx in range(file_ln - 2, -1, -1):
            cand = lines[idx]
            s = cand.strip()
            if not s or s.startswith(('//', '#', '/*', '*', '[', '@')) or s in ('{', '}'):
                continue
            cand_indent = len(cand) - len(cand.lstrip())
            if cand_indent < cur_indent:
                if not s.endswith(';') and (header_rx.match(s) or s.endswith(':') or s.endswith('{') or '(' in s):
                    found_ln = idx + 1
                    break

        if found_ln:
            self.sticky_target_line = found_ln
            preview = lines[found_ln - 1].strip()
            self.sticky_var.set(f"📌 ⬆ стр. {found_ln} | {preview[:120]}")
        else:
            self.sticky_target_line = None
            self.sticky_var.set(f"📌 {self.current_file} (верхний уровень)")

    def on_sticky_click(self):
        """Прыжок в начало цикла -> затем в начало метода -> затем в начало класса по одному клику!"""
        if not self.sticky_target_line or not self.current_file:
            return
        ed_ln = self._code_start_ed_line + self.sticky_target_line - 1
        self.editor.tag_remove("highlight_line", "1.0", tk.END)
        self.editor.tag_add("highlight_line", f"{ed_ln}.0", f"{ed_ln}.end+1c")
        self.editor.yview(f"{ed_ln}.0")
        self.current_line = self.sticky_target_line
        self.after(20, self._update_sticky_line)

    # ================= ПЕРЕХОД К РЕАЛИЗАЦИИ МЕТОДА / КЛАССА (CTRL+КЛИК / F12) =================
    def _get_symbol_at_index(self, tk_index: str) -> tuple[str, int]:
        line_no_str, col_str = self.editor.index(tk_index).split('.')
        col = int(col_str)
        line_text = self.editor.get(f"{line_no_str}.0", f"{line_no_str}.end")

        # Узнаем реальный номер строки в файле (из префикса "  25 | ")
        m_num = re.match(r'^\s*(\d+)\s*\|', line_text)
        file_ln = int(m_num.group(1)) if m_num else self.current_line

        if col >= len(line_text) or not re.match(r'[A-Za-z0-9_]', line_text[col]):
            if col > 0 and re.match(r'[A-Za-z0-9_]', line_text[col - 1]):
                col -= 1
            else:
                return "", file_ln

        left, right = col, col
        while left > 0 and re.match(r'[A-Za-z0-9_]', line_text[left - 1]):
            left -= 1
        while right < len(line_text) and re.match(r'[A-Za-z0-9_]', line_text[right]):
            right += 1
        return line_text[left:right], file_ln

    def _find_symbol_definitions(self, symbol: str) -> list[tuple[str, int, str]]:
        """Ищет реализацию метода или класса сначала в текущем файле, затем по всему проекту."""
        results = []
        seen = set()

        file_order = list(self.struct_cache.keys())
        if self.current_file in file_order:
            file_order.remove(self.current_file)
            file_order.insert(0, self.current_file)

        # 1. Поиск в распарсенной структуре классов и методов
        for rel_path in file_order:
            for item in self.struct_cache.get(rel_path, []):
                if item['raw_name'] == symbol:
                    key = (rel_path, item['start'])
                    if key not in seen:
                        seen.add(key)
                        results.append((rel_path, item['start'], item['name']))
                for sub in item.get('children', []):
                    if sub['raw_name'] == symbol:
                        key = (rel_path, sub['start'])
                        if key not in seen:
                            seen.add(key)
                            results.append((rel_path, sub['start'], f"{item['raw_name']}.{sub['raw_name']}()"))

        # 2. Дополнительный поиск (локальные функции, методы без модификаторов, свойства, JS функции)
        all_files = list(self.files_cache.keys())
        if self.current_file in all_files:
            all_files.remove(self.current_file)
            all_files.insert(0, self.current_file)

        def_rx = re.compile(
            rf'^\s*(?:async\s+)?(?:def|function)\s+{re.escape(symbol)}\s*\(|'
            rf'^\s*(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new)\s+)*'
            rf'(?:[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\s]*\s+){re.escape(symbol)}\s*\('
        )
        for rel_path in all_files:
            content = self.files_cache.get(rel_path, "")
            if symbol not in content:
                continue
            for ln, line in enumerate(content.split('\n'), 1):
                if symbol in line and def_rx.match(line):
                    key = (rel_path, ln)
                    if key not in seen:
                        seen.add(key)
                        results.append((rel_path, ln, f"🔧 {symbol}()"))
        return results

    def _jump_to_symbol_at_index(self, tk_index: str, popup_x: int = None, popup_y: int = None):
        symbol, curr_file_ln = self._get_symbol_at_index(tk_index)
        if not symbol or len(symbol) < 2:
            self.status_var.set("ℹ️ Наведите/кликните на название метода или класса (Ctrl+Клик или F12).")
            return

        matches = self._find_symbol_definitions(symbol)
        if not matches:
            self.status_var.set(f"🔍 Реализация «{symbol}» не найдена в файлах проекта (возможно, это встроенный метод).")
            return

        # Убираем саму текущую строку, если есть другие совпадения
        other_matches = [m for m in matches if not (m[0] == self.current_file and m[1] == curr_file_ln)]
        if not other_matches:
            self.status_var.set(f"ℹ️ Вы уже находитесь на реализации «{symbol}» (стр. {curr_file_ln}).")
            return

        if len(other_matches) == 1:
            target_file, target_ln, label = other_matches[0]
            self.current_line = curr_file_ln
            self._open_file_in_editor(target_file, target_line=target_ln, save_history=True)
            self.status_var.set(f"➡️ Переход к реализации: {label} -> {target_file} (стр. {target_ln})")
        else:
            # Если реализаций несколько (например, Index() в разных контроллерах) — показываем меню выбора!
            pick_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
            for target_file, target_ln, label in other_matches[:15]:
                pick_menu.add_command(
                    label=f"➡️ {label}   [{target_file} : стр. {target_ln}]",
                    command=lambda tf=target_file, tl=target_ln, lb=label: (
                        setattr(self, 'current_line', curr_file_ln),
                        self._open_file_in_editor(tf, target_line=tl, save_history=True),
                        self.status_var.set(f"➡️ Переход: {lb} -> {tf} (стр. {tl})")
                    )
                )
            px = popup_x if popup_x is not None else self.winfo_pointerx()
            py = popup_y if popup_y is not None else self.winfo_pointery()
            pick_menu.post(px, py)

    def on_editor_ctrl_click(self, event):
        idx = self.editor.index(f"@{event.x},{event.y}")
        self._jump_to_symbol_at_index(idx, event.x_root, event.y_root)
        return "break"

    def on_editor_f12(self, event):
        self._jump_to_symbol_at_index("insert")
        return "break"

    def on_editor_right_click(self, event):
        idx = self.editor.index(f"@{event.x},{event.y}")
        self.editor.mark_set("insert", idx)
        self.editor_menu.post(event.x_root, event.y_root)

    def goto_definition_at_cursor(self):
        self._jump_to_symbol_at_index("insert")

    def navigate_back(self):
        while self.nav_history:
            prev_file, prev_line = self.nav_history.pop()
            if prev_file in self.files_cache or (self.active_project and os.path.exists(os.path.join(self.active_project, prev_file))):
                self._open_file_in_editor(prev_file, target_line=prev_line, save_history=False)
                self.status_var.set(f"◀ Возврат назад: {prev_file} (стр. {prev_line})")
                return
        self.status_var.set("ℹ️ История переходов пуста.")

    def on_tree_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        if vals:
            self._open_file_in_editor(vals[0], target_line=int(vals[1]))

    def on_tree_right_click(self, event):
        row = self.tree.identify_row(event.y)
        if row:
            self.tree.selection_set(row)
            self.tree_menu.post(event.x_root, event.y_root)

    # ================= ВКЛАДКИ ПРОЕКТОВ И КОПИРОВАНИЕ =================
    def _load_config(self):
        cur = os.path.abspath(".")
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    d = json.load(f)
                    self.projects = [p for p in d.get("projects", []) if os.path.isdir(p)]
                    self.active_project = d.get("active")
                    self.auto_apply_var.set(d.get("auto_apply", True))
                    self.search_case_var.set(d.get("search_case", False))
                    self.search_whole_var.set(d.get("search_whole", False))
                    self.smart_search_var.set(d.get("smart_search", True))
                    self._saved_layout = {
                        "geometry": d.get("geometry"),
                        "zoomed": d.get("zoomed", False),
                        "sash_main_0": d.get("sash_main_0"),
                        "sash_main_1": d.get("sash_main_1"),
                        "sash_center_0": d.get("sash_center_0"),
                    }
            except Exception:
                pass
        if not self.projects:
            self.projects.append(cur)
        if not self.active_project or self.active_project not in self.projects:
            self.active_project = self.projects[0]

        if self._saved_layout.get("geometry"):
            try:
                self.geometry(self._saved_layout["geometry"])
            except Exception:
                pass
        if self._saved_layout.get("zoomed"):
            try:
                self.state("zoomed")
            except Exception:
                pass

        self._render_project_tabs()
        self.reload_project()
        self.after(150, self._restore_sashes)

    def _restore_sashes(self):
        self.update_idletasks()
        try:
            s0 = self._saved_layout.get("sash_main_0")
            s1 = self._saved_layout.get("sash_main_1")
            sc = self._saved_layout.get("sash_center_0")
            if isinstance(s0, int) and s0 > 120:
                self.main_paned.sash_place(0, s0, 0)
            if isinstance(s1, int) and s1 > 300:
                self.main_paned.sash_place(1, s1, 0)
            if isinstance(sc, int) and sc > 150:
                self.center_paned.sash_place(0, 0, sc)
        except Exception:
            pass

    def _save_config(self):
        try:
            data = {
                "projects": self.projects,
                "active": self.active_project,
                "auto_apply": self.auto_apply_var.get(),
                "search_case": self.search_case_var.get(),
                "search_whole": self.search_whole_var.get(),
                "smart_search": self.smart_search_var.get(),
                "geometry": self._saved_layout.get("geometry"),
                "zoomed": self._saved_layout.get("zoomed", False),
                "sash_main_0": self._saved_layout.get("sash_main_0"),
                "sash_main_1": self._saved_layout.get("sash_main_1"),
                "sash_center_0": self._saved_layout.get("sash_center_0"),
            }
            if self.winfo_width() > 300:
                is_zoomed = (self.state() == "zoomed")
                data["zoomed"] = is_zoomed
                if not is_zoomed:
                    data["geometry"] = self.geometry()
                data["sash_main_0"] = self.main_paned.sash_coord(0)[0]
                data["sash_main_1"] = self.main_paned.sash_coord(1)[0]
                data["sash_center_0"] = self.center_paned.sash_coord(0)[1]
                self._saved_layout.update({k: data[k] for k in ("geometry", "zoomed", "sash_main_0", "sash_main_1", "sash_center_0")})

            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def _on_close(self):
        self._save_config()
        self.destroy()

    def _render_project_tabs(self):
        for w in self.tabs_container.winfo_children():
            w.destroy()
        for p in self.projects:
            name = os.path.basename(p.rstrip("/\\")) or p
            active = (p == self.active_project)
            bg, fg = ("#2d2d30", "#ffffff") if active else ("#181818", "#888888")
            tf = tk.Frame(self.tabs_container, bg=bg)
            tf.pack(side=tk.LEFT, padx=2)
            if active:
                tk.Frame(tf, bg="#007acc", height=3).pack(side=tk.TOP, fill=tk.X)
            tk.Button(tf, text=f"📁 {name}", bg=bg, fg=fg, activebackground="#333337", relief=tk.FLAT, font=("Segoe UI", 9, "bold" if active else "normal"), padx=10, pady=4, cursor="hand2", command=lambda x=p: self.switch_project(x)).pack(side=tk.LEFT)
            if len(self.projects) > 1:
                tk.Button(tf, text="✕", bg=bg, fg="#777777", activebackground="#c42b1c", activeforeground="white", relief=tk.FLAT, font=("Segoe UI", 8), padx=4, pady=4, cursor="hand2", command=lambda x=p: self.close_project_tab(x)).pack(side=tk.RIGHT)

    def add_project_dialog(self):
        folder = filedialog.askdirectory(title="Выберите папку проекта")
        if folder:
            folder = os.path.abspath(folder)
            if folder not in self.projects:
                self.projects.append(folder)
            self.switch_project(folder)

    def close_project_tab(self, proj_path):
        if proj_path in self.projects and len(self.projects) > 1:
            self.projects.remove(proj_path)
            if self.active_project == proj_path:
                self.active_project = self.projects[0]
            self._save_config()
            self._render_project_tabs()
            self.reload_project()

    def switch_project(self, proj_path):
        self.active_project = proj_path
        self.modified_methods.clear()
        self.modified_files.clear()
        self.file_diffs.clear()
        self.search_var.set("")
        self._save_config()
        self._render_project_tabs()
        self.reload_project()
        self.status_var.set(f"Активный проект: {proj_path}")

    def copy_selected_item(self, force_whole_file: bool = False):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Выбор", "Кликните на файл или класс в дереве слева!")
            return
        vals = self.tree.item(sel[0], "values")
        if not vals:
            return
        rel_path, s_ln, e_ln, kind = vals[0], int(vals[1]), int(vals[2]), vals[3]
        lines = self.files_cache.get(rel_path, "").split('\n')
        if force_whole_file or kind == "file":
            self.set_clipboard(f"FILE: {rel_path}\n```\n" + '\n'.join(lines) + "\n```")
            self.status_var.set(f"📄 Файл [{rel_path}] целиком скопирован!")
        else:
            self.set_clipboard(f"FILE: {rel_path} (стр. {s_ln}-{e_ln})\n```\n" + '\n'.join(lines[s_ln - 1:e_ln]) + "\n```")
            self.status_var.set(f"📦 Блок из [{rel_path}] (стр. {s_ln}-{e_ln}) скопирован!")

    def copy_selected_file_with_cheatsheet(self):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        if vals:
            code = self.files_cache.get(vals[0], "")
            self.set_clipboard(f"Вот актуальный код файла:\n\nFILE: {vals[0]}\n```\n{code}\n```\n\n{AI_CHEATSHEET}")
            self.status_var.set(f"📋 Файл [{vals[0]}] + Шпаргалка скопированы!")

    def show_cheatsheet_in_editor(self):
        self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов")
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, AI_CHEATSHEET)

    def copy_cheatsheet_only(self):
        self.set_clipboard(AI_CHEATSHEET)
        self.status_var.set("📖 Шпаргалка скопирована в буфер!")

    def show_and_copy_browser_script(self):
        self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, BROWSER_JS_GUIDE)
        self.set_clipboard(BROWSER_JS_SCRIPT)
        self.status_var.set("🌐 Чистый JS-скрипт для браузера скопирован в буфер обмена! Следуйте инструкции на экране.")

    def copy_project_with_prompt(self):
        if not self.files_cache:
            return
        blocks = [f"# === FILE: {rp} ===\n```\n{cd}\n```" for rp, cd in self.files_cache.items()]
        self.set_clipboard("Вот актуальный код проекта:\n\n" + "\n\n".join(blocks) + "\n\n" + AI_CHEATSHEET)
        self.status_var.set(f"📋 Скопировано файлов: {len(self.files_cache)} шт. + Шпаргалка!")

    # ================= ОТДЕЛЬНЫЙ ФАЙЛ ИСТОРИИ ИЗМЕНЕНИЙ (AI_CHANGES_LOG.md) =================
    def _append_to_changes_file(self, applied: int, failed: int):
        if not self.active_project or not self.file_diffs:
            return
        log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = [f"## ⚡ Изменения от {now}", f"**Файлы ({len(self.modified_files)}):** {', '.join(sorted(self.modified_files))} | **Применено:** {applied} | **Ошибок:** {failed}\n"]
        for fname, diffs in self.file_diffs.items():
            entry.append(f"### 📂 `{fname}`")
            for i, (s_blk, r_blk) in enumerate(diffs, 1):
                entry.append(f"```diff\n@@ Изменение #{i} @@")
                entry.extend(f"- {l}" for l in s_blk.split('\n') if l)
                entry.extend(f"+ {l}" for l in r_blk.split('\n') if l)
                entry.append("```\n")
        entry.append("---\n\n")
        old = open(log_path, "r", encoding="utf-8").read() if os.path.exists(log_path) else ""
        with open(log_path, "w", encoding="utf-8") as f:
            f.write("\n".join(entry) + old)

    def open_changes_log_here(self):
        log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
        self.view_mode_lbl.config(text=f"📜 Файл изменений: {CHANGES_LOG_FILE}")
        self.editor.delete("1.0", tk.END)
        if not os.path.exists(log_path):
            self.editor.insert(tk.END, f"Файл {CHANGES_LOG_FILE} еще не создан (появится после первого применения кода).\n", "header")
            return
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f.read().split('\n'):
                tag = "diff_add" if line.startswith('+ ') else ("diff_del" if line.startswith('- ') else ("header" if line.startswith(('## ', '### ', '@@ ')) else ""))
                self.editor.insert(tk.END, line + "\n", tag)

    def open_changes_log_external(self):
        log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
        if not os.path.exists(log_path):
            messagebox.showinfo("Нет файла", f"Файл {CHANGES_LOG_FILE} появится после первого применения изменений.")
            return
        os.startfile(log_path)

    # ================= ПРИМЕНЕНИЕ ИЗМЕНЕНИЙ И ЛОГ =================
    def clear_log(self):
        self.log_box.delete("1.0", tk.END)

    def log_write(self, msg: str, tag: str = ""):
        self.log_box.insert(tk.END, msg, tag) if tag else self.log_box.insert(tk.END, msg)
        self.log_box.see(tk.END)

    def _diagnose_failure(self, hint: str | None, s_clean: str, r_clean: str, files_content: dict) -> str:
        s_preview = "\n      ".join(s_clean.split('\n')[:8])
        if s_clean.count('\n') >= 8:
            s_preview += f"\n      ... (ещё {s_clean.count(chr(10)) - 7} стр.)"
        r_preview = "\n      ".join(r_clean.split('\n')[:8]) if r_clean else "(удаление блока)"
        if r_clean.count('\n') >= 8:
            r_preview += f"\n      ... (ещё {r_clean.count(chr(10)) - 7} стр.)"

        debug_tail = (
            f"\n   ┌── 🔍 ЧТО ИСКАЛ (SEARCH):\n      {s_preview}"
            f"\n   └── ✏️ НА ЧТО ПЫТАЛСЯ ПОМЕНЯТЬ (REPLACE):\n      {r_preview}"
        )

        if not s_clean:
            return "Блок SEARCH пустой и не указан новый файл FILE:." + debug_tail
        if hint and hint not in files_content:
            return f"Файл '{hint}' не существует в папке проекта." + debug_tail

        s_lines = [l.strip() for l in s_clean.split('\n') if l.strip()]
        first_line = s_lines[0] if s_lines else ""

        for fname in ([hint] if (hint and hint in files_content) else list(files_content.keys())):
            f_lines = files_content[fname].split('\n')
            for ln, line in enumerate(f_lines, 1):
                if first_line and first_line in line:
                    # Ищем точную первую строчку, на которой блок SEARCH разошелся с файлом
                    f_idx = ln - 1
                    for s_i, s_ln in enumerate(s_lines):
                        while f_idx < len(f_lines) and not f_lines[f_idx].strip():
                            f_idx += 1
                        if f_idx >= len(f_lines):
                            return f"1-я строка найдена в [{fname}] (стр. {ln}), но файл закончился раньше конца блока SEARCH." + debug_tail
                        if f_lines[f_idx].strip() != s_ln:
                            return (
                                f"1-я строка найдена в [{fname}] (стр. {ln}), но на стр. {f_idx + 1} код отличается!\n"
                                f"      ❗ Искал строку #{s_i + 1}: «{s_ln[:85]}»\n"
                                f"      ❗ А в файле (стр. {f_idx + 1}): «{f_lines[f_idx].strip()[:85]}»"
                                + debug_tail
                            )
                        f_idx += 1
                    return f"1-я строка найдена в [{fname}] (стр. {ln}), но код внутри блока отличается от файла." + debug_tail

        return f"Строка «{first_line[:60]}» не найдена ни в одном файле проекта." + debug_tail

    def apply_from_clipboard(self, is_auto: bool = False):
        raw_clip = self.get_clipboard().replace('\r\n', '\n')
        if not raw_clip.strip():
            return

        sig = self._get_blocks_signature(raw_clip)
        if sig:
            self._processed_signatures.add(sig)

        self.reload_project()

        block_rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
        file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)

        blocks = []
        prev_end = 0
        for m in block_rx.finditer(raw_clip):
            prefix_chunk = raw_clip[max(prev_end, m.start() - 350):m.start()]
            f_matches = file_rx.findall(prefix_chunk)
            hint_file = f_matches[-1].strip() if f_matches else ""
            search_body, replace_body = m.group(1), m.group(2)

            if not hint_file and search_body.lstrip().upper().startswith("FILE:"):
                first_ln, _, rest_s = search_body.lstrip().partition('\n')
                fm = file_rx.search(first_ln)
                if fm:
                    hint_file = fm.group(1).strip()
                    search_body = rest_s

            blocks.append((hint_file, search_body, replace_body))
            prev_end = m.end()

        # Автоматически переключаемся на нужную вкладку проекта, если сейчас открыт другой проект!
        switched_to = self._auto_select_matching_project(blocks)

        files_content = dict(self.files_cache)
        orig_snapshot = dict(files_content)
        self.last_backups.clear()
        self.modified_files.clear()
        self.modified_methods.clear()
        self.file_diffs.clear()

        applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
        if switched_to:
            log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))

        if blocks:
            log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
            proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""

            # Находим настоящую папку проекта (где лежит .csproj / Program.cs), если открыта верхняя папка решения (.sln)
            root_has_csproj = any("/" not in k and k.endswith(".csproj") for k in files_content)
            code_root_prefix = ""
            if not root_has_csproj:
                csproj_dirs = sorted({os.path.dirname(k).replace('\\', '/') for k in files_content if k.endswith(".csproj") and "/" in k})
                if len(csproj_dirs) == 1:
                    code_root_prefix = csproj_dirs[0]
                elif proj_name and any(k.casefold().startswith(proj_name.casefold() + "/") for k in files_content):
                    code_root_prefix = proj_name

            for i, (hint_file, search, replace) in enumerate(blocks, 1):
                s_clean, r_clean = search.strip(), replace.strip()
                hint = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('/') if hint_file else None

                # Если SEARCH пустой и FILE: не захватился — сами вычисляем путь из namespace и имени класса C#!
                if not s_clean and not hint and r_clean:
                    m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
                    m_cl = re.search(r'\b(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
                    if m_cl:
                        cls_n = m_cl.group(1)
                        if m_ns:
                            ns_parts = m_ns.group(1).split('.')
                            if proj_name and ns_parts[0].casefold() == proj_name.casefold():
                                ns_parts = ns_parts[1:]
                            hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
                        else:
                            hint = f"{cls_n}.cs"

                # Авто-привязка пути к папке проекта (.csproj), чтобы файлы не создавались в корне решения (.sln)
                if hint:
                    if code_root_prefix and not hint.casefold().startswith(code_root_prefix.casefold() + "/"):
                        # Если ранее этот файл был ошибочно создан в корне решения — удаляем ошибочный дубликат!
                        wrong_abs = os.path.join(self.active_project, hint)
                        if os.path.isfile(wrong_abs):
                            try:
                                os.remove(wrong_abs)
                                files_content.pop(hint, None)
                                os.removedirs(os.path.dirname(wrong_abs))
                            except Exception:
                                pass
                        hint = f"{code_root_prefix}/{hint}"

                    # Ищем точное совпадение с существующим файлом без учета регистра
                    for existing_k in list(files_content.keys()):
                        if existing_k.casefold() == hint.casefold() or existing_k.casefold().endswith("/" + hint.casefold()):
                            if not code_root_prefix or existing_k.casefold().startswith(code_root_prefix.casefold() + "/"):
                                hint = existing_k
                                break

                order = list(files_content.keys())
                if hint and not s_clean:
                    if hint in files_content and files_content[hint].strip() == r_clean:
                        already += 1
                        log_entries.append((f"ℹ️ #{i} -> [{hint}] — УЖЕ СУЩЕСТВУЕТ С ЭТИМ КОДОМ\n", "log_info"))
                        continue
                    is_new = hint not in files_content
                    old_c = files_content.get(hint, "")
                    files_content[hint] = r_clean + '\n'
                    self.modified_files.add(hint)
                    self.file_diffs.setdefault(hint, []).append((old_c, r_clean))
                    applied += 1
                    act = "СОЗДАН НОВЫЙ ФАЙЛ!" if is_new else "ФАЙЛ ПЕРЕЗАПИСАН!"
                    log_entries.append((f"✅ #{i} -> [{hint}] — {act}\n", "log_ok"))
                    continue
                elif hint and hint in files_content:
                    order.remove(hint)
                    order.insert(0, hint)

                found_in = None
                for fname in order:
                    c = files_content[fname]
                    if s_clean and s_clean in c:
                        files_content[fname] = c.replace(s_clean, r_clean, 1)
                        found_in = fname
                        break
                    elif s_clean and (m := re.search(make_flexible_regex(s_clean), c)):
                        st = m.start()
                        while st > 0 and c[st - 1] in (' ', '\t'):
                            st -= 1
                        files_content[fname] = c[:st] + r_clean + c[m.end():]
                        found_in = fname
                        break

                if found_in:
                    self.modified_files.add(found_in)
                    self.file_diffs.setdefault(found_in, []).append((s_clean, r_clean))
                    applied += 1
                    log_entries.append((f"✅ #{i} -> [{found_in}] — {'УДАЛЕН' if not r_clean else 'ЗАМЕНЕН'}\n", "log_ok"))
                else:
                    is_alr = False
                    if r_clean:
                        for fname in order:
                            if r_clean in files_content[fname] or re.search(make_flexible_regex(r_clean), files_content[fname]):
                                already += 1
                                is_alr = True
                                log_entries.append((f"ℹ️ #{i} -> [{fname}] — УЖЕ ПРИМЕНЕН ранее\n", "log_info"))
                                break
                    if not is_alr:
                        failed += 1
                        if hint:
                            failed_files.add(hint)
                        log_entries.append((f"❌ #{i} {f'[{hint}] ' if hint else ''}— НЕ ПРИМЕНЕН!\n", "log_err"))
                        log_entries.append((f"   ↳ Причина: {self._diagnose_failure(hint, s_clean, r_clean, files_content)}\n", "log_reason"))
        else:
            all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
            if not all_defs:
                now_t = datetime.now().strftime("%H:%M:%S")
                self.log_write(f"\n🕒 [{now_t}] ❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
                return
            log_entries.append(("🧠 УМНАЯ ЗАМЕНА ЦЕЛЫХ КЛАССОВ / ФУНКЦИЙ\n", "log_head"))
            for idx, d in enumerate(all_defs, 1):
                match_info = None
                for fname, struct in self.struct_cache.items():
                    for item in struct:
                        if item['raw_name'] == d['name'] and item['kind'] == d['kind']:
                            match_info = (fname, item)
                            break
                    if match_info:
                        break
                if not match_info:
                    failed += 1
                    log_entries.append((f"❌ #{idx} [{d['kind']} {d['name']}] — НЕ НАЙДЕН в проекте!\n", "log_err"))
                    continue
                fname, item = match_info
                lines = files_content[fname].split('\n')
                st, en = item['start'] - 1, item['end']
                if d['has_decorators']:
                    while st > 0 and lines[st - 1].strip().startswith(('@', '[')):
                        st -= 1
                orig_l = lines[item['start'] - 1]
                adj_new = reindent_code(d['code'], orig_l[:len(orig_l) - len(orig_l.lstrip())])
                self.file_diffs.setdefault(fname, []).append(('\n'.join(lines[st:en]), adj_new))
                files_content[fname] = '\n'.join(lines[:st] + adj_new.split('\n') + lines[en:])
                self.modified_files.add(fname)
                self.modified_methods.setdefault(fname, set()).add(d['name'])
                applied += 1
                log_entries.append((f"✅ #{idx} [{fname}] -> {d['kind']} {d['name']} — ЗАМЕНЕН ЦЕЛИКОМ!\n", "log_ok"))

        for fname in self.modified_files:
            abs_p = os.path.join(self.active_project, fname)
            if fname in orig_snapshot:
                self.last_backups[abs_p] = orig_snapshot[fname]
            os.makedirs(os.path.dirname(abs_p) or '.', exist_ok=True)
            with open(abs_p, 'w', encoding='utf-8') as f:
                f.write(files_content[fname])

        if self.modified_files:
            # Обновляем метку времени .csproj, чтобы Visual Studio мгновенно увидела все новые папки и .cs файлы!
            for k in files_content:
                if k.endswith(".csproj"):
                    try:
                        os.utime(os.path.join(self.active_project, k), None)
                    except Exception:
                        pass
            self._append_to_changes_file(applied, failed)

        now_t = datetime.now().strftime("%H:%M:%S")
        if self.log_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 70 + "\n", "log_head")
        self.log_write(f"🕒 [{now_t}] 📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
        self.log_write(f"🟢 Измененные файлы: {', '.join(sorted(self.modified_files)) or 'нет'}\n", "log_ok")
        if failed_files:
            self.log_write(f"🔴 Файлы с ошибками: {', '.join(sorted(failed_files))}\n", "log_err")
        self.log_write("-" * 70 + "\n", "log_head")
        for msg, tag in log_entries:
            self.log_write(msg, tag)

        self.reload_project()
        if self.file_diffs:
            self.open_changes_log_here()
        self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")

    def undo_last_apply(self):
        if not self.last_backups:
            messagebox.showinfo("Откат", "Нет изменений для отката.")
            return
        for abs_p, old_c in self.last_backups.items():
            with open(abs_p, "w", encoding="utf-8") as f:
                f.write(old_c)
        cnt = len(self.last_backups)
        self.last_backups.clear()
        self.modified_files.clear()
        self.modified_methods.clear()
        self.file_diffs.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self._processed_signatures.clear()
        self.reload_project()
        self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")


if __name__ == "__main__":
    app = AIBridgeApp()
    app.mainloop()