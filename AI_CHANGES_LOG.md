## ⚡ Изменения от 2026-12-07 13:16:46
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- if query:
-                 q_low, l_low, pos = query.casefold(), line.casefold(), 0
-                 while (idx := l_low.find(q_low, pos)) != -1:
-                     self.editor.tag_add("search_hit", f"{ln}.{idx}", f"{ln}.{idx + len(query)}")
-                     pos = idx + len(query)
+ if q_rx:
+                 for m in q_rx.finditer(code):
+                     self.editor.tag_add("search_hit", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")
```

---

## ⚡ Изменения от 2026-12-07 13:16:45
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- query = self.search_var.get().strip()
-         for offset, line in enumerate(lines):
+ q_rx = self._build_search_regex(self.search_var.get().strip())
+         for offset, line in enumerate(lines):
```

---

## ⚡ Изменения от 2026-12-07 13:16:36
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def run_class_search(self):
-         self.search_tree.delete(*self.search_tree.get_children())
-         query = self.search_var.get().strip()
-         q_cf = query.casefold()
-         found_count = 0
-         for rel_path, classes in self.struct_cache.items():
-             content = self.files_cache.get(rel_path, "")
-             if query and q_cf not in content.casefold() and q_cf not in rel_path.casefold():
-                 continue
-             lines = content.split('\n')
-             for cls in classes:
-                 cls_code = "\n".join(lines[cls['start'] - 1:cls['end']])
-                 if not query:
-                     hits = 0
-                     first_hit_ln = cls['start']
-                 else:
-                     if q_cf not in cls['raw_name'].casefold() and q_cf not in cls_code.casefold():
-                         continue
-                     hit_lines = [ln for ln in range(cls['start'], min(cls['end'] + 1, len(lines) + 1)) if q_cf in lines[ln - 1].casefold()]
-                     hits = len(hit_lines)
-                     first_hit_ln = hit_lines[0] if hit_lines else cls['start']
-                 found_count += 1
-                 badge = f" ({hits} совп.)" if query and hits > 0 else ""
-                 node_id = self.search_tree.insert(
-                     "", tk.END,
-                     text=f"📦 {cls['raw_name']}{badge}",
-                     values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
-                     open=True, tags=("cls_hit",)
-                 )
-                 self.search_tree.insert(
-                     node_id, tk.END,
-                     text=f"   ↳ {rel_path} (стр. {cls['start']}-{cls['end']})",
-                     values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
-                     tags=("cls_path",)
-                 )
-         if query:
-             self.search_count_lbl.config(text=f"Найдено классов с «{query}»: {found_count} шт.", fg="#4ec9b0" if found_count else "#f48771")
-         else:
-             self.search_count_lbl.config(text=f"Все классы проекта: {found_count} шт. (введите слово для фильтра)", fg="#999999")
+ def _build_search_regex(self, query: str):
+         if not query:
+             return None
+         esc = re.escape(query)
+         if self.search_whole_var.get():
+             esc = rf'(?<![A-Za-z0-9_А-Яа-яЁё]){esc}(?![A-Za-z0-9_А-Яа-яЁё])'
+         flags = 0 if self.search_case_var.get() else re.IGNORECASE
+         return re.compile(esc, flags)
+     def on_search_options_changed(self):
+         self.run_class_search()
+         self._refresh_editor_search_highlights()
+     def _refresh_editor_search_highlights(self):
+         self.editor.tag_remove("search_hit", "1.0", tk.END)
+         q_rx = self._build_search_regex(self.search_var.get().strip())
+         if not q_rx:
+             return
+         for ln, line in enumerate(self.editor.get("1.0", tk.END).split('\n'), 1):
+             m_num = re.match(r'^(\s*\d+\s*\|)', line)
+             col0 = m_num.end() if m_num else 0
+             for m in q_rx.finditer(line[col0:]):
+                 self.editor.tag_add("search_hit", f"{ln}.{col0 + m.start()}", f"{ln}.{col0 + m.end()}")
+     def on_editor_double_click(self, event):
+         """Выделяет строго одно чистое слово (без точек, скобок и кавычек) и при Умном поиске сразу ищет его."""
+         idx = self.editor.index(f"@{event.x},{event.y}")
+         line_no_str, col_str = idx.split('.')
+         col = int(col_str)
+         line_text = self.editor.get(f"{line_no_str}.0", f"{line_no_str}.end")
+         word_ch = re.compile(r'[A-Za-z0-9_А-Яа-яЁё]')
+         if col >= len(line_text) or not word_ch.match(line_text[col]):
+             if col > 0 and word_ch.match(line_text[col - 1]):
+                 col -= 1
+             else:
+                 return "break"
+         left, right = col, col
+         while left > 0 and word_ch.match(line_text[left - 1]):
+             left -= 1
+         while right < len(line_text) and word_ch.match(line_text[right]):
+             right += 1
+         word = line_text[left:right]
+         if not word:
+             return "break"
+         self.editor.tag_remove("sel", "1.0", tk.END)
+         self.editor.tag_add("sel", f"{line_no_str}.{left}", f"{line_no_str}.{right}")
+         self.editor.mark_set("insert", f"{line_no_str}.{right}")
+         if self.smart_search_var.get() and not word.isdigit():
+             self.search_var.set(word)
+             if self._search_after_id:
+                 self.after_cancel(self._search_after_id)
+                 self._search_after_id = None
+             self.run_class_search()
+             self._refresh_editor_search_highlights()
+             self.status_var.set(f"✨ Умный поиск по слову: «{word}»")
+         return "break"
+     def run_class_search(self):
+         self.search_tree.delete(*self.search_tree.get_children())
+         query = self.search_var.get().strip()
+         q_rx = self._build_search_regex(query)
+         found_count = 0
+         for rel_path, classes in self.struct_cache.items():
+             content = self.files_cache.get(rel_path, "")
+             if q_rx and not q_rx.search(content) and not q_rx.search(rel_path):
+                 continue
+             lines = content.split('\n')
+             short_file = os.path.basename(rel_path)
+             for cls in classes:
+                 cls_code = "\n".join(lines[cls['start'] - 1:cls['end']])
+                 hit_lines = []
+                 if not q_rx:
+                     first_hit_ln = cls['start']
+                 else:
+                     if not q_rx.search(cls['raw_name']) and not q_rx.search(cls_code):
+                         continue
+                     hit_lines = [
+                         (ln, lines[ln - 1].strip())
+                         for ln in range(cls['start'], min(cls['end'] + 1, len(lines) + 1))
+                         if q_rx.search(lines[ln - 1])
+                     ]
+                     first_hit_ln = hit_lines[0][0] if hit_lines else cls['start']
+                 found_count += 1
+                 badge = f" ({len(hit_lines)} совп.)" if q_rx and hit_lines else ""
+                 # Все классы по умолчанию СВЕРНУТЫ (open=False); клик открывает файл на 1-м совпадении
+                 cls_node = self.search_tree.insert(
+                     "", tk.END,
+                     text=f"📦 {cls['raw_name']}{badge} — {short_file}",
+                     values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
+                     open=False, tags=("cls_hit",)
+                 )
+                 # Строка файла внутри раскрытого класса (клик также открывает 1-е совпадение)
+                 self.search_tree.insert(
+                     cls_node, tk.END,
+                     text=f"📄 {rel_path} (стр. {cls['start']}-{cls['end']})",
+                     values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
+                     tags=("cls_path",)
+                 )
+                 # Если ссылок больше 4 — прячем их в отдельный выпадающий список (свернут по умолчанию)
+                 if hit_lines:
+                     if len(hit_lines) > 4:
+                         links_parent = self.search_tree.insert(
+                             cls_node, tk.END,
+                             text=f"📂 Ссылки в классе ({len(hit_lines)} шт.)",
+                             values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
+                             open=False, tags=("cls_group",)
+                         )
+                     else:
+                         links_parent = cls_node
+                     for ln, snippet in hit_lines:
+                         short_snip = snippet if len(snippet) <= 46 else snippet[:43] + "..."
+                         self.search_tree.insert(
+                             links_parent, tk.END,
+                             text=f"🔗 стр. {ln}: {short_snip}",
+                             values=(rel_path, cls['start'], cls['end'], ln, cls['raw_name']),
+                             tags=("cls_link",)
+                         )
+         if query:
+             self.search_count_lbl.config(text=f"Найдено классов с «{query}»: {found_count} шт.", fg="#4ec9b0" if found_count else "#f48771")
+         else:
+             self.search_count_lbl.config(text=f"Все классы проекта: {found_count} шт. (введите слово или 2x клик)", fg="#999999")
```

---

## ⚡ Изменения от 2026-12-07 13:16:30
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- tk.Button(s_box, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=lambda: self.search_var.set(""), cursor="hand2").pack(side=tk.RIGHT)
-         self.search_count_lbl = tk.Label(right_frame, text="Введите слово — покажу классы, где оно есть", bg="#252526", fg="#999999", font=("Segoe UI", 8), anchor="w", padx=10)
-         self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(0, 4))
-         s_scroll = ttk.Scrollbar(right_frame)
-         s_scroll.pack(side=tk.RIGHT, fill=tk.Y)
-         self.search_tree = ttk.Treeview(right_frame, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
-         self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=4)
-         s_scroll.config(command=self.search_tree.yview)
-         self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 10, "bold"))
-         self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
-         self.search_tree.bind("<<TreeviewSelect>>", self.on_search_class_click)
+ tk.Button(s_box, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=lambda: self.search_var.set(""), cursor="hand2").pack(side=tk.RIGHT)
+         # Панель опций поиска: Регистр / Слово целиком / Умный поиск (2x клик)
+         opt_frame = tk.Frame(right_frame, bg="#252526", padx=6, pady=2)
+         opt_frame.pack(side=tk.TOP, fill=tk.X)
+         cb_st = {"bg": "#252526", "selectcolor": "#1e1e1e", "activebackground": "#252526", "font": ("Segoe UI", 8, "bold"), "cursor": "hand2"}
+         tk.Checkbutton(opt_frame, text="Aa Регистр", variable=self.search_case_var, fg="#9cdcfe", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Checkbutton(opt_frame, text="Слово целиком", variable=self.search_whole_var, fg="#dcdcaa", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st).pack(side=tk.LEFT, padx=4)
+         tk.Checkbutton(opt_frame, text="✨ Умный поиск", variable=self.smart_search_var, fg="#4ec9b0", activeforeground="#7ee787", **cb_st).pack(side=tk.LEFT, padx=4)
+         self.search_count_lbl = tk.Label(right_frame, text="Введите слово или 2x клик по слову в коде", bg="#252526", fg="#999999", font=("Segoe UI", 8), anchor="w", padx=10)
+         self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(2, 4))
+         s_scroll = ttk.Scrollbar(right_frame)
+         s_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.search_tree = ttk.Treeview(right_frame, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
+         self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=4)
+         s_scroll.config(command=self.search_tree.yview)
+         self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
+         self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
+         self.search_tree.tag_configure("cls_group", foreground="#dcdcaa", font=("Segoe UI", 8, "bold"))
+         self.search_tree.tag_configure("cls_link", foreground="#9cdcfe", font=("Consolas", 8))
+         self.search_tree.bind("<<TreeviewSelect>>", self.on_search_class_click)
```

---

## ⚡ Изменения от 2026-12-07 13:16:26
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.editor.bind("<Control-Button-1>", self.on_editor_ctrl_click)
-         self.editor.bind("<F12>", self.on_editor_f12)
-         self.editor.bind("<Button-3>", self.on_editor_right_click)
-         self.bind("<Alt-Left>", lambda e: self.navigate_back())
+ self.editor.bind("<Control-Button-1>", self.on_editor_ctrl_click)
+         self.editor.bind("<Double-Button-1>", self.on_editor_double_click)
+         self.editor.bind("<F12>", self.on_editor_f12)
+         self.editor.bind("<Button-3>", self.on_editor_right_click)
+         self.bind("<Alt-Left>", lambda e: self.navigate_back())
```

---

## ⚡ Изменения от 2026-12-07 13:16:23
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.search_var = tk.StringVar()
-         self._search_after_id = None
-         self._last_seen_clipboard = ""
-         self.current_file = None
-         self.current_line = 1
-         self.nav_history = []
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.search_var = tk.StringVar()
+         self.search_case_var = tk.BooleanVar(value=False)
+         self.search_whole_var = tk.BooleanVar(value=False)
+         self.smart_search_var = tk.BooleanVar(value=True)
+         self._search_after_id = None
+         self._last_seen_clipboard = ""
+         self.current_file = None
+         self.current_line = 1
+         self.nav_history = []
```

---

## ⚡ Изменения от 2026-12-07 13:05:39
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def _open_file_in_editor(self, rel_path: str, target_line: int = 1):
-         content = self.files_cache.get(rel_path)
-         if content is None:
-             abs_p = os.path.join(self.active_project, rel_path)
-             if not os.path.exists(abs_p):
-                 return
-             with open(abs_p, "r", encoding="utf-8") as f:
-                 content = f.read().replace('\r\n', '\n')
-         self.editor.delete("1.0", tk.END)
-         if rel_path in self.file_diffs and self.file_diffs[rel_path]:
-             self.view_mode_lbl.config(text=f"⚡ Diff + Код: {rel_path} (стр. {target_line})")
-             self.editor.insert(tk.END, f"=== ⚡ ПОСЛЕДНИЕ ИЗМЕНЕНИЯ В {rel_path} ===\n", "header")
-             for idx, (s_blk, r_blk) in enumerate(self.file_diffs[rel_path], 1):
-                 self.editor.insert(tk.END, f"--- Блок #{idx} ---\n", "header")
-                 for l in s_blk.split('\n'):
-                     if l:
-                         self.editor.insert(tk.END, f"- {l}\n", "diff_del")
-                 for l in r_blk.split('\n'):
-                     if l:
-                         self.editor.insert(tk.END, f"+ {l}\n", "diff_add")
-             self.editor.insert(tk.END, f"\n{'='*70}\n=== 📄 КОД ФАЙЛА: {rel_path} ===\n\n", "header")
-         else:
-             self.view_mode_lbl.config(text=f"📄 {rel_path} (стр. {target_line})")
-         start_hl = int(self.editor.index(tk.END).split('.')[0])
-         target_idx = "1.0"
-         for i, l in enumerate(content.split('\n'), 1):
-             curr = self.editor.index(tk.END)
-             if i == target_line:
-                 target_idx = curr
-                 self.editor.insert(tk.END, f"{i:4d} | {l}\n", "highlight_line")
-             else:
-                 self.editor.insert(tk.END, f"{i:4d} | {l}\n")
-         self._highlight_code_in_editor(start_line=start_hl)
-         self.editor.see(target_idx)
+ def _open_file_in_editor(self, rel_path: str, target_line: int = 1, save_history: bool = True):
+         content = self.files_cache.get(rel_path)
+         if content is None:
+             abs_p = os.path.join(self.active_project, rel_path)
+             if not os.path.exists(abs_p):
+                 return
+             with open(abs_p, "r", encoding="utf-8") as f:
+                 content = f.read().replace('\r\n', '\n')
+         if save_history and self.current_file and (self.current_file != rel_path or self.current_line != target_line):
+             self.nav_history.append((self.current_file, self.current_line))
+             if len(self.nav_history) > 50:
+                 self.nav_history.pop(0)
+         self.current_file = rel_path
+         self.current_line = target_line
+         self.editor.delete("1.0", tk.END)
+         if rel_path in self.file_diffs and self.file_diffs[rel_path]:
+             self.view_mode_lbl.config(text=f"⚡ Diff + Код: {rel_path} (стр. {target_line})")
+             self.editor.insert(tk.END, f"=== ⚡ ПОСЛЕДНИЕ ИЗМЕНЕНИЯ В {rel_path} ===\n", "header")
+             for idx, (s_blk, r_blk) in enumerate(self.file_diffs[rel_path], 1):
+                 self.editor.insert(tk.END, f"--- Блок #{idx} ---\n", "header")
+                 for l in s_blk.split('\n'):
+                     if l:
+                         self.editor.insert(tk.END, f"- {l}\n", "diff_del")
+                 for l in r_blk.split('\n'):
+                     if l:
+                         self.editor.insert(tk.END, f"+ {l}\n", "diff_add")
+             self.editor.insert(tk.END, f"\n{'='*70}\n=== 📄 КОД ФАЙЛА: {rel_path} ===\n\n", "header")
+         else:
+             self.view_mode_lbl.config(text=f"📄 {rel_path} (стр. {target_line})  |  Ctrl+Клик по методу — к реализации")
+         start_hl = int(self.editor.index(tk.END).split('.')[0])
+         target_idx = "1.0"
+         for i, l in enumerate(content.split('\n'), 1):
+             curr = self.editor.index(tk.END)
+             if i == target_line:
+                 target_idx = curr
+                 self.editor.insert(tk.END, f"{i:4d} | {l}\n", "highlight_line")
+             else:
+                 self.editor.insert(tk.END, f"{i:4d} | {l}\n")
+         self._highlight_code_in_editor(start_line=start_hl)
+         # Прокручиваем так, чтобы нужная строка оказалась ближе к центру экрана
+         t_ln = int(target_idx.split('.')[0])
+         self.editor.see(f"{max(1, t_ln - 6)}.0")
+         self.editor.see(f"{t_ln + 8}.0")
+         self.editor.see(target_idx)
+     # ================= ПЕРЕХОД К РЕАЛИЗАЦИИ МЕТОДА / КЛАССА (CTRL+КЛИК / F12) =================
+     def _get_symbol_at_index(self, tk_index: str) -> tuple[str, int]:
+         line_no_str, col_str = self.editor.index(tk_index).split('.')
+         col = int(col_str)
+         line_text = self.editor.get(f"{line_no_str}.0", f"{line_no_str}.end")
+         # Узнаем реальный номер строки в файле (из префикса "  25 | ")
+         m_num = re.match(r'^\s*(\d+)\s*\|', line_text)
+         file_ln = int(m_num.group(1)) if m_num else self.current_line
+         if col >= len(line_text) or not re.match(r'[A-Za-z0-9_]', line_text[col]):
+             if col > 0 and re.match(r'[A-Za-z0-9_]', line_text[col - 1]):
+                 col -= 1
+             else:
+                 return "", file_ln
+         left, right = col, col
+         while left > 0 and re.match(r'[A-Za-z0-9_]', line_text[left - 1]):
+             left -= 1
+         while right < len(line_text) and re.match(r'[A-Za-z0-9_]', line_text[right]):
+             right += 1
+         return line_text[left:right], file_ln
+     def _find_symbol_definitions(self, symbol: str) -> list[tuple[str, int, str]]:
+         """Ищет реализацию метода или класса сначала в текущем файле, затем по всему проекту."""
+         results = []
+         seen = set()
+         file_order = list(self.struct_cache.keys())
+         if self.current_file in file_order:
+             file_order.remove(self.current_file)
+             file_order.insert(0, self.current_file)
+         # 1. Поиск в распарсенной структуре классов и методов
+         for rel_path in file_order:
+             for item in self.struct_cache.get(rel_path, []):
+                 if item['raw_name'] == symbol:
+                     key = (rel_path, item['start'])
+                     if key not in seen:
+                         seen.add(key)
+                         results.append((rel_path, item['start'], item['name']))
+                 for sub in item.get('children', []):
+                     if sub['raw_name'] == symbol:
+                         key = (rel_path, sub['start'])
+                         if key not in seen:
+                             seen.add(key)
+                             results.append((rel_path, sub['start'], f"{item['raw_name']}.{sub['raw_name']}()"))
+         # 2. Дополнительный поиск (локальные функции, методы без модификаторов, свойства, JS функции)
+         all_files = list(self.files_cache.keys())
+         if self.current_file in all_files:
+             all_files.remove(self.current_file)
+             all_files.insert(0, self.current_file)
+         def_rx = re.compile(
+             rf'^\s*(?:async\s+)?(?:def|function)\s+{re.escape(symbol)}\s*\(|'
+             rf'^\s*(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new)\s+)*'
+             rf'(?:[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\s]*\s+){re.escape(symbol)}\s*\('
+         )
+         for rel_path in all_files:
+             content = self.files_cache.get(rel_path, "")
+             if symbol not in content:
+                 continue
+             for ln, line in enumerate(content.split('\n'), 1):
+                 if symbol in line and def_rx.match(line):
+                     key = (rel_path, ln)
+                     if key not in seen:
+                         seen.add(key)
+                         results.append((rel_path, ln, f"🔧 {symbol}()"))
+         return results
+     def _jump_to_symbol_at_index(self, tk_index: str, popup_x: int = None, popup_y: int = None):
+         symbol, curr_file_ln = self._get_symbol_at_index(tk_index)
+         if not symbol or len(symbol) < 2:
+             self.status_var.set("ℹ️ Наведите/кликните на название метода или класса (Ctrl+Клик или F12).")
+             return
+         matches = self._find_symbol_definitions(symbol)
+         if not matches:
+             self.status_var.set(f"🔍 Реализация «{symbol}» не найдена в файлах проекта (возможно, это встроенный метод).")
+             return
+         # Убираем саму текущую строку, если есть другие совпадения
+         other_matches = [m for m in matches if not (m[0] == self.current_file and m[1] == curr_file_ln)]
+         if not other_matches:
+             self.status_var.set(f"ℹ️ Вы уже находитесь на реализации «{symbol}» (стр. {curr_file_ln}).")
+             return
+         if len(other_matches) == 1:
+             target_file, target_ln, label = other_matches[0]
+             self.current_line = curr_file_ln
+             self._open_file_in_editor(target_file, target_line=target_ln, save_history=True)
+             self.status_var.set(f"➡️ Переход к реализации: {label} -> {target_file} (стр. {target_ln})")
+         else:
+             # Если реализаций несколько (например, Index() в разных контроллерах) — показываем меню выбора!
+             pick_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+             for target_file, target_ln, label in other_matches[:15]:
+                 pick_menu.add_command(
+                     label=f"➡️ {label}   [{target_file} : стр. {target_ln}]",
+                     command=lambda tf=target_file, tl=target_ln, lb=label: (
+                         setattr(self, 'current_line', curr_file_ln),
+                         self._open_file_in_editor(tf, target_line=tl, save_history=True),
+                         self.status_var.set(f"➡️ Переход: {lb} -> {tf} (стр. {tl})")
+                     )
+                 )
+             px = popup_x if popup_x is not None else self.winfo_pointerx()
+             py = popup_y if popup_y is not None else self.winfo_pointery()
+             pick_menu.post(px, py)
+     def on_editor_ctrl_click(self, event):
+         idx = self.editor.index(f"@{event.x},{event.y}")
+         self._jump_to_symbol_at_index(idx, event.x_root, event.y_root)
+         return "break"
+     def on_editor_f12(self, event):
+         self._jump_to_symbol_at_index("insert")
+         return "break"
+     def on_editor_right_click(self, event):
+         idx = self.editor.index(f"@{event.x},{event.y}")
+         self.editor.mark_set("insert", idx)
+         self.editor_menu.post(event.x_root, event.y_root)
+     def goto_definition_at_cursor(self):
+         self._jump_to_symbol_at_index("insert")
+     def navigate_back(self):
+         while self.nav_history:
+             prev_file, prev_line = self.nav_history.pop()
+             if prev_file in self.files_cache or (self.active_project and os.path.exists(os.path.join(self.active_project, prev_file))):
+                 self._open_file_in_editor(prev_file, target_line=prev_line, save_history=False)
+                 self.status_var.set(f"◀ Возврат назад: {prev_file} (стр. {prev_line})")
+                 return
+         self.status_var.set("ℹ️ История переходов пуста.")
```

---

## ⚡ Изменения от 2026-12-07 13:05:17
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- ed_top = tk.Frame(editor_frame, bg="#252526")
-         ed_top.pack(side=tk.TOP, fill=tk.X)
-         self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 10, "bold"), padx=12, pady=6)
-         self.view_mode_lbl.pack(side=tk.LEFT)
-         tk.Button(ed_top, text="Показать Шпаргалку", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)
-         ed_scroll_y = ttk.Scrollbar(editor_frame)
-         ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
-         ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
-         ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
-         self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=ed_scroll_y.set, xscrollcommand=ed_scroll_x.set, wrap=tk.NONE)
-         self.editor.pack(fill=tk.BOTH, expand=True)
-         ed_scroll_y.config(command=self.editor.yview)
-         ed_scroll_x.config(command=self.editor.xview)
+ ed_top = tk.Frame(editor_frame, bg="#252526")
+         ed_top.pack(side=tk.TOP, fill=tk.X)
+         tk.Button(ed_top, text="◀ Назад", bg="#333337", fg="#dcdcdc", activebackground="#45454a", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.navigate_back, cursor="hand2").pack(side=tk.LEFT, padx=(6, 2), pady=4)
+         tk.Button(ed_top, text="➡️ К реализации (F12)", bg="#0e639c", fg="#ffffff", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.goto_definition_at_cursor, cursor="hand2").pack(side=tk.LEFT, padx=(2, 6), pady=4)
+         self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 9, "bold"), padx=6, pady=6)
+         self.view_mode_lbl.pack(side=tk.LEFT)
+         tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)
+         ed_scroll_y = ttk.Scrollbar(editor_frame)
+         ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
+         ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
+         ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
+         self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=ed_scroll_y.set, xscrollcommand=ed_scroll_x.set, wrap=tk.NONE)
+         self.editor.pack(fill=tk.BOTH, expand=True)
+         ed_scroll_y.config(command=self.editor.yview)
+         ed_scroll_x.config(command=self.editor.xview)
+         self.editor.bind("<Control-Button-1>", self.on_editor_ctrl_click)
+         self.editor.bind("<F12>", self.on_editor_f12)
+         self.editor.bind("<Button-3>", self.on_editor_right_click)
+         self.bind("<Alt-Left>", lambda e: self.navigate_back())
+         self.editor_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.editor_menu.add_command(label="➡️ Перейти к реализации (Ctrl+Клик / F12)", command=self.goto_definition_at_cursor)
+         self.editor_menu.add_command(label="◀ Назад (Alt+←)", command=self.navigate_back)
+         self.editor_menu.add_separator()
+         self.editor_menu.add_command(label="📋 Копировать выделенное", command=lambda: self.editor.event_generate("<<Copy>>"))
```

---

## ⚡ Изменения от 2026-12-07 13:05:11
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.search_var = tk.StringVar()
-         self._search_after_id = None
-         self._last_seen_clipboard = ""
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.search_var = tk.StringVar()
+         self._search_after_id = None
+         self._last_seen_clipboard = ""
+         self.current_file = None
+         self.current_line = 1
+         self.nav_history = []
```

---

