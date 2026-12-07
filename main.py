import os
import re
import ast
import json
from datetime import datetime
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

СПОСОБ А (Точечные правки через SEARCH/REPLACE):
FILE: путь/к/файлу.cs
```csharp
<<<<<<< SEARCH
(точные старые строчки кода из файла)
=======
(новые строчки кода)
>>>>>>> REPLACE
```
• Создать новый файл: оставь блок между SEARCH и ======= пустым.
• Удалить код: оставь блок между ======= и REPLACE пустым.

СПОСОБ Б (Умная замена целого класса / функции):
Просто напиши обновленный класс (class Name...) или функцию (def name...) целиком в блоке кода — программа сама найдет нужный файл проекта и заменит этот класс!
===================================================================
Мое задание: """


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
        self._search_after_id = None
        self._last_seen_clipboard = ""

        self._setup_styles()
        self._build_ui()
        self._load_config()

        self._last_seen_clipboard = self.get_clipboard()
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

    def _watch_clipboard(self):
        if self.auto_apply_var.get():
            clip = self.get_clipboard()
            if clip and clip != self._last_seen_clipboard:
                self._last_seen_clipboard = clip
                norm = clip.replace('\r\n', '\n')
                if "ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ" not in norm:
                    if re.search(r'^<{5,}\s*SEARCH[ \t]*\n.*?^={5,}[ \t]*\n.*?^>{5,}\s*REPLACE', norm, re.DOTALL | re.MULTILINE):
                        self.apply_from_clipboard()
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
        tk.Button(toolbar, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)

        # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
        main_paned = tk.PanedWindow(self, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
        main_paned.pack(fill=tk.BOTH, expand=True)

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
        main_paned.add(center_paned, minsize=450, width=780)

        editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
        center_paned.add(editor_frame, minsize=260, height=520)

        ed_top = tk.Frame(editor_frame, bg="#252526")
        ed_top.pack(side=tk.TOP, fill=tk.X)
        self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 10, "bold"), padx=12, pady=6)
        self.view_mode_lbl.pack(side=tk.LEFT)
        tk.Button(ed_top, text="Показать Шпаргалку", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)

        ed_scroll_y = ttk.Scrollbar(editor_frame)
        ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
        ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=ed_scroll_y.set, xscrollcommand=ed_scroll_x.set, wrap=tk.NONE)
        self.editor.pack(fill=tk.BOTH, expand=True)
        ed_scroll_y.config(command=self.editor.yview)
        ed_scroll_x.config(command=self.editor.xview)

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

        self.search_count_lbl = tk.Label(right_frame, text="Введите слово — покажу классы, где оно есть", bg="#252526", fg="#999999", font=("Segoe UI", 8), anchor="w", padx=10)
        self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(0, 4))

        s_scroll = ttk.Scrollbar(right_frame)
        s_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.search_tree = ttk.Treeview(right_frame, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
        self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=4)
        s_scroll.config(command=self.search_tree.yview)

        self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 10, "bold"))
        self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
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

    def run_class_search(self):
        self.search_tree.delete(*self.search_tree.get_children())
        query = self.search_var.get().strip()
        q_cf = query.casefold()
        found_count = 0

        for rel_path, classes in self.struct_cache.items():
            content = self.files_cache.get(rel_path, "")
            if query and q_cf not in content.casefold() and q_cf not in rel_path.casefold():
                continue
            lines = content.split('\n')

            for cls in classes:
                cls_code = "\n".join(lines[cls['start'] - 1:cls['end']])
                if not query:
                    hits = 0
                    first_hit_ln = cls['start']
                else:
                    if q_cf not in cls['raw_name'].casefold() and q_cf not in cls_code.casefold():
                        continue
                    hit_lines = [ln for ln in range(cls['start'], min(cls['end'] + 1, len(lines) + 1)) if q_cf in lines[ln - 1].casefold()]
                    hits = len(hit_lines)
                    first_hit_ln = hit_lines[0] if hit_lines else cls['start']

                found_count += 1
                badge = f" ({hits} совп.)" if query and hits > 0 else ""
                node_id = self.search_tree.insert(
                    "", tk.END,
                    text=f"📦 {cls['raw_name']}{badge}",
                    values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                    open=True, tags=("cls_hit",)
                )
                self.search_tree.insert(
                    node_id, tk.END,
                    text=f"   ↳ {rel_path} (стр. {cls['start']}-{cls['end']})",
                    values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                    tags=("cls_path",)
                )

        if query:
            self.search_count_lbl.config(text=f"Найдено классов с «{query}»: {found_count} шт.", fg="#4ec9b0" if found_count else "#f48771")
        else:
            self.search_count_lbl.config(text=f"Все классы проекта: {found_count} шт. (введите слово для фильтра)", fg="#999999")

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
        query = self.search_var.get().strip()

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

            if query:
                q_low, l_low, pos = query.casefold(), line.casefold(), 0
                while (idx := l_low.find(q_low, pos)) != -1:
                    self.editor.tag_add("search_hit", f"{ln}.{idx}", f"{ln}.{idx + len(query)}")
                    pos = idx + len(query)

    def _open_file_in_editor(self, rel_path: str, target_line: int = 1):
        content = self.files_cache.get(rel_path)
        if content is None:
            abs_p = os.path.join(self.active_project, rel_path)
            if not os.path.exists(abs_p):
                return
            with open(abs_p, "r", encoding="utf-8") as f:
                content = f.read().replace('\r\n', '\n')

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
            self.view_mode_lbl.config(text=f"📄 {rel_path} (стр. {target_line})")

        start_hl = int(self.editor.index(tk.END).split('.')[0])
        target_idx = "1.0"
        for i, l in enumerate(content.split('\n'), 1):
            curr = self.editor.index(tk.END)
            if i == target_line:
                target_idx = curr
                self.editor.insert(tk.END, f"{i:4d} | {l}\n", "highlight_line")
            else:
                self.editor.insert(tk.END, f"{i:4d} | {l}\n")

        self._highlight_code_in_editor(start_line=start_hl)
        self.editor.see(target_idx)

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
            except Exception:
                pass
        if not self.projects:
            self.projects.append(cur)
        if not self.active_project or self.active_project not in self.projects:
            self.active_project = self.projects[0]
        self._save_config()
        self._render_project_tabs()
        self.reload_project()

    def _save_config(self):
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump({"projects": self.projects, "active": self.active_project}, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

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

    def _diagnose_failure(self, hint: str | None, s_clean: str, files_content: dict) -> str:
        if not s_clean:
            return "Блок SEARCH пустой и не указан новый файл FILE:."
        if hint and hint not in files_content:
            return f"Файл '{hint}' не существует в папке проекта."
        first_line = next((l.strip() for l in s_clean.split('\n') if l.strip()), "")
        for fname in ([hint] if (hint and hint in files_content) else list(files_content.keys())):
            for ln, line in enumerate(files_content[fname].split('\n'), 1):
                if first_line and first_line in line:
                    return f"1-я строка найдена в [{fname}] (стр. {ln}), но код внутри блока отличается от файла."
        return f"Строка «{first_line[:50]}» не найдена ни в одном файле проекта."

    def apply_from_clipboard(self):
        raw_clip = self.get_clipboard().replace('\r\n', '\n')
        if not raw_clip.strip():
            return
        self.reload_project()
        files_content = dict(self.files_cache)
        orig_snapshot = dict(files_content)
        self.last_backups.clear()
        self.modified_files.clear()
        self.modified_methods.clear()
        self.file_diffs.clear()

        pattern = r'(?:(?:FILE|# === FILE):\s*([^\n]+)\n\s*(?:```[a-zA-Z0-9_+#-]*\n)?)?^<{5,}\s*SEARCH[ \t]*\n(.*?)^={5,}[ \t]*\n(.*?)^>{5,}\s*REPLACE'
        blocks = re.findall(pattern, raw_clip, re.DOTALL | re.MULTILINE)
        applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()

        if blocks:
            log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
            for i, (hint_file, search, replace) in enumerate(blocks, 1):
                s_clean, r_clean = search.strip(), replace.strip()
                hint = hint_file.strip().strip('`*# ').replace('\\', '/') if hint_file else None
                order = list(files_content.keys())
                if hint and hint in files_content:
                    order.remove(hint)
                    order.insert(0, hint)
                elif hint and not s_clean and hint not in files_content:
                    files_content[hint] = r_clean + '\n'
                    self.modified_files.add(hint)
                    self.file_diffs.setdefault(hint, []).append(("", r_clean))
                    applied += 1
                    log_entries.append((f"✅ #{i} -> [{hint}] — СОЗДАН НОВЫЙ ФАЙЛ!\n", "log_ok"))
                    continue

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
                        log_entries.append((f"   ↳ Причина: {self._diagnose_failure(hint, s_clean, files_content)}\n", "log_reason"))
        else:
            all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
            if not all_defs:
                self.clear_log()
                self.log_write("❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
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
            self._append_to_changes_file(applied, failed)

        self.clear_log()
        self.log_write(f"📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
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
        self.reload_project()
        self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")


if __name__ == "__main__":
    app = AIBridgeApp()
    app.mainloop()