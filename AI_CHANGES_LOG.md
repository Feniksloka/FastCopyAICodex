## ⚡ Изменения от 2026-12-14 14:10:08
**Файлы (1):** main.py | **Применено:** 3 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._search_after_id = None
-         self._last_seen_clipboard = ""
-         self.current_file = None
+ self._search_after_id = None
+         self._last_seen_clipboard = ""
+         self._last_collected_bundle = ""
+         self.current_file = None
```

```diff
@@ Изменение #2 @@
- # 2. ПАНЕЛЬ КНОПОК
-         toolbar = tk.Frame(self, bg="#252526", pady=7, padx=10)
-         self.toolbar = toolbar
-         toolbar.pack(side=tk.TOP, fill=tk.X)
-         bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
-         tk.Button(toolbar, text="⚡ ПРИМЕНИТЬ ИЗ БУФЕРА", bg="#0e639c", fg="white", activebackground="#1177bb", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 6))
-         tk.Checkbutton(toolbar, text="🟢 Авто-применение", variable=self.auto_apply_var, bg="#252526", fg="#4ec9b0", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(2, 8))
-         tk.Button(toolbar, text="📄 Копировать файл/класс", bg="#68217a", fg="white", activebackground="#823099", command=self.copy_selected_item, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="📋 Весь проект + Шпаргалка", bg="#2ea043", fg="white", activebackground="#3fb950", command=self.copy_project_with_prompt, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(8, 3))
-         tk.Button(toolbar, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=3)
-         tk.Button(toolbar, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=3)
-         tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
+ # 2. ПАНЕЛЬ КНОПОК
+         toolbar = tk.Frame(self, bg="#252526", pady=4, padx=10)
+         self.toolbar = toolbar
+         toolbar.pack(side=tk.TOP, fill=tk.X)
+         bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 4, "cursor": "hand2"}
+         tb_row1 = tk.Frame(toolbar, bg="#252526")
+         tb_row1.pack(side=tk.TOP, fill=tk.X, pady=(0, 3))
+         tb_row2 = tk.Frame(toolbar, bg="#252526")
+         tb_row2.pack(side=tk.TOP, fill=tk.X)
+         tk.Button(tb_row1, text="⚡ ПРИМЕНИТЬ ИЗ БУФЕРА", bg="#0e639c", fg="white", activebackground="#1177bb", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 6))
+         tk.Checkbutton(tb_row1, text="🟢 Авто-применение", variable=self.auto_apply_var, bg="#252526", fg="#4ec9b0", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(2, 8))
+         tk.Button(tb_row1, text="📥 Найти файлы из ответа", bg="#007f7f", fg="white", activebackground="#009e9e", command=self.collect_requested_files_from_clipboard, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row1, text="📄 Копировать файл/класс", bg="#68217a", fg="white", activebackground="#823099", command=self.copy_selected_item, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row1, text="📋 Весь проект + Шпаргалка", bg="#2ea043", fg="white", activebackground="#3fb950", command=self.copy_project_with_prompt, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row1, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row1, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(tb_row2, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=(10, 4))
+         tk.Button(tb_row2, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
```

```diff
@@ Изменение #3 @@
- self.status_var.set(
-             f"📋 Скопирована структура проекта ({len(self.files_cache)} файлов: классы, поля, свойства, методы) + Шпаргалка!")
-     # ================= ОТДЕЛЬНЫЙ ФАЙЛ ИСТОРИИ ИЗМЕНЕНИЙ (AI_CHANGES_LOG.md) =================
+ self.status_var.set(
+             f"📋 Скопирована структура проекта ({len(self.files_cache)} файлов: классы, поля, свойства, методы) + Шпаргалка!")
+     # ================= АВТОСБОР ФАЙЛОВ ПО ЗАПРОСУ ИЗ ОТВЕТА ИИ =================
+     def _guess_code_lang(self, rel_path: str) -> str:
+         ext = os.path.splitext(rel_path)[1].lower()
+         return {
+             '.cs': 'csharp', '.cshtml': 'cshtml', '.razor': 'razor', '.py': 'python',
+             '.js': 'javascript', '.ts': 'typescript', '.tsx': 'tsx', '.jsx': 'jsx',
+             '.html': 'html', '.css': 'css', '.scss': 'scss', '.json': 'json',
+             '.xml': 'xml', '.csproj': 'xml', '.xaml': 'xml', '.config': 'xml',
+             '.sql': 'sql', '.cpp': 'cpp', '.h': 'cpp', '.hpp': 'cpp', '.java': 'java',
+             '.md': 'markdown', '.yml': 'yaml', '.yaml': 'yaml',
+         }.get(ext, '')
+     def _match_dir_hint(self, dir_cand: str, all_dirs: dict[str, str]) -> str | None:
+         norm_d = dir_cand.strip().replace('\\', '/').strip('/')
+         if not norm_d:
+             return None
+         low_d = norm_d.casefold()
+         if low_d in all_dirs:
+             return all_dirs[low_d]
+         suf = [v for k, v in all_dirs.items() if k.endswith('/' + low_d)]
+         if suf:
+             return min(suf, key=len)
+         parts = low_d.split('/')
+         for cut in range(1, len(parts)):
+             sub = '/'.join(parts[cut:])
+             if sub in all_dirs:
+                 return all_dirs[sub]
+             suf = [v for k, v in all_dirs.items() if k.endswith('/' + sub)]
+             if suf:
+                 return min(suf, key=len)
+         return None
+     def _resolve_requested_file_in_keys(
+         self,
+         cand: str,
+         files_keys: list[str],
+         proj_name: str,
+         line_dir: str | None,
+         last_dir: str | None,
+         line_tokens: set[str],
+     ) -> str | None:
+         norm = cand.strip().replace('\\', '/')
+         while norm.startswith(('./', '/')):
+             norm = norm[2:] if norm.startswith('./') else norm[1:]
+         if not norm:
+             return None
+         norm_low = norm.casefold()
+         base_low = os.path.basename(norm).casefold()
+         for k in files_keys:
+             if k.casefold() == norm_low:
+                 return k
+         def pick_best(cands: list[str]) -> str:
+             if len(cands) == 1:
+                 return cands[0]
+             def score(k: str):
+                 d_low = os.path.dirname(k).casefold()
+                 ld_low = line_dir.casefold() if line_dir else ""
+                 prev_low = last_dir.casefold() if last_dir else ""
+                 same_line_dir = 1 if (ld_low and d_low == ld_low) else 0
+                 rel_line_dir = 1 if (ld_low and (d_low.startswith(ld_low + '/') or ld_low.startswith(d_low + '/'))) else 0
+                 dir_parts = {p for p in d_low.split('/') if p}
+                 tok_hits = len(dir_parts & line_tokens)
+                 same_last_dir = 1 if (prev_low and d_low == prev_low) else 0
+                 return (same_line_dir, rel_line_dir, tok_hits, same_last_dir, -k.count('/'), -len(k))
+             return max(cands, key=score)
+         if '/' in norm_low:
+             suffix_hits = [k for k in files_keys if k.casefold().endswith('/' + norm_low)]
+             if suffix_hits:
+                 return pick_best(suffix_hits)
+             parts = norm_low.split('/')
+             for cut in range(1, len(parts)):
+                 sub = '/'.join(parts[cut:])
+                 if '/' not in sub:
+                     same_base = [k for k in files_keys if os.path.basename(k).casefold() == sub]
+                     if len(same_base) == 1:
+                         return same_base[0]
+                     if proj_name and parts[0] == proj_name and same_base:
+                         exact_root = [k for k in same_base if k.casefold() == sub]
+                         if exact_root:
+                             return exact_root[0]
+                         return pick_best(same_base)
+                     break
+                 exact_sub = [k for k in files_keys if k.casefold() == sub]
+                 if exact_sub:
+                     return pick_best(exact_sub)
+                 suf_sub = [k for k in files_keys if k.casefold().endswith('/' + sub)]
+                 if suf_sub:
+                     return pick_best(suf_sub)
+             return None
+         same_base = [k for k in files_keys if os.path.basename(k).casefold() == base_low]
+         if not same_base:
+             return None
+         return pick_best(same_base)
+     def _try_resolve_on_disk(self, cand: str, proj_path: str | None, proj_name: str) -> str | None:
+         if not proj_path or not os.path.isdir(proj_path):
+             return None
+         norm = cand.strip().replace('\\', '/')
+         while norm.startswith(('./', '/')):
+             norm = norm[2:] if norm.startswith('./') else norm[1:]
+         if not norm:
+             return None
+         attempts = [norm]
+         parts = norm.split('/')
+         if len(parts) > 1 and proj_name and parts[0].casefold() == proj_name:
+             attempts.append('/'.join(parts[1:]))
+         for rel_try in attempts:
+             abs_p = os.path.normpath(os.path.join(proj_path, rel_try))
+             try:
+                 if os.path.isfile(abs_p) and os.path.getsize(abs_p) <= MAX_FILE_SIZE:
+                     rel_real = os.path.relpath(abs_p, proj_path).replace('\\', '/')
+                     if not rel_real.startswith('..') and not any(seg in IGNORE_DIRS for seg in rel_real.split('/')):
+                         return rel_real
+             except Exception:
+                 pass
+         return None
+     def _extract_and_resolve_requested_files(
+         self,
+         raw_text: str,
+         proj_path: str | None,
+         files_map: dict[str, str],
+         struct_map: dict | None = None,
+     ) -> tuple[list[str], list[str]]:
+         files_keys = list(files_map.keys())
+         proj_name = os.path.basename(proj_path.rstrip('/\\')).casefold() if proj_path else ""
+         all_dirs = {os.path.dirname(k).casefold(): os.path.dirname(k) for k in files_keys if '/' in k}
+         all_exts = tuple(dict.fromkeys(CODE_EXTS + ('.config', '.yml', '.yaml', '.txt', '.sln', '.props')))
+         ext_pat = "|".join(re.escape(e.lstrip('.')) for e in sorted(all_exts, key=len, reverse=True))
+         mention_rx = re.compile(
+             rf'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))(?![A-Za-z0-9_])',
+             re.IGNORECASE,
+         )
+         dir_rx = re.compile(r'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_.-]+(?:[/\\][A-Za-z0-9_.-]+)+[/\\]?)(?![A-Za-z0-9_.-])')
+         found, seen_found = [], set()
+         missing, seen_missing = [], set()
+         last_dir = None
+         for line in raw_text.split('\n'):
+             line_tokens = {w.casefold() for w in re.findall(r'[A-Za-z0-9_]{2,}', line)}
+             line_dir = None
+             for dm in dir_rx.finditer(line):
+                 before_d = line[max(0, dm.start() - 8):dm.start()].lower()
+                 if before_d.endswith(('http://', 'https://')):
+                     continue
+                 matched_d = self._match_dir_hint(dm.group(1), all_dirs)
+                 if matched_d:
+                     line_dir = matched_d
+                     last_dir = matched_d
+                     break
+             raw_matches = []
+             for m in mention_rx.finditer(line):
+                 before = line[max(0, m.start() - 8):m.start()].lower()
+                 if before.endswith(('http://', 'https://')) or '://' in m.group(1):
+                     continue
+                 raw_matches.append(m.group(1))
+             if not raw_matches:
+                 continue
+             # Если на строке есть полный путь, используем его папку как контекст даже если короткое имя стоит раньше
+             if line_dir is None:
+                 for cand in raw_matches:
+                     if '/' in cand or '\\' in cand:
+                         pre_res = self._resolve_requested_file_in_keys(cand, files_keys, proj_name, None, last_dir, line_tokens)
+                         if pre_res:
+                             d = os.path.dirname(pre_res)
+                             if d:
+                                 line_dir = d
+                                 break
+             for cand in raw_matches:
+                 resolved = self._resolve_requested_file_in_keys(cand, files_keys, proj_name, line_dir, last_dir, line_tokens)
+                 if not resolved:
+                     resolved = self._try_resolve_on_disk(cand, proj_path, proj_name)
+                 if resolved:
+                     if resolved not in seen_found:
+                         seen_found.add(resolved)
+                         found.append(resolved)
+                     d = os.path.dirname(resolved)
+                     if d and ('/' in cand or '\\' in cand or line_dir is None):
+                         line_dir = d
+                         last_dir = d
+                 else:
+                     norm_m = cand.replace('\\', '/')
+                     if norm_m.casefold() not in seen_missing:
+                         seen_missing.add(norm_m.casefold())
+                         missing.append(norm_m)
+         # Запасной режим (только если в тексте вообще не было имен с расширениями): ищем по именам файлов/классов в `...` или **...**
+         if not found and not missing:
+             stem_map: dict[str, list[str]] = {}
+             for k in files_keys:
+                 st = os.path.splitext(os.path.basename(k))[0].casefold()
+                 stem_map.setdefault(st, []).append(k)
+             class_map: dict[str, list[str]] = {}
+             if struct_map:
+                 for rel_p, items in struct_map.items():
+                     for it in items:
+                         if it.get('kind') == 'class':
+                             class_map.setdefault(it['raw_name'].casefold(), []).append(rel_p)
+             toks = re.findall(r'`([A-Za-z_][A-Za-z0-9_]{2,})`|\*\*([A-Za-z_][A-Za-z0-9_]{2,})\*\*', raw_text)
+             candidates = [a or b for a, b in toks]
+             if not candidates:
+                 candidates = re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{3,})\b', raw_text)
+             for tok in candidates:
+                 tl = tok.casefold()
+                 hits = stem_map.get(tl) or class_map.get(tl) or []
+                 for h in hits:
+                     if h not in seen_found:
+                         seen_found.add(h)
+                         found.append(h)
+         return found, missing
+     def collect_requested_files_from_clipboard(self):
+         raw_clip = self.get_clipboard().replace('\r\n', '\n')
+         if not raw_clip.strip():
+             self.status_var.set("⚠️ Буфер обмена пуст! Скопируйте ответ ИИ со списком нужных файлов.")
+             messagebox.showinfo("Буфер пуст", "Сначала скопируйте сообщение нейросети со списком файлов, затем нажмите эту кнопку.")
+             return
+         if (
+             (self._last_collected_bundle and raw_clip.strip() == self._last_collected_bundle.strip())
+             or raw_clip.lstrip().startswith("Вот запрошенные файлы (")
+         ):
+             self.status_var.set("ℹ️ Собранные файлы уже в буфере обмена — просто нажмите Ctrl+V в чате с ИИ!")
+             return
+         self.reload_project()
+         found_paths, missing_mentions = self._extract_and_resolve_requested_files(
+             raw_clip, self.active_project, self.files_cache, self.struct_cache
+         )
+         # Если открыта не та вкладка проекта — автоматически находим проект, где этих файлов больше!
+         switched_to = None
+         if len(self.projects) > 1 and (not found_paths or missing_mentions):
+             best_proj = self.active_project
+             best_count = len(found_paths)
+             for proj_path in self.projects:
+                 if proj_path == self.active_project:
+                     continue
+                 p_files = self._read_project_files_quick(proj_path)
+                 cand_found, _ = self._extract_and_resolve_requested_files(raw_clip, proj_path, p_files, None)
+                 if len(cand_found) > best_count:
+                     best_count = len(cand_found)
+                     best_proj = proj_path
+             if best_proj != self.active_project:
+                 self.switch_project(best_proj)
+                 switched_to = os.path.basename(best_proj.rstrip('/\\'))
+                 found_paths, missing_mentions = self._extract_and_resolve_requested_files(
+                     raw_clip, self.active_project, self.files_cache, self.struct_cache
+                 )
+         now_t = datetime.now().strftime("%H:%M:%S")
+         if self.log_box.get("1.0", tk.END).strip():
+             self.log_write("\n" + "═" * 70 + "\n", "log_head")
+         if not found_paths:
+             self.log_write(f"🕒 [{now_t}] 📥 ПОИСК ФАЙЛОВ ИЗ ОТВЕТА ИИ: совпадений не найдено.\n", "log_err")
+             if missing_mentions:
+                 self.log_write(f"❌ Упомянуты, но не найдены в проекте: {', '.join(missing_mentions)}\n", "log_reason")
+             else:
+                 self.log_write("ℹ️ В тексте из буфера не обнаружено названий файлов проекта.\n", "log_info")
+             self.status_var.set("⚠️ Не удалось найти файлы проекта в тексте из буфера обмена.")
+             return
+         collected = []
+         for rel_path in found_paths:
+             content = self.files_cache.get(rel_path)
+             if content is None and self.active_project:
+                 abs_p = os.path.join(self.active_project, rel_path)
+                 try:
+                     with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
+                         content = f.read().replace('\r\n', '\n')
+                 except Exception:
+                     content = None
+             if content is not None:
+                 collected.append((rel_path, content))
+             elif rel_path not in missing_mentions:
+                 missing_mentions.append(rel_path)
+         parts = []
+         total_lines = 0
+         for rel_path, content in collected:
+             lang = self._guess_code_lang(rel_path)
+             clean_c = content.rstrip('\n')
+             total_lines += clean_c.count('\n') + 1 if clean_c else 0
+             parts.append(f"FILE: {rel_path}\n```{lang}\n{clean_c}\n```")
+         bundle = (
+             f"Вот запрошенные файлы ({len(collected)} шт.):\n\n"
+             + "\n\n".join(parts)
+             + "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         )
+         total_kb = len(bundle.encode("utf-8")) / 1024.0
+         self._last_collected_bundle = bundle
+         self.set_clipboard(bundle)
+         if switched_to:
+             self.log_write(f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info")
+         self.log_write(
+             f"🕒 [{now_t}] 📥 СОБРАНО ФАЙЛОВ ИЗ ОТВЕТА ИИ: {len(collected)} шт. | Не найдено: {len(missing_mentions)} | {total_lines} стр. ({total_kb:.1f} КБ)\n",
+             "log_head",
+         )
+         self.log_write("-" * 70 + "\n", "log_head")
+         for idx, (rel_path, content) in enumerate(collected, 1):
+             ln_cnt = content.count('\n') + 1 if content else 0
+             self.log_write(f"✅ {idx:2d}. {rel_path} ({ln_cnt} стр.)\n", "log_ok")
+         for miss in missing_mentions:
+             self.log_write(f"❌ Не найден: {miss}\n", "log_err")
+         self.log_write("📋 Готовый пакет файлов скопирован в буфер обмена — просто нажмите Ctrl+V в чате!\n", "log_info")
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(
+             text=f"📥 Собрано файлов для ИИ: {len(collected)} шт. ({total_kb:.1f} КБ) — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
+         )
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(
+             tk.END,
+             f"=== 📥 СОБРАНО ФАЙЛОВ: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ) — УЖЕ В БУФЕРЕ (Ctrl+V)! ===\n",
+             "header",
+         )
+         for idx, (rel_path, content) in enumerate(collected, 1):
+             ln_cnt = content.count('\n') + 1 if content else 0
+             self.editor.insert(tk.END, f"+ {idx:2d}. {rel_path} ({ln_cnt} стр.)\n", "diff_add")
+         if missing_mentions:
+             self.editor.insert(tk.END, "\n=== ❌ НЕ НАЙДЕНО В ПРОЕКТЕ ===\n", "header")
+             for miss in missing_mentions:
+                 self.editor.insert(tk.END, f"- {miss}\n", "diff_del")
+         self.editor.insert(tk.END, f"\n{'=' * 70}\n=== 📋 ТЕКСТ, СКОПИРОВАННЫЙ В БУФЕР ОБМЕНА ===\n\n", "header")
+         self.editor.insert(tk.END, bundle)
+         miss_note = f" | ❌ Не найдено: {len(missing_mentions)}" if missing_mentions else ""
+         self.status_var.set(
+             f"📥 Собрано файлов: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ){miss_note} — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
+         )
+     # ================= ОТДЕЛЬНЫЙ ФАЙЛ ИСТОРИИ ИЗМЕНЕНИЙ (AI_CHANGES_LOG.md) =================
```

---

## ⚡ Изменения от 2026-12-10 10:26:19
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- import os
- import re
- import ast
- import json
- import os
- import sys
- from datetime import datetime
- import threading
- import subprocess
- import webbrowser
- from http.server import BaseHTTPRequestHandler, HTTPServer
- import tkinter as tk
- from tkinter import ttk, filedialog, messagebox
- CONFIG_FILE = os.path.expanduser("~/.ai_bridge_projects.json")
- CHANGES_LOG_FILE = "AI_CHANGES_LOG.md"
- IGNORE_FILES = {'apply.py', 'copy_code.py', 'ai_bridge_app.py', CHANGES_LOG_FILE}
- IGNORE_DIRS = {'.git', '.venv', 'venv', '__pycache__', '.idea', '.vscode', '.vs', 'bin', 'obj', 'node_modules', 'dist', 'build', 'lib'}
- CODE_EXTS = ('.py', '.cs', '.cshtml', '.razor', '.xaml', '.csproj', '.xml', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx', '.html', '.css', '.scss', '.json', '.sql', '.md')
- MAX_FILE_SIZE = 350_000  # Не читаем огромные минифицированные бандлы
- AI_CHEATSHEET = """===================================================================
- 🤖 ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ (СКОПИРУЙ И ВСТАВЬ В AI STUDIO)
- ===================================================================
- Начиная с этого момента, НЕ пиши файлы целиком (если не прошу).
- ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок SEARCH/REPLACE в тройные кавычки (```код```), чтобы Markdown не ломал разметку!
- (новые строчки кода)
+ (новые строчки кода)
```

---

## ⚡ Изменения от 2026-12-10 10:25:52
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._layout_restored = False
-         self._processed_signatures = set()
-         self.run_proc = None
-         self.build_errors = []
-         self._seen_err_keys = set()
-         self._layout_restored = False
-         self._processed_signatures = set()
-         self.run_proc = None
-         self.build_errors = []
-         self._seen_err_keys = set()
-         self._opened_run_url = False
+ self._layout_restored = False
+         self._processed_signatures = set()
+         self.run_proc = None
+         self.build_errors = []
+         self._seen_err_keys = set()
+         self._opened_run_url = False
```

```diff
@@ Изменение #2 @@
- if "ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ" not in norm:
+ if "СТРОГИЕ ПРАВИЛА ОТВЕТА" not in norm and "(точные старые строчки кода из файла)" not in norm:
```

---

## ⚡ Изменения от 2026-12-09 16:59:13
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def find_indent_block_end(lines: list[str], start_idx: int) -> int:
+ _S_TAG = "<" * 7 + " SEARCH"
+ _D_TAG = "=" * 7
+ _R_TAG = ">" * 7 + " REPLACE"
+ AI_CHEATSHEET = f"""-------------------------------------------------------------------
+ 🤖 ПРАВИЛА ОТВЕТА ( СТРОГО ТОЛЬКО КОД — БЕЗ ОБЪЯСНЕНИЙ! )
+ -------------------------------------------------------------------
+ 1. НЕ ПИШИ НИКАКИХ ОБЪЯСНЕНИЙ, приветствий, описаний изменений или выводов!
+    Отвечай ТОЛЬКО блоками кода (ноль лишнего текста = экономия токенов и скорость).
+    Объяснения пиши ТОЛЬКО если я сам явно попрошу об этом в задании.
+ 2. НЕ пиши файлы целиком (если я не прошу).
+ 3. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок в тройные кавычки (```код```) и первой
+    строкой внутри блока указывай точный путь FILE: путь/к/файлу:
+ ```csharp
+ FILE: путь/к/файлу.cs
+ {_S_TAG}
+ (точные старые строчки кода из файла)
+ {_D_TAG}
+ (новые строчки кода)
+ {_R_TAG}
+ • Создать новый файл: оставь блок между SEARCH и ======= пустым.
+ • Удалить код: оставь блок между ======= и REPLACE пустым.
+ Мое задание: """
+ def find_indent_block_end(lines: list[str], start_idx: int) -> int:
+ REPLACE
+ code
+ Code
+ download
+ content_copy
+ expand_less
+ ```python
+ FILE: main.py
+ <<<<<<< SEARCH
+         lines_out = [f"При сборке/запуске проекта возникло ошибок: {len(self.build_errors)} шт. Исправь их через блоки SEARCH/REPLACE:\n"]
+ =======
+         lines_out = [
+             f"При сборке/запуске проекта возникло ошибок: {len(self.build_errors)} шт.\n"
+             f"ВАЖНО: НЕ пиши никаких объяснений и текста! Выдай ТОЛЬКО блоки кода FILE: + SEARCH/REPLACE с исправлением:\n"
+         ]
```

```diff
@@ Изменение #2 @@
- block_rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
-         file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)
-         blocks = []
-         prev_end = 0
-         for m in block_rx.finditer(raw_clip):
-             prefix_chunk = raw_clip[max(prev_end, m.start() - 350):m.start()]
-             f_matches = file_rx.findall(prefix_chunk)
-             hint_file = f_matches[-1].strip() if f_matches else ""
-             search_body, replace_body = m.group(1), m.group(2)
-             if not hint_file and search_body.lstrip().upper().startswith("FILE:"):
-                 first_ln, _, rest_s = search_body.lstrip().partition('\n')
-                 fm = file_rx.search(first_ln)
-                 if fm:
-                     hint_file = fm.group(1).strip()
-                     search_body = rest_s
-             blocks.append((hint_file, search_body, replace_body))
-             prev_end = m.end()
-         # Автоматически переключаемся на нужную вкладку проекта, если сейчас открыт другой проект!
-         switched_to = self._auto_select_matching_project(blocks)
-         files_content = dict(self.files_cache)
-         orig_snapshot = dict(files_content)
-         self.last_backups.clear()
-         self.modified_files.clear()
-         self.modified_methods.clear()
-         self.file_diffs.clear()
-         applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
-         if switched_to:
-             log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))
-         if blocks:
-             log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
-             proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""
-             # Находим настоящую папку проекта (где лежит .csproj / Program.cs), если открыта верхняя папка решения (.sln)
-             root_has_csproj = any("/" not in k and k.endswith(".csproj") for k in files_content)
-             code_root_prefix = ""
-             if not root_has_csproj:
-                 csproj_dirs = sorted({os.path.dirname(k).replace('\\', '/') for k in files_content if k.endswith(".csproj") and "/" in k})
-                 if len(csproj_dirs) == 1:
-                     code_root_prefix = csproj_dirs[0]
-                 elif proj_name and any(k.casefold().startswith(proj_name.casefold() + "/") for k in files_content):
-                     code_root_prefix = proj_name
-             for i, (hint_file, search, replace) in enumerate(blocks, 1):
-                 s_clean, r_clean = search.strip(), replace.strip()
-                 hint = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('/') if hint_file else None
-                 # Если SEARCH пустой и FILE: не захватился — сами вычисляем путь из namespace и имени класса C#!
-                 if not s_clean and not hint and r_clean:
-                     m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
-                     m_cl = re.search(r'\b(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
-                     if m_cl:
-                         cls_n = m_cl.group(1)
-                         if m_ns:
-                             ns_parts = m_ns.group(1).split('.')
-                             if proj_name and ns_parts[0].casefold() == proj_name.casefold():
-                                 ns_parts = ns_parts[1:]
-                             hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
-                         else:
-                             hint = f"{cls_n}.cs"
-                 # Авто-привязка пути к папке проекта (.csproj), чтобы файлы не создавались в корне решения (.sln)
-                 if hint:
-                     if code_root_prefix and not hint.casefold().startswith(code_root_prefix.casefold() + "/"):
-                         # Если ранее этот файл был ошибочно создан в корне решения — удаляем ошибочный дубликат!
-                         wrong_abs = os.path.join(self.active_project, hint)
-                         if os.path.isfile(wrong_abs):
-                             try:
-                                 os.remove(wrong_abs)
-                                 files_content.pop(hint, None)
-                                 os.removedirs(os.path.dirname(wrong_abs))
-                             except Exception:
-                                 pass
-                         hint = f"{code_root_prefix}/{hint}"
-                     # Ищем точное совпадение с существующим файлом без учета регистра
-                     for existing_k in list(files_content.keys()):
-                         if existing_k.casefold() == hint.casefold() or existing_k.casefold().endswith("/" + hint.casefold()):
-                             if not code_root_prefix or existing_k.casefold().startswith(code_root_prefix.casefold() + "/"):
-                                 hint = existing_k
-                                 break
+ block_rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
+         file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)
+         ext_pat = "|".join(e.lstrip(".") for e in CODE_EXTS)
+         bare_path_rx = re.compile(rf'([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))\b', re.IGNORECASE)
+         blocks = []
+         prev_end = 0
+         for m in block_rx.finditer(raw_clip):
+             prefix_chunk = raw_clip[max(prev_end, m.start() - 400):m.start()]
+             f_matches = file_rx.findall(prefix_chunk)
+             hint_file = f_matches[-1].strip() if f_matches else ""
+             search_body, replace_body = m.group(1), m.group(2)
+             # Если ИИ написал FILE: первой строкой внутри SEARCH или REPLACE
+             if not hint_file and re.match(r'^\s*(?://|#)?\s*FILE\s*:', search_body, re.IGNORECASE):
+                 first_ln, _, rest_s = search_body.lstrip().partition('\n')
+                 fm = file_rx.search(first_ln)
+                 if fm:
+                     hint_file = fm.group(1).strip()
+                     search_body = rest_s
+             if not hint_file and not search_body.strip() and re.match(r'^\s*(?://|#)?\s*FILE\s*:', replace_body, re.IGNORECASE):
+                 first_ln, _, rest_r = replace_body.lstrip().partition('\n')
+                 fm = file_rx.search(first_ln)
+                 if fm:
+                     hint_file = fm.group(1).strip()
+                     replace_body = rest_r
+             # Если ИИ забыл слово FILE:, но написал путь к файлу в заголовке перед блоком
+             if not hint_file:
+                 bp_matches = bare_path_rx.findall(prefix_chunk)
+                 if bp_matches:
+                     hint_file = bp_matches[-1].strip()
+             blocks.append((hint_file, search_body, replace_body))
+             prev_end = m.end()
+         # Автоматически переключаемся на нужную вкладку проекта, если сейчас открыт другой проект!
+         switched_to = self._auto_select_matching_project(blocks)
+         files_content = dict(self.files_cache)
+         orig_snapshot = dict(files_content)
+         self.last_backups.clear()
+         self.modified_files.clear()
+         self.modified_methods.clear()
+         self.file_diffs.clear()
+         applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
+         if switched_to:
+             log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))
+         if blocks:
+             log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
+             proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""
+             # Находим настоящую папку проекта (где лежит .csproj / Program.cs) напрямую на диске и в кэше
+             root_has_csproj = any("/" not in k and k.endswith(".csproj") for k in files_content)
+             code_root_prefix = ""
+             if not root_has_csproj and self.active_project:
+                 csproj_dirs = sorted({os.path.dirname(k).replace('\\', '/') for k in files_content if k.endswith(".csproj") and "/" in k})
+                 if csproj_dirs:
+                     code_root_prefix = csproj_dirs[0]
+                 elif proj_name and os.path.isdir(os.path.join(self.active_project, proj_name)):
+                     sub_p = os.path.join(self.active_project, proj_name)
+                     if any(f.endswith(".csproj") or f == "Program.cs" for f in os.listdir(sub_p)):
+                         code_root_prefix = proj_name
+             # Авто-перенос: если в корне решения (.sln) ранее случайно создались папки Filters/Services/Models/Views/Areas — переносим их внутрь проекта!
+             if code_root_prefix and self.active_project:
+                 stray_folders = ("Filters", "Services", "ViewModels", "Models", "Controllers", "Views", "Areas", "Middleware", "Data", "Migrations")
+                 for sf in stray_folders:
+                     wrong_dir = os.path.join(self.active_project, sf)
+                     if os.path.isdir(wrong_dir) and sf.casefold() != code_root_prefix.casefold():
+                         for r_root, _, r_files in os.walk(wrong_dir, topdown=False):
+                             for rf in r_files:
+                                 w_file = os.path.join(r_root, rf)
+                                 rel_in_sln = os.path.relpath(w_file, self.active_project).replace('\\', '/')
+                                 right_rel = f"{code_root_prefix}/{rel_in_sln}"
+                                 right_abs = os.path.join(self.active_project, right_rel)
+                                 try:
+                                     os.makedirs(os.path.dirname(right_abs), exist_ok=True)
+                                     if not os.path.exists(right_abs):
+                                         with open(w_file, 'r', encoding='utf-8') as src_f:
+                                             c_data = src_f.read().replace('\r\n', '\n')
+                                         with open(right_abs, 'w', encoding='utf-8') as dst_f:
+                                             dst_f.write(c_data)
+                                         files_content[right_rel] = c_data
+                                         self.files_cache[right_rel] = c_data
+                                     os.remove(w_file)
+                                     files_content.pop(rel_in_sln, None)
+                                     self.files_cache.pop(rel_in_sln, None)
+                                 except Exception:
+                                     pass
+                             try:
+                                 os.rmdir(r_root)
+                             except Exception:
+                                 pass
+             for i, (hint_file, search, replace) in enumerate(blocks, 1):
+                 s_clean, r_clean = search.strip(), replace.strip()
+                 hint = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('./') if hint_file else None
+                 # Если SEARCH пустой и FILE: не захватился — вычисляем путь из namespace и имени класса C#
+                 if not s_clean and not hint and r_clean:
+                     m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
+                     # Ищем именно главный class/interface, а не вспомогательный record в начале файла
+                     m_cl = re.search(r'\b(?:class|interface|struct)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean) or re.search(r'\brecord\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
+                     if m_cl:
+                         cls_n = m_cl.group(1)
+                         if m_ns:
+                             ns_parts = m_ns.group(1).split('.')
+                             if proj_name and ns_parts[0].casefold() == proj_name.casefold():
+                                 ns_parts = ns_parts[1:]
+                             hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
+                         else:
+                             hint = f"{cls_n}.cs"
+                 # Всегда привязываем путь к папке проекта (.csproj), чтобы файлы и папки ложились строго в проект!
+                 if hint:
+                     if code_root_prefix and not hint.casefold().startswith(code_root_prefix.casefold() + "/"):
+                         hint = f"{code_root_prefix}/{hint}"
+                     for existing_k in list(files_content.keys()):
+                         if existing_k.casefold() == hint.casefold() or existing_k.casefold().endswith("/" + hint.casefold()):
+                             if not code_root_prefix or existing_k.casefold().startswith(code_root_prefix.casefold() + "/"):
+                                 hint = existing_k
+                                 break
```

---

## ⚡ Изменения от 2026-12-09 15:14:37
**Файлы (1):** main.py | **Применено:** 4 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.protocol("WM_DELETE_WINDOW", self._on_close)
-         self._last_seen_clipboard = self.get_clipboard()
-         self._start_browser_bridge_server()
-         self.after(500, self._watch_clipboard)
+ self._resize_after_id = None
+         self.bind("<Configure>", self._on_window_configure)
+         self.protocol("WM_DELETE_WINDOW", self._on_close)
+         self._last_seen_clipboard = self.get_clipboard()
+         self._start_browser_bridge_server()
+         self.after(500, self._watch_clipboard)
```

```diff
@@ Изменение #2 @@
- main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))
+ main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
```

```diff
@@ Изменение #3 @@
- center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))
+ center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
```

```diff
@@ Изменение #4 @@
- def run_project(self):
-         self.reload_project()
-         kind, target, cwd = self._find_run_target()
-         if kind == "dotnet":
-             self._run_background_cmd(["dotnet", "run", "--project", target], cwd, f"▶️ Запуск C# (.NET): {os.path.basename(target)}", is_run=True)
+ def run_project(self):
+         self.reload_project()
+         kind, target, cwd = self._find_run_target()
+         if kind == "dotnet":
+             # Автоматически закрываем старый запущенный экземпляр сайта (<Project>.exe), чтобы порт не был занят!
+             exe_name = os.path.splitext(os.path.basename(target))[0] + ".exe"
+             try:
+                 flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
+                 r = subprocess.run(["taskkill", "/F", "/IM", exe_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags)
+                 if r.returncode == 0:
+                     self.log_write(f"🔄 Закрыт старый процесс {exe_name} (освобождён порт)\n", "log_info")
+             except Exception:
+                 pass
+             self._run_background_cmd(["dotnet", "run", "--project", target], cwd, f"▶️ Запуск C# (.NET): {os.path.basename(target)}", is_run=True)
```

---

## ⚡ Изменения от 2026-12-09 14:51:08
**Файлы (1):** main.py | **Применено:** 5 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- # 2. ПАНЕЛЬ КНОПОК
-         toolbar = tk.Frame(self, bg="#252526", pady=7, padx=10)
-         toolbar.pack(side=tk.TOP, fill=tk.X)
-         bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
+ # 2. ПАНЕЛЬ КНОПОК
+         toolbar = tk.Frame(self, bg="#252526", pady=7, padx=10)
+         self.toolbar = toolbar
+         toolbar.pack(side=tk.TOP, fill=tk.X)
+         bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
```

```diff
@@ Изменение #2 @@
- tk.Button(toolbar, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=3)
-         tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
-         # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ:
+ tk.Button(toolbar, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=3)
+         tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
+         # 2.5 ПАНЕЛЬ EF CORE МИГРАЦИЙ (видна только для C# проектов с DbContext)
+         self.ef_bar = tk.Frame(self, bg="#1d242d", pady=5, padx=10)
+         tk.Label(self.ef_bar, text="🗄️ EF Core Контекст:", bg="#1d242d", fg="#4ec9b0", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=(0, 6))
+         self.ef_radios_frame = tk.Frame(self.ef_bar, bg="#1d242d")
+         self.ef_radios_frame.pack(side=tk.LEFT, padx=(0, 10))
+         tk.Label(self.ef_bar, text="Имя миграции (опц.):", bg="#1d242d", fg="#aaaaaa", font=("Segoe UI", 8)).pack(side=tk.LEFT, padx=(6, 4))
+         tk.Entry(self.ef_bar, textvariable=self.mig_name_var, bg="#2d333b", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), width=20).pack(side=tk.LEFT, ipady=3, padx=(0, 8))
+         ef_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 10, "pady": 4, "cursor": "hand2"}
+         tk.Button(self.ef_bar, text="🗄️ Миграция + Update DB", bg="#1b6e78", fg="white", activebackground="#238c99", command=self.run_ef_migrate_and_update, **ef_bs).pack(side=tk.LEFT, padx=3)
+         tk.Button(self.ef_bar, text="⬆️ Только Update DB", bg="#33557a", fg="white", activebackground="#416c9c", command=self.run_ef_update_only, **ef_bs).pack(side=tk.LEFT, padx=3)
+         # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ:
```

```diff
@@ Изменение #3 @@
- self.refresh_tree()
-         self.run_class_search()
+ self.refresh_tree()
+         self.run_class_search()
+         self._refresh_ef_contexts_bar()
```

```diff
@@ Изменение #4 @@
- self.smart_search_var.set(d.get("smart_search", True))
-                     self._saved_layout = {
+ self.smart_search_var.set(d.get("smart_search", True))
+                     self._saved_contexts = d.get("selected_contexts", {})
+                     self._saved_layout = {
```

```diff
@@ Изменение #5 @@
- "smart_search": self.smart_search_var.get(),
-                 "geometry": self._saved_layout.get("geometry"),
+ "smart_search": self.smart_search_var.get(),
+                 "selected_contexts": self._saved_contexts,
+                 "geometry": self._saved_layout.get("geometry"),
```

---

## ⚡ Изменения от 2026-12-09 14:41:48
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 1

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._layout_restored = False
-         self._processed_signatures = set()
+ self._layout_restored = False
+         self._processed_signatures = set()
+         self.run_proc = None
+         self.build_errors = []
+         self._seen_err_keys = set()
+         self._opened_run_url = False
```

---

## ⚡ Изменения от 2026-12-09 14:39:32
**Файлы (1):** main.py | **Применено:** 3 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- import threading
- from http.server import BaseHTTPRequestHandler, HTTPServer
- import tkinter as tk
+ import threading
+ import subprocess
+ import webbrowser
+ from http.server import BaseHTTPRequestHandler, HTTPServer
+ import tkinter as tk
```

```diff
@@ Изменение #2 @@
- self._layout_restored = False
-         self._processed_signatures = set()
+ self._layout_restored = False
+         self._processed_signatures = set()
+         self.run_proc = None
+         self.build_errors = []
+         self._seen_err_keys = set()
+         self._opened_run_url = False
```

```diff
@@ Изменение #3 @@
- tk.Button(toolbar, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
+ tk.Button(toolbar, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(toolbar, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(8, 3))
+         tk.Button(toolbar, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=3)
+         tk.Button(toolbar, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=3)
+         tk.Button(toolbar, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
```

---

## ⚡ Изменения от 2026-12-08 14:48:10
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- BROWSER_JS_SCRIPT = """// ==UserScript==
- // @name         AI Studio -> AutoReplacer Bridge
- // @namespace    http://tampermonkey.net/
- // @version      1.2
- // @description  Автоматически отправляет блоки SEARCH/REPLACE из Google AI Studio напрямую в программу AI Bridge
- // @match        https://aistudio.google.com/*
- // @grant        none
- // ==/UserScript==
- (function() {
-     'use strict';
-     let lastSentHash = "";
-     let idleTimer = null;
-     function showToast(msg, color = "#0e639c") {
-         let t = document.createElement("div");
-         t.textContent = msg;
-         t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);transition:opacity 0.3s;`;
-         document.body.appendChild(t);
-         setTimeout(() => t.remove(), 3500);
-     }
-     function pushToApp(force = false) {
-         const turns = Array.from(document.querySelectorAll("ms-chat-turn"));
-         if (!turns.length) return;
-         const sLineRx = /^[ \\t]*<{5,12}[ \\t]*SEARCH[ \\t]*$/gm;
-         const rLineRx = /^[ \\t]*>{5,12}[ \\t]*REPLACE[ \\t]*$/gm;
-         let fullText = "";
-         for (let i = turns.length - 1; i >= 0; i--) {
-             const txt = (turns[i].innerText || "").replace(/\\r\\n/g, "\\n");
-             if (/^[ \\t]*<{5,12}[ \\t]*SEARCH[ \\t]*$/m.test(txt)) {
-                 fullText = txt;
-                 break;
-             }
-         }
-         if (!fullText) {
-             if (force) showToast("⚠️ В ответах не найдено блоков SEARCH/REPLACE", "#a86e20");
-             return;
-         }
-         const sMatches = [...fullText.matchAll(sLineRx)];
-         const rMatches = [...fullText.matchAll(rLineRx)];
-         if (rMatches.length === 0) {
-             if (force) showToast("⏳ ИИ ещё печатает первый блок...", "#a86e20");
-             return;
-         }
-         const lastS = sMatches[sMatches.length - 1].index;
-         const lastR = rMatches[rMatches.length - 1].index;
-         if (!force && (rMatches.length < sMatches.length || lastR < lastS)) return;
-         if (!force && fullText === lastSentHash) return;
-         lastSentHash = fullText;
-         const payload = force ? (fullText + `\\n<!-- push_${Date.now()} -->`) : fullText;
-         const ta = document.createElement("textarea");
-         ta.value = payload;
-         ta.style.position = "fixed";
-         ta.style.left = "-9999px";
-         document.body.appendChild(ta);
-         ta.focus();
-         ta.select();
-         const ok = document.execCommand("copy");
-         ta.remove();
-         if (ok) {
-             showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
-         } else if (navigator.clipboard && navigator.clipboard.writeText) {
-             navigator.clipboard.writeText(payload).then(() => {
-                 showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
-             });
-         }
-     }
-     // Добавляем удобную кнопку в правый нижний угол AI Studio
-     const oldBtn = document.getElementById("ai-bridge-push-btn");
-     if (oldBtn) oldBtn.remove();
-     const btn = document.createElement("button");
-     btn.id = "ai-bridge-push-btn";
-     btn.textContent = "⚡ Отправить в AI Bridge";
-     btn.style = "position:fixed;bottom:18px;right:20px;background:#0e639c;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
-     btn.onclick = () => pushToApp(true);
-     document.body.appendChild(btn);
-     const observer = new MutationObserver(() => {
-         clearTimeout(idleTimer);
-         idleTimer = setTimeout(() => pushToApp(false), 1200);
-     });
-     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
-     showToast("🟢 Мост с AI Bridge активирован!");
- })();"""
+ BROWSER_JS_SCRIPT = r"""// ==UserScript==
+ // @name         AI Studio -> AutoReplacer Bridge
+ // @namespace    http://tampermonkey.net/
+ // @version      3.1
+ // @description  Авто-мост из Google AI Studio в AI Studio Bridge (поддержка свернутых блоков кода!)
+ // @match        https://aistudio.google.com/*
+ // @grant        GM_xmlhttpRequest
+ // @grant        GM_setClipboard
+ // @connect      127.0.0.1
+ // @connect      localhost
+ // ==/UserScript==
+ (function() {
+     'use strict';
+     let lastSentSig = "";
+     let idleTimer = null;
+     const expandedTurns = new WeakSet();
+     function showToast(msg, color = "#0e639c") {
+         let t = document.createElement("div");
+         t.textContent = msg;
+         t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);`;
+         document.body.appendChild(t);
+         setTimeout(() => t.remove(), 3500);
+     }
+     function isModelStillGenerating() {
+         const stopBtn = document.querySelector(
+             'button[aria-label*="Stop" i], button[aria-label*="Cancel" i], button[aria-label*="Остановить" i], ms-run-button .stoppable'
+         );
+         return Boolean(stopBtn && stopBtn.offsetParent !== null);
+     }
+     function getLatestModelTurn() {
+         const selectors = [
+             "ms-chat-turn",
+             "[data-turn-role='model']",
+             ".chat-turn-container",
+             "[class*='turn-content']",
+             "article"
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (let i = els.length - 1; i >= 0; i--) {
+                 const txt = (els[i].textContent || "").trim();
+                 if (txt.length > 5 && !els[i].querySelector("textarea")) {
+                     return els[i];
+                 }
+             }
+         }
+         return document.querySelector("main") || document.body;
+     }
+     function extractTextSmart(turnEl) {
+         if (!turnEl) return "";
+         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
+         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
+         if (sLineTest.test(visText)) return visText;
+         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
+         if (sLineTest.test(rawText)) {
+             const chunks = [];
+             const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
+             let node;
+             while ((node = walker.nextNode())) {
+                 if (node.tagName === "PRE") {
+                     chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
+                 } else if (/^(P|H1|H2|H3|H4|DIV)$/.test(node.tagName) && node.children.length <= 2) {
+                     const t = (node.innerText || node.textContent || "").trim();
+                     if (/^FILE\s*:/i.test(t) && t.length < 250) chunks.push(t);
+                 }
+             }
+             return chunks.length ? chunks.join("\n\n") : rawText;
+         }
+         return "";
+     }
+     function expandCollapsedCodeBlocks(turnEl) {
+         if (!turnEl) return 0;
+         let clicked = 0;
+         const codeBlocks = turnEl.querySelectorAll("ms-code-block, [class*='code-block']");
+         for (const blk of codeBlocks) {
+             if (blk.querySelector("pre") && (blk.innerText || "").includes("SEARCH")) continue;
+             const header = blk.querySelector("mat-expansion-panel-header[aria-expanded='false'], [aria-expanded='false']");
+             if (header) {
+                 header.click();
+                 clicked++;
+                 continue;
+             }
+             const btns = Array.from(blk.querySelectorAll("button"));
+             for (const b of btns) {
+                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (label.includes("download") || label.includes("copy") || label.includes("скачат") || label.includes("копир")) continue;
+                 if (label.includes("expand") || label.includes("arrow_down") || label.includes("chevron") || b === btns[btns.length - 1]) {
+                     b.click();
+                     clicked++;
+                     break;
+                 }
+             }
+         }
+         if (clicked === 0) {
+             const headers = turnEl.querySelectorAll("mat-expansion-panel-header[aria-expanded='false']");
+             for (const h of headers) {
+                 const t = (h.innerText || h.textContent || "").trim();
+                 if (/thought|thinking|мысли|размышл/i.test(t)) continue;
+                 if (t.length < 40) {
+                     h.click();
+                     clicked++;
+                 }
+             }
+         }
+         return clicked;
+     }
+     function computeBlocksSignature(text) {
+         const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
+         const parts = [];
+         let m;
+         while ((m = rx.exec(text)) !== null) {
+             parts.push(m[1].trim() + ":::" + m[2].trim());
+         }
+         return parts.join("|||");
+     }
+     function fallbackClipboard(payload, blockCount) {
+         if (typeof GM_setClipboard === "function") {
+             try {
+                 GM_setClipboard(payload, "text");
+                 showToast(`⚡ Отправлено через буфер (${blockCount} блок.)!`, "#2ea043");
+                 return;
+             } catch (e) {}
+         }
+         try {
+             const ta = document.createElement("textarea");
+             ta.value = payload;
+             ta.style.position = "fixed";
+             ta.style.left = "-9999px";
+             document.body.appendChild(ta);
+             ta.focus();
+             ta.select();
+             const ok = document.execCommand("copy");
+             ta.remove();
+             if (ok) {
+                 showToast(`⚡ Отправлено через буфер (${blockCount} блок.)!`, "#2ea043");
+                 return;
+             }
+         } catch (e) {}
+         if (navigator.clipboard && navigator.clipboard.writeText) {
+             navigator.clipboard.writeText(payload).then(() => {
+                 showToast(`⚡ Отправлено через буфер (${blockCount} блок.)!`, "#2ea043");
+             }).catch(() => {});
+         }
+     }
+     function pushToApp(force = false, alreadyExpanded = false) {
+         if (!force && isModelStillGenerating()) return;
+         const latestTurn = getLatestModelTurn();
+         let fullText = extractTextSmart(latestTurn);
+         if (!fullText && latestTurn && !alreadyExpanded) {
+             const turnVis = latestTurn.innerText || "";
+             const looksLikeCodeTurn = turnVis.includes("FILE:") || latestTurn.querySelector("ms-code-block, [class*='code-block']");
+             if (looksLikeCodeTurn && (force || !expandedTurns.has(latestTurn))) {
+                 const opened = expandCollapsedCodeBlocks(latestTurn);
+                 if (opened > 0) {
+                     expandedTurns.add(latestTurn);
+                     setTimeout(() => pushToApp(force, true), 350);
+                     return;
+                 }
+             }
+         }
+         if (!fullText) {
+             if (force) showToast("⚠️ В последнем ответе не найдено блоков SEARCH/REPLACE", "#a86e20");
+             return;
+         }
+         const sMatches = [...fullText.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
+         const rMatches = [...fullText.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
+         if (rMatches.length === 0) {
+             if (force) showToast("⏳ ИИ ещё печатает первый блок...", "#a86e20");
+             return;
+         }
+         const lastS = sMatches[sMatches.length - 1].index;
+         const lastR = rMatches[rMatches.length - 1].index;
+         if (!force && (rMatches.length < sMatches.length || lastR < lastS)) return;
+         const sig = computeBlocksSignature(fullText);
+         if (!sig) return;
+         if (!force && sig === lastSentSig) return;
+         lastSentSig = sig;
+         const payload = force ? (fullText + `\n<!-- push_${Date.now()} -->`) : fullText;
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "POST",
+                 url: "http://127.0.0.1:17321/apply",
+                 headers: { "Content-Type": "text/plain;charset=utf-8" },
+                 data: payload,
+                 timeout: 4000,
+                 onload: () => showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043"),
+                 onerror: () => fallbackClipboard(payload, rMatches.length),
+                 ontimeout: () => fallbackClipboard(payload, rMatches.length)
+             });
+         } else {
+             fallbackClipboard(payload, rMatches.length);
+         }
+     }
+     setTimeout(() => {
+         const t = getLatestModelTurn();
+         if (t) {
+             expandedTurns.add(t);
+             const initText = extractTextSmart(t);
+             if (initText) lastSentSig = computeBlocksSignature(initText);
+         }
+     }, 1500);
+     const oldBtn = document.getElementById("ai-bridge-push-btn");
+     if (oldBtn) oldBtn.remove();
+     const btn = document.createElement("button");
+     btn.id = "ai-bridge-push-btn";
+     btn.textContent = "⚡ Отправить в AI Bridge";
+     btn.style = "position:fixed;bottom:18px;right:20px;background:#0e639c;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
+     btn.onclick = () => pushToApp(true, false);
+     document.body.appendChild(btn);
+     const observer = new MutationObserver(() => {
+         clearTimeout(idleTimer);
+         idleTimer = setTimeout(() => pushToApp(false, false), 1500);
+     });
+     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
+     showToast("🟢 Авто-мост AI Bridge v3.1 (со свернутыми блоками) активен!");
+ })();"""
```

---

## ⚡ Изменения от 2026-12-08 14:21:46
**Файлы (1):** main.py | **Применено:** 3 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def _send_cors(self, code=200):
-                 self.send_response(code)
-                 self.send_header("Access-Control-Allow-Origin", "*")
-                 self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
-                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
-                 self.end_headers()
+ def _send_cors(self, code=200):
+                 self.send_response(code)
+                 self.send_header("Access-Control-Allow-Origin", "*")
+                 self.send_header("Access-Control-Allow-Private-Network", "true")
+                 self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
+                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
+                 self.end_headers()
```

```diff
@@ Изменение #2 @@
- def _apply_from_browser_push(self, text: str):
-         if not self.auto_apply_var.get():
-             return
-         self.set_clipboard(text)
-         self.apply_from_clipboard()
-         if self.modified_files:
-             self.bell()
-             self.status_var.set("🌐 [НАПРЯМУЮ ИЗ БРАУЗЕРА] " + self.status_var.get())
+ def _apply_from_browser_push(self, text: str):
+         if not self.auto_apply_var.get():
+             return
+         norm = text.replace('\r\n', '\n')
+         sig = self._get_blocks_signature(norm)
+         is_manual_push = "<!-- push_" in norm
+         if sig and not is_manual_push and sig in self._processed_signatures:
+             return
+         if sig:
+             self._processed_signatures.add(sig)
+         self.apply_from_clipboard(is_auto=True, direct_text=text)
+         if self.modified_files:
+             self.bell()
+             self.status_var.set("🌐 [НАПРЯМУЮ ИЗ БРАУЗЕРА] " + self.status_var.get())
```

```diff
@@ Изменение #3 @@
- def apply_from_clipboard(self, is_auto: bool = False):
-         raw_clip = self.get_clipboard().replace('\r\n', '\n')
-         if not raw_clip.strip():
-             return
+ def apply_from_clipboard(self, is_auto: bool = False, direct_text: str | None = None):
+         raw_clip = (direct_text if direct_text is not None else self.get_clipboard()).replace('\r\n', '\n')
+         if not raw_clip.strip():
+             return
```

---

## ⚡ Изменения от 2026-12-07 15:41:37
**Файлы (1):** main.py | **Применено:** 7 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
-         self._processed_signatures = set()
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._layout_restored = False
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- # --- КОЛОНКА 1 (СЛЕВА): ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ VISUAL STUDIO ---
-         left_frame = tk.Frame(main_paned, bg="#1f1f22")
-         main_paned.add(left_frame, minsize=250, width=310)
+ # --- КОЛОНКА 1 (СЛЕВА): ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ VISUAL STUDIO ---
+         left_frame = tk.Frame(main_paned, bg="#1f1f22")
+         main_paned.add(left_frame, minsize=180, width=290, stretch="never")
```

```diff
@@ Изменение #3 @@
- # --- КОЛОНКА 2 (ЦЕНТР): РЕДАКТОР КОДА С ПОДСВЕТКОЙ VS + НИЖНИЙ ЛОГ ---
-         center_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
-         self.center_paned = center_paned
-         main_paned.add(center_paned, minsize=450, width=780)
-         center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))
-         editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
-         center_paned.add(editor_frame, minsize=260, height=520)
+ # --- КОЛОНКА 2 (ЦЕНТР): РЕДАКТОР КОДА С ПОДСВЕТКОЙ VS + НИЖНИЙ ЛОГ ---
+         center_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.center_paned = center_paned
+         main_paned.add(center_paned, minsize=400, width=830, stretch="always")
+         center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))
+         editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
+         center_paned.add(editor_frame, minsize=240, height=540, stretch="always")
```

```diff
@@ Изменение #4 @@
- # Нижняя панель логов
-         log_frame = tk.Frame(center_paned, bg="#181818")
-         center_paned.add(log_frame, minsize=130, height=210)
+ # Нижняя панель логов
+         log_frame = tk.Frame(center_paned, bg="#181818")
+         center_paned.add(log_frame, minsize=110, height=210, stretch="never")
```

```diff
@@ Изменение #5 @@
- # --- КОЛОНКА 3 (СПРАВА): ПОИСК ПО КЛАССАМ (ВЫВОДЯТСЯ ТОЛЬКО КЛАССЫ СО СЛОВОМ) ---
-         right_frame = tk.Frame(main_paned, bg="#252526")
-         main_paned.add(right_frame, minsize=260, width=340)
+ # --- КОЛОНКА 3 (СПРАВА): ПОИСК ПО КЛАССАМ (ВЫВОДЯТСЯ ТОЛЬКО КЛАССЫ СО СЛОВОМ) ---
+         right_frame = tk.Frame(main_paned, bg="#252526")
+         main_paned.add(right_frame, minsize=180, width=320, stretch="never")
```

```diff
@@ Изменение #6 @@
- self._saved_layout = {
-                         "geometry": d.get("geometry"),
-                         "zoomed": d.get("zoomed", False),
-                         "sash_main_0": d.get("sash_main_0"),
-                         "sash_main_1": d.get("sash_main_1"),
-                         "sash_center_0": d.get("sash_center_0"),
-                     }
-             except Exception:
-                 pass
-         if not self.projects:
-             self.projects.append(cur)
-         if not self.active_project or self.active_project not in self.projects:
-             self.active_project = self.projects[0]
-         if self._saved_layout.get("geometry"):
-             try:
-                 self.geometry(self._saved_layout["geometry"])
-             except Exception:
-                 pass
-         if self._saved_layout.get("zoomed"):
-             try:
-                 self.state("zoomed")
-             except Exception:
-                 pass
-         self._render_project_tabs()
-         self.reload_project()
-         self.after(150, self._restore_sashes)
-     def _restore_sashes(self):
-         self.update_idletasks()
-         try:
-             s0 = self._saved_layout.get("sash_main_0")
-             s1 = self._saved_layout.get("sash_main_1")
-             sc = self._saved_layout.get("sash_center_0")
-             if isinstance(s0, int) and s0 > 120:
-                 self.main_paned.sash_place(0, s0, 0)
-             if isinstance(s1, int) and s1 > 300:
-                 self.main_paned.sash_place(1, s1, 0)
-             if isinstance(sc, int) and sc > 150:
-                 self.center_paned.sash_place(0, 0, sc)
-         except Exception:
-             pass
-     def _save_config(self):
-         try:
-             data = {
-                 "projects": self.projects,
-                 "active": self.active_project,
-                 "auto_apply": self.auto_apply_var.get(),
-                 "search_case": self.search_case_var.get(),
-                 "search_whole": self.search_whole_var.get(),
-                 "smart_search": self.smart_search_var.get(),
-                 "geometry": self._saved_layout.get("geometry"),
-                 "zoomed": self._saved_layout.get("zoomed", False),
-                 "sash_main_0": self._saved_layout.get("sash_main_0"),
-                 "sash_main_1": self._saved_layout.get("sash_main_1"),
-                 "sash_center_0": self._saved_layout.get("sash_center_0"),
-             }
-             if self.winfo_width() > 300:
-                 is_zoomed = (self.state() == "zoomed")
-                 data["zoomed"] = is_zoomed
-                 if not is_zoomed:
-                     data["geometry"] = self.geometry()
-                 data["sash_main_0"] = self.main_paned.sash_coord(0)[0]
-                 data["sash_main_1"] = self.main_paned.sash_coord(1)[0]
-                 data["sash_center_0"] = self.center_paned.sash_coord(0)[1]
-                 self._saved_layout.update({k: data[k] for k in ("geometry", "zoomed", "sash_main_0", "sash_main_1", "sash_center_0")})
-             with open(CONFIG_FILE, "w", encoding="utf-8") as f:
-                 json.dump(data, f, ensure_ascii=False, indent=2)
-         except Exception:
-             pass
+ self._saved_layout = {
+                         "geometry": d.get("geometry"),
+                         "zoomed": d.get("zoomed", False),
+                         "left_width": d.get("left_width", 290),
+                         "right_width": d.get("right_width", 320),
+                         "log_height": d.get("log_height", 210),
+                     }
+             except Exception:
+                 pass
+         if not self.projects:
+             self.projects.append(cur)
+         if not self.active_project or self.active_project not in self.projects:
+             self.active_project = self.projects[0]
+         if self._saved_layout.get("geometry"):
+             try:
+                 self.geometry(self._saved_layout["geometry"])
+             except Exception:
+                 pass
+         if self._saved_layout.get("zoomed"):
+             try:
+                 self.state("zoomed")
+             except Exception:
+                 pass
+         self._render_project_tabs()
+         self.reload_project()
+         self.after(120, self._restore_sashes)
+         self.after(400, self._restore_sashes)
+     def _restore_sashes(self):
+         self.update_idletasks()
+         try:
+             total_w = self.main_paned.winfo_width()
+             total_h = self.center_paned.winfo_height()
+             if total_w > 500 and total_h > 300:
+                 lw = max(180, min(int(self._saved_layout.get("left_width") or 290), total_w - 500))
+                 rw = max(180, min(int(self._saved_layout.get("right_width") or 320), total_w - lw - 350))
+                 lh = max(110, min(int(self._saved_layout.get("log_height") or 210), total_h - 200))
+                 self.main_paned.sash_place(0, lw, 0)
+                 self.main_paned.sash_place(1, total_w - rw, 0)
+                 self.center_paned.sash_place(0, 0, total_h - lh)
+                 self._layout_restored = True
+         except Exception:
+             pass
+     def _save_config(self):
+         try:
+             data = {
+                 "projects": self.projects,
+                 "active": self.active_project,
+                 "auto_apply": self.auto_apply_var.get(),
+                 "search_case": self.search_case_var.get(),
+                 "search_whole": self.search_whole_var.get(),
+                 "smart_search": self.smart_search_var.get(),
+                 "geometry": self._saved_layout.get("geometry"),
+                 "zoomed": self._saved_layout.get("zoomed", False),
+                 "left_width": self._saved_layout.get("left_width", 290),
+                 "right_width": self._saved_layout.get("right_width", 320),
+                 "log_height": self._saved_layout.get("log_height", 210),
+             }
+             if self._layout_restored and self.winfo_width() > 500:
+                 is_zoomed = (self.state() == "zoomed")
+                 data["zoomed"] = is_zoomed
+                 if not is_zoomed:
+                     data["geometry"] = self.geometry()
+                 total_w = self.main_paned.winfo_width()
+                 total_h = self.center_paned.winfo_height()
+                 s0 = self.main_paned.sash_coord(0)[0]
+                 s1 = self.main_paned.sash_coord(1)[0]
+                 sc = self.center_paned.sash_coord(0)[1]
+                 data["left_width"] = max(180, s0)
+                 data["right_width"] = max(180, total_w - s1)
+                 data["log_height"] = max(110, total_h - sc)
+                 self._saved_layout.update({k: data[k] for k in ("geometry", "zoomed", "left_width", "right_width", "log_height")})
+             with open(CONFIG_FILE, "w", encoding="utf-8") as f:
+                 json.dump(data, f, ensure_ascii=False, indent=2)
+         except Exception:
+             pass
```

```diff
@@ Изменение #7 @@
- self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
-         self._processed_signatures.clear()
+ self._processed_signatures.clear()
```

---

## ⚡ Изменения от 2026-12-07 15:36:25
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:24
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:24
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:24
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:24
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:23
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:20
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:19
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:18
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:14
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:12
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

```diff
@@ Изменение #2 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:36:08
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def _watch_clipboard(self):
-         if self.auto_apply_var.get():
-             clip = self.get_clipboard()
-             if clip and clip != self._last_seen_clipboard:
-                 self._last_seen_clipboard = clip
-                 norm = clip.replace('\r\n', '\n')
-                 if "ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ" not in norm:
-                     if re.search(r'^<{5,}\s*SEARCH[ \t]*\n.*?^={5,}[ \t]*\n.*?^>{5,}\s*REPLACE', norm, re.DOTALL | re.MULTILINE):
-                         self.apply_from_clipboard()
-                         if self.modified_files:
-                             self.bell()
-                             self.status_var.set("🟢 [АВТО-ПРИМЕНЕНИЕ] " + self.status_var.get())
-         self.after(500, self._watch_clipboard)
+ def _get_blocks_signature(self, text: str) -> str:
+         """Возвращает уникальный отпечаток блоков SEARCH/REPLACE, игнорируя мусор вокруг них."""
+         norm = text.replace('\r\n', '\n')
+         rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
+         pairs = [(m.group(1).strip(), m.group(2).strip()) for m in rx.finditer(norm)]
+         if not pairs:
+             return ""
+         return json.dumps(pairs, ensure_ascii=False)
+     def _read_project_files_quick(self, proj_path: str) -> dict:
+         res = {}
+         if not proj_path or not os.path.isdir(proj_path):
+             return res
+         for root, dirs, files in os.walk(proj_path):
+             dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
+             for file in files:
+                 if file in IGNORE_FILES or not file.endswith(CODE_EXTS):
+                     continue
+                 abs_p = os.path.join(root, file)
+                 try:
+                     if os.path.getsize(abs_p) > MAX_FILE_SIZE:
+                         continue
+                     rel_p = os.path.relpath(abs_p, proj_path).replace('\\', '/')
+                     with open(abs_p, 'r', encoding='utf-8') as f:
+                         res[rel_p] = f.read().replace('\r\n', '\n')
+                 except Exception:
+                     pass
+         return res
+     def _auto_select_matching_project(self, blocks: list) -> str | None:
+         """Если открыта не та вкладка проекта — автоматически находит нужный проект среди вкладок и переключается на него!"""
+         if len(self.projects) <= 1 or not blocks:
+             return None
+         def score_project(proj_path: str, p_files: dict) -> int:
+             score = 0
+             p_name = os.path.basename(proj_path.rstrip("/\\")).casefold()
+             for hint_file, search_body, replace_body in blocks:
+                 s_c, r_c = search_body.strip(), replace_body.strip()
+                 h_c = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('/').casefold() if hint_file else ""
+                 if s_c and any(s_c in content or re.search(make_flexible_regex(s_c), content) for content in p_files.values()):
+                     score += 20
+                     continue
+                 if h_c and any(k.casefold() == h_c or k.casefold().endswith("/" + h_c) for k in p_files):
+                     score += 10
+                     continue
+                 if r_c and any(r_c in content for content in p_files.values()):
+                     score += 5
+                     continue
+                 if p_name and (p_name in h_c or f"namespace {p_name}" in r_c.casefold()):
+                     score += 8
+             return score
+         active_score = score_project(self.active_project, self.files_cache)
+         # Если все блоки идеально нашлись в текущем проекте — никуда не переключаемся
+         if active_score >= 20 * len(blocks):
+             return None
+         best_proj = self.active_project
+         best_score = active_score
+         for proj_path in self.projects:
+             if proj_path == self.active_project:
+                 continue
+             p_files = self._read_project_files_quick(proj_path)
+             sc = score_project(proj_path, p_files)
+             if sc > best_score:
+                 best_score = sc
+                 best_proj = proj_path
+         if best_proj != self.active_project and best_score > active_score:
+             self.switch_project(best_proj)
+             return os.path.basename(best_proj.rstrip("/\\"))
+         return None
+     def _watch_clipboard(self):
+         if self.auto_apply_var.get():
+             clip = self.get_clipboard()
+             if clip and clip != self._last_seen_clipboard:
+                 self._last_seen_clipboard = clip
+                 norm = clip.replace('\r\n', '\n')
+                 if "ШПАРГАЛКА-ИНСТРУКЦИЯ ДЛЯ ИИ" not in norm:
+                     sig = self._get_blocks_signature(norm)
+                     # Применяем ТОЛЬКО если такой набор блоков ещё не применялся!
+                     if sig and sig not in self._processed_signatures:
+                         self._processed_signatures.add(sig)
+                         self.apply_from_clipboard(is_auto=True)
+                         if self.modified_files:
+                             self.bell()
+                             self.status_var.set("🟢 [АВТО-ПРИМЕНЕНИЕ] " + self.status_var.get())
+         self.after(500, self._watch_clipboard)
```

---

## ⚡ Изменения от 2026-12-07 15:36:04
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.sticky_target_line = None
-         self._code_start_ed_line = 1
-         self._saved_layout = {}
+ self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._processed_signatures = set()
```

---

## ⚡ Изменения от 2026-12-07 15:35:54
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def apply_from_clipboard(self):
-         raw_clip = self.get_clipboard().replace('\r\n', '\n')
-         if not raw_clip.strip():
-             return
-         self.reload_project()
-         files_content = dict(self.files_cache)
-         orig_snapshot = dict(files_content)
-         self.last_backups.clear()
-         self.modified_files.clear()
-         self.modified_methods.clear()
-         self.file_diffs.clear()
-         block_rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
-         file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)
-         blocks = []
-         prev_end = 0
-         for m in block_rx.finditer(raw_clip):
-             # Ищем FILE: в тексте перед блоком (до 350 символов вверх) или на первой строке внутри SEARCH
-             prefix_chunk = raw_clip[max(prev_end, m.start() - 350):m.start()]
-             f_matches = file_rx.findall(prefix_chunk)
-             hint_file = f_matches[-1].strip() if f_matches else ""
-             search_body, replace_body = m.group(1), m.group(2)
-             if not hint_file and search_body.lstrip().upper().startswith("FILE:"):
-                 first_ln, _, rest_s = search_body.lstrip().partition('\n')
-                 fm = file_rx.search(first_ln)
-                 if fm:
-                     hint_file = fm.group(1).strip()
-                     search_body = rest_s
-             blocks.append((hint_file, search_body, replace_body))
-             prev_end = m.end()
-         applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
+ def apply_from_clipboard(self, is_auto: bool = False):
+         raw_clip = self.get_clipboard().replace('\r\n', '\n')
+         if not raw_clip.strip():
+             return
+         sig = self._get_blocks_signature(raw_clip)
+         if sig:
+             self._processed_signatures.add(sig)
+         self.reload_project()
+         block_rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
+         file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)
+         blocks = []
+         prev_end = 0
+         for m in block_rx.finditer(raw_clip):
+             prefix_chunk = raw_clip[max(prev_end, m.start() - 350):m.start()]
+             f_matches = file_rx.findall(prefix_chunk)
+             hint_file = f_matches[-1].strip() if f_matches else ""
+             search_body, replace_body = m.group(1), m.group(2)
+             if not hint_file and search_body.lstrip().upper().startswith("FILE:"):
+                 first_ln, _, rest_s = search_body.lstrip().partition('\n')
+                 fm = file_rx.search(first_ln)
+                 if fm:
+                     hint_file = fm.group(1).strip()
+                     search_body = rest_s
+             blocks.append((hint_file, search_body, replace_body))
+             prev_end = m.end()
+         # Автоматически переключаемся на нужную вкладку проекта, если сейчас открыт другой проект!
+         switched_to = self._auto_select_matching_project(blocks)
+         files_content = dict(self.files_cache)
+         orig_snapshot = dict(files_content)
+         self.last_backups.clear()
+         self.modified_files.clear()
+         self.modified_methods.clear()
+         self.file_diffs.clear()
+         applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
+         if switched_to:
+             log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))
```

---

## ⚡ Изменения от 2026-12-07 15:35:49
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.reload_project()
-         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
+ self._processed_signatures.clear()
+         self.reload_project()
+         self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")
```

---

## ⚡ Изменения от 2026-12-07 15:30:17
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- for fname in self.modified_files:
-             abs_p = os.path.join(self.active_project, fname)
-             if fname in orig_snapshot:
-                 self.last_backups[abs_p] = orig_snapshot[fname]
-             os.makedirs(os.path.dirname(abs_p) or '.', exist_ok=True)
-             with open(abs_p, 'w', encoding='utf-8') as f:
-                 f.write(files_content[fname])
-         if self.modified_files:
-             self._append_to_changes_file(applied, failed)
+ for fname in self.modified_files:
+             abs_p = os.path.join(self.active_project, fname)
+             if fname in orig_snapshot:
+                 self.last_backups[abs_p] = orig_snapshot[fname]
+             os.makedirs(os.path.dirname(abs_p) or '.', exist_ok=True)
+             with open(abs_p, 'w', encoding='utf-8') as f:
+                 f.write(files_content[fname])
+         if self.modified_files:
+             # Обновляем метку времени .csproj, чтобы Visual Studio мгновенно увидела все новые папки и .cs файлы!
+             for k in files_content:
+                 if k.endswith(".csproj"):
+                     try:
+                         os.utime(os.path.join(self.active_project, k), None)
+                     except Exception:
+                         pass
+             self._append_to_changes_file(applied, failed)
```

---

## ⚡ Изменения от 2026-12-07 15:27:33
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- if blocks:
-             log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
-             proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""
-             for i, (hint_file, search, replace) in enumerate(blocks, 1):
-                 s_clean, r_clean = search.strip(), replace.strip()
-                 hint = hint_file.strip().strip('`*# ').replace('\\', '/') if hint_file else None
-                 # Если SEARCH пустой и FILE: не захватился — сами вычисляем путь из namespace и имени класса C#!
-                 if not s_clean and not hint and r_clean:
-                     m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
-                     m_cl = re.search(r'\b(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
-                     if m_cl:
-                         cls_n = m_cl.group(1)
-                         if m_ns:
-                             ns_parts = m_ns.group(1).split('.')
-                             if proj_name and ns_parts[0].casefold() == proj_name.casefold():
-                                 ns_parts = ns_parts[1:]
-                             hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
-                         else:
-                             hint = f"{cls_n}.cs"
-                 order = list(files_content.keys())
-                 if hint and not s_clean:
-                     if hint in files_content and files_content[hint].strip() == r_clean:
-                         already += 1
-                         log_entries.append((f"ℹ️ #{i} -> [{hint}] — УЖЕ СУЩЕСТВУЕТ С ЭТИМ КОДОМ\n", "log_info"))
-                         continue
-                     is_new = hint not in files_content
-                     old_c = files_content.get(hint, "")
-                     files_content[hint] = r_clean + '\n'
-                     self.modified_files.add(hint)
-                     self.file_diffs.setdefault(hint, []).append((old_c, r_clean))
-                     applied += 1
-                     act = "СОЗДАН НОВЫЙ ФАЙЛ!" if is_new else "ФАЙЛ ПЕРЕЗАПИСАН!"
-                     log_entries.append((f"✅ #{i} -> [{hint}] — {act}\n", "log_ok"))
-                     continue
-                 elif hint and hint in files_content:
-                     order.remove(hint)
-                     order.insert(0, hint)
+ if blocks:
+             log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
+             proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""
+             # Находим настоящую папку проекта (где лежит .csproj / Program.cs), если открыта верхняя папка решения (.sln)
+             root_has_csproj = any("/" not in k and k.endswith(".csproj") for k in files_content)
+             code_root_prefix = ""
+             if not root_has_csproj:
+                 csproj_dirs = sorted({os.path.dirname(k).replace('\\', '/') for k in files_content if k.endswith(".csproj") and "/" in k})
+                 if len(csproj_dirs) == 1:
+                     code_root_prefix = csproj_dirs[0]
+                 elif proj_name and any(k.casefold().startswith(proj_name.casefold() + "/") for k in files_content):
+                     code_root_prefix = proj_name
+             for i, (hint_file, search, replace) in enumerate(blocks, 1):
+                 s_clean, r_clean = search.strip(), replace.strip()
+                 hint = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('/') if hint_file else None
+                 # Если SEARCH пустой и FILE: не захватился — сами вычисляем путь из namespace и имени класса C#!
+                 if not s_clean and not hint and r_clean:
+                     m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
+                     m_cl = re.search(r'\b(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
+                     if m_cl:
+                         cls_n = m_cl.group(1)
+                         if m_ns:
+                             ns_parts = m_ns.group(1).split('.')
+                             if proj_name and ns_parts[0].casefold() == proj_name.casefold():
+                                 ns_parts = ns_parts[1:]
+                             hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
+                         else:
+                             hint = f"{cls_n}.cs"
+                 # Авто-привязка пути к папке проекта (.csproj), чтобы файлы не создавались в корне решения (.sln)
+                 if hint:
+                     if code_root_prefix and not hint.casefold().startswith(code_root_prefix.casefold() + "/"):
+                         # Если ранее этот файл был ошибочно создан в корне решения — удаляем ошибочный дубликат!
+                         wrong_abs = os.path.join(self.active_project, hint)
+                         if os.path.isfile(wrong_abs):
+                             try:
+                                 os.remove(wrong_abs)
+                                 files_content.pop(hint, None)
+                                 os.removedirs(os.path.dirname(wrong_abs))
+                             except Exception:
+                                 pass
+                         hint = f"{code_root_prefix}/{hint}"
+                     # Ищем точное совпадение с существующим файлом без учета регистра
+                     for existing_k in list(files_content.keys()):
+                         if existing_k.casefold() == hint.casefold() or existing_k.casefold().endswith("/" + hint.casefold()):
+                             if not code_root_prefix or existing_k.casefold().startswith(code_root_prefix.casefold() + "/"):
+                                 hint = existing_k
+                                 break
+                 order = list(files_content.keys())
+                 if hint and not s_clean:
+                     if hint in files_content and files_content[hint].strip() == r_clean:
+                         already += 1
+                         log_entries.append((f"ℹ️ #{i} -> [{hint}] — УЖЕ СУЩЕСТВУЕТ С ЭТИМ КОДОМ\n", "log_info"))
+                         continue
+                     is_new = hint not in files_content
+                     old_c = files_content.get(hint, "")
+                     files_content[hint] = r_clean + '\n'
+                     self.modified_files.add(hint)
+                     self.file_diffs.setdefault(hint, []).append((old_c, r_clean))
+                     applied += 1
+                     act = "СОЗДАН НОВЫЙ ФАЙЛ!" if is_new else "ФАЙЛ ПЕРЕЗАПИСАН!"
+                     log_entries.append((f"✅ #{i} -> [{hint}] — {act}\n", "log_ok"))
+                     continue
+                 elif hint and hint in files_content:
+                     order.remove(hint)
+                     order.insert(0, hint)
```

---

## ⚡ Изменения от 2026-12-07 14:44:36
**Файлы (1):** main.py | **Применено:** 3 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def _diagnose_failure(self, hint: str | None, s_clean: str, files_content: dict) -> str:
-         if not s_clean:
-             return "Блок SEARCH пустой и не указан новый файл FILE:."
-         if hint and hint not in files_content:
-             return f"Файл '{hint}' не существует в папке проекта."
-         first_line = next((l.strip() for l in s_clean.split('\n') if l.strip()), "")
-         for fname in ([hint] if (hint and hint in files_content) else list(files_content.keys())):
-             for ln, line in enumerate(files_content[fname].split('\n'), 1):
-                 if first_line and first_line in line:
-                     return f"1-я строка найдена в [{fname}] (стр. {ln}), но код внутри блока отличается от файла."
-         return f"Строка «{first_line[:50]}» не найдена ни в одном файле проекта."
+ def _diagnose_failure(self, hint: str | None, s_clean: str, r_clean: str, files_content: dict) -> str:
+         s_preview = "\n      ".join(s_clean.split('\n')[:8])
+         if s_clean.count('\n') >= 8:
+             s_preview += f"\n      ... (ещё {s_clean.count(chr(10)) - 7} стр.)"
+         r_preview = "\n      ".join(r_clean.split('\n')[:8]) if r_clean else "(удаление блока)"
+         if r_clean.count('\n') >= 8:
+             r_preview += f"\n      ... (ещё {r_clean.count(chr(10)) - 7} стр.)"
+         debug_tail = (
+             f"\n   ┌── 🔍 ЧТО ИСКАЛ (SEARCH):\n      {s_preview}"
+             f"\n   └── ✏️ НА ЧТО ПЫТАЛСЯ ПОМЕНЯТЬ (REPLACE):\n      {r_preview}"
+         )
+         if not s_clean:
+             return "Блок SEARCH пустой и не указан новый файл FILE:." + debug_tail
+         if hint and hint not in files_content:
+             return f"Файл '{hint}' не существует в папке проекта." + debug_tail
+         s_lines = [l.strip() for l in s_clean.split('\n') if l.strip()]
+         first_line = s_lines[0] if s_lines else ""
+         for fname in ([hint] if (hint and hint in files_content) else list(files_content.keys())):
+             f_lines = files_content[fname].split('\n')
+             for ln, line in enumerate(f_lines, 1):
+                 if first_line and first_line in line:
+                     # Ищем точную первую строчку, на которой блок SEARCH разошелся с файлом
+                     f_idx = ln - 1
+                     for s_i, s_ln in enumerate(s_lines):
+                         while f_idx < len(f_lines) and not f_lines[f_idx].strip():
+                             f_idx += 1
+                         if f_idx >= len(f_lines):
+                             return f"1-я строка найдена в [{fname}] (стр. {ln}), но файл закончился раньше конца блока SEARCH." + debug_tail
+                         if f_lines[f_idx].strip() != s_ln:
+                             return (
+                                 f"1-я строка найдена в [{fname}] (стр. {ln}), но на стр. {f_idx + 1} код отличается!\n"
+                                 f"      ❗ Искал строку #{s_i + 1}: «{s_ln[:85]}»\n"
+                                 f"      ❗ А в файле (стр. {f_idx + 1}): «{f_lines[f_idx].strip()[:85]}»"
+                                 + debug_tail
+                             )
+                         f_idx += 1
+                     return f"1-я строка найдена в [{fname}] (стр. {ln}), но код внутри блока отличается от файла." + debug_tail
+         return f"Строка «{first_line[:60]}» не найдена ни в одном файле проекта." + debug_tail
```

```diff
@@ Изменение #2 @@
- log_entries.append((f"❌ #{i} {f'[{hint}] ' if hint else ''}— НЕ ПРИМЕНЕН!\n", "log_err"))
-                         log_entries.append((f"   ↳ Причина: {self._diagnose_failure(hint, s_clean, files_content)}\n", "log_reason"))
+ log_entries.append((f"❌ #{i} {f'[{hint}] ' if hint else ''}— НЕ ПРИМЕНЕН!\n", "log_err"))
+                         log_entries.append((f"   ↳ Причина: {self._diagnose_failure(hint, s_clean, r_clean, files_content)}\n", "log_reason"))
```

```diff
@@ Изменение #3 @@
- fetch("http://127.0.0.1:17321/apply", {
-             method: "POST",
-             headers: { "Content-Type": "text/plain;charset=utf-8" },
-             body: fullText
-         }).then(() => {
-             showToast(`⚡ Авто-отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
-         }).catch(() => {
-             if (force) showToast("❌ Программа AI Bridge не запущена (порт 17321)!", "#c42b1c");
-         });
+ const payload = force ? (fullText + `\\n<!-- push_${Date.now()} -->`) : fullText;
+         const ta = document.createElement("textarea");
+         ta.value = payload;
+         ta.style.position = "fixed";
+         ta.style.left = "-9999px";
+         document.body.appendChild(ta);
+         ta.focus();
+         ta.select();
+         const ok = document.execCommand("copy");
+         ta.remove();
+         if (ok) {
+             showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
+         } else if (navigator.clipboard && navigator.clipboard.writeText) {
+             navigator.clipboard.writeText(payload).then(() => {
+                 showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
+             });
+         }
```

---

## ⚡ Изменения от 2026-12-07 14:37:41
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- if __name__ == "__main__":
-     app = AIBridgeApp()
-     app.mainloop()
+ //if __name__ == "__main__":
+ //    app = AIBridgeApp()
+ //    app.mainloop()
```

---

## ⚡ Изменения от 2026-12-07 14:27:39
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- function pushToApp(force = false) {
-         const turns = document.querySelectorAll("ms-chat-turn");
-         if (!turns.length) {
-             if (force) showToast("⚠️ Сообщений в чате не найдено", "#a86e20");
-             return;
-         }
-         const lastTurn = turns[turns.length - 1];
-         const fullText = lastTurn.innerText || "";
-         if (!fullText.includes("<<<<<<< SEARCH") || !fullText.includes(">>>>>>> REPLACE")) {
-             if (force) showToast("⚠️ В последнем ответе нет блоков SEARCH/REPLACE", "#a86e20");
-             return;
-         }
-         const searchCount = (fullText.match(/<{5,}\\s*SEARCH/g) || []).length;
-         const replaceCount = (fullText.match(/>{5,}\\s*REPLACE/g) || []).length;
-         if (searchCount === 0 || searchCount !== replaceCount) {
-             if (force) showToast("⏳ ИИ ещё не дописал блок до >>>>>>> REPLACE...", "#a86e20");
-             return;
-         }
-         if (!force && fullText === lastSentHash) return;
-         lastSentHash = fullText;
-         fetch("http://127.0.0.1:17321/apply", {
-             method: "POST",
-             headers: { "Content-Type": "text/plain;charset=utf-8" },
-             body: fullText
-         }).then(() => {
-             showToast(`⚡ Отправлено в AI Bridge (${replaceCount} блок.)!`, "#2ea043");
-         }).catch(() => {
-             if (force) showToast("❌ Не удалось связаться с программой (порт 17321). Запустите AI Bridge!", "#c42b1c");
-         });
-     }
+ function pushToApp(force = false) {
+         const turns = Array.from(document.querySelectorAll("ms-chat-turn"));
+         if (!turns.length) return;
+         const sLineRx = /^[ \\t]*<{5,12}[ \\t]*SEARCH[ \\t]*$/gm;
+         const rLineRx = /^[ \\t]*>{5,12}[ \\t]*REPLACE[ \\t]*$/gm;
+         let fullText = "";
+         for (let i = turns.length - 1; i >= 0; i--) {
+             const txt = (turns[i].innerText || "").replace(/\\r\\n/g, "\\n");
+             if (/^[ \\t]*<{5,12}[ \\t]*SEARCH[ \\t]*$/m.test(txt)) {
+                 fullText = txt;
+                 break;
+             }
+         }
+         if (!fullText) {
+             if (force) showToast("⚠️ В ответах не найдено блоков SEARCH/REPLACE", "#a86e20");
+             return;
+         }
+         const sMatches = [...fullText.matchAll(sLineRx)];
+         const rMatches = [...fullText.matchAll(rLineRx)];
+         if (rMatches.length === 0) {
+             if (force) showToast("⏳ ИИ ещё печатает первый блок...", "#a86e20");
+             return;
+         }
+         const lastS = sMatches[sMatches.length - 1].index;
+         const lastR = rMatches[rMatches.length - 1].index;
+         if (!force && (rMatches.length < sMatches.length || lastR < lastS)) return;
+         if (!force && fullText === lastSentHash) return;
+         lastSentHash = fullText;
+         fetch("http://127.0.0.1:17321/apply", {
+             method: "POST",
+             headers: { "Content-Type": "text/plain;charset=utf-8" },
+             body: fullText
+         }).then(() => {
+             showToast(`⚡ Авто-отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043");
+         }).catch(() => {
+             if (force) showToast("❌ Программа AI Bridge не запущена (порт 17321)!", "#c42b1c");
+         });
+     }
```

---

## ⚡ Изменения от 2026-12-07 14:23:03
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- pattern = r'(?:(?:FILE|# === FILE):\s*([^\n]+)\n\s*(?:```[a-zA-Z0-9_+#-]*\n)?)?^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE'
-         blocks = re.findall(pattern, raw_clip, re.DOTALL | re.MULTILINE)
-         applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
-         if blocks:
-             log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
-             for i, (hint_file, search, replace) in enumerate(blocks, 1):
-                 s_clean, r_clean = search.strip(), replace.strip()
-                 hint = hint_file.strip().strip('`*# ').replace('\\', '/') if hint_file else None
-                 order = list(files_content.keys())
-                 if hint and hint in files_content:
-                     order.remove(hint)
-                     order.insert(0, hint)
-                 elif hint and not s_clean and hint not in files_content:
-                     files_content[hint] = r_clean + '\n'
-                     self.modified_files.add(hint)
-                     self.file_diffs.setdefault(hint, []).append(("", r_clean))
-                     applied += 1
-                     log_entries.append((f"✅ #{i} -> [{hint}] — СОЗДАН НОВЫЙ ФАЙЛ!\n", "log_ok"))
-                     continue
+ block_rx = re.compile(r'^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE', re.DOTALL | re.MULTILINE)
+         file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)
+         blocks = []
+         prev_end = 0
+         for m in block_rx.finditer(raw_clip):
+             # Ищем FILE: в тексте перед блоком (до 350 символов вверх) или на первой строке внутри SEARCH
+             prefix_chunk = raw_clip[max(prev_end, m.start() - 350):m.start()]
+             f_matches = file_rx.findall(prefix_chunk)
+             hint_file = f_matches[-1].strip() if f_matches else ""
+             search_body, replace_body = m.group(1), m.group(2)
+             if not hint_file and search_body.lstrip().upper().startswith("FILE:"):
+                 first_ln, _, rest_s = search_body.lstrip().partition('\n')
+                 fm = file_rx.search(first_ln)
+                 if fm:
+                     hint_file = fm.group(1).strip()
+                     search_body = rest_s
+             blocks.append((hint_file, search_body, replace_body))
+             prev_end = m.end()
+         applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
+         if blocks:
+             log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
+             proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""
+             for i, (hint_file, search, replace) in enumerate(blocks, 1):
+                 s_clean, r_clean = search.strip(), replace.strip()
+                 hint = hint_file.strip().strip('`*# ').replace('\\', '/') if hint_file else None
+                 # Если SEARCH пустой и FILE: не захватился — сами вычисляем путь из namespace и имени класса C#!
+                 if not s_clean and not hint and r_clean:
+                     m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
+                     m_cl = re.search(r'\b(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
+                     if m_cl:
+                         cls_n = m_cl.group(1)
+                         if m_ns:
+                             ns_parts = m_ns.group(1).split('.')
+                             if proj_name and ns_parts[0].casefold() == proj_name.casefold():
+                                 ns_parts = ns_parts[1:]
+                             hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
+                         else:
+                             hint = f"{cls_n}.cs"
+                 order = list(files_content.keys())
+                 if hint and not s_clean:
+                     if hint in files_content and files_content[hint].strip() == r_clean:
+                         already += 1
+                         log_entries.append((f"ℹ️ #{i} -> [{hint}] — УЖЕ СУЩЕСТВУЕТ С ЭТИМ КОДОМ\n", "log_info"))
+                         continue
+                     is_new = hint not in files_content
+                     old_c = files_content.get(hint, "")
+                     files_content[hint] = r_clean + '\n'
+                     self.modified_files.add(hint)
+                     self.file_diffs.setdefault(hint, []).append((old_c, r_clean))
+                     applied += 1
+                     act = "СОЗДАН НОВЫЙ ФАЙЛ!" if is_new else "ФАЙЛ ПЕРЕЗАПИСАН!"
+                     log_entries.append((f"✅ #{i} -> [{hint}] — {act}\n", "log_ok"))
+                     continue
+                 elif hint and hint in files_content:
+                     order.remove(hint)
+                     order.insert(0, hint)
```

---

## ⚡ Изменения от 2026-12-07 14:22:59
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- СПОСОБ А (Точечные правки через SEARCH/REPLACE):
- FILE: путь/к/файлу.cs
- ```csharp
- <<<<<<< SEARCH
- (точные старые строчки кода из файла)
+ (новые строчки кода)
```

---

## ⚡ Изменения от 2026-12-07 14:10:23
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- pattern = r'(?:(?:FILE|# === FILE):\s*([^\n]+)\n\s*(?:```[a-zA-Z0-9_+#-]*\n)?)?^<{5,}\s*SEARCH[ \t]*\n(.*?)^={5,}[ \t]*\n(.*?)^>{5,}\s*REPLACE'
+ pattern = r'(?:(?:FILE|# === FILE):\s*([^\n]+)\n\s*(?:```[a-zA-Z0-9_+#-]*\n)?)?^<{5,12}\s*SEARCH[ \t]*\n(.*?)^={5,12}[ \t]*\n(.*?)^>{5,12}\s*REPLACE'
```

---

## ⚡ Изменения от 2026-12-07 14:10:19
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- • Создать новый файл: оставь блок между SEARCH и ======= пустым.
- • Удалить код: оставь блок между ======= и REPLACE пустым.
+ СПОСОБ Б (Умная замена целого класса / функции):
+ =======
+ • Создать новый файл: оставь блок между SEARCH и ======= пустым.
+ • Удалить код: оставь блок между ======= и REPLACE пустым.
+ СПОСОБ Б (Умная замена целого класса / функции):
```

---

## ⚡ Изменения от 2026-12-07 14:05:34
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- tk.Button(toolbar, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(toolbar, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
+ tk.Button(toolbar, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(toolbar, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(toolbar, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
```

---

## ⚡ Изменения от 2026-12-07 14:05:30
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- {BROWSER_JS_SCRIPT}
- """
+ Мое задание: """
+ def find_indent_block_end(lines: list[str], start_idx: int) -> int:
+ =======
+ {BROWSER_JS_SCRIPT}
+ """
+ def find_indent_block_end(lines: list[str], start_idx: int) -> int:
```

---

## ⚡ Изменения от 2026-12-07 14:01:32
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def copy_cheatsheet_only(self):
-         self.set_clipboard(AI_CHEATSHEET)
-         self.status_var.set("📖 Шпаргалка скопирована в буфер!")
+ def copy_cheatsheet_only(self):
+         self.set_clipboard(AI_CHEATSHEET)
+         self.status_var.set("📖 Шпаргалка скопирована в буфер!")
+     def show_and_copy_browser_script(self):
+         self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, BROWSER_JS_GUIDE)
+         self.set_clipboard(BROWSER_JS_SCRIPT)
+         self.status_var.set("🌐 Чистый JS-скрипт для браузера скопирован в буфер обмена! Следуйте инструкции на экране.")
```

---

## ⚡ Изменения от 2026-12-07 14:01:29
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.protocol("WM_DELETE_WINDOW", self._on_close)
-         self._last_seen_clipboard = self.get_clipboard()
-         self.after(500, self._watch_clipboard)
+ self.protocol("WM_DELETE_WINDOW", self._on_close)
+         self._last_seen_clipboard = self.get_clipboard()
+         self._start_browser_bridge_server()
+         self.after(500, self._watch_clipboard)
```

---

## ⚡ Изменения от 2026-12-07 14:01:23
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- СПОСОБ Б (Умная замена целого класса / функции):
- Просто напиши обновленный класс (class Name...) или функцию (def name...) целиком в блоке кода — программа сама найдет нужный файл проекта и заменит этот класс!
+ Мое задание: """
+ =======
+ СПОСОБ Б (Умная замена целого класса / функции):
+ Просто напиши обновленный класс (class Name...) или функцию (def name...) целиком в блоке кода — программа сама найдет нужный файл проекта и заменит этот класс!
+ ===================================================================
+ Мое задание: """
+ BROWSER_JS_SCRIPT = """// ==UserScript==
+ // @name         AI Studio -> AutoReplacer Bridge
+ // @namespace    http://tampermonkey.net/
+ // @version      1.2
+ // @description  Автоматически отправляет блоки SEARCH/REPLACE из Google AI Studio напрямую в программу AI Bridge
+ // @match        https://aistudio.google.com/*
+ // @grant        none
+ // ==/UserScript==
+ (function() {
+     'use strict';
+     let lastSentHash = "";
+     let idleTimer = null;
+     function showToast(msg, color = "#0e639c") {
+         let t = document.createElement("div");
+         t.textContent = msg;
+         t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);transition:opacity 0.3s;`;
+         document.body.appendChild(t);
+         setTimeout(() => t.remove(), 3500);
+     }
+     function pushToApp(force = false) {
+         const turns = document.querySelectorAll("ms-chat-turn");
+         if (!turns.length) {
+             if (force) showToast("⚠️ Сообщений в чате не найдено", "#a86e20");
+             return;
+         }
+         const lastTurn = turns[turns.length - 1];
+         const fullText = lastTurn.innerText || "";
+         if (!fullText.includes("<<<<<<< SEARCH") || !fullText.includes(">>>>>>> REPLACE")) {
+             if (force) showToast("⚠️ В последнем ответе нет блоков SEARCH/REPLACE", "#a86e20");
+             return;
+         }
+         const searchCount = (fullText.match(/<{5,}\\s*SEARCH/g) || []).length;
+         const replaceCount = (fullText.match(/>{5,}\\s*REPLACE/g) || []).length;
+         if (searchCount === 0 || searchCount !== replaceCount) {
+             if (force) showToast("⏳ ИИ ещё не дописал блок до >>>>>>> REPLACE...", "#a86e20");
+             return;
+         }
+         if (!force && fullText === lastSentHash) return;
+         lastSentHash = fullText;
+         fetch("http://127.0.0.1:17321/apply", {
+             method: "POST",
+             headers: { "Content-Type": "text/plain;charset=utf-8" },
+             body: fullText
+         }).then(() => {
+             showToast(`⚡ Отправлено в AI Bridge (${replaceCount} блок.)!`, "#2ea043");
+         }).catch(() => {
+             if (force) showToast("❌ Не удалось связаться с программой (порт 17321). Запустите AI Bridge!", "#c42b1c");
+         });
+     }
+     // Добавляем удобную кнопку в правый нижний угол AI Studio
+     const oldBtn = document.getElementById("ai-bridge-push-btn");
+     if (oldBtn) oldBtn.remove();
+     const btn = document.createElement("button");
+     btn.id = "ai-bridge-push-btn";
+     btn.textContent = "⚡ Отправить в AI Bridge";
+     btn.style = "position:fixed;bottom:18px;right:20px;background:#0e639c;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
+     btn.onclick = () => pushToApp(true);
+     document.body.appendChild(btn);
+     const observer = new MutationObserver(() => {
+         clearTimeout(idleTimer);
+         idleTimer = setTimeout(() => pushToApp(false), 1200);
+     });
+     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
+     showToast("🟢 Мост с AI Bridge активирован!");
+ })();"""
+ BROWSER_JS_GUIDE = f"""===========================================================================
+ 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ АВТО-ОТПРАВКУ ИЗ БРАУЗЕРА В ПРОГРАММУ
+ ===========================================================================
+ ✅ САМ JS-СКРИПТ УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
+ Этот скрипт соединяет вкладку Google AI Studio с вашей программой напрямую
+ через локальный порт http://127.0.0.1:17321/apply.
+ Как только ИИ допишет ответ с блоками SEARCH/REPLACE — браузер САМ через
+ 1 секунду перешлет код в программу, и файлы обновятся вообще без нажатия Copy!
+ Также в правом нижнем углу сайта AI Studio появится синяя кнопка:
+ [⚡ Отправить в AI Bridge] — на случай, если захотите отправить ответ вручную.
+ ---------------------------------------------------------------------------
+ ВАРИАНТ 1 (ЛУЧШИЙ — НАСТРОИТЬ ОДИН РАЗ НАВСЕГДА ЧЕРЕЗ TAMPERMONKEY):
+ ---------------------------------------------------------------------------
+ 1. Установите в браузер (Chrome / Edge / Яндекс / Opera) бесплатное расширение
+    «Tampermonkey» из магазина расширений.
+ 2. Нажмите на иконку Tampermonkey в браузере -> «Создать новый скрипт...».
+ 3. Удалите всё, что там написано (`Ctrl + A` -> `Delete`).
+ 4. Нажмите `Ctrl + V` (скрипт уже в вашем буфере обмена!).
+ 5. Нажмите `Ctrl + S` (Сохранить) и обновите вкладку Google AI Studio (`F5`).
+    Готово! Теперь мост включается сам при каждом открытии AI Studio.
+ ---------------------------------------------------------------------------
+ ВАРИАНТ 2 (БЫСТРЫЙ — БЕЗ РАСШИРЕНИЙ ЧЕРЕЗ КОНСОЛЬ F12):
+ ---------------------------------------------------------------------------
+ 1. На открытой вкладке Google AI Studio нажмите клавишу `F12` (откроется панель
+    разработчика) и перейдите на вкладку «Console» (Консоль).
+ 2. (Если вставляете впервые и браузер просит подтвердить вставку — напишите в
+    консоли `allow pasting` или `разрешить вставку` и нажмите Enter).
+ 3. Нажмите `Ctrl + V` и `Enter`.
+    В углу экрана появится зеленая надпись «🟢 Мост с AI Bridge активирован!».
+ ===========================================================================
+ 👇 ТЕКСТ САМОГО СКРИПТА (УЖЕ В БУФЕРЕ ОБМЕНА):
+ ===========================================================================
+ {BROWSER_JS_SCRIPT}
+ """
```

---

## ⚡ Изменения от 2026-12-07 13:47:52
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def _watch_clipboard(self):
+ def _start_browser_bridge_server(self):
+         """Локальный HTTP-мост (127.0.0.1:17321): принимает код напрямую из браузера без буфера обмена!"""
+         app_ref = self
+         class BridgeHandler(BaseHTTPRequestHandler):
+             def _send_cors(self, code=200):
+                 self.send_response(code)
+                 self.send_header("Access-Control-Allow-Origin", "*")
+                 self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
+                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
+                 self.end_headers()
+             def do_OPTIONS(self):
+                 self._send_cors(200)
+             def do_POST(self):
+                 if self.path == "/apply":
+                     length = int(self.headers.get("Content-Length", 0))
+                     body = self.rfile.read(length).decode("utf-8", errors="replace")
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     if body.strip():
+                         app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
+                 else:
+                     self._send_cors(404)
+             def log_message(self, format, *args):
+                 pass
+         def run_srv():
+             try:
+                 srv = HTTPServer(("127.0.0.1", 17321), BridgeHandler)
+                 srv.serve_forever()
+             except Exception:
+                 pass
+         threading.Thread(target=run_srv, daemon=True).start()
+     def _apply_from_browser_push(self, text: str):
+         if not self.auto_apply_var.get():
+             return
+         self.set_clipboard(text)
+         self.apply_from_clipboard()
+         if self.modified_files:
+             self.bell()
+             self.status_var.set("🌐 [НАПРЯМУЮ ИЗ БРАУЗЕРА] " + self.status_var.get())
+     def _watch_clipboard(self):
```

---

## ⚡ Изменения от 2026-12-07 13:47:34
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- from datetime import datetime
- import tkinter as tk
- from tkinter import ttk, filedialog, messagebox
+ from datetime import datetime
+ import threading
+ from http.server import BaseHTTPRequestHandler, HTTPServer
+ import tkinter as tk
+ from tkinter import ttk, filedialog, messagebox
```

---

## ⚡ Изменения от 2026-12-07 13:32:29
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.clear_log()
-         self.log_write(f"📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
+ now_t = datetime.now().strftime("%H:%M:%S")
+         if self.log_box.get("1.0", tk.END).strip():
+             self.log_write("\n" + "═" * 70 + "\n", "log_head")
+         self.log_write(f"🕒 [{now_t}] 📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
```

---

## ⚡ Изменения от 2026-12-07 13:32:26
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- else:
-             all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
-             if not all_defs:
-                 self.clear_log()
-                 self.log_write("❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
-                 return
+ else:
+             all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
+             if not all_defs:
+                 now_t = datetime.now().strftime("%H:%M:%S")
+                 self.log_write(f"\n🕒 [{now_t}] ❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
+                 return
```

---

## ⚡ Изменения от 2026-12-07 13:32:20
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def _load_config(self):
-         cur = os.path.abspath(".")
-         if os.path.exists(CONFIG_FILE):
-             try:
-                 with open(CONFIG_FILE, "r", encoding="utf-8") as f:
-                     d = json.load(f)
-                     self.projects = [p for p in d.get("projects", []) if os.path.isdir(p)]
-                     self.active_project = d.get("active")
-             except Exception:
-                 pass
-         if not self.projects:
-             self.projects.append(cur)
-         if not self.active_project or self.active_project not in self.projects:
-             self.active_project = self.projects[0]
-         self._save_config()
-         self._render_project_tabs()
-         self.reload_project()
-     def _save_config(self):
-         try:
-             with open(CONFIG_FILE, "w", encoding="utf-8") as f:
-                 json.dump({"projects": self.projects, "active": self.active_project}, f, ensure_ascii=False, indent=2)
-         except Exception:
-             pass
+ def _load_config(self):
+         cur = os.path.abspath(".")
+         if os.path.exists(CONFIG_FILE):
+             try:
+                 with open(CONFIG_FILE, "r", encoding="utf-8") as f:
+                     d = json.load(f)
+                     self.projects = [p for p in d.get("projects", []) if os.path.isdir(p)]
+                     self.active_project = d.get("active")
+                     self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.search_case_var.set(d.get("search_case", False))
+                     self.search_whole_var.set(d.get("search_whole", False))
+                     self.smart_search_var.set(d.get("smart_search", True))
+                     self._saved_layout = {
+                         "geometry": d.get("geometry"),
+                         "zoomed": d.get("zoomed", False),
+                         "sash_main_0": d.get("sash_main_0"),
+                         "sash_main_1": d.get("sash_main_1"),
+                         "sash_center_0": d.get("sash_center_0"),
+                     }
+             except Exception:
+                 pass
+         if not self.projects:
+             self.projects.append(cur)
+         if not self.active_project or self.active_project not in self.projects:
+             self.active_project = self.projects[0]
+         if self._saved_layout.get("geometry"):
+             try:
+                 self.geometry(self._saved_layout["geometry"])
+             except Exception:
+                 pass
+         if self._saved_layout.get("zoomed"):
+             try:
+                 self.state("zoomed")
+             except Exception:
+                 pass
+         self._render_project_tabs()
+         self.reload_project()
+         self.after(150, self._restore_sashes)
+     def _restore_sashes(self):
+         self.update_idletasks()
+         try:
+             s0 = self._saved_layout.get("sash_main_0")
+             s1 = self._saved_layout.get("sash_main_1")
+             sc = self._saved_layout.get("sash_center_0")
+             if isinstance(s0, int) and s0 > 120:
+                 self.main_paned.sash_place(0, s0, 0)
+             if isinstance(s1, int) and s1 > 300:
+                 self.main_paned.sash_place(1, s1, 0)
+             if isinstance(sc, int) and sc > 150:
+                 self.center_paned.sash_place(0, 0, sc)
+         except Exception:
+             pass
+     def _save_config(self):
+         try:
+             data = {
+                 "projects": self.projects,
+                 "active": self.active_project,
+                 "auto_apply": self.auto_apply_var.get(),
+                 "search_case": self.search_case_var.get(),
+                 "search_whole": self.search_whole_var.get(),
+                 "smart_search": self.smart_search_var.get(),
+                 "geometry": self._saved_layout.get("geometry"),
+                 "zoomed": self._saved_layout.get("zoomed", False),
+                 "sash_main_0": self._saved_layout.get("sash_main_0"),
+                 "sash_main_1": self._saved_layout.get("sash_main_1"),
+                 "sash_center_0": self._saved_layout.get("sash_center_0"),
+             }
+             if self.winfo_width() > 300:
+                 is_zoomed = (self.state() == "zoomed")
+                 data["zoomed"] = is_zoomed
+                 if not is_zoomed:
+                     data["geometry"] = self.geometry()
+                 data["sash_main_0"] = self.main_paned.sash_coord(0)[0]
+                 data["sash_main_1"] = self.main_paned.sash_coord(1)[0]
+                 data["sash_center_0"] = self.center_paned.sash_coord(0)[1]
+                 self._saved_layout.update({k: data[k] for k in ("geometry", "zoomed", "sash_main_0", "sash_main_1", "sash_center_0")})
+             with open(CONFIG_FILE, "w", encoding="utf-8") as f:
+                 json.dump(data, f, ensure_ascii=False, indent=2)
+         except Exception:
+             pass
+     def _on_close(self):
+         self._save_config()
+         self.destroy()
```

---

## ⚡ Изменения от 2026-12-07 13:32:15
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- start_hl = int(self.editor.index(tk.END).split('.')[0])
-         target_idx = "1.0"
-         for i, l in enumerate(content.split('\n'), 1):
-             curr = self.editor.index(tk.END)
-             if i == target_line:
-                 target_idx = curr
-                 self.editor.insert(tk.END, f"{i:4d} | {l}\n", "highlight_line")
-             else:
-                 self.editor.insert(tk.END, f"{i:4d} | {l}\n")
-         self._highlight_code_in_editor(start_line=start_hl)
-         # Прокручиваем так, чтобы нужная строка оказалась ближе к центру экрана
-         t_ln = int(target_idx.split('.')[0])
-         self.editor.see(f"{max(1, t_ln - 6)}.0")
-         self.editor.see(f"{t_ln + 8}.0")
-         self.editor.see(target_idx)
+ start_hl = int(self.editor.index("end-1c").split('.')[0])
+         self._code_start_ed_line = start_hl
+         target_idx = f"{start_hl}.0"
+         for i, l in enumerate(content.split('\n'), 1):
+             curr = self.editor.index("end-1c")
+             if i == target_line:
+                 target_idx = curr
+                 self.editor.insert(tk.END, f"{i:4d} | {l}\n", "highlight_line")
+             else:
+                 self.editor.insert(tk.END, f"{i:4d} | {l}\n")
+         self._highlight_code_in_editor(start_line=start_hl)
+         t_ln = int(target_idx.split('.')[0])
+         self.editor.see(f"{max(1, t_ln - 6)}.0")
+         self.editor.see(f"{t_ln + 8}.0")
+         self.editor.see(target_idx)
+         self.after(20, self._update_sticky_line)
+     # ================= ЧИСТОЕ КОПИРОВАНИЕ ВЫДЕЛЕНИЯ И STICKY-СТРОКА =================
+     def on_editor_ctrl_key(self, event):
+         # Работает и на английской, и на русской раскладке! (keycode 67 = C/С, 65 = A/Ф)
+         if event.keycode == 67:
+             return self.copy_editor_selection()
+         if event.keycode == 65:
+             self.editor.tag_add("sel", "1.0", "end-1c")
+             return "break"
+     def copy_editor_selection(self, event=None):
+         try:
+             raw_sel = self.editor.get("sel.first", "sel.last")
+         except tk.TclError:
+             return "break"
+         if not raw_sel:
+             return "break"
+         # Убираем префиксы номеров строк "  23 | ", чтобы копировался идеально чистый код
+         cleaned_lines = [re.sub(r'^\s*\d+\s*\|\s?', '', ln) for ln in raw_sel.split('\n')]
+         clean_text = '\n'.join(cleaned_lines)
+         self.set_clipboard(clean_text)
+         self.status_var.set(f"📋 Скопирован выделенный код ({len(cleaned_lines)} стр.) — без номеров строк!")
+         return "break"
+     def _on_editor_yscroll(self, first, last):
+         self.ed_scroll_y.set(first, last)
+         self._update_sticky_line()
+     def _update_sticky_line(self):
+         """Показывает 1 строку родительского блока (цикл -> условие -> метод -> класс) над видимой областью."""
+         if not self.current_file or self.current_file not in self.files_cache:
+             self.sticky_target_line = None
+             self.sticky_var.set("")
+             return
+         top_ed_ln = int(self.editor.index("@0,2").split('.')[0])
+         top_text = self.editor.get(f"{top_ed_ln}.0", f"{top_ed_ln}.end")
+         m_num = re.match(r'^\s*(\d+)\s*\|', top_text)
+         if not m_num:
+             self.sticky_target_line = None
+             self.sticky_var.set("")
+             return
+         file_ln = int(m_num.group(1))
+         lines = self.files_cache[self.current_file].split('\n')
+         if file_ln < 1 or file_ln > len(lines):
+             return
+         cur_line = lines[file_ln - 1]
+         cur_strip = cur_line.strip()
+         if cur_strip == "{":
+             cur_indent = len(cur_line) - len(cur_line.lstrip()) + 1
+         elif not cur_strip or cur_strip == "}":
+             cur_indent = 999
+             for j in range(file_ln, min(len(lines), file_ln + 12)):
+                 if lines[j].strip() and lines[j].strip() not in ("{", "}"):
+                     cur_indent = len(lines[j]) - len(lines[j].lstrip())
+                     break
+         else:
+             cur_indent = len(cur_line) - len(cur_line.lstrip())
+         header_rx = re.compile(
+             r'^(?:namespace|class|struct|interface|record|def|async\s+def|if|elif|else|for|foreach|while|switch|try|catch|finally|except|with|using\s*\(|'
+             r'(?:public|private|protected|internal|static|partial|virtual|override|async|sealed)\b)'
+         )
+         found_ln = None
+         for idx in range(file_ln - 2, -1, -1):
+             cand = lines[idx]
+             s = cand.strip()
+             if not s or s.startswith(('//', '#', '/*', '*', '[', '@')) or s in ('{', '}'):
+                 continue
+             cand_indent = len(cand) - len(cand.lstrip())
+             if cand_indent < cur_indent:
+                 if not s.endswith(';') and (header_rx.match(s) or s.endswith(':') or s.endswith('{') or '(' in s):
+                     found_ln = idx + 1
+                     break
+         if found_ln:
+             self.sticky_target_line = found_ln
+             preview = lines[found_ln - 1].strip()
+             self.sticky_var.set(f"📌 ⬆ стр. {found_ln} | {preview[:120]}")
+         else:
+             self.sticky_target_line = None
+             self.sticky_var.set(f"📌 {self.current_file} (верхний уровень)")
+     def on_sticky_click(self):
+         """Прыжок в начало цикла -> затем в начало метода -> затем в начало класса по одному клику!"""
+         if not self.sticky_target_line or not self.current_file:
+             return
+         ed_ln = self._code_start_ed_line + self.sticky_target_line - 1
+         self.editor.tag_remove("highlight_line", "1.0", tk.END)
+         self.editor.tag_add("highlight_line", f"{ed_ln}.0", f"{ed_ln}.end+1c")
+         self.editor.yview(f"{ed_ln}.0")
+         self.current_line = self.sticky_target_line
+         self.after(20, self._update_sticky_line)
```

---

## ⚡ Изменения от 2026-12-07 13:32:09
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- # --- КОЛОНКА 2 (ЦЕНТР): РЕДАКТОР КОДА С ПОДСВЕТКОЙ VS + НИЖНИЙ ЛОГ ---
-         center_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
-         main_paned.add(center_paned, minsize=450, width=780)
-         editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
-         center_paned.add(editor_frame, minsize=260, height=520)
-         ed_top = tk.Frame(editor_frame, bg="#252526")
-         ed_top.pack(side=tk.TOP, fill=tk.X)
-         tk.Button(ed_top, text="◀ Назад", bg="#333337", fg="#dcdcdc", activebackground="#45454a", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.navigate_back, cursor="hand2").pack(side=tk.LEFT, padx=(6, 2), pady=4)
-         tk.Button(ed_top, text="➡️ К реализации (F12)", bg="#0e639c", fg="#ffffff", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.goto_definition_at_cursor, cursor="hand2").pack(side=tk.LEFT, padx=(2, 6), pady=4)
-         self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 9, "bold"), padx=6, pady=6)
-         self.view_mode_lbl.pack(side=tk.LEFT)
-         tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)
-         ed_scroll_y = ttk.Scrollbar(editor_frame)
-         ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
-         ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
-         ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
-         self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=ed_scroll_y.set, xscrollcommand=ed_scroll_x.set, wrap=tk.NONE)
-         self.editor.pack(fill=tk.BOTH, expand=True)
-         ed_scroll_y.config(command=self.editor.yview)
-         ed_scroll_x.config(command=self.editor.xview)
-         self.editor.bind("<Control-Button-1>", self.on_editor_ctrl_click)
-         self.editor.bind("<Double-Button-1>", self.on_editor_double_click)
-         self.editor.bind("<F12>", self.on_editor_f12)
-         self.editor.bind("<Button-3>", self.on_editor_right_click)
-         self.bind("<Alt-Left>", lambda e: self.navigate_back())
-         self.editor_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
-         self.editor_menu.add_command(label="➡️ Перейти к реализации (Ctrl+Клик / F12)", command=self.goto_definition_at_cursor)
-         self.editor_menu.add_command(label="◀ Назад (Alt+←)", command=self.navigate_back)
-         self.editor_menu.add_separator()
-         self.editor_menu.add_command(label="📋 Копировать выделенное", command=lambda: self.editor.event_generate("<<Copy>>"))
+ # --- КОЛОНКА 2 (ЦЕНТР): РЕДАКТОР КОДА С ПОДСВЕТКОЙ VS + НИЖНИЙ ЛОГ ---
+         center_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.center_paned = center_paned
+         main_paned.add(center_paned, minsize=450, width=780)
+         center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))
+         editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
+         center_paned.add(editor_frame, minsize=260, height=520)
+         ed_top = tk.Frame(editor_frame, bg="#252526")
+         ed_top.pack(side=tk.TOP, fill=tk.X)
+         tk.Button(ed_top, text="◀ Назад", bg="#333337", fg="#dcdcdc", activebackground="#45454a", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.navigate_back, cursor="hand2").pack(side=tk.LEFT, padx=(6, 2), pady=4)
+         tk.Button(ed_top, text="➡️ К реализации (F12)", bg="#0e639c", fg="#ffffff", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.goto_definition_at_cursor, cursor="hand2").pack(side=tk.LEFT, padx=(2, 6), pady=4)
+         self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 9, "bold"), padx=6, pady=6)
+         self.view_mode_lbl.pack(side=tk.LEFT)
+         tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)
+         # Одна прилипающая строка сверху (Sticky Line как в PyCharm: цикл -> метод -> класс)
+         self.sticky_var = tk.StringVar(value="")
+         self.sticky_btn = tk.Button(
+             editor_frame, textvariable=self.sticky_var,
+             bg="#26262a", fg="#dcdcaa", activebackground="#33333a", activeforeground="#ffffff",
+             relief=tk.FLAT, anchor="w", font=("Consolas", 9, "bold"),
+             padx=12, pady=3, cursor="hand2", command=self.on_sticky_click
+         )
+         self.sticky_btn.pack(side=tk.TOP, fill=tk.X)
+         tk.Frame(editor_frame, bg="#38383d", height=1).pack(side=tk.TOP, fill=tk.X)
+         ed_scroll_y = ttk.Scrollbar(editor_frame)
+         ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
+         self.ed_scroll_y = ed_scroll_y
+         ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
+         ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
+         self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=self._on_editor_yscroll, xscrollcommand=ed_scroll_x.set, wrap=tk.NONE)
+         self.editor.pack(fill=tk.BOTH, expand=True)
+         ed_scroll_y.config(command=self.editor.yview)
+         ed_scroll_x.config(command=self.editor.xview)
+         self.editor.bind("<Control-Button-1>", self.on_editor_ctrl_click)
+         self.editor.bind("<Double-Button-1>", self.on_editor_double_click)
+         self.editor.bind("<Control-KeyPress>", self.on_editor_ctrl_key)
+         self.editor.bind("<F12>", self.on_editor_f12)
+         self.editor.bind("<Button-3>", self.on_editor_right_click)
+         self.bind("<Alt-Left>", lambda e: self.navigate_back())
+         self.editor_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.editor_menu.add_command(label="➡️ Перейти к реализации (Ctrl+Клик / F12)", command=self.goto_definition_at_cursor)
+         self.editor_menu.add_command(label="◀ Назад (Alt+←)", command=self.navigate_back)
+         self.editor_menu.add_separator()
+         self.editor_menu.add_command(label="📋 Копировать выделенное (чистый код)", command=self.copy_editor_selection)
```

---

## ⚡ Изменения от 2026-12-07 13:32:07
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
-         main_paned = tk.PanedWindow(self, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
-         main_paned.pack(fill=tk.BOTH, expand=True)
+ # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
+         main_paned = tk.PanedWindow(self, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.main_paned = main_paned
+         main_paned.pack(fill=tk.BOTH, expand=True)
+         main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._save_config))
```

---

## ⚡ Изменения от 2026-12-07 13:32:03
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.current_file = None
-         self.current_line = 1
-         self.nav_history = []
-         self._setup_styles()
-         self._build_ui()
-         self._load_config()
-         self._last_seen_clipboard = self.get_clipboard()
-         self.after(500, self._watch_clipboard)
+ self.current_file = None
+         self.current_line = 1
+         self.nav_history = []
+         self.sticky_target_line = None
+         self._code_start_ed_line = 1
+         self._saved_layout = {}
+         self._setup_styles()
+         self._build_ui()
+         self._load_config()
+         # Автосохранение галочек при любом переключении
+         for var in (self.auto_apply_var, self.search_case_var, self.search_whole_var, self.smart_search_var):
+             var.trace_add("write", lambda *_: self._save_config())
+         self.protocol("WM_DELETE_WINDOW", self._on_close)
+         self._last_seen_clipboard = self.get_clipboard()
+         self.after(500, self._watch_clipboard)
```

---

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

