## ⚡ Изменения от 2026-12-20 10:07:07
**Коммит:** Шаг 6: Удалить тестовые поля _acc_test_1..5
> Удалены все тестовые поля self._acc_test_1, self._acc_test_2, self._acc_test_3, self._acc_test_4 и self._acc_test_5 из AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._standalone_need_last_ts = 0.0
-         self._acc_test_1 = 1
-         self._acc_test_2 = 2
-         self._acc_test_3 = 3
-         self._acc_test_4 = 4
-         self._acc_test_5 = 5
-         self.search_var = tk.StringVar()
+ self._standalone_need_last_ts = 0.0
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-20 10:06:36
**Коммит:** Шаг 5: Добавить тестовое поле _acc_test_5
> Добавлено тестовое поле self._acc_test_5 = 5 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._acc_test_1 = 1
-         self._acc_test_2 = 2
-         self._acc_test_3 = 3
-         self._acc_test_4 = 4
-         self.search_var = tk.StringVar()
+ self._acc_test_1 = 1
+         self._acc_test_2 = 2
+         self._acc_test_3 = 3
+         self._acc_test_4 = 4
+         self._acc_test_5 = 5
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-20 10:06:04
**Коммит:** Шаг 4: Добавить тестовое поле _acc_test_4
> Добавлено тестовое поле self._acc_test_4 = 4 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._acc_test_1 = 1
-         self._acc_test_2 = 2
-         self._acc_test_3 = 3
-         self.search_var = tk.StringVar()
+ self._acc_test_1 = 1
+         self._acc_test_2 = 2
+         self._acc_test_3 = 3
+         self._acc_test_4 = 4
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-20 10:05:17
**Коммит:** Шаг 3: Добавить тестовое поле _acc_test_3
> Добавлено тестовое поле self._acc_test_3 = 3 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._acc_test_1 = 1
-         self._acc_test_2 = 2
-         self.search_var = tk.StringVar()
+ self._acc_test_1 = 1
+         self._acc_test_2 = 2
+         self._acc_test_3 = 3
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-20 10:04:40
**Коммит:** Шаг 2: Добавить тестовое поле _acc_test_2
> Добавлено тестовое поле self._acc_test_2 = 2 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._acc_test_1 = 1
-         self.search_var = tk.StringVar()
+ self._acc_test_1 = 1
+         self._acc_test_2 = 2
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-20 10:04:06
**Коммит:** Шаг 1: Добавить тестовое поле _acc_test_1
> Добавлено тестовое поле self._acc_test_1 = 1 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._standalone_need_last_ts = 0.0
-         self.search_var = tk.StringVar()
+ self._standalone_need_last_ts = 0.0
+         self._acc_test_1 = 1
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-20 10:00:45
**Коммит:** Ускорена загрузка Git-истории и снята блокировка на _git_lock
> Чтение веток, тегов, статуса и лога в refresh_git_fork_view переведено на неблокирующий режим без ожидания _git_lock (--no-optional-locks, объединённый for-each-ref, обработка ошибок и счётчик генераций), а фоновый авто-pull перестал блокировать интерфейс и сократил таймаут fetch до 15с.
**Файлы (1):** main.py | **Применено:** 3 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- def refresh_git_fork_view(self, do_fetch: bool = False):
-         cwd = self.active_project
-         if not cwd or not os.path.isdir(cwd):
-             return
-         proj_name = os.path.basename(cwd.rstrip("/\\"))
-         self.git_view_title_var.set(f"⏳ Загрузка Git-истории ({proj_name})...")
-         branch_filter = self._git_branch_filter
-         def worker():
-             with self._git_lock:
-                 rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=10)
-                 if rc != 0 or out.strip().lower() != "true":
-                     self.after(0, lambda: self._render_git_not_a_repo(proj_name))
-                     return
-                 if do_fetch:
-                     self._run_git(["fetch", "--all", "--prune"], cwd=cwd, use_auth=True, silent_auth=False, timeout=45)
-                 rc_b, out_b = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
-                 cur_branch = out_b.strip() if (rc_b == 0 and out_b.strip()) else "HEAD"
-                 # Локальные ветки
-                 local_branches = []
-                 rc_lb, out_lb = self._run_git(
-                     ["for-each-ref", "--sort=-committerdate", "--format=%(HEAD)\x1f%(refname:short)\x1f%(objectname)\x1f%(upstream:track)", "refs/heads"],
-                     cwd=cwd, timeout=12,
-                 )
-                 if rc_lb == 0:
-                     for ln in out_lb.splitlines():
-                         parts = ln.split("\x1f")
-                         if len(parts) >= 3:
-                             local_branches.append({
-                                 "is_head": parts[0].strip() == "*",
-                                 "name": parts[1].strip(),
-                                 "sha": parts[2].strip(),
-                                 "track": parts[3].strip() if len(parts) > 3 else "",
-                             })
-                 # Удалённые ветки
-                 remote_branches = []
-                 rc_rb, out_rb = self._run_git(
-                     ["for-each-ref", "--sort=-committerdate", "--format=%(refname:short)\x1f%(objectname)", "refs/remotes"],
-                     cwd=cwd, timeout=12,
-                 )
-                 if rc_rb == 0:
-                     for ln in out_rb.splitlines():
-                         parts = ln.split("\x1f")
-                         if len(parts) >= 2 and not parts[0].endswith("/HEAD"):
-                             remote_branches.append({"name": parts[0].strip(), "sha": parts[1].strip()})
-                 # Теги
-                 tags = []
-                 rc_tg, out_tg = self._run_git(
-                     ["for-each-ref", "--sort=-creatordate", "--count=25", "--format=%(refname:short)\x1f%(objectname)", "refs/tags"],
-                     cwd=cwd, timeout=10,
-                 )
-                 if rc_tg == 0:
-                     for ln in out_tg.splitlines():
-                         parts = ln.split("\x1f")
-                         if len(parts) >= 2:
-                             tags.append({"name": parts[0].strip(), "sha": parts[1].strip()})
-                 # Локальные изменения
-                 dirty_items = []
-                 rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
-                 if rc_st == 0:
-                     for ln in out_st.splitlines():
-                         if len(ln) >= 4:
-                             code = ln[:2]
-                             p = ln[3:].strip()
-                             if " -> " in p:
-                                 p = p.split(" -> ", 1)[1].strip()
-                             if p.startswith('"') and p.endswith('"'):
-                                 p = p[1:-1]
-                             dirty_items.append((code, p.replace("\\", "/")))
-                 # Граф коммитов
-                 log_args = ["log", "--date-order", "--max-count=220"]
-                 if branch_filter:
-                     log_args.append(branch_filter)
-                 else:
-                     log_args.append("--all")
-                 log_args += ["--format=%H\x1f%h\x1f%P\x1f%an\x1f%ae\x1f%ad\x1f%D\x1f%s", "--date=format:%d.%m.%Y %H:%M"]
-                 commits = []
-                 rc_lg, out_lg = self._run_git(log_args, cwd=cwd, timeout=20)
-                 if rc_lg == 0:
-                     for ln in out_lg.splitlines():
-                         parts = ln.split("\x1f")
-                         if len(parts) < 8:
-                             continue
-                         refs_raw = [r.strip() for r in parts[6].split(",") if r.strip()]
-                         is_head = any(r.startswith("HEAD ->") or r == "HEAD" for r in refs_raw)
-                         commits.append({
-                             "sha": parts[0],
-                             "short": parts[1],
-                             "parents": [p for p in parts[2].split() if p],
-                             "author": parts[3],
-                             "email": parts[4],
-                             "date": parts[5],
-                             "refs": refs_raw,
-                             "is_head": is_head,
-                             "subject": parts[7],
-                         })
-             self.after(0, lambda: self._populate_git_fork_ui(
-                 proj_name, cur_branch, local_branches, remote_branches, tags, dirty_items, commits
-             ))
-         threading.Thread(target=worker, daemon=True).start()
+ def refresh_git_fork_view(self, do_fetch: bool = False):
+         cwd = self.active_project
+         if not cwd or not os.path.isdir(cwd):
+             return
+         proj_name = os.path.basename(cwd.rstrip("/\\"))
+         gen = getattr(self, "_git_refresh_gen", 0) + 1
+         self._git_refresh_gen = gen
+         self.git_view_title_var.set(f"⏳ Загрузка Git-истории ({proj_name})...")
+         branch_filter = self._git_branch_filter
+         def load_local_snapshot():
+             # Читаем все ветки, remotes и теги одним вызовом без ожидания _git_lock
+             rc_refs, out_refs = self._run_git(
+                 [
+                     "--no-optional-locks",
+                     "for-each-ref",
+                     "--sort=-committerdate",
+                     "--format=%(refname)\x1f%(HEAD)\x1f%(refname:short)\x1f%(objectname)\x1f%(upstream:track)\x1f%(creatordate:unix)",
+                     "refs/heads",
+                     "refs/remotes",
+                     "refs/tags",
+                 ],
+                 cwd=cwd,
+                 timeout=10,
+             )
+             if rc_refs != 0:
+                 if "not a git repository" in out_refs.lower():
+                     return "not_repo", None
+                 return "error", out_refs.strip() or f"git for-each-ref завершился с кодом {rc_refs}"
+             local_branches = []
+             remote_branches = []
+             tag_rows = []
+             cur_branch = ""
+             for ln in out_refs.splitlines():
+                 parts = ln.split("\x1f")
+                 if len(parts) < 4:
+                     continue
+                 full_ref = parts[0].strip()
+                 is_head = parts[1].strip() == "*"
+                 short_n = parts[2].strip()
+                 sha = parts[3].strip()
+                 track = parts[4].strip() if len(parts) > 4 else ""
+                 ts_raw = parts[5].strip() if len(parts) > 5 else "0"
+                 if full_ref.startswith("refs/heads/"):
+                     local_branches.append({
+                         "is_head": is_head,
+                         "name": short_n,
+                         "sha": sha,
+                         "track": track,
+                     })
+                     if is_head:
+                         cur_branch = short_n
+                 elif full_ref.startswith("refs/remotes/"):
+                     if not short_n.endswith("/HEAD"):
+                         remote_branches.append({"name": short_n, "sha": sha})
+                 elif full_ref.startswith("refs/tags/"):
+                     ts_val = int(ts_raw) if ts_raw.isdigit() else 0
+                     tag_rows.append((ts_val, {"name": short_n, "sha": sha}))
+             tag_rows.sort(key=lambda x: x[0], reverse=True)
+             tags = [row[1] for row in tag_rows[:25]]
+             if not cur_branch:
+                 rc_b, out_b = self._run_git(["--no-optional-locks", "branch", "--show-current"], cwd=cwd, timeout=6)
+                 cur_branch = out_b.strip() if (rc_b == 0 and out_b.strip()) else "HEAD"
+             dirty_items = []
+             rc_st, out_st = self._run_git(["--no-optional-locks", "status", "--porcelain"], cwd=cwd, timeout=10)
+             if rc_st == 0:
+                 for ln in out_st.splitlines():
+                     if len(ln) >= 4:
+                         code = ln[:2]
+                         p = ln[3:].strip()
+                         if " -> " in p:
+                             p = p.split(" -> ", 1)[1].strip()
+                         if p.startswith('"') and p.endswith('"'):
+                             p = p[1:-1]
+                         dirty_items.append((code, p.replace("\\", "/")))
+             log_args = ["--no-optional-locks", "log", "--date-order", "--max-count=220"]
+             log_args.append(branch_filter if branch_filter else "--all")
+             log_args += ["--format=%H\x1f%h\x1f%P\x1f%an\x1f%ae\x1f%ad\x1f%D\x1f%s", "--date=format:%d.%m.%Y %H:%M"]
+             commits = []
+             rc_lg, out_lg = self._run_git(log_args, cwd=cwd, timeout=12)
+             if rc_lg == 0:
+                 for ln in out_lg.splitlines():
+                     parts = ln.split("\x1f")
+                     if len(parts) < 8:
+                         continue
+                     refs_raw = [r.strip() for r in parts[6].split(",") if r.strip()]
+                     is_head = any(r.startswith("HEAD ->") or r == "HEAD" for r in refs_raw)
+                     commits.append({
+                         "sha": parts[0],
+                         "short": parts[1],
+                         "parents": [p for p in parts[2].split() if p],
+                         "author": parts[3],
+                         "email": parts[4],
+                         "date": parts[5],
+                         "refs": refs_raw,
+                         "is_head": is_head,
+                         "subject": parts[7],
+                     })
+             return "ok", (cur_branch, local_branches, remote_branches, tags, dirty_items, commits)
+         def is_stale() -> bool:
+             return gen != getattr(self, "_git_refresh_gen", 0) or cwd != self.active_project
+         def worker():
+             try:
+                 status, data = load_local_snapshot()
+                 if is_stale():
+                     return
+                 if status == "not_repo":
+                     self.after(0, lambda: (not is_stale()) and self._render_git_not_a_repo(proj_name))
+                     return
+                 if status == "error":
+                     err_msg = str(data or "Ошибка чтения Git")
+                     def _show_err(m=err_msg):
+                         if is_stale():
+                             return
+                         self.git_view_title_var.set(f"⚠️ Ошибка Git ({proj_name})")
+                         self.log_write(f"❌ [Git-история] {m}\n", "log_err")
+                         self.status_var.set(f"⚠️ Ошибка загрузки Git-истории: {m[:80]}")
+                     self.after(0, _show_err)
+                     return
+                 def _apply_snapshot(payload=data, is_after_fetch=False):
+                     if is_stale():
+                         return
+                     cur_b, l_br, r_br, tgs, d_it, cms = payload
+                     try:
+                         self._populate_git_fork_ui(proj_name, cur_b, l_br, r_br, tgs, d_it, cms)
+                         if do_fetch and not is_after_fetch:
+                             self.git_view_title_var.set(f"📁 {proj_name}   •   🌿 {cur_b}   •   🔄 Fetch...")
+                     except Exception as ui_ex:
+                         self.git_view_title_var.set(f"⚠️ Ошибка отображения Git ({proj_name})")
+                         self.log_write(f"❌ [Git UI] {ui_ex}\n", "log_err")
+                 self.after(0, _apply_snapshot)
+                 if do_fetch:
+                     def _restore_title(br=data[0], note=""):
+                         if is_stale():
+                             return
+                         self.git_view_title_var.set(f"📁 {proj_name}   •   🌿 {br}")
+                         if note:
+                             self.log_write(f"⚠️ [Git Fetch] {note}\n", "log_reason")
+                     if self._git_lock.acquire(timeout=2.0):
+                         try:
+                             rc_f, out_f = self._run_git(
+                                 ["fetch", "--all", "--prune"],
+                                 cwd=cwd,
+                                 use_auth=True,
+                                 silent_auth=True,
+                                 timeout=25,
+                             )
+                         finally:
+                             self._git_lock.release()
+                         if is_stale():
+                             return
+                         if rc_f == 0:
+                             st2, data2 = load_local_snapshot()
+                             if st2 == "ok" and not is_stale():
+                                 self.after(0, lambda p=data2: _apply_snapshot(p, is_after_fetch=True))
+                             else:
+                                 self.after(0, _restore_title)
+                         else:
+                             self.after(0, lambda o=out_f.strip(): _restore_title(note=o))
+                     else:
+                         self.after(0, _restore_title)
+             except Exception as ex:
+                 msg = str(ex)
+                 def _show_exc(m=msg):
+                     if is_stale():
+                         return
+                     self.git_view_title_var.set(f"⚠️ Ошибка Git ({proj_name})")
+                     self.log_write(f"❌ [Git-история] {m}\n", "log_err")
+                 self.after(0, _show_exc)
+         threading.Thread(target=worker, daemon=True).start()
```

```diff
@@ Изменение #2 @@
- rc_f, out_f = self._run_git(["fetch", "origin", branch], cwd=cwd, use_auth=True, silent_auth=silent_auth, timeout=45)
+ fetch_timeout = 15 if is_auto else 45
+         rc_f, out_f = self._run_git(["fetch", "origin", branch], cwd=cwd, use_auth=True, silent_auth=silent_auth, timeout=fetch_timeout)
```

```diff
@@ Изменение #3 @@
- def worker():
-             try:
-                 with self._git_lock:
-                     rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=10)
-                     if rc != 0 or out.strip().lower() != "true":
-                         if not is_auto:
-                             self.after(0, lambda: (
-                                 self.log_write("⚠️ [Git] Папка не является Git-репозиторием. Откройте «🐙 GitHub».\n", "log_reason"),
-                                 self.status_var.set("⚠️ Нет Git-репозитория в активном проекте."),
-                             ))
-                         return
-                     rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
-                     branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
-                     outcome, conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=silent_auth, is_auto=is_auto)
+ def worker():
+             try:
+                 if is_auto:
+                     if not self._git_lock.acquire(blocking=False):
+                         return
+                 else:
+                     self._git_lock.acquire()
+                 try:
+                     rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=10)
+                     if rc != 0 or out.strip().lower() != "true":
+                         if not is_auto:
+                             self.after(0, lambda: (
+                                 self.log_write("⚠️ [Git] Папка не является Git-репозиторием. Откройте «🐙 GitHub».\n", "log_reason"),
+                                 self.status_var.set("⚠️ Нет Git-репозитория в активном проекте."),
+                             ))
+                         return
+                     rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                     branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
+                     outcome, conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=silent_auth, is_auto=is_auto)
+                 finally:
+                     self._git_lock.release()
```

---

## ⚡ Изменения от 2026-12-20 09:47:22
**Коммит:** Аккумулятор пушей и новая компоновка панелей (Авто-шаги/Пуши слева, Поиск/Дерево справа)
> Перестроены боковые панели (слева сверху Авто-шаги, снизу Аккумулятор пушей; справа сверху Поиск, снизу Обозреватель решений) и добавлена персистентная очередь коммитов с отправкой пачкой в один Push.
**Файлы (1):** main.py | **Применено:** 19 | **Ошибок:** 1

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._project_git_prefs = {}
-         self._suppress_pref_save = False
-         self._project_steps = {}
-         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
+ self._project_git_prefs = {}
+         self._suppress_pref_save = False
+         self._project_steps = {}
+         self._project_pending_pushes = {}
+         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
```

```diff
@@ Изменение #2 @@
- # --- КОЛОНКА 1 (СЛЕВА): ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ + АВТО-ШАГИ (AUTOPILOT) ---
-         left_frame = tk.Frame(main_paned, bg="#1f1f22")
-         main_paned.add(left_frame, minsize=200, width=300, stretch="never")
-         self.left_paned = tk.PanedWindow(left_frame, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
-         self.left_paned.pack(fill=tk.BOTH, expand=True)
-         self.left_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
-         # Верх левой колонки: Обозреватель решений
-         tree_pane = tk.Frame(self.left_paned, bg="#1f1f22")
-         self.left_paned.add(tree_pane, minsize=140, height=420, stretch="always")
-         tk.Label(tree_pane, text="Обозреватель решений", bg="#2d2d30", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)
-         tree_scroll = ttk.Scrollbar(tree_pane)
-         tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
-         self.tree = ttk.Treeview(tree_pane, yscrollcommand=tree_scroll.set, show="tree")
-         self.tree.pack(fill=tk.BOTH, expand=True)
-         tree_scroll.config(command=self.tree.yview)
-         self.tree.tag_configure("root_sln", foreground="#ffffff", font=("Segoe UI", 9, "bold"))
-         self.tree.tag_configure("folder", foreground="#dcb67a", font=("Segoe UI", 9))
-         self.tree.tag_configure("file_cs", foreground="#86c691", font=("Segoe UI", 9))
-         self.tree.tag_configure("file_other", foreground="#dcdcdc", font=("Segoe UI", 9))
-         self.tree.tag_configure("file_mod", foreground="#4ec9b0", font=("Segoe UI", 9, "bold"))
-         self.tree.tag_configure("class_node", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
-         self.tree.tag_configure("method", foreground="#dcdcaa", font=("Consolas", 9))
-         self.tree.tag_configure("method_mod", foreground="#ffb86c", background="#3b2e1e", font=("Consolas", 9, "bold"))
-         self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
-         self.tree.bind("<Button-3>", self.on_tree_right_click)
-         self.tree_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
-         self.tree_menu.add_command(label="📄 Копировать весь файл (Путь + Код)", command=lambda: self.copy_selected_item(force_whole_file=True))
-         self.tree_menu.add_command(label="📦 Копировать выбранный класс / метод", command=lambda: self.copy_selected_item(force_whole_file=False))
-         self.tree_menu.add_separator()
-         self.tree_menu.add_command(label="📋 Копировать файл + Шпаргалку ИИ", command=self.copy_selected_file_with_cheatsheet)
-         # Низ левой колонки: Авто-шаги (Autopilot)
-         steps_pane = tk.Frame(self.left_paned, bg="#1b1c20")
-         self.left_paned.add(steps_pane, minsize=140, height=260, stretch="never")
-         st_hdr = tk.Frame(steps_pane, bg="#252730")
-         st_hdr.pack(side=tk.TOP, fill=tk.X)
-         self.steps_title_lbl = tk.Label(st_hdr, text="🤖 АВТО-ШАГИ (0/0)", bg="#252730", fg="#4ec9b0", font=("Segoe UI", 8, "bold"), anchor="w", padx=8, pady=5)
-         self.steps_title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
-         self.bridge_status_lbl = tk.Label(st_hdr, text="⚪ Нет моста", bg="#252730", fg="#8b949e", font=("Segoe UI", 7, "bold"), padx=6)
-         self.bridge_status_lbl.pack(side=tk.RIGHT)
-         st_bar1 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=3)
-         st_bar1.pack(side=tk.TOP, fill=tk.X)
-         s_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 6, "pady": 2, "cursor": "hand2"}
-         tk.Button(st_bar1, text="▶ Старт", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=self.start_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
-         tk.Button(st_bar1, text="⏹ Стоп", bg="#8c2323", fg="white", activebackground="#b02c2c", command=self.stop_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
-         tk.Button(st_bar1, text="📥 Буфер", bg="#0f7474", fg="white", activebackground="#159191", command=self.import_steps_from_clipboard, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
-         tk.Button(st_bar1, text="📝 План", bg="#433866", fg="white", activebackground="#554780", command=self.copy_plan_prompt, **s_bs).pack(side=tk.LEFT)
-         st_bar2 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=2)
-         st_bar2.pack(side=tk.TOP, fill=tk.X)
-         tk.Label(st_bar2, text="Тест:", bg="#1f2127", fg="#aaaaaa", font=("Segoe UI", 7, "bold")).pack(side=tk.LEFT, padx=(0, 3))
-         verify_cb = ttk.Combobox(
-             st_bar2,
-             textvariable=self.step_verify_mode_var,
-             values=("Сборка + запуск", "Только сборка", "Без проверки"),
-             state="readonly",
-             width=15,
-             font=("Segoe UI", 8),
-         )
-         verify_cb.pack(side=tk.LEFT, padx=(0, 4))
-         tk.Button(st_bar2, text="🗑", bg="#30343e", fg="#ffaaaa", activebackground="#4b2929", command=self._clear_all_steps, **s_bs).pack(side=tk.RIGHT)
-         tk.Button(st_bar2, text="➕", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self._add_step_dialog, **s_bs).pack(side=tk.RIGHT, padx=(0, 3))
-         st_scroll = ttk.Scrollbar(steps_pane)
-         st_scroll.pack(side=tk.RIGHT, fill=tk.Y)
-         self.steps_tree = ttk.Treeview(steps_pane, yscrollcommand=st_scroll.set, show="tree")
-         self.steps_tree.pack(fill=tk.BOTH, expand=True)
-         st_scroll.config(command=self.steps_tree.yview)
-         self.steps_tree.tag_configure("step_pending", foreground="#cccccc", font=("Segoe UI", 8))
-         self.steps_tree.tag_configure("step_running", foreground="#ffd166", background="#3b3214", font=("Segoe UI", 8, "bold"))
-         self.steps_tree.tag_configure("step_done", foreground="#7ee787", background="#183323", font=("Segoe UI", 8, "bold"))
-         self.steps_tree.tag_configure("step_error", foreground="#ff7b72", background="#3d1c1e", font=("Segoe UI", 8, "bold"))
-         self.steps_tree.bind("<<TreeviewSelect>>", self._on_step_select)
-         self.steps_tree.bind("<Double-1>", self._on_step_double_click)
-         self.steps_tree.bind("<Button-3>", self._on_step_right_click)
-         self.steps_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
-         self.steps_menu.add_command(label="▶ Запустить с этого шага", command=lambda: self.start_autopilot(self._get_selected_step_index()))
-         self.steps_menu.add_command(label="✏️ Редактировать шаг", command=self._on_step_double_click)
-         self.steps_menu.add_separator()
-         self.steps_menu.add_command(label="↻ Сбросить статус (в ожидание)", command=lambda: self._set_step_status("pending"))
-         self.steps_menu.add_command(label="🟢 Отметить выполненным", command=lambda: self._set_step_status("done"))
-         self.steps_menu.add_separator()
-         self.steps_menu.add_command(label="⬆️ Поднять выше", command=lambda: self._move_step(-1))
-         self.steps_menu.add_command(label="⬇️ Опустить ниже", command=lambda: self._move_step(1))
-         self.steps_menu.add_command(label="🗑 Удалить шаг", command=self._delete_step)
+ # --- КОЛОНКА 1 (СЛЕВА): СВЕРХУ АВТО-ШАГИ, СНИЗУ АККУМУЛЯТОР ПУШЕЙ ---
+         left_frame = tk.Frame(main_paned, bg="#1f1f22")
+         main_paned.add(left_frame, minsize=210, width=310, stretch="never")
+         self.left_paned = tk.PanedWindow(left_frame, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.left_paned.pack(fill=tk.BOTH, expand=True)
+         self.left_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
+         # Верх левой колонки: Авто-шаги (Autopilot)
+         steps_pane = tk.Frame(self.left_paned, bg="#1b1c20")
+         self.left_paned.add(steps_pane, minsize=150, height=380, stretch="always")
+         st_hdr = tk.Frame(steps_pane, bg="#252730")
+         st_hdr.pack(side=tk.TOP, fill=tk.X)
+         self.steps_title_lbl = tk.Label(st_hdr, text="🤖 АВТО-ШАГИ (0/0)", bg="#252730", fg="#4ec9b0", font=("Segoe UI", 8, "bold"), anchor="w", padx=8, pady=5)
+         self.steps_title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
+         self.bridge_status_lbl = tk.Label(st_hdr, text="⚪ Нет моста", bg="#252730", fg="#8b949e", font=("Segoe UI", 7, "bold"), padx=6)
+         self.bridge_status_lbl.pack(side=tk.RIGHT)
+         st_bar1 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=3)
+         st_bar1.pack(side=tk.TOP, fill=tk.X)
+         s_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 6, "pady": 2, "cursor": "hand2"}
+         tk.Button(st_bar1, text="▶ Старт", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=self.start_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(st_bar1, text="⏹ Стоп", bg="#8c2323", fg="white", activebackground="#b02c2c", command=self.stop_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(st_bar1, text="📥 Буфер", bg="#0f7474", fg="white", activebackground="#159191", command=self.import_steps_from_clipboard, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(st_bar1, text="📝 План", bg="#433866", fg="white", activebackground="#554780", command=self.copy_plan_prompt, **s_bs).pack(side=tk.LEFT)
+         st_bar2 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=2)
+         st_bar2.pack(side=tk.TOP, fill=tk.X)
+         tk.Label(st_bar2, text="Тест:", bg="#1f2127", fg="#aaaaaa", font=("Segoe UI", 7, "bold")).pack(side=tk.LEFT, padx=(0, 3))
+         verify_cb = ttk.Combobox(
+             st_bar2,
+             textvariable=self.step_verify_mode_var,
+             values=("Сборка + запуск", "Только сборка", "Без проверки"),
+             state="readonly",
+             width=15,
+             font=("Segoe UI", 8),
+         )
+         verify_cb.pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(st_bar2, text="🗑", bg="#30343e", fg="#ffaaaa", activebackground="#4b2929", command=self._clear_all_steps, **s_bs).pack(side=tk.RIGHT)
+         tk.Button(st_bar2, text="➕", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self._add_step_dialog, **s_bs).pack(side=tk.RIGHT, padx=(0, 3))
+         st_scroll = ttk.Scrollbar(steps_pane)
+         st_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.steps_tree = ttk.Treeview(steps_pane, yscrollcommand=st_scroll.set, show="tree")
+         self.steps_tree.pack(fill=tk.BOTH, expand=True)
+         st_scroll.config(command=self.steps_tree.yview)
+         self.steps_tree.tag_configure("step_pending", foreground="#cccccc", font=("Segoe UI", 8))
+         self.steps_tree.tag_configure("step_running", foreground="#ffd166", background="#3b3214", font=("Segoe UI", 8, "bold"))
+         self.steps_tree.tag_configure("step_done", foreground="#7ee787", background="#183323", font=("Segoe UI", 8, "bold"))
+         self.steps_tree.tag_configure("step_error", foreground="#ff7b72", background="#3d1c1e", font=("Segoe UI", 8, "bold"))
+         self.steps_tree.bind("<<TreeviewSelect>>", self._on_step_select)
+         self.steps_tree.bind("<Double-1>", self._on_step_double_click)
+         self.steps_tree.bind("<Button-3>", self._on_step_right_click)
+         self.steps_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.steps_menu.add_command(label="▶ Запустить с этого шага", command=lambda: self.start_autopilot(self._get_selected_step_index()))
+         self.steps_menu.add_command(label="✏️ Редактировать шаг", command=self._on_step_double_click)
+         self.steps_menu.add_separator()
+         self.steps_menu.add_command(label="↻ Сбросить статус (в ожидание)", command=lambda: self._set_step_status("pending"))
+         self.steps_menu.add_command(label="🟢 Отметить выполненным", command=lambda: self._set_step_status("done"))
+         self.steps_menu.add_separator()
+         self.steps_menu.add_command(label="⬆️ Поднять выше", command=lambda: self._move_step(-1))
+         self.steps_menu.add_command(label="⬇️ Опустить ниже", command=lambda: self._move_step(1))
+         self.steps_menu.add_command(label="🗑 Удалить шаг", command=self._delete_step)
+         # Низ левой колонки: Аккумулятор пушей (копим коммиты и отправляем одной пачкой)
+         push_pane = tk.Frame(self.left_paned, bg="#191c1f")
+         self.left_paned.add(push_pane, minsize=150, height=280, stretch="never")
+         pq_hdr = tk.Frame(push_pane, bg="#1f2a26")
+         pq_hdr.pack(side=tk.TOP, fill=tk.X)
+         self.push_queue_title_lbl = tk.Label(
+             pq_hdr, text="📦 ПУШИ В ОЧЕРЕДИ (0)", bg="#1f2a26", fg="#7ee787",
+             font=("Segoe UI", 8, "bold"), anchor="w", padx=8, pady=5
+         )
+         self.push_queue_title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
+         pq_bar = tk.Frame(push_pane, bg="#1c2024", padx=4, pady=4)
+         pq_bar.pack(side=tk.TOP, fill=tk.X)
+         pq_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 6, "pady": 3, "cursor": "hand2"}
+         self.push_batch_btn = tk.Button(
+             pq_bar, text="🚀 Закоммитить и запушить", bg="#1f6f54", fg="white",
+             activebackground="#29916e", command=self.commit_and_push_accumulated, **pq_bs
+         )
+         self.push_batch_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 3))
+         tk.Button(pq_bar, text="➕", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self._add_pending_push_dialog, **pq_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(pq_bar, text="🗑", bg="#30343e", fg="#ffaaaa", activebackground="#4b2929", command=self._clear_pending_pushes_dialog, **pq_bs).pack(side=tk.LEFT)
+         pq_scroll = ttk.Scrollbar(push_pane)
+         pq_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.push_queue_tree = ttk.Treeview(push_pane, yscrollcommand=pq_scroll.set, show="tree")
+         self.push_queue_tree.pack(fill=tk.BOTH, expand=True)
+         pq_scroll.config(command=self.push_queue_tree.yview)
+         self.push_queue_tree.tag_configure("pq_item", foreground="#e6edf3", font=("Segoe UI", 8, "bold"))
+         self.push_queue_tree.tag_configure("pq_desc", foreground="#9aa5b1", font=("Segoe UI", 8))
+         self.push_queue_tree.bind("<<TreeviewSelect>>", self._on_pending_push_select)
+         self.push_queue_tree.bind("<Double-1>", self._on_pending_push_double_click)
+         self.push_queue_tree.bind("<Button-3>", self._on_pending_push_right_click)
+         self.push_queue_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.push_queue_menu.add_command(label="🚀 Закоммитить и запушить всё пачкой", command=self.commit_and_push_accumulated)
+         self.push_queue_menu.add_command(label="👁 Показать итоговый коммит", command=self._show_pending_pushes_preview_in_editor)
+         self.push_queue_menu.add_separator()
+         self.push_queue_menu.add_command(label="✏️ Редактировать запись", command=self._on_pending_push_double_click)
+         self.push_queue_menu.add_command(label="🗑 Удалить выбранную запись", command=self._delete_selected_pending_push)
+         self.push_queue_menu.add_command(label="🧹 Очистить всю очередь", command=self._clear_pending_pushes_dialog)
```

```diff
@@ Изменение #3 @@
- # --- КОЛОНКА 3 (СПРАВА): ПОИСК ПО КЛАССАМ (ВЫВОДЯТСЯ ТОЛЬКО КЛАССЫ СО СЛОВОМ) ---
-         right_frame = tk.Frame(main_paned, bg="#252526")
-         main_paned.add(right_frame, minsize=180, width=320, stretch="never")
-         tk.Label(right_frame, text="🔍 ПОИСК ПО КЛАССАМ", bg="#2d2d30", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)
-         s_box = tk.Frame(right_frame, bg="#252526", padx=8, pady=8)
-         s_box.pack(side=tk.TOP, fill=tk.X)
-         self.search_entry = tk.Entry(s_box, textvariable=self.search_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Segoe UI", 10))
-         self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 4))
-         self.search_var.trace_add("write", lambda *_: self.schedule_class_search())
-         tk.Button(s_box, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=lambda: self.search_var.set(""), cursor="hand2").pack(side=tk.RIGHT)
-         # Панель опций поиска: Регистр / Слово целиком / Умный поиск (2x клик)
-         opt_frame = tk.Frame(right_frame, bg="#252526", padx=6, pady=2)
-         opt_frame.pack(side=tk.TOP, fill=tk.X)
-         cb_st = {"bg": "#252526", "selectcolor": "#1e1e1e", "activebackground": "#252526", "font": ("Segoe UI", 8, "bold"), "cursor": "hand2"}
-         tk.Checkbutton(opt_frame, text="Aa Регистр", variable=self.search_case_var, fg="#9cdcfe", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st).pack(side=tk.LEFT, padx=(0, 4))
-         tk.Checkbutton(opt_frame, text="Слово целиком", variable=self.search_whole_var, fg="#dcdcaa", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st).pack(side=tk.LEFT, padx=4)
-         tk.Checkbutton(opt_frame, text="✨ Умный поиск", variable=self.smart_search_var, fg="#4ec9b0", activeforeground="#7ee787", **cb_st).pack(side=tk.LEFT, padx=4)
-         self.search_count_lbl = tk.Label(right_frame, text="Введите слово или 2x клик по слову в коде", bg="#252526", fg="#999999", font=("Segoe UI", 8), anchor="w", padx=10)
-         self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(2, 4))
-         s_scroll = ttk.Scrollbar(right_frame)
-         s_scroll.pack(side=tk.RIGHT, fill=tk.Y)
-         self.search_tree = ttk.Treeview(right_frame, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
-         self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=4)
-         s_scroll.config(command=self.search_tree.yview)
-         self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
-         self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
-         self.search_tree.tag_configure("cls_group", foreground="#dcdcaa", font=("Segoe UI", 8, "bold"))
-         self.search_tree.tag_configure("cls_link", foreground="#9cdcfe", font=("Consolas", 8))
-         self.search_tree.bind("<<TreeviewSelect>>", self.on_search_class_click)
-         tk.Button(right_frame, text="📋 Копировать выбранный класс (для ИИ)", bg="#0e639c", fg="white", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), pady=7, command=self.copy_selected_search_class, cursor="hand2").pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=8)
+ # --- КОЛОНКА 3 (СПРАВА): СВЕРХУ ПОИСК ПО КЛАССАМ, СНИЗУ ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ ---
+         right_frame = tk.Frame(main_paned, bg="#252526")
+         main_paned.add(right_frame, minsize=200, width=320, stretch="never")
+         self.right_paned = tk.PanedWindow(right_frame, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.right_paned.pack(fill=tk.BOTH, expand=True)
+         self.right_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
+         # Верх правой колонки: Поиск по классам
+         search_pane = tk.Frame(self.right_paned, bg="#252526")
+         self.right_paned.add(search_pane, minsize=160, height=310, stretch="never")
+         tk.Label(search_pane, text="🔍 ПОИСК ПО КЛАССАМ", bg="#2d2d30", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)
+         s_box = tk.Frame(search_pane, bg="#252526", padx=8, pady=6)
+         s_box.pack(side=tk.TOP, fill=tk.X)
+         self.search_entry = tk.Entry(s_box, textvariable=self.search_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Segoe UI", 10))
+         self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 4))
+         self.search_var.trace_add("write", lambda *_: self.schedule_class_search())
+         tk.Button(s_box, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=lambda: self.search_var.set(""), cursor="hand2").pack(side=tk.RIGHT)
+         opt_frame = tk.Frame(search_pane, bg="#252526", padx=6, pady=2)
+         opt_frame.pack(side=tk.TOP, fill=tk.X)
+         cb_st_r = {"bg": "#252526", "selectcolor": "#1e1e1e", "activebackground": "#252526", "font": ("Segoe UI", 8, "bold"), "cursor": "hand2"}
+         tk.Checkbutton(opt_frame, text="Aa Регистр", variable=self.search_case_var, fg="#9cdcfe", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st_r).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Checkbutton(opt_frame, text="Слово целиком", variable=self.search_whole_var, fg="#dcdcaa", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st_r).pack(side=tk.LEFT, padx=4)
+         tk.Checkbutton(opt_frame, text="✨ Умный поиск", variable=self.smart_search_var, fg="#4ec9b0", activeforeground="#7ee787", **cb_st_r).pack(side=tk.LEFT, padx=4)
+         self.search_count_lbl = tk.Label(search_pane, text="Введите слово или 2x клик по слову в коде", bg="#252526", fg="#999999", font=("Segoe UI", 8), anchor="w", padx=10)
+         self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(2, 4))
+         tk.Button(search_pane, text="📋 Копировать выбранный класс (для ИИ)", bg="#0e639c", fg="white", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), pady=5, command=self.copy_selected_search_class, cursor="hand2").pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=6)
+         s_scroll = ttk.Scrollbar(search_pane)
+         s_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.search_tree = ttk.Treeview(search_pane, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
+         self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=2)
+         s_scroll.config(command=self.search_tree.yview)
+         self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
+         self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
+         self.search_tree.tag_configure("cls_group", foreground="#dcdcaa", font=("Segoe UI", 8, "bold"))
+         self.search_tree.tag_configure("cls_link", foreground="#9cdcfe", font=("Consolas", 8))
+         self.search_tree.bind("<<TreeviewSelect>>", self.on_search_class_click)
+         # Низ правой колонки: Обозреватель решений Visual Studio
+         tree_pane = tk.Frame(self.right_paned, bg="#1f1f22")
+         self.right_paned.add(tree_pane, minsize=160, height=370, stretch="always")
+         tk.Label(tree_pane, text="Обозреватель решений", bg="#2d2d30", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)
+         tree_scroll = ttk.Scrollbar(tree_pane)
+         tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.tree = ttk.Treeview(tree_pane, yscrollcommand=tree_scroll.set, show="tree")
+         self.tree.pack(fill=tk.BOTH, expand=True)
+         tree_scroll.config(command=self.tree.yview)
+         self.tree.tag_configure("root_sln", foreground="#ffffff", font=("Segoe UI", 9, "bold"))
+         self.tree.tag_configure("folder", foreground="#dcb67a", font=("Segoe UI", 9))
+         self.tree.tag_configure("file_cs", foreground="#86c691", font=("Segoe UI", 9))
+         self.tree.tag_configure("file_other", foreground="#dcdcdc", font=("Segoe UI", 9))
+         self.tree.tag_configure("file_mod", foreground="#4ec9b0", font=("Segoe UI", 9, "bold"))
+         self.tree.tag_configure("class_node", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
+         self.tree.tag_configure("method", foreground="#dcdcaa", font=("Consolas", 9))
+         self.tree.tag_configure("method_mod", foreground="#ffb86c", background="#3b2e1e", font=("Consolas", 9, "bold"))
+         self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
+         self.tree.bind("<Button-3>", self.on_tree_right_click)
+         self.tree_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.tree_menu.add_command(label="📄 Копировать весь файл (Путь + Код)", command=lambda: self.copy_selected_item(force_whole_file=True))
+         self.tree_menu.add_command(label="📦 Копировать выбранный класс / метод", command=lambda: self.copy_selected_item(force_whole_file=False))
+         self.tree_menu.add_separator()
+         self.tree_menu.add_command(label="📋 Копировать файл + Шпаргалку ИИ", command=self.copy_selected_file_with_cheatsheet)
```

```diff
@@ Изменение #4 @@
- self._render_project_tabs()
-         self.reload_project()
-         self._refresh_steps_tree()
-         if self.active_view_mode == "git":
+ self._render_project_tabs()
+         self.reload_project()
+         self._refresh_steps_tree()
+         self._refresh_pending_pushes_tree()
+         if self.active_view_mode == "git":
```

```diff
@@ Изменение #5 @@
- def _get_active_cheatsheet(self) -> str:
-         return AI_CHEATSHEET_COMMIT if self.auto_git_push_var.get() else AI_CHEATSHEET
+ def _wants_commit_block(self) -> bool:
+         if self.auto_git_push_var.get():
+             return True
+         if self.active_project and os.path.isdir(os.path.join(self.active_project, ".git")):
+             return True
+         return False
+     def _get_active_cheatsheet(self) -> str:
+         return AI_CHEATSHEET_COMMIT if self._wants_commit_block() else AI_CHEATSHEET
```

```diff
@@ Изменение #6 @@
- def _clear_all_steps(self):
-         steps = self._get_active_steps()
-         if not steps:
-             return
-         if messagebox.askyesno("Очистить шаги", f"Удалить все авто-шаги ({len(steps)} шт.) для текущего проекта?"):
-             self.stop_autopilot(silent=True)
-             self._set_active_steps([])
+ def _clear_all_steps(self):
+         steps = self._get_active_steps()
+         if not steps:
+             return
+         if messagebox.askyesno("Очистить шаги", f"Удалить все авто-шаги ({len(steps)} шт.) для текущего проекта?"):
+             self.stop_autopilot(silent=True)
+             self._set_active_steps([])
+     # ================= АККУМУЛЯТОР ПУШЕЙ (ОЧЕРЕДЬ КОММИТОВ В ОДИН PUSH) =================
+     def _get_active_pending_pushes(self) -> list[dict]:
+         key = self._norm_proj_key(self.active_project)
+         if not key:
+             return []
+         return self._project_pending_pushes.setdefault(key, [])
+     def _set_active_pending_pushes(self, items: list[dict]):
+         key = self._norm_proj_key(self.active_project)
+         if not key:
+             return
+         self._project_pending_pushes[key] = items
+         self._refresh_pending_pushes_tree()
+         self._save_config()
+     def _add_pending_push_item(self, title: str, desc: str = "", files: list[str] | None = None):
+         key = self._norm_proj_key(self.active_project)
+         if not key:
+             return
+         clean_title = (title or "").strip() or f"Update ({datetime.now().strftime('%H:%M')})"
+         clean_desc = (desc or "").strip()
+         clean_files = sorted({str(f).strip() for f in (files or []) if str(f).strip()})
+         items = self._project_pending_pushes.setdefault(key, [])
+         items.append({
+             "id": f"pq_{int(time.time() * 1000)}_{len(items) + 1}",
+             "time": datetime.now().strftime("%H:%M"),
+             "title": clean_title,
+             "desc": clean_desc,
+             "files": clean_files,
+         })
+         self._refresh_pending_pushes_tree()
+         self._save_config()
+         self.log_write(f"📦 [АККУМУЛЯТОР ПУШЕЙ] Добавлено в очередь ({len(items)} шт.): {clean_title}\n", "log_info")
+     def _build_accumulated_commit_message(self, items: list[dict]) -> tuple[str, str]:
+         if not items:
+             return f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})", ""
+         if len(items) == 1:
+             return (items[0].get("title") or "").strip(), (items[0].get("desc") or "").strip()
+         titles = [(it.get("title") or "").strip() for it in items if (it.get("title") or "").strip()]
+         raw_hdr = f"Пакет ({len(items)}): " + "; ".join(titles)
+         if len(raw_hdr) > 72:
+             raw_hdr = raw_hdr[:69].rstrip(" ;,.-") + "..."
+         desc_lines = [f"Объединённые изменения ({len(items)} шт.):"]
+         for i, it in enumerate(items, 1):
+             t_p = (it.get("title") or "").strip()
+             d_p = (it.get("desc") or "").strip()
+             tm = (it.get("time") or "").strip()
+             tm_s = f"[{tm}] " if tm else ""
+             if d_p and d_p.casefold() != t_p.casefold():
+                 desc_lines.append(f"{i}. {tm_s}{t_p} — {d_p}")
+             else:
+                 desc_lines.append(f"{i}. {tm_s}{t_p}")
+         all_files = sorted({f for it in items for f in (it.get("files") or [])})
+         if all_files:
+             desc_lines.append("")
+             desc_lines.append(f"Изменённые файлы: {', '.join(all_files)}")
+         return raw_hdr, "\n".join(desc_lines)
+     def _refresh_pending_pushes_tree(self):
+         if not hasattr(self, "push_queue_tree"):
+             return
+         self.push_queue_tree.delete(*self.push_queue_tree.get_children())
+         items = self._get_active_pending_pushes()
+         cnt = len(items)
+         self.push_queue_title_lbl.config(
+             text=f"📦 ПУШИ В ОЧЕРЕДИ ({cnt})",
+             fg="#ffd166" if cnt > 0 else "#7ee787",
+         )
+         if hasattr(self, "push_batch_btn"):
+             btn_txt = f"🚀 Закоммитить и запушить ({cnt})" if cnt > 0 else "🚀 Закоммитить и запушить"
+             self.push_batch_btn.config(
+                 text=btn_txt,
+                 bg="#238636" if cnt > 0 else "#1f6f54",
+             )
+         for idx, it in enumerate(items):
+             tm = it.get("time", "")
+             tm_s = f"[{tm}] " if tm else ""
+             title = it.get("title", "")
+             p_iid = self.push_queue_tree.insert(
+                 "", tk.END, text=f"📝 {idx + 1}. {tm_s}{title}",
+                 values=(idx,), open=True, tags=("pq_item",),
+             )
+             desc = (it.get("desc") or "").strip()
+             files = it.get("files") or []
+             sub_parts = []
+             if desc:
+                 sub_parts.append(desc)
+             if files:
+                 sub_parts.append(f"({', '.join(files[:4])}{'…' if len(files) > 4 else ''})")
+             if sub_parts:
+                 self.push_queue_tree.insert(
+                     p_iid, tk.END, text="↳ " + " ".join(sub_parts),
+                     values=(idx,), tags=("pq_desc",),
+                 )
+     def _get_selected_pending_push_index(self) -> int | None:
+         if not hasattr(self, "push_queue_tree"):
+             return None
+         sel = self.push_queue_tree.selection()
+         if not sel:
+             return None
+         vals = self.push_queue_tree.item(sel[0], "values")
+         if not vals:
+             return None
+         try:
+             return int(vals[0])
+         except Exception:
+             return None
+     def _show_pending_pushes_preview_in_editor(self, focus_idx: int | None = None):
+         items = self._get_active_pending_pushes()
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(text=f"📦 Аккумулятор пушей ({len(items)} шт.) — единый коммит")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, f"=== 📦 АККУМУЛЯТОР ПУШЕЙ ({len(items)} записей) ===\n\n", "header")
+         if not items:
+             self.editor.insert(tk.END, "Очередь пуста. Все применённые правки ИИ автоматически попадают сюда и отправляются одним коммитом.\n", "step_ed_meta")
+             return
+         comb_title, comb_desc = self._build_accumulated_commit_message(items)
+         self.editor.insert(tk.END, "Итоговый заголовок коммита:\n", "header")
+         self.editor.insert(tk.END, f"  {comb_title}\n\n", "diff_add")
+         if comb_desc:
+             self.editor.insert(tk.END, "Итоговое описание коммита:\n", "header")
+             self.editor.insert(tk.END, comb_desc + "\n\n")
+         self.editor.insert(tk.END, "─" * 68 + "\nСписок накопленных изменений:\n\n", "header")
+         for i, it in enumerate(items):
+             hdr_tag = "step_ed_run_hdr" if (focus_idx is not None and i == focus_idx) else "step_ed_done_hdr"
+             tm = f"[{it.get('time', '')}] " if it.get("time") else ""
+             self.editor.insert(tk.END, f"  #{i + 1}. {tm}{it.get('title', '')}  \n", hdr_tag)
+             if it.get("desc"):
+                 self.editor.insert(tk.END, f"  Описание: {it['desc']}\n")
+             if it.get("files"):
+                 self.editor.insert(tk.END, f"  Файлы: {', '.join(it['files'])}\n", "step_ed_meta")
+             self.editor.insert(tk.END, "\n")
+     def _on_pending_push_select(self, event=None):
+         idx = self._get_selected_pending_push_index()
+         if idx is not None:
+             self._show_pending_pushes_preview_in_editor(focus_idx=idx)
+     def _on_pending_push_double_click(self, event=None):
+         idx = self._get_selected_pending_push_index()
+         if idx is not None:
+             self._edit_pending_push_dialog(idx)
+     def _on_pending_push_right_click(self, event):
+         iid = self.push_queue_tree.identify_row(event.y)
+         if iid:
+             self.push_queue_tree.selection_set(iid)
+         self.push_queue_menu.post(event.x_root, event.y_root)
+     def _add_pending_push_dialog(self):
+         self._edit_pending_push_dialog(None)
+     def _edit_pending_push_dialog(self, idx: int | None):
+         items = self._get_active_pending_pushes()
+         cur = items[idx] if (idx is not None and 0 <= idx < len(items)) else None
+         win = tk.Toplevel(self)
+         win.title("✏️ Редактировать запись пуша" if cur else "➕ Добавить запись в очередь пушей")
+         win.geometry("520x250")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
+         body = tk.Frame(win, bg="#1e1e1e", padx=12, pady=10)
+         body.pack(fill=tk.BOTH, expand=True)
+         tk.Label(body, text="Название изменения (COMMIT_TITLE):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         t_var = tk.StringVar(value=cur.get("title", "") if cur else "")
+         t_ent = tk.Entry(body, textvariable=t_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
+         t_ent.pack(fill=tk.X, ipady=4, pady=(3, 8))
+         tk.Label(body, text="Описание (COMMIT_DESC):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         d_txt = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
+         d_txt.pack(fill=tk.BOTH, expand=True, pady=(3, 10))
+         if cur and cur.get("desc"):
+             d_txt.insert("1.0", cur["desc"])
+         def save_item():
+             nt = t_var.get().strip()
+             nd = d_txt.get("1.0", tk.END).strip()
+             if not nt:
+                 messagebox.showwarning("Пусто", "Введите название изменения!", parent=win)
+                 return
+             if cur is not None:
+                 cur["title"] = nt
+                 cur["desc"] = nd
+                 self._set_active_pending_pushes(items)
+             else:
+                 self._add_pending_push_item(nt, nd, [])
+             win.destroy()
+         row = tk.Frame(body, bg="#1e1e1e")
+         row.pack(fill=tk.X)
+         bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 5, "cursor": "hand2"}
+         tk.Button(row, text="💾 Сохранить", bg="#1f6f54", fg="white", command=save_item, **bs_d).pack(side=tk.LEFT)
+         tk.Button(row, text="Отмена", bg="#333337", fg="#cccccc", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
+         t_ent.focus_set()
+     def _delete_selected_pending_push(self):
+         idx = self._get_selected_pending_push_index()
+         items = self._get_active_pending_pushes()
+         if idx is None or idx >= len(items):
+             return
+         items.pop(idx)
+         self._set_active_pending_pushes(items)
+     def _clear_pending_pushes_dialog(self):
+         items = self._get_active_pending_pushes()
+         if not items:
+             return
+         if messagebox.askyesno("Очистить очередь пушей", f"Удалить все накопленные записи ({len(items)} шт.) без отправки на GitHub?"):
+             self._set_active_pending_pushes([])
+     def _remove_pushed_items_by_ids(self, proj_key: str, pushed_ids: set[str]):
+         cur_list = self._project_pending_pushes.get(proj_key, [])
+         rem = [it for it in cur_list if it.get("id") not in pushed_ids]
+         self._project_pending_pushes[proj_key] = rem
+         self._save_config()
+         if self._norm_proj_key(self.active_project) == proj_key:
+             self._refresh_pending_pushes_tree()
+         self.log_write(f"🧹 [АККУМУЛЯТОР ПУШЕЙ] Отправлено и очищено из очереди: {len(pushed_ids)} зап.\n", "log_ok")
+     def commit_and_push_accumulated(self, is_auto: bool = False):
+         if not self.active_project or not os.path.isdir(self.active_project):
+             return
+         proj_key = self._norm_proj_key(self.active_project)
+         items = list(self._get_active_pending_pushes())
+         if not items:
+             if not is_auto:
+                 self.open_manual_commit_dialog()
+             return
+         info = self._get_git_repo_info(self.active_project)
+         if not info["is_repo"]:
+             if not is_auto and messagebox.askyesno("Git не настроен", "Эта папка ещё не является Git-репозиторием.\nОткрыть настройки GitHub / Git для подключения?"):
+                 self.open_github_settings_dialog()
+             return
+         comb_title, comb_desc = self._build_accumulated_commit_message(items)
+         pushed_ids = {it.get("id") for it in items if it.get("id")}
+         self.last_ai_commit_title = comb_title
+         self.last_ai_commit_desc = comb_desc
+         self._git_commit_and_push_async(
+             comb_title,
+             comb_desc,
+             is_auto=is_auto,
+             on_success=lambda pk=proj_key, ids=pushed_ids: self._remove_pushed_items_by_ids(pk, ids),
+         )
```

```diff
@@ Изменение #7 @@
- if idx >= len(steps):
-             self._autopilot_running = False
-             self._autopilot_phase = "idle"
-             self._autopilot_phase_note = ""
-             self._autopilot_step_idx = None
-             self._refresh_steps_tree()
-             self._render_autopilot_board_in_editor(focus_idx=max(0, len(steps) - 1), scroll_prev_green=True)
-             self.bell()
-             self.log_write("\n🎉 [АВТОПИЛОТ] ВСЕ ШАГИ ПЛАНА УСПЕШНО ВЫПОЛНЕНЫ!\n", "log_ok")
-             self.status_var.set("🎉 Автопилот: все шаги успешно выполнены!")
-             return
+ if idx >= len(steps):
+             self._autopilot_running = False
+             self._autopilot_phase = "idle"
+             self._autopilot_phase_note = ""
+             self._autopilot_step_idx = None
+             self._refresh_steps_tree()
+             self._render_autopilot_board_in_editor(focus_idx=max(0, len(steps) - 1), scroll_prev_green=True)
+             self.bell()
+             self.log_write("\n🎉 [АВТОПИЛОТ] ВСЕ ШАГИ ПЛАНА УСПЕШНО ВЫПОЛНЕНЫ!\n", "log_ok")
+             self.status_var.set("🎉 Автопилот: все шаги успешно выполнены!")
+             if self.auto_git_push_var.get() and self._get_active_pending_pushes():
+                 self.log_write("🚀 [АВТОПИЛОТ] Отправляю накопленную пачку коммитов в один Push на GitHub...\n", "log_info")
+                 self.commit_and_push_accumulated(is_auto=True)
+             return
```

```diff
@@ Изменение #8 @@
- if result_info.get("modified_files"):
-             self._autopilot_pending_commit = (
-                 result_info.get("commit_title", ""),
-                 result_info.get("commit_desc", ""),
-             )
+ if result_info.get("modified_files"):
+             self._autopilot_pending_commit = (
+                 result_info.get("commit_title", ""),
+                 result_info.get("commit_desc", ""),
+                 list(result_info.get("modified_files") or []),
+             )
```

```diff
@@ Изменение #9 @@
- if self._autopilot_pending_commit and self.auto_git_push_var.get():
-             c_title, c_desc = self._autopilot_pending_commit
-             self._autopilot_pending_commit = None
-             self._git_commit_and_push_async(c_title, c_desc, is_auto=True)
-         else:
-             self._autopilot_pending_commit = None
+ if self._autopilot_pending_commit:
+             c_title, c_desc, c_files = self._autopilot_pending_commit
+             self._autopilot_pending_commit = None
+             self._add_pending_push_item(c_title, c_desc, c_files)
```

```diff
@@ Изменение #10 @@
- def _git_commit_and_push_async(
-         self,
-         title: str,
-         desc: str = "",
-         is_auto: bool = False,
-         create_tag: bool | None = None,
-         custom_tag: str = "",
-     ):
+ def _git_commit_and_push_async(
+         self,
+         title: str,
+         desc: str = "",
+         is_auto: bool = False,
+         create_tag: bool | None = None,
+         custom_tag: str = "",
+         on_success=None,
+     ):
```

```diff
@@ Изменение #11 @@
- if self.active_view_mode == "git":
-                             self.refresh_git_fork_view()
-                     self.after(0, _finish_push_ui)
+ if on_success:
+                             try:
+                                 on_success()
+                             except Exception:
+                                 pass
+                         if self.active_view_mode == "git":
+                             self.refresh_git_fork_view()
+                     self.after(0, _finish_push_ui)
```

```diff
@@ Изменение #12 @@
- tk.Label(body, text="Название коммита (COMMIT_TITLE):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
-         title_var = tk.StringVar(value=self.last_ai_commit_title or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})")
-         title_ent = tk.Entry(body, textvariable=title_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
-         title_ent.pack(fill=tk.X, ipady=5, pady=(4, 10))
-         title_ent.select_range(0, tk.END)
-         title_ent.focus_set()
-         tk.Label(body, text="Описание коммита (1–2 предложения, опционально):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
-         desc_txt = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
-         desc_txt.pack(fill=tk.X, pady=(4, 10))
-         if self.last_ai_commit_desc:
-             desc_txt.insert("1.0", self.last_ai_commit_desc)
+ pending_items = list(self._get_active_pending_pushes())
+         pushed_ids = {it.get("id") for it in pending_items if it.get("id")}
+         proj_key = self._norm_proj_key(self.active_project)
+         if pending_items:
+             init_title, init_desc = self._build_accumulated_commit_message(pending_items)
+         else:
+             init_title = self.last_ai_commit_title or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
+             init_desc = self.last_ai_commit_desc or ""
+         tk.Label(body, text="Название коммита (COMMIT_TITLE):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         title_var = tk.StringVar(value=init_title)
+         title_ent = tk.Entry(body, textvariable=title_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
+         title_ent.pack(fill=tk.X, ipady=5, pady=(4, 10))
+         title_ent.select_range(0, tk.END)
+         title_ent.focus_set()
+         tk.Label(body, text="Описание коммита (опционально):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         desc_txt = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
+         desc_txt.pack(fill=tk.X, pady=(4, 10))
+         if init_desc:
+             desc_txt.insert("1.0", init_desc)
```

```diff
@@ Изменение #13 @@
- self._git_commit_and_push_async(t, d, is_auto=False, create_tag=use_tag, custom_tag=custom_t)
+ on_ok = (lambda pk=proj_key, ids=pushed_ids: self._remove_pushed_items_by_ids(pk, ids)) if pushed_ids else None
+             self._git_commit_and_push_async(t, d, is_auto=False, create_tag=use_tag, custom_tag=custom_t, on_success=on_ok)
```

```diff
@@ Изменение #14 @@
- tk.Checkbutton(
-             repo_box,
-             text="🐙 Автоматически делать Commit + Push после каждого применённого ответа ИИ (и просить у ИИ название коммита)",
-             variable=self.auto_git_push_var,
+ tk.Checkbutton(
+             repo_box,
+             text="🐙 Автоматически отправлять накопленную пачку пушей одним коммитом после завершения всех Авто-шагов",
+             variable=self.auto_git_push_var,
```

```diff
@@ Изменение #15 @@
- if self._autopilot_running and self._autopilot_phase == "waiting_ai":
-             self._autopilot_on_apply_finished(result_info)
-         elif self.modified_files and self.auto_git_push_var.get():
-             self._git_commit_and_push_async(commit_title, commit_desc, is_auto=True)
-         return result_info
+ if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+             self._autopilot_on_apply_finished(result_info)
+         elif self.modified_files:
+             self._add_pending_push_item(commit_title, commit_desc, sorted(self.modified_files))
+         return result_info
```

```diff
@@ Изменение #16 @@
- if self.auto_git_push_var.get():
-             reply_rule = (
-                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
-                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
-             )
-         else:
-             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
-         hdr_kind = "методы и файлы" if (found_m and found_f) else ("методы" if found_m else "файлы")
+ if self._wants_commit_block():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         hdr_kind = "методы и файлы" if (found_m and found_f) else ("методы" if found_m else "файлы")
```

```diff
@@ Изменение #17 @@
- if self.auto_git_push_var.get():
-             reply_rule = (
-                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
-                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
-             )
-         else:
-             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
-         bundle = (
-             f"Вот запрошенные файлы ({len(collected)} шт.):\n\n"
+ if self._wants_commit_block():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         bundle = (
+             f"Вот запрошенные файлы ({len(collected)} шт.):\n\n"
```

```diff
@@ Изменение #18 @@
- if self.auto_git_push_var.get():
-             reply_rule = (
-                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
-                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
-             )
-         else:
-             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
-         bundle = (
-             f"Вот запрошенные методы ({len(collected)} шт.):\n\n"
+ if self._wants_commit_block():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         bundle = (
+             f"Вот запрошенные методы ({len(collected)} шт.):\n\n"
```

```diff
@@ Изменение #19 @@
- if self.auto_git_push_var.get():
-             reply_rule = (
-                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
-                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
-             )
-         else:
-             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
-         bundle = f"Вот запрошенный код ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + reply_rule
+ if self._wants_commit_block():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         bundle = f"Вот запрошенный код ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + reply_rule
```

---

## ⚡ Изменения от 2026-12-20 01:05:49
**Коммит:** Авто-отправка NEED_METHODS и NEED_FILES в AI Studio без авто-шагов
> При получении от ИИ запроса NEED_METHODS или NEED_FILES вне режима Автопилота программа сама собирает нужные методы/файлы (с авто-переключением проекта) и автоматически отправляет их в поле ввода Google AI Studio через мост.
**Файлы (1):** main.py | **Применено:** 5 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._browser_preferred_tab_id = ""
-         self._browser_preferred_tab_seen = 0.0
-         self.search_var = tk.StringVar()
+ self._browser_preferred_tab_id = ""
+         self._browser_preferred_tab_seen = 0.0
+         self._processed_need_sigs = set()
+         self._standalone_need_streak = 0
+         self._standalone_need_last_ts = 0.0
+         self.search_var = tk.StringVar()
```

```diff
@@ Изменение #2 @@
- if cleared:
-                         def _on_prompt_acked():
-                             app_ref.log_write("🚀 [АВТОПИЛОТ] Скрипт Tampermonkey вставил промпт в Google AI Studio и нажал Run!\n", "log_ok")
-                             if app_ref._autopilot_running:
-                                 app_ref._autopilot_phase_note = "⏳ Промпт вставлен в Google AI Studio — ИИ генерирует ответ..."
-                                 app_ref._render_autopilot_board_in_editor()
-                         app_ref.after(10, _on_prompt_acked)
+ if cleared:
+                         def _on_prompt_acked():
+                             if app_ref._autopilot_running:
+                                 app_ref.log_write("🚀 [АВТОПИЛОТ] Скрипт Tampermonkey вставил промпт в Google AI Studio и нажал Run!\n", "log_ok")
+                                 app_ref._autopilot_phase_note = "⏳ Промпт вставлен в Google AI Studio — ИИ генерирует ответ..."
+                                 app_ref._render_autopilot_board_in_editor()
+                             else:
+                                 app_ref.log_write("🚀 [АВТО-ОТВЕТ] Запрошенный код вставлен в Google AI Studio и отправлен (Run)!\n", "log_ok")
+                         app_ref.after(10, _on_prompt_acked)
```

```diff
@@ Изменение #3 @@
- if kind == "need_code":
-             if self._autopilot_running and self._autopilot_phase == "waiting_ai":
-                 self._autopilot_handle_ai_need_request(text)
-             else:
-                 self.log_write("ℹ️ [AI Bridge] Получен запрос NEED_METHODS/NEED_FILES (Автопилот не запущен — используйте кнопки копирования).\n", "log_info")
-             return
+ if kind == "need_code":
+             if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+                 self._autopilot_handle_ai_need_request(text)
+             elif self.auto_apply_var.get() or is_manual:
+                 self._auto_reply_need_request_to_browser(text, sig=data.get("sig") or "", is_manual=is_manual)
+             else:
+                 self.log_write("ℹ️ [AI Bridge] Получен запрос NEED_METHODS/NEED_FILES (включите «Авто-применение» для авто-отправки или используйте кнопки копирования).\n", "log_info")
+             return
```

```diff
@@ Изменение #4 @@
- if kind == "text":
-             if self._autopilot_running and self._autopilot_phase == "waiting_ai":
-                 preview = " ".join(text.strip().split())[:180]
-                 self._autopilot_fail_step(f"ИИ ответил текстом без блоков SEARCH/REPLACE и без NEED_METHODS/NEED_FILES: {preview}")
-     # ================= ПЕРСОНАЛЬНЫЕ НАСТРОЙКИ GIT ПО ПРОЕКТАМ =================
+ if kind == "text":
+             if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+                 preview = " ".join(text.strip().split())[:180]
+                 self._autopilot_fail_step(f"ИИ ответил текстом без блоков SEARCH/REPLACE и без NEED_METHODS/NEED_FILES: {preview}")
+     def _auto_reply_need_request_to_browser(self, raw_text: str, sig: str = "", is_manual: bool = False):
+         """Автоматически собирает запрошенные ИИ NEED_METHODS / NEED_FILES (без режима шагов) и отправляет их в AI Studio."""
+         sig_key = (sig or f"need:{raw_text.strip()[:2000]}").strip()
+         if not is_manual and sig_key in self._processed_need_sigs:
+             return
+         now_ts = time.time()
+         if now_ts - self._standalone_need_last_ts > 60.0:
+             self._standalone_need_streak = 0
+         if not is_manual and self._standalone_need_streak >= 4:
+             self.log_write("⚠️ [АВТО-ОТВЕТ] Достигнут лимит подряд идущих авто-ответов NEED_METHODS/NEED_FILES (4 шт.) — отправьте вручную.\n", "log_reason")
+             return
+         self.reload_project()
+         has_nm = bool(re.search(r'^\s*NEED_METHODS\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
+         has_nf = bool(re.search(r'^\s*NEED_FILES\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
+         def _resolve_for_proj(p_path, f_map, s_map):
+             fm, mm, ff, mf = [], [], [], []
+             if has_nm or not has_nf:
+                 fm, mm = self._extract_and_resolve_requested_methods(raw_text, p_path, f_map, s_map)
+             if has_nf:
+                 ff, mf = self._extract_and_resolve_requested_files(raw_text, p_path, f_map, s_map)
+             return fm, mm, ff, mf
+         found_m, miss_m, found_f, miss_f = _resolve_for_proj(
+             self.active_project, self.files_cache, self.struct_cache
+         )
+         # Авто-переключение вкладки проекта, если нужные методы/файлы лежат в другом открытом проекте
+         switched_to = None
+         if len(self.projects) > 1 and ((not found_m and not found_f) or miss_m or miss_f):
+             best_proj = self.active_project
+             best_cnt = len(found_m) + len(found_f)
+             for proj_path in self.projects:
+                 if proj_path == self.active_project:
+                     continue
+                 p_files = self._read_project_files_quick(proj_path)
+                 p_struct = self._build_struct_map_quick(p_files)
+                 cm, _, cf, _ = _resolve_for_proj(proj_path, p_files, p_struct)
+                 if (len(cm) + len(cf)) > best_cnt:
+                     best_cnt = len(cm) + len(cf)
+                     best_proj = proj_path
+             if best_proj != self.active_project:
+                 self.switch_project(best_proj)
+                 switched_to = os.path.basename(best_proj.rstrip('/\\'))
+                 found_m, miss_m, found_f, miss_f = _resolve_for_proj(
+                     self.active_project, self.files_cache, self.struct_cache
+                 )
+         found_f_low = {rp.casefold() for rp in found_f}
+         parts = []
+         collected_labels = []
+         total_lines = 0
+         for it in found_m:
+             rel_p = it["rel_path"]
+             if rel_p.casefold() in found_f_low:
+                 continue
+             content = self.files_cache.get(rel_p)
+             if content is None:
+                 continue
+             lines = content.split('\n')
+             s_ln = max(1, min(int(it["start"]), len(lines)))
+             e_ln = max(s_ln, min(int(it["end"]), len(lines)))
+             real_s = s_ln
+             while real_s > 1:
+                 prev = lines[real_s - 2].strip()
+                 if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
+                     real_s -= 1
+                 else:
+                     break
+             snip = '\n'.join(lines[real_s - 1:e_ln]).rstrip('\n')
+             ln_cnt = snip.count('\n') + 1 if snip else 0
+             total_lines += ln_cnt
+             lang = self._guess_code_lang(rel_p)
+             k_ru = "класс" if it["kind"] == "class" else "метод"
+             parts.append(f"FILE: {rel_p} ({k_ru} {it['label']}, стр. {real_s}-{e_ln})\n```{lang}\n{snip}\n```")
+             collected_labels.append(f"{rel_p} :: {it['label']} ({ln_cnt} стр.)")
+         for rel_p in found_f:
+             content = self.files_cache.get(rel_p)
+             if content is None and self.active_project:
+                 try:
+                     content = read_text_file_smart(os.path.join(self.active_project, rel_p))
+                 except Exception:
+                     content = None
+             if content is None:
+                 miss_f.append(rel_p)
+                 continue
+             clean_c = content.rstrip('\n')
+             ln_cnt = clean_c.count('\n') + 1 if clean_c else 0
+             total_lines += ln_cnt
+             lang = self._guess_code_lang(rel_p)
+             parts.append(f"FILE: {rel_p}\n```{lang}\n{clean_c}\n```")
+             collected_labels.append(f"{rel_p} (файл, {ln_cnt} стр.)")
+         missing_all = list(dict.fromkeys(miss_m + miss_f))
+         now_t = datetime.now().strftime("%H:%M:%S")
+         if not parts:
+             self.log_write(
+                 f"\n🕒 [{now_t}] ℹ️ [АВТО-ОТВЕТ NEED] Запрошенные методы/файлы не найдены в проекте"
+                 + (f": {', '.join(missing_all)}" if missing_all else ".") + "\n",
+                 "log_reason",
+             )
+             return
+         self._processed_need_sigs.add(sig_key)
+         self._standalone_need_streak += 1
+         self._standalone_need_last_ts = now_ts
+         miss_note_ai = f"\n\n⚠️ Не найдены в проекте: {', '.join(missing_all)}" if missing_all else ""
+         if self.auto_git_push_var.get():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         hdr_kind = "методы и файлы" if (found_m and found_f) else ("методы" if found_m else "файлы")
+         bundle = f"Вот запрошенные {hdr_kind} ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + miss_note_ai + reply_rule
+         total_kb = len(bundle.encode("utf-8")) / 1024.0
+         self._last_collected_bundle = bundle
+         self.set_clipboard(bundle)
+         self._autopilot_enqueue_prompt(bundle, expect_reply=True)
+         if self.log_box.get("1.0", tk.END).strip():
+             self.log_write("\n" + "═" * 70 + "\n", "log_head")
+         if switched_to:
+             self.log_write(f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info")
+         self.log_write(
+             f"🕒 [{now_t}] 🤖 [АВТО-ОТВЕТ NEED] Отправляю в AI Studio: {len(parts)} шт. ({total_lines} стр., {total_kb:.1f} КБ)\n",
+             "log_head",
+         )
+         for idx, lbl in enumerate(collected_labels, 1):
+             self.log_write(f"✅ {idx:2d}. {lbl}\n", "log_ok")
+         for miss in missing_all:
+             self.log_write(f"❌ Не найден: {miss}\n", "log_err")
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(text=f"🤖 Авто-ответ в AI Studio: {len(parts)} шт. ({total_kb:.1f} КБ)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(
+             tk.END,
+             f"=== 🤖 АВТО-ОТПРАВКА ЗАПРОШЕННОГО КОДА В AI STUDIO ({len(parts)} шт., {total_lines} стр., {total_kb:.1f} КБ) ===\n",
+             "header",
+         )
+         for idx, lbl in enumerate(collected_labels, 1):
+             self.editor.insert(tk.END, f"+ {idx:2d}. {lbl}\n", "diff_add")
+         if missing_all:
+             self.editor.insert(tk.END, "\n=== ❌ НЕ НАЙДЕНО В ПРОЕКТЕ ===\n", "header")
+             for miss in missing_all:
+                 self.editor.insert(tk.END, f"- {miss}\n", "diff_del")
+         self.editor.insert(tk.END, f"\n{'=' * 70}\n\n", "header")
+         self.editor.insert(tk.END, bundle)
+         self.bell()
+         self.status_var.set(f"🤖 Авто-ответ в AI Studio: отправлено {len(parts)} шт. ({total_kb:.1f} КБ)!")
+     # ================= ПЕРСОНАЛЬНЫЕ НАСТРОЙКИ GIT ПО ПРОЕКТАМ =================
```

```diff
@@ Изменение #5 @@
- self.reload_project()
-         if self.file_diffs and not self._autopilot_running:
-             self.open_changes_log_here()
-         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
+ if applied > 0:
+             self._standalone_need_streak = 0
+         self.reload_project()
+         if self.file_diffs and not self._autopilot_running:
+             self.open_changes_log_here()
+         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
```

---

## ⚡ Изменения от 2026-12-19 16:28:52
**Коммит:** Шаг 5: Удалить тестовые поля _test_step_1..4
> Удалены все тестовые поля self._test_step_1, self._test_step_2, self._test_step_4 и дубликат строк инициализации из AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._browser_preferred_tab_id = ""
-         self._browser_preferred_tab_seen = 0.0
-         self._browser_preferred_tab_id = ""
-         self._browser_preferred_tab_seen = 0.0
-         self._test_step_1 = 1
-         self._test_step_2 = 2
-         self._test_step_4 = 4
-         self.search_var = tk.StringVar()
+ self._browser_preferred_tab_id = ""
+         self._browser_preferred_tab_seen = 0.0
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-19 16:28:17
**Коммит:** Шаг 4: Добавить тестовое поле _test_step_4
> Добавлено тестовое поле self._test_step_4 = 4 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._test_step_1 = 1
-         self._test_step_2 = 2
-         self.search_var = tk.StringVar()
+ self._test_step_1 = 1
+         self._test_step_2 = 2
+         self._test_step_4 = 4
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-19 16:27:37
**Коммит:** Исправление потери поля ввода AI Studio (Tampermonkey v4.3)
> Добавлены @noframes, привязка к активной вкладке чата (tab/vis/has_input), устойчивый поиск поля ввода даже при свёрнутом окне и повторные попытки (до 5с) без ложной остановки Автопилота; убрано ложное сообщение о коде 1 при штатной остановке авто-теста.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._autopilot_stop_by_verify = False
-         self._autopilot_run_ok_scheduled = False
-         self._browser_last_ping = 0.0
+ self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._browser_last_ping = 0.0
+         self._browser_preferred_tab_id = ""
+         self._browser_preferred_tab_seen = 0.0
```

---

## ⚡ Изменения от 2026-12-19 16:26:44
**Коммит:** Исправление потери поля ввода AI Studio (Tampermonkey v4.3)
> Добавлены @noframes, привязка к активной вкладке чата (tab/vis/has_input), устойчивый поиск поля ввода даже при свёрнутом окне и повторные попытки (до 5с) без ложной остановки Автопилота; убрано ложное сообщение о коде 1 при штатной остановке авто-теста.
**Файлы (1):** main.py | **Применено:** 6 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- BROWSER_JS_SCRIPT = r"""// ==UserScript==
- // @name         AI Studio -> AutoReplacer Bridge
- // @namespace    http://tampermonkey.net/
- // @version      4.2
- // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
- // @match        https://aistudio.google.com/*
- // @grant        GM_xmlhttpRequest
- // @grant        GM_setClipboard
- // @connect      127.0.0.1
- // @connect      localhost
- // ==/UserScript==
- (function() {
-     'use strict';
-     const BASE_URL = "http://127.0.0.1:17321";
-     let lastSentSig = "";
-     let lastHandledPromptId = "";
-     let idleTimer = null;
-     let injectBusy = false;
-     let awaitingAutopilotReply = false;
-     let promptSentAt = 0;
-     let turnBeforeSend = null;
-     let turnCountBeforeSend = 0;
-     let turnTextBeforeSend = "";
-     let bridgeOnline = false;
-     let wasGenerating = false;
-     let lastObsTurn = null;
-     let lastObsLen = -1;
-     let lastObsStableAt = 0;
-     const expandedTurns = new WeakSet();
-     function showToast(msg, color = "#0e639c") {
-         let t = document.createElement("div");
-         t.className = "ai-bridge-toast";
-         t.textContent = msg;
-         t.style = `position:fixed;bottom:70px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:440px;`;
-         document.body.appendChild(t);
-         setTimeout(() => t.remove(), 3500);
-     }
-     function updateBadge(online, extraText = "") {
-         bridgeOnline = online;
-         const badge = document.getElementById("ai-bridge-status-badge");
-         if (!badge) return;
-         let nextTxt, nextBg;
-         if (extraText) {
-             nextTxt = extraText;
-             nextBg = "#1f6f54";
-         } else if (online) {
-             nextTxt = "🟢 Bridge v4.2";
-             nextBg = "#184d2c";
-         } else {
-             nextTxt = "🔴 Bridge offline";
-             nextBg = "#6e2222";
-         }
-         // Не трогаем DOM, если статус не изменился (чтобы не дёргать MutationObserver!)
-         if (badge.textContent !== nextTxt) badge.textContent = nextTxt;
-         if (badge.dataset.bg !== nextBg) {
-             badge.style.background = nextBg;
-             badge.dataset.bg = nextBg;
-         }
-     }
-     function isModelStillGenerating() {
-         const runBtns = Array.from(document.querySelectorAll('ms-run-button button, run-button button, button.run-button'));
-         for (const b of runBtns) {
-             if (b.offsetParent === null || b.closest("ms-chat-turn")) continue;
-             const txt = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).trim().toLowerCase();
-             if (txt.includes("stop") || txt.includes("останов") || b.classList.contains("stop")) {
-                 return true;
-             }
-         }
-         const stopBtns = Array.from(document.querySelectorAll('button[aria-label*="Stop" i], button[aria-label*="Остановить" i]'));
-         for (const b of stopBtns) {
-             if (b.offsetParent !== null) return true;
-         }
-         return false;
-     }
-     function isUserTurn(el) {
-         if (!el) return false;
-         const role = (el.getAttribute("data-turn-role") || "").toLowerCase();
-         if (role === "user") return true;
-         if (el.querySelector('[data-turn-role="User"], [data-turn-role="user"], .chat-turn-container.user')) return true;
-         return false;
-     }
-     function getModelTurns() {
-         const strictSelectors = [
-             'ms-chat-turn:has([data-turn-role="Model"])',
-             'ms-chat-turn:has([data-turn-role="model"])',
-             'ms-chat-turn:has(.chat-turn-container.model)',
-             '[data-turn-role="Model"]',
-             '[data-turn-role="model"]',
-             '.chat-turn-container.model'
-         ];
-         for (const sel of strictSelectors) {
-             try {
-                 const els = Array.from(document.querySelectorAll(sel)).filter(el => {
-                     if (isUserTurn(el) || el.querySelector("textarea")) return false;
-                     return (el.textContent || "").trim().length > 5;
-                 });
-                 if (els.length > 0) return els;
-             } catch (e) {}
-         }
-         // Запасной фильтр: ms-chat-turn, кроме user-сообщений
-         return Array.from(document.querySelectorAll("ms-chat-turn")).filter(el => {
-             if (isUserTurn(el) || el.querySelector("textarea")) return false;
-             return (el.textContent || "").trim().length > 5;
-         });
-     }
-     function getLatestModelTurn() {
-         const els = getModelTurns();
-         return els.length ? els[els.length - 1] : null;
-     }
-     function isInsideThought(node) {
-         return Boolean(node && node.closest && node.closest("ms-thought-chunk, .thought-container, [class*='thought-panel']"));
-     }
-     function isBlockCollapsed(blk) {
-         const pre = blk.querySelector("pre, code");
-         if (!pre) return true;
-         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
-         return false;
-     }
-     function expandCollapsedCodeBlocks(turnEl) {
-         if (!turnEl) return 0;
-         let clicked = 0;
-         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
-         for (const blk of codeBlocks) {
-             if (isInsideThought(blk) || !isBlockCollapsed(blk)) continue;
-             const btns = Array.from(blk.querySelectorAll("button"));
-             for (const b of btns) {
-                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
-                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (
-                     label.includes("more_vert") || label.includes("download") ||
-                     label.includes("copy") || label.includes("run") ||
-                     label.includes("play") || label.includes("скачат") || label.includes("копир")
-                 ) continue;
-                 if (
-                     label.includes("expand") || label.includes("arrow_down") ||
-                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
-                 ) {
-                     b.click();
-                     clicked++;
-                     break;
-                 }
-             }
-         }
-         return clicked;
-     }
-     function extractTurnPayload(turnEl) {
-         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
-         const chunks = [];
-         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
-         let node;
-         while ((node = walker.nextNode())) {
-             if (isInsideThought(node)) continue;
-             if (node.tagName === "PRE") {
-                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
-             } else if (
-                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
-                 node.children.length <= 3 &&
-                 !node.closest("pre, code") &&
-                 !node.querySelector("pre, code")
-             ) {
-                 const t = (node.innerText || node.textContent || "").trim();
-                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
-                     chunks.push(t);
-                 }
-             }
-         }
-         const combined = chunks.join("\n\n");
-         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
-         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
-         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
-         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
-         if (codeCandidate) {
-             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
-             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
-             if (rMatches.length > 0) {
-                 const lastS = sMatches[sMatches.length - 1].index;
-                 const lastR = rMatches[rMatches.length - 1].index;
-                 if (rMatches.length >= sMatches.length && lastR > lastS) {
-                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
-                 }
-                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
-             }
-             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
-         }
-         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
-         if (!bestText) return { kind: "", text: "", blockCount: 0 };
-         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
-         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
-             return { kind: "plan", text: bestText, blockCount: stepLines.length };
-         }
-         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
-             return { kind: "need_code", text: bestText, blockCount: 1 };
-         }
-         return { kind: "text", text: bestText, blockCount: 0 };
-     }
-     function computePayloadSignature(kind, text) {
-         if (kind === "code") {
-             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
-             const parts = [];
-             let m;
-             while ((m = rx.exec(text)) !== null) {
-                 parts.push(m[1].trim() + ":::" + m[2].trim());
-             }
-             return "code:" + parts.join("|||");
-         }
-         return kind + ":" + text.trim().slice(0, 4000);
-     }
-     function httpGetJson(path, onOk, onErr) {
-         const url = BASE_URL + path;
-         if (typeof GM_xmlhttpRequest === "function") {
-             GM_xmlhttpRequest({
-                 method: "GET",
-                 url: url,
-                 timeout: 3000,
-                 onload: (resp) => {
-                     if (resp.status === 200 && resp.responseText) {
-                         try { onOk(JSON.parse(resp.responseText)); return; } catch (e) {}
-                     }
-                     if (onErr) onErr();
-                 },
-                 onerror: () => { if (onErr) onErr(); },
-                 ontimeout: () => { if (onErr) onErr(); }
-             });
-         } else {
-             fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(onOk).catch(() => { if (onErr) onErr(); });
-         }
-     }
-     function postJson(path, obj, onOk, onErr) {
-         const url = BASE_URL + path;
-         const body = JSON.stringify(obj);
-         if (typeof GM_xmlhttpRequest === "function") {
-             GM_xmlhttpRequest({
-                 method: "POST",
-                 url: url,
-                 headers: { "Content-Type": "application/json;charset=utf-8" },
-                 data: body,
-                 timeout: 8000,
-                 onload: (resp) => { if (onOk) onOk(resp); },
-                 onerror: () => { if (onErr) onErr(); },
-                 ontimeout: () => { if (onErr) onErr(); }
-             });
-         } else {
-             fetch(url, {
-                 method: "POST",
-                 headers: { "Content-Type": "application/json;charset=utf-8" },
-                 body: body
-             }).then(r => r.ok ? (onOk && onOk(r)) : (onErr && onErr())).catch(() => { if (onErr) onErr(); });
-         }
-     }
-     function fallbackClipboard(payload, label) {
-         if (typeof GM_setClipboard === "function") {
-             try {
-                 GM_setClipboard(payload, "text");
-                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
-                 return;
-             } catch (e) {}
-         }
-         if (navigator.clipboard && navigator.clipboard.writeText) {
-             navigator.clipboard.writeText(payload).then(() => {
-                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
-             }).catch(() => {});
-         }
-     }
-     function pushToApp(force = false, alreadyExpanded = false) {
-         if (!force && isModelStillGenerating()) return;
-         const latestTurn = getLatestModelTurn();
-         if (!latestTurn) return;
-         if (!force && awaitingAutopilotReply) {
-             const curCount = getModelTurns().length;
-             const curRaw = (latestTurn.textContent || "").trim();
-             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
-             if (!isNewTurn && (Date.now() - promptSentAt < 60000)) return;
-         }
-         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
-             expandedTurns.add(latestTurn);
-             const openedNow = expandCollapsedCodeBlocks(latestTurn);
-             if (openedNow > 0) {
-                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
-                 setTimeout(() => pushToApp(force, true), 450);
-                 return;
-             }
-         }
-         const res = extractTurnPayload(latestTurn);
-         if (!res.kind || res.kind === "incomplete_code") {
-             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
-             return;
-         }
-         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
-         const sig = computePayloadSignature(res.kind, res.text);
-         if (!sig) return;
-         if (!force && sig === lastSentSig) return;
-         lastSentSig = sig;
-         awaitingAutopilotReply = false;
-         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
-         const labels = {
-             code: `код (${res.blockCount} блок.)`,
-             plan: `план шагов (${res.blockCount} шт.)`,
-             need_code: "запрос методов/файлов",
-             text: "текстовый ответ"
-         };
-         postJson(
-             "/ai_event",
-             { kind: res.kind, text: payloadText, sig: sig, manual: force },
-             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
-             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
-         );
-     }
-     function findPromptInput() {
-         const selectors = [
-             'ms-prompt-input-wrapper textarea',
-             'ms-autosize-textarea textarea',
-             'ms-chunk-editor footer textarea',
-             'footer textarea',
-             'textarea[aria-label*="Type something" i]',
-             'textarea[aria-label*="prompt" i]',
-             'textarea[aria-label*="Введите" i]',
-             'textarea[placeholder]',
-             'ms-prompt-input-wrapper [contenteditable="true"]',
-             'div[contenteditable="true"][role="textbox"]'
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (const el of els) {
-                 if (el.offsetParent === null || el.disabled || el.readOnly) continue;
-                 const aria = (el.getAttribute("aria-label") || "").toLowerCase();
-                 if (aria.includes("system instruction") || aria.includes("системн")) continue;
-                 if (el.closest("ms-system-instructions")) continue;
-                 const r = el.getBoundingClientRect();
-                 if (r.width > 100 && r.height > 15) return el;
-             }
-         }
-         return null;
-     }
-     function setPromptText(el, text) {
-         el.focus();
-         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
-             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
-             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
-             if (setter) setter.call(el, text);
-             else el.value = text;
-             try {
-                 el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: "" }));
-             } catch (e) {
-                 el.dispatchEvent(new Event("input", { bubbles: true }));
-             }
-             el.dispatchEvent(new Event("change", { bubbles: true }));
-             el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
-         } else {
-             el.textContent = text;
-             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
-         }
-     }
-     function findRunButton() {
-         const selectors = [
-             'ms-run-button button[type="submit"]',
-             'ms-run-button button',
-             'run-button button',
-             'button.run-button',
-             'button[aria-label="Run" i]',
-             'button[aria-label*="Run" i]',
-             'button[aria-label*="Send" i]',
-             'button[aria-label*="Отправ" i]',
-             'button[aria-label*="Выполн" i]'
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (const b of els) {
-                 if (b.offsetParent === null || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
-                 if (b.closest("ms-chat-turn")) continue;
-                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов") || lbl.includes("rerun")) continue;
-                 return b;
-             }
-         }
-         return null;
-     }
-     function injectAndSendPrompt(promptId, promptText, expectReply) {
-         const inputEl = findPromptInput();
-         if (!inputEl) {
-             injectBusy = false;
-             updateBadge(bridgeOnline);
-             showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
-             postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio (откройте чат)." });
-             return;
-         }
-         updateBadge(true, "🤖 Вставляю шаг...");
-         turnBeforeSend = getLatestModelTurn();
-         turnCountBeforeSend = getModelTurns().length;
-         turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
-         setPromptText(inputEl, promptText);
-         function markDispatched(msg) {
-             awaitingAutopilotReply = Boolean(expectReply);
-             promptSentAt = Date.now();
-             injectBusy = false;
-             updateBadge(true);
-             postJson("/ack_prompt", { id: promptId });
-             showToast(msg, "#1f6f54");
-         }
-         function tryClick(attempt) {
-             const runBtn = findRunButton();
-             if (runBtn) {
-                 runBtn.click();
-                 markDispatched("🤖 Автопилот: промпт вставлен и отправлен в AI Studio!");
-                 return;
-             }
-             if (attempt < 5) {
-                 setTimeout(() => tryClick(attempt + 1), 350);
-                 return;
-             }
-             inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
-             markDispatched("🤖 Автопилот: промпт отправлен (Ctrl+Enter)!");
-         }
-         setTimeout(() => tryClick(1), 350);
-     }
-     function checkStableTurnAndPoll() {
-         const gen = isModelStillGenerating();
-         // Гарантированная проверка завершения генерации по таймеру (не зависит от MutationObserver!)
-         if (!gen && !injectBusy) {
-             const latestTurn = getLatestModelTurn();
-             if (latestTurn) {
-                 const curLen = (latestTurn.textContent || "").length;
-                 if (latestTurn !== lastObsTurn || curLen !== lastObsLen) {
-                     lastObsTurn = latestTurn;
-                     lastObsLen = curLen;
-                     lastObsStableAt = Date.now();
-                 } else if (wasGenerating || (Date.now() - lastObsStableAt >= 900)) {
-                     pushToApp(false, false);
-                 }
-             }
-         }
-         wasGenerating = gen;
-         const busy = (injectBusy || gen) ? 1 : 0;
-         httpGetJson(
-             `/next_prompt?busy=${busy}`,
-             (data) => {
-                 updateBadge(true);
-                 if (!busy && data && data.id && data.text && data.id !== lastHandledPromptId) {
-                     lastHandledPromptId = data.id;
-                     injectBusy = true;
-                     injectAndSendPrompt(data.id, data.text, data.expect_reply !== false);
-                 }
-             },
-             () => updateBadge(false)
-         );
-     }
-     setTimeout(() => {
-         const t = getLatestModelTurn();
-         if (t) {
-             expandedTurns.add(t);
-             lastObsTurn = t;
-             lastObsLen = (t.textContent || "").length;
-             lastObsStableAt = Date.now();
-             const initRes = extractTurnPayload(t);
-             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
-         }
-     }, 1500);
-     const oldWrap = document.getElementById("ai-bridge-wrap");
-     if (oldWrap) oldWrap.remove();
-     const oldBtn = document.getElementById("ai-bridge-push-btn");
-     if (oldBtn) oldBtn.remove();
-     const wrap = document.createElement("div");
-     wrap.id = "ai-bridge-wrap";
-     wrap.style = "position:fixed;bottom:16px;right:20px;display:flex;align-items:center;gap:6px;z-index:999999;";
-     const badge = document.createElement("div");
-     badge.id = "ai-bridge-status-badge";
-     badge.textContent = "⚪ Подключаюсь...";
-     badge.style = "background:#333;color:#fff;padding:8px 10px;border-radius:8px;font-family:sans-serif;font-size:12px;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.4);user-select:none;";
-     wrap.appendChild(badge);
-     const btn = document.createElement("button");
-     btn.id = "ai-bridge-push-btn";
-     btn.textContent = "⚡ Отправить в AI Bridge";
-     btn.style = "background:#0e639c;color:#fff;border:none;padding:9px 14px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
-     btn.onclick = () => pushToApp(true, false);
-     wrap.appendChild(btn);
-     document.body.appendChild(wrap);
-     const observer = new MutationObserver((mutations) => {
-         const external = mutations.some(m => {
-             const tgt = m.target && m.target.nodeType === 1 ? m.target : (m.target && m.target.parentElement);
-             return !(tgt && tgt.closest && tgt.closest("#ai-bridge-wrap, .ai-bridge-toast"));
-         });
-         if (!external) return;
-         clearTimeout(idleTimer);
-         idleTimer = setTimeout(() => pushToApp(false, false), 1400);
-     });
-     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
-     setInterval(checkStableTurnAndPoll, 1000);
-     checkStableTurnAndPoll();
-     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.2 активен!");
- })();"""
- BROWSER_JS_GUIDE = f"""===========================================================================
- 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.2)
- ===========================================================================
- ✅ САМ JS-СКРИПТ v4.2 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
- Этот скрипт двусторонне соединяет Google AI Studio с программой через
- локальный порт http://127.0.0.1:17321:
- • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
- • В режиме «Авто-шаги (Autopilot)» САМ забирает промпт шага из программы, вставляет его
-   в поле ввода Google AI Studio и нажимает Run!
- • Показывает живой индикатор связи «🟢 Bridge v4.2» в правом нижнем углу AI Studio.
+ BROWSER_JS_SCRIPT = r"""// ==UserScript==
+ // @name         AI Studio -> AutoReplacer Bridge
+ // @namespace    http://tampermonkey.net/
+ // @version      4.3
+ // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
+ // @match        https://aistudio.google.com/*
+ // @noframes
+ // @grant        GM_xmlhttpRequest
+ // @grant        GM_setClipboard
+ // @connect      127.0.0.1
+ // @connect      localhost
+ // ==/UserScript==
+ (function() {
+     'use strict';
+     if (window.top !== window.self) return;
+     const BASE_URL = "http://127.0.0.1:17321";
+     const TAB_ID = "tab_" + Math.random().toString(36).slice(2, 10);
+     let lastSentSig = "";
+     let lastHandledPromptId = "";
+     let idleTimer = null;
+     let injectBusy = false;
+     let awaitingAutopilotReply = false;
+     let promptSentAt = 0;
+     let turnBeforeSend = null;
+     let turnCountBeforeSend = 0;
+     let turnTextBeforeSend = "";
+     let bridgeOnline = false;
+     let wasGenerating = false;
+     let lastObsTurn = null;
+     let lastObsLen = -1;
+     let lastObsStableAt = 0;
+     const expandedTurns = new WeakSet();
+     function showToast(msg, color = "#0e639c") {
+         let t = document.createElement("div");
+         t.className = "ai-bridge-toast";
+         t.textContent = msg;
+         t.style = `position:fixed;bottom:70px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:440px;`;
+         document.body.appendChild(t);
+         setTimeout(() => t.remove(), 3500);
+     }
+     function updateBadge(online, extraText = "") {
+         bridgeOnline = online;
+         const badge = document.getElementById("ai-bridge-status-badge");
+         if (!badge) return;
+         let nextTxt, nextBg;
+         if (extraText) {
+             nextTxt = extraText;
+             nextBg = "#1f6f54";
+         } else if (online) {
+             nextTxt = "🟢 Bridge v4.3";
+             nextBg = "#184d2c";
+         } else {
+             nextTxt = "🔴 Bridge offline";
+             nextBg = "#6e2222";
+         }
+         if (badge.textContent !== nextTxt) badge.textContent = nextTxt;
+         if (badge.dataset.bg !== nextBg) {
+             badge.style.background = nextBg;
+             badge.dataset.bg = nextBg;
+         }
+     }
+     function isElementUsable(el) {
+         if (!el || !el.isConnected || el.disabled || el.readOnly) return false;
+         const cs = window.getComputedStyle(el);
+         if (!cs || cs.display === "none" || cs.visibility === "hidden") return false;
+         if (document.visibilityState === "hidden") return true;
+         const r = el.getBoundingClientRect();
+         return r.width > 40 && r.height > 10;
+     }
+     function isModelStillGenerating() {
+         const runBtns = Array.from(document.querySelectorAll('ms-run-button button, run-button button, button.run-button'));
+         for (const b of runBtns) {
+             if (!b.isConnected || b.closest("ms-chat-turn")) continue;
+             const cs = window.getComputedStyle(b);
+             if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
+             const txt = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).trim().toLowerCase();
+             if (txt.includes("stop") || txt.includes("останов") || b.classList.contains("stop")) {
+                 return true;
+             }
+         }
+         const stopBtns = Array.from(document.querySelectorAll('button[aria-label*="Stop" i], button[aria-label*="Остановить" i]'));
+         for (const b of stopBtns) {
+             if (b.isConnected && b.offsetParent !== null) return true;
+         }
+         return false;
+     }
+     function isUserTurn(el) {
+         if (!el) return false;
+         const role = (el.getAttribute("data-turn-role") || "").toLowerCase();
+         if (role === "user") return true;
+         if (el.querySelector('[data-turn-role="User"], [data-turn-role="user"], .chat-turn-container.user')) return true;
+         return false;
+     }
+     function getModelTurns() {
+         const strictSelectors = [
+             'ms-chat-turn:has([data-turn-role="Model"])',
+             'ms-chat-turn:has([data-turn-role="model"])',
+             'ms-chat-turn:has(.chat-turn-container.model)',
+             '[data-turn-role="Model"]',
+             '[data-turn-role="model"]',
+             '.chat-turn-container.model'
+         ];
+         for (const sel of strictSelectors) {
+             try {
+                 const els = Array.from(document.querySelectorAll(sel)).filter(el => {
+                     if (isUserTurn(el) || el.querySelector("textarea")) return false;
+                     return (el.textContent || "").trim().length > 5;
+                 });
+                 if (els.length > 0) return els;
+             } catch (e) {}
+         }
+         return Array.from(document.querySelectorAll("ms-chat-turn")).filter(el => {
+             if (isUserTurn(el) || el.querySelector("textarea")) return false;
+             return (el.textContent || "").trim().length > 5;
+         });
+     }
+     function getLatestModelTurn() {
+         const els = getModelTurns();
+         return els.length ? els[els.length - 1] : null;
+     }
+     function isInsideThought(node) {
+         return Boolean(node && node.closest && node.closest("ms-thought-chunk, .thought-container, [class*='thought-panel']"));
+     }
+     function isBlockCollapsed(blk) {
+         const pre = blk.querySelector("pre, code");
+         if (!pre) return true;
+         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
+         return false;
+     }
+     function expandCollapsedCodeBlocks(turnEl) {
+         if (!turnEl) return 0;
+         let clicked = 0;
+         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
+         for (const blk of codeBlocks) {
+             if (isInsideThought(blk) || !isBlockCollapsed(blk)) continue;
+             const btns = Array.from(blk.querySelectorAll("button"));
+             for (const b of btns) {
+                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
+                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (
+                     label.includes("more_vert") || label.includes("download") ||
+                     label.includes("copy") || label.includes("run") ||
+                     label.includes("play") || label.includes("скачат") || label.includes("копир")
+                 ) continue;
+                 if (
+                     label.includes("expand") || label.includes("arrow_down") ||
+                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
+                 ) {
+                     b.click();
+                     clicked++;
+                     break;
+                 }
+             }
+         }
+         return clicked;
+     }
+     function extractTurnPayload(turnEl) {
+         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
+         const chunks = [];
+         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
+         let node;
+         while ((node = walker.nextNode())) {
+             if (isInsideThought(node)) continue;
+             if (node.tagName === "PRE") {
+                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
+             } else if (
+                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
+                 node.children.length <= 3 &&
+                 !node.closest("pre, code") &&
+                 !node.querySelector("pre, code")
+             ) {
+                 const t = (node.innerText || node.textContent || "").trim();
+                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
+                     chunks.push(t);
+                 }
+             }
+         }
+         const combined = chunks.join("\n\n");
+         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
+         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
+         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
+         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
+         if (codeCandidate) {
+             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
+             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
+             if (rMatches.length > 0) {
+                 const lastS = sMatches[sMatches.length - 1].index;
+                 const lastR = rMatches[rMatches.length - 1].index;
+                 if (rMatches.length >= sMatches.length && lastR > lastS) {
+                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
+                 }
+                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
+             }
+             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
+         }
+         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
+         if (!bestText) return { kind: "", text: "", blockCount: 0 };
+         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
+         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
+             return { kind: "plan", text: bestText, blockCount: stepLines.length };
+         }
+         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
+             return { kind: "need_code", text: bestText, blockCount: 1 };
+         }
+         return { kind: "text", text: bestText, blockCount: 0 };
+     }
+     function computePayloadSignature(kind, text) {
+         if (kind === "code") {
+             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
+             const parts = [];
+             let m;
+             while ((m = rx.exec(text)) !== null) {
+                 parts.push(m[1].trim() + ":::" + m[2].trim());
+             }
+             return "code:" + parts.join("|||");
+         }
+         return kind + ":" + text.trim().slice(0, 4000);
+     }
+     function httpGetJson(path, onOk, onErr) {
+         const url = BASE_URL + path;
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "GET",
+                 url: url,
+                 timeout: 3000,
+                 onload: (resp) => {
+                     if (resp.status === 200 && resp.responseText) {
+                         try { onOk(JSON.parse(resp.responseText)); return; } catch (e) {}
+                     }
+                     if (onErr) onErr();
+                 },
+                 onerror: () => { if (onErr) onErr(); },
+                 ontimeout: () => { if (onErr) onErr(); }
+             });
+         } else {
+             fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(onOk).catch(() => { if (onErr) onErr(); });
+         }
+     }
+     function postJson(path, obj, onOk, onErr) {
+         const url = BASE_URL + path;
+         const body = JSON.stringify(obj);
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "POST",
+                 url: url,
+                 headers: { "Content-Type": "application/json;charset=utf-8" },
+                 data: body,
+                 timeout: 8000,
+                 onload: (resp) => { if (onOk) onOk(resp); },
+                 onerror: () => { if (onErr) onErr(); },
+                 ontimeout: () => { if (onErr) onErr(); }
+             });
+         } else {
+             fetch(url, {
+                 method: "POST",
+                 headers: { "Content-Type": "application/json;charset=utf-8" },
+                 body: body
+             }).then(r => r.ok ? (onOk && onOk(r)) : (onErr && onErr())).catch(() => { if (onErr) onErr(); });
+         }
+     }
+     function fallbackClipboard(payload, label) {
+         if (typeof GM_setClipboard === "function") {
+             try {
+                 GM_setClipboard(payload, "text");
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+                 return;
+             } catch (e) {}
+         }
+         if (navigator.clipboard && navigator.clipboard.writeText) {
+             navigator.clipboard.writeText(payload).then(() => {
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+             }).catch(() => {});
+         }
+     }
+     function pushToApp(force = false, alreadyExpanded = false) {
+         if (!force && isModelStillGenerating()) return;
+         const latestTurn = getLatestModelTurn();
+         if (!latestTurn) return;
+         if (!force && awaitingAutopilotReply) {
+             const curCount = getModelTurns().length;
+             const curRaw = (latestTurn.textContent || "").trim();
+             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
+             if (!isNewTurn && (Date.now() - promptSentAt < 60000)) return;
+         }
+         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
+             expandedTurns.add(latestTurn);
+             const openedNow = expandCollapsedCodeBlocks(latestTurn);
+             if (openedNow > 0) {
+                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
+                 setTimeout(() => pushToApp(force, true), 450);
+                 return;
+             }
+         }
+         const res = extractTurnPayload(latestTurn);
+         if (!res.kind || res.kind === "incomplete_code") {
+             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
+             return;
+         }
+         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
+         const sig = computePayloadSignature(res.kind, res.text);
+         if (!sig) return;
+         if (!force && sig === lastSentSig) return;
+         lastSentSig = sig;
+         awaitingAutopilotReply = false;
+         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
+         const labels = {
+             code: `код (${res.blockCount} блок.)`,
+             plan: `план шагов (${res.blockCount} шт.)`,
+             need_code: "запрос методов/файлов",
+             text: "текстовый ответ"
+         };
+         postJson(
+             "/ai_event",
+             { kind: res.kind, text: payloadText, sig: sig, manual: force, tab: TAB_ID },
+             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
+             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
+         );
+     }
+     function isForbiddenInput(el) {
+         if (!el) return true;
+         const aria = ((el.getAttribute("aria-label") || "") + " " + (el.getAttribute("placeholder") || "")).toLowerCase();
+         if (aria.includes("system instruction") || aria.includes("системн") || aria.includes("search") || aria.includes("поиск") || aria.includes("filter")) return true;
+         if (el.closest("ms-system-instructions, ms-chat-turn, header, nav, aside")) return true;
+         return false;
+     }
+     function findPromptInput() {
+         const selectors = [
+             'ms-prompt-input-wrapper textarea',
+             'ms-autosize-textarea textarea',
+             'ms-chunk-editor footer textarea',
+             'footer textarea',
+             'textarea[aria-label*="Type something" i]',
+             'textarea[aria-label*="prompt" i]',
+             'textarea[aria-label*="Введите" i]',
+             'textarea[placeholder]',
+             'ms-prompt-input-wrapper [contenteditable="true"]',
+             'div[contenteditable="true"][role="textbox"]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const el of els) {
+                 if (!isElementUsable(el) || isForbiddenInput(el)) continue;
+                 return el;
+             }
+         }
+         // Запасной поиск: самый нижний textarea/textbox вне системных инструкций и истории чата
+         const fallback = Array.from(document.querySelectorAll('textarea, [contenteditable="true"][role="textbox"]'))
+             .filter(el => isElementUsable(el) && !isForbiddenInput(el));
+         if (fallback.length > 0) {
+             fallback.sort((a, b) => b.getBoundingClientRect().top - a.getBoundingClientRect().top);
+             return fallback[0];
+         }
+         return null;
+     }
+     function setPromptText(el, text) {
+         el.focus();
+         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
+             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
+             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
+             if (setter) setter.call(el, text);
+             else el.value = text;
+             try {
+                 el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: "" }));
+             } catch (e) {
+                 el.dispatchEvent(new Event("input", { bubbles: true }));
+             }
+             el.dispatchEvent(new Event("change", { bubbles: true }));
+             el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
+         } else {
+             el.textContent = text;
+             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
+         }
+     }
+     function findRunButton() {
+         const selectors = [
+             'ms-run-button button[type="submit"]',
+             'ms-run-button button',
+             'run-button button',
+             'button.run-button',
+             'button[aria-label="Run" i]',
+             'button[aria-label*="Run" i]',
+             'button[aria-label*="Send" i]',
+             'button[aria-label*="Отправ" i]',
+             'button[aria-label*="Выполн" i]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const b of els) {
+                 if (!b.isConnected || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
+                 const cs = window.getComputedStyle(b);
+                 if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
+                 if (b.closest("ms-chat-turn")) continue;
+                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов") || lbl.includes("rerun")) continue;
+                 return b;
+             }
+         }
+         return null;
+     }
+     function injectAndSendPrompt(promptId, promptText, expectReply) {
+         updateBadge(true, "🤖 Вставляю шаг...");
+         function waitAndInject(attempt) {
+             const inputEl = findPromptInput();
+             if (!inputEl) {
+                 if (attempt < 12) {
+                     setTimeout(() => waitAndInject(attempt + 1), 400);
+                     return;
+                 }
+                 injectBusy = false;
+                 updateBadge(bridgeOnline);
+                 showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
+                 postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio (проверьте открытую вкладку чата)." });
+                 return;
+             }
+             turnBeforeSend = getLatestModelTurn();
+             turnCountBeforeSend = getModelTurns().length;
+             turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
+             setPromptText(inputEl, promptText);
+             function markDispatched(msg) {
+                 awaitingAutopilotReply = Boolean(expectReply);
+                 promptSentAt = Date.now();
+                 injectBusy = false;
+                 updateBadge(true);
+                 postJson("/ack_prompt", { id: promptId, tab: TAB_ID });
+                 showToast(msg, "#1f6f54");
+             }
+             function tryClick(clickAttempt) {
+                 const runBtn = findRunButton();
+                 if (runBtn) {
+                     runBtn.click();
+                     markDispatched("🤖 Автопилот: промпт вставлен и отправлен в AI Studio!");
+                     return;
+                 }
+                 if (clickAttempt < 6) {
+                     setTimeout(() => tryClick(clickAttempt + 1), 350);
+                     return;
+                 }
+                 inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
+                 markDispatched("🤖 Автопилот: промпт отправлен (Ctrl+Enter)!");
+             }
+             setTimeout(() => tryClick(1), 350);
+         }
+         waitAndInject(1);
+     }
+     function checkStableTurnAndPoll() {
+         const gen = isModelStillGenerating();
+         const hasInput = Boolean(findPromptInput());
+         if (!gen && !injectBusy && hasInput) {
+             const latestTurn = getLatestModelTurn();
+             if (latestTurn) {
+                 const curLen = (latestTurn.textContent || "").length;
+                 if (latestTurn !== lastObsTurn || curLen !== lastObsLen) {
+                     lastObsTurn = latestTurn;
+                     lastObsLen = curLen;
+                     lastObsStableAt = Date.now();
+                 } else if (wasGenerating || (Date.now() - lastObsStableAt >= 900)) {
+                     pushToApp(false, false);
+                 }
+             }
+         }
+         wasGenerating = gen;
+         const busy = (injectBusy || gen) ? 1 : 0;
+         const vis = document.visibilityState === "visible" ? 1 : 0;
+         httpGetJson(
+             `/next_prompt?busy=${busy}&has_input=${hasInput ? 1 : 0}&vis=${vis}&tab=${TAB_ID}`,
+             (data) => {
+                 updateBadge(true);
+                 if (!busy && hasInput && data && data.id && data.text && data.id !== lastHandledPromptId) {
+                     lastHandledPromptId = data.id;
+                     injectBusy = true;
+                     injectAndSendPrompt(data.id, data.text, data.expect_reply !== false);
+                 }
+             },
+             () => updateBadge(false)
+         );
+     }
+     setTimeout(() => {
+         const t = getLatestModelTurn();
+         if (t) {
+             expandedTurns.add(t);
+             lastObsTurn = t;
+             lastObsLen = (t.textContent || "").length;
+             lastObsStableAt = Date.now();
+             const initRes = extractTurnPayload(t);
+             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
+         }
+     }, 1500);
+     const oldWrap = document.getElementById("ai-bridge-wrap");
+     if (oldWrap) oldWrap.remove();
+     const oldBtn = document.getElementById("ai-bridge-push-btn");
+     if (oldBtn) oldBtn.remove();
+     const wrap = document.createElement("div");
+     wrap.id = "ai-bridge-wrap";
+     wrap.style = "position:fixed;bottom:16px;right:20px;display:flex;align-items:center;gap:6px;z-index:999999;";
+     const badge = document.createElement("div");
+     badge.id = "ai-bridge-status-badge";
+     badge.textContent = "⚪ Подключаюсь...";
+     badge.style = "background:#333;color:#fff;padding:8px 10px;border-radius:8px;font-family:sans-serif;font-size:12px;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.4);user-select:none;";
+     wrap.appendChild(badge);
+     const btn = document.createElement("button");
+     btn.id = "ai-bridge-push-btn";
+     btn.textContent = "⚡ Отправить в AI Bridge";
+     btn.style = "background:#0e639c;color:#fff;border:none;padding:9px 14px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
+     btn.onclick = () => pushToApp(true, false);
+     wrap.appendChild(btn);
+     document.body.appendChild(wrap);
+     const observer = new MutationObserver((mutations) => {
+         const external = mutations.some(m => {
+             const tgt = m.target && m.target.nodeType === 1 ? m.target : (m.target && m.target.parentElement);
+             return !(tgt && tgt.closest && tgt.closest("#ai-bridge-wrap, .ai-bridge-toast"));
+         });
+         if (!external) return;
+         clearTimeout(idleTimer);
+         idleTimer = setTimeout(() => pushToApp(false, false), 1400);
+     });
+     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
+     setInterval(checkStableTurnAndPoll, 1000);
+     checkStableTurnAndPoll();
+     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.3 активен!");
+ })();"""
+ BROWSER_JS_GUIDE = f"""===========================================================================
+ 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.3)
+ ===========================================================================
+ ✅ САМ JS-СКРИПТ v4.3 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
+ Этот скрипт двусторонне соединяет Google AI Studio с программой через
+ локальный порт http://127.0.0.1:17321:
+ • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
+ • В режиме «Авто-шаги (Autopilot)» САМ забирает промпт шага из программы, вставляет его
+   в поле ввода активной вкладки чата Google AI Studio и нажимает Run!
+ • Показывает живой индикатор связи «🟢 Bridge v4.3» в правом нижнем углу AI Studio.
```

```diff
@@ Изменение #2 @@
- self._autopilot_stop_by_verify = False
-         self._autopilot_run_ok_scheduled = False
-         self._browser_last_ping = 0.0
+ self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._browser_last_ping = 0.0
+         self._browser_preferred_tab_id = ""
+         self._browser_preferred_tab_seen = 0.0
```

```diff
@@ Изменение #3 @@
- def do_GET(self):
-                 if self.path.startswith("/next_prompt"):
-                     app_ref._browser_last_ping = time.time()
-                     is_busy = "busy=1" in self.path
-                     payload = {"id": "", "text": "", "expect_reply": True}
-                     if not is_busy:
-                         now_ts = time.time()
-                         with app_ref._autopilot_prompt_lock:
-                             p = app_ref._autopilot_pending_prompt
-                             if p and (not p.get("dispatched") or (now_ts - p.get("dispatched_at", 0.0) > 10.0)):
-                                 p["dispatched"] = True
-                                 p["dispatched_at"] = now_ts
-                                 payload = {
-                                     "id": p["id"],
-                                     "text": p["text"],
-                                     "expect_reply": p.get("expect_reply", True),
-                                 }
-                     self._send_cors(200)
-                     self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
-                 else:
-                     self._send_cors(404)
-                     self.wfile.write(b'{"error":"not_found"}')
+ def do_GET(self):
+                 if self.path.startswith("/next_prompt"):
+                     qs = self.path.split("?", 1)[1] if "?" in self.path else ""
+                     qmap = {}
+                     for kv in qs.split("&"):
+                         if "=" in kv:
+                             k, v = kv.split("=", 1)
+                             qmap[k] = v
+                     now_ts = time.time()
+                     is_busy = qmap.get("busy") == "1"
+                     has_input = qmap.get("has_input", "1") == "1"
+                     is_vis = qmap.get("vis") == "1"
+                     tab_id = qmap.get("tab", "")
+                     if has_input:
+                         app_ref._browser_last_ping = now_ts
+                         if tab_id:
+                             if is_vis or not app_ref._browser_preferred_tab_id or (now_ts - app_ref._browser_preferred_tab_seen > 5.0):
+                                 app_ref._browser_preferred_tab_id = tab_id
+                                 app_ref._browser_preferred_tab_seen = now_ts
+                             elif tab_id == app_ref._browser_preferred_tab_id:
+                                 app_ref._browser_preferred_tab_seen = now_ts
+                     payload = {"id": "", "text": "", "expect_reply": True}
+                     tab_allowed = (
+                         not tab_id
+                         or not app_ref._browser_preferred_tab_id
+                         or tab_id == app_ref._browser_preferred_tab_id
+                         or (now_ts - app_ref._browser_preferred_tab_seen > 5.0)
+                     )
+                     if not is_busy and has_input and tab_allowed:
+                         with app_ref._autopilot_prompt_lock:
+                             p = app_ref._autopilot_pending_prompt
+                             if p and (not p.get("dispatched") or (now_ts - p.get("dispatched_at", 0.0) > 10.0)):
+                                 p["dispatched"] = True
+                                 p["dispatched_at"] = now_ts
+                                 payload = {
+                                     "id": p["id"],
+                                     "text": p["text"],
+                                     "expect_reply": p.get("expect_reply", True),
+                                 }
+                     self._send_cors(200)
+                     self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
+                 else:
+                     self._send_cors(404)
+                     self.wfile.write(b'{"error":"not_found"}')
```

```diff
@@ Изменение #4 @@
- self.log_write(f"✅ [АВТОПИЛОТ] {note} — останавливаю проект и перехожу дальше.\n", "log_ok")
-             self._autopilot_stop_by_verify = True
-             self.stop_project(silent=True)
-             self._autopilot_stop_by_verify = False
-             self._autopilot_complete_current_step()
+ self.log_write(f"✅ [АВТОПИЛОТ] {note} — останавливаю проект и перехожу дальше.\n", "log_ok")
+             self._autopilot_stop_by_verify = True
+             self.stop_project(silent=True)
+             self._autopilot_complete_current_step()
```

```diff
@@ Изменение #5 @@
- def _run_background_cmd(
-         self,
-         cmd: list[str],
-         cwd: str,
-         title: str,
-         is_run: bool = False,
-         open_browser: bool = True,
-         on_finished=None,
-         on_run_ready=None,
-     ):
-         self.stop_project(silent=True)
-         self.clear_errors()
-         self._opened_run_url = False
+ def _run_background_cmd(
+         self,
+         cmd: list[str],
+         cwd: str,
+         title: str,
+         is_run: bool = False,
+         open_browser: bool = True,
+         on_finished=None,
+         on_run_ready=None,
+     ):
+         self.stop_project(silent=True)
+         self._autopilot_stop_by_verify = False
+         self.clear_errors()
+         self._opened_run_url = False
```

```diff
@@ Изменение #6 @@
- def on_done():
-                     if rc == 0 and not self.build_errors:
-                         self.err_box.insert(tk.END, "✅ Ошибок нет! Сборка прошла успешно.\n", "err_ok")
-                         self.log_write("✅ Готово (код выхода: 0)\n", "log_ok")
-                         self.status_var.set(f"✅ {title} — успешно! Ошибок: 0")
-                     elif not self._autopilot_stop_by_verify:
-                         self.log_write(f"⛔ Завершено с кодом: {rc} (Ошибок: {len(self.build_errors)})\n", "log_err")
-                         self.status_var.set(f"🔴 {title} — найдено ошибок: {len(self.build_errors)} (можно скопировать для ИИ)")
-                     if on_finished:
-                         on_finished(rc, len(self.build_errors))
+ def on_done():
+                     was_verify_stop = self._autopilot_stop_by_verify
+                     if rc == 0 and not self.build_errors:
+                         self.err_box.insert(tk.END, "✅ Ошибок нет! Сборка прошла успешно.\n", "err_ok")
+                         self.log_write("✅ Готово (код выхода: 0)\n", "log_ok")
+                         self.status_var.set(f"✅ {title} — успешно! Ошибок: 0")
+                     elif not was_verify_stop:
+                         self.log_write(f"⛔ Завершено с кодом: {rc} (Ошибок: {len(self.build_errors)})\n", "log_err")
+                         self.status_var.set(f"🔴 {title} — найдено ошибок: {len(self.build_errors)} (можно скопировать для ИИ)")
+                     if on_finished:
+                         on_finished(rc, len(self.build_errors))
+                     if was_verify_stop:
+                         self._autopilot_stop_by_verify = False
```

---

## ⚡ Изменения от 2026-12-19 16:23:33
**Коммит:** Шаг 2: Добавить тестовое поле _test_step_2
> Добавлено тестовое поле self._test_step_2 = 2 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._test_step_1 = 1
-         self.search_var = tk.StringVar()
+ self._test_step_1 = 1
+         self._test_step_2 = 2
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-19 16:23:06
**Коммит:** Шаг 1: Добавить тестовое поле _test_step_1
> Добавлено тестовое поле self._test_step_1 = 1 в AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._browser_last_ping = 0.0
-         self.search_var = tk.StringVar()
+ self._browser_last_ping = 0.0
+         self._test_step_1 = 1
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-19 16:21:06
**Коммит:** Живое окно всех авто-шагов в редакторе с автопрокруткой
> Вывод всех шагов плана и их live-статусов (зелёный/жёлтый/красный/ожидает) в центральном окне просмотра с автопрокруткой: сверху 1 предыдущий зелёный шаг, сразу за ним активный жёлтый шаг.
**Файлы (1):** main.py | **Применено:** 14 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._autopilot_step_idx = None
-         self._autopilot_phase = "idle"
-         self._autopilot_need_rounds = 0
+ self._autopilot_step_idx = None
+         self._autopilot_phase = "idle"
+         self._autopilot_phase_note = ""
+         self._autopilot_need_rounds = 0
```

```diff
@@ Изменение #2 @@
- if cleared:
-                         app_ref.after(10, lambda: app_ref.log_write("🚀 [АВТОПИЛОТ] Скрипт Tampermonkey вставил промпт в Google AI Studio и нажал Run!\n", "log_ok"))
+ if cleared:
+                         def _on_prompt_acked():
+                             app_ref.log_write("🚀 [АВТОПИЛОТ] Скрипт Tampermonkey вставил промпт в Google AI Studio и нажал Run!\n", "log_ok")
+                             if app_ref._autopilot_running:
+                                 app_ref._autopilot_phase_note = "⏳ Промпт вставлен в Google AI Studio — ИИ генерирует ответ..."
+                                 app_ref._render_autopilot_board_in_editor()
+                         app_ref.after(10, _on_prompt_acked)
```

```diff
@@ Изменение #3 @@
- self.editor.tag_configure("syn_comment", foreground="#57a64a")  # Зеленые комментарии // и #
-         self.editor.tag_configure("search_hit", background="#7a5b14", foreground="#ffffff")
+ self.editor.tag_configure("syn_comment", foreground="#57a64a")  # Зеленые комментарии // и #
+         self.editor.tag_configure("search_hit", background="#7a5b14", foreground="#ffffff")
+         self.editor.tag_configure("step_ed_done_hdr", foreground="#7ee787", background="#163022", font=("Consolas", 10, "bold"))
+         self.editor.tag_configure("step_ed_done_body", foreground="#c9f2d0", background="#13261c", font=("Consolas", 9))
+         self.editor.tag_configure("step_ed_run_hdr", foreground="#ffd166", background="#3d3210", font=("Consolas", 10, "bold"))
+         self.editor.tag_configure("step_ed_run_body", foreground="#fff1c2", background="#2d250d", font=("Consolas", 9))
+         self.editor.tag_configure("step_ed_phase", foreground="#ffd166", background="#2d250d", font=("Consolas", 9, "bold"))
+         self.editor.tag_configure("step_ed_err_hdr", foreground="#ff7b72", background="#451c1f", font=("Consolas", 10, "bold"))
+         self.editor.tag_configure("step_ed_err_body", foreground="#ffd0cc", background="#301517", font=("Consolas", 9))
+         self.editor.tag_configure("step_ed_pend_hdr", foreground="#9cdcfe", background="#252529", font=("Consolas", 10, "bold"))
+         self.editor.tag_configure("step_ed_pend_body", foreground="#b8b8b8", font=("Consolas", 9))
+         self.editor.tag_configure("step_ed_meta", foreground="#8b949e", font=("Consolas", 8))
```

```diff
@@ Изменение #4 @@
- def _on_step_select(self, event=None):
-         idx = self._get_selected_step_index()
-         steps = self._get_active_steps()
-         if idx is None or idx >= len(steps):
-             return
-         st = steps[idx]
-         self.current_file = None
-         self.sticky_target_line = None
-         self.sticky_var.set("")
-         st_ru = {"pending": "⬜ Ожидает", "running": "🟡 В процессе", "done": "🟢 Выполнен", "error": "🔴 Ошибка"}.get(st.get("status", "pending"), "⬜ Ожидает")
-         self.view_mode_lbl.config(text=f"🤖 Шаг #{idx + 1} — {st_ru}")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, f"=== 🤖 АВТО-ШАГ #{idx + 1} ({st_ru}) ===\n\n", "header")
-         self.editor.insert(tk.END, f"Задача:\n{st.get('title', '')}\n\n")
-         self.editor.insert(tk.END, "Запрашиваемые методы/классы (METHODS):\n", "header")
-         self.editor.insert(tk.END, (", ".join(st.get("methods") or []) or "— (будет отправлена карта проекта)") + "\n\n")
-         self.editor.insert(tk.END, "Запрашиваемые файлы (FILES):\n", "header")
-         self.editor.insert(tk.END, (", ".join(st.get("files") or []) or "—") + "\n\n")
-         if st.get("error"):
-             self.editor.insert(tk.END, "=== 🔴 ОШИБКА ШАГА ===\n", "header")
-             self.editor.insert(tk.END, st["error"] + "\n", "diff_del")
+ def _render_autopilot_board_in_editor(self, focus_idx: int | None = None, scroll_prev_green: bool = True):
+         """Отображает ВСЕ авто-шаги и их актуальные статусы в центральном окне с автопрокруткой (1 зелёный + текущий жёлтый)."""
+         steps = self._get_active_steps()
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         done_cnt = sum(1 for s in steps if s.get("status") == "done")
+         err_cnt = sum(1 for s in steps if s.get("status") == "error")
+         run_idx = next((i for i, s in enumerate(steps) if s.get("status") == "running"), None)
+         err_idx = next((i for i, s in enumerate(steps) if s.get("status") == "error"), None)
+         if focus_idx is None:
+             if run_idx is not None:
+                 focus_idx = run_idx
+             elif err_idx is not None:
+                 focus_idx = err_idx
+             elif steps:
+                 focus_idx = len(steps) - 1
+             else:
+                 focus_idx = 0
+         if run_idx is not None:
+             state_lbl = f"🟡 Выполняется шаг #{run_idx + 1}"
+         elif err_idx is not None:
+             state_lbl = f"🔴 Остановлен на шаге #{err_idx + 1}"
+         elif steps and done_cnt == len(steps):
+             state_lbl = "🟢 Все шаги выполнены!"
+         else:
+             state_lbl = "⏸ Ожидание запуска"
+         self.view_mode_lbl.config(text=f"🤖 Авто-шаги ({done_cnt}/{len(steps)}) — {state_lbl}")
+         self.editor.delete("1.0", tk.END)
+         err_part = f" | 🔴 ошибок: {err_cnt}" if err_cnt else ""
+         self.editor.insert(
+             tk.END,
+             f"=== 🤖 АВТО-ШАГИ ({done_cnt}/{len(steps)} выполнено{err_part}) — {state_lbl} ===\n\n",
+             "header",
+         )
+         if not steps:
+             self.editor.insert(tk.END, "Список шагов пуст. Нажмите «📝 План» или «📥 Буфер» слева.\n", "step_ed_meta")
+             return
+         status_meta = {
+             "done": ("🟢 ВЫПОЛНЕН", "step_ed_done_hdr", "step_ed_done_body"),
+             "running": ("🟡 В ПРОЦЕССЕ", "step_ed_run_hdr", "step_ed_run_body"),
+             "error": ("🔴 ОШИБКА", "step_ed_err_hdr", "step_ed_err_body"),
+             "pending": ("⬜ ОЖИДАЕТ", "step_ed_pend_hdr", "step_ed_pend_body"),
+         }
+         step_start_lines: dict[int, int] = {}
+         for i, st in enumerate(steps):
+             st_code = st.get("status", "pending")
+             badge_txt, hdr_tag, body_tag = status_meta.get(st_code, status_meta["pending"])
+             step_start_lines[i] = int(self.editor.index("end-1c").split(".")[0])
+             self.editor.insert(tk.END, f"  ШАГ {i + 1} из {len(steps)}   —   {badge_txt}  \n", hdr_tag)
+             self.editor.insert(tk.END, f"  Задача: {st.get('title', '')}\n", body_tag)
+             if st_code == "running" and self._autopilot_phase_note:
+                 self.editor.insert(tk.END, f"  Статус: {self._autopilot_phase_note}\n", "step_ed_phase")
+             m_list = st.get("methods") or []
+             f_list = st.get("files") or []
+             if m_list:
+                 self.editor.insert(tk.END, f"  Методы/классы: {', '.join(m_list)}\n", "step_ed_meta")
+             if f_list:
+                 self.editor.insert(tk.END, f"  Файлы: {', '.join(f_list)}\n", "step_ed_meta")
+             if not m_list and not f_list:
+                 self.editor.insert(tk.END, "  Контекст: карта проекта\n", "step_ed_meta")
+             if st.get("error"):
+                 self.editor.insert(tk.END, f"  ❌ Ошибка: {st['error']}\n", "step_ed_err_body")
+             self.editor.insert(tk.END, "\n")
+         # Небольшой отступ снизу, чтобы даже на последних шагах автопрокрутка ставила сверху 1 зелёный + жёлтый
+         if len(steps) > 1:
+             self.editor.insert(tk.END, "\n" * 18)
+         self.editor.update_idletasks()
+         if 0 <= focus_idx < len(steps):
+             anchor_idx = focus_idx
+             if scroll_prev_green and focus_idx > 0:
+                 prev_green = next((j for j in range(focus_idx - 1, -1, -1) if steps[j].get("status") == "done"), None)
+                 if prev_green is not None:
+                     anchor_idx = prev_green
+             if anchor_idx == 0:
+                 self.editor.yview_moveto(0.0)
+             else:
+                 self.editor.yview(f"{step_start_lines.get(anchor_idx, 1)}.0")
+     def _on_step_select(self, event=None):
+         idx = self._get_selected_step_index()
+         steps = self._get_active_steps()
+         if idx is None or idx >= len(steps):
+             return
+         st_code = steps[idx].get("status", "pending")
+         self._render_autopilot_board_in_editor(
+             focus_idx=idx,
+             scroll_prev_green=(st_code in ("running", "error")),
+         )
```

```diff
@@ Изменение #5 @@
- def stop_autopilot(self, silent: bool = False):
-         was_running = self._autopilot_running
-         self._autopilot_running = False
-         self._autopilot_phase = "idle"
-         self._autopilot_pending_commit = None
-         self._autopilot_cancel_verify_timer()
-         self._autopilot_clear_pending_prompt()
-         if self._autopilot_stop_by_verify or was_running:
-             self._autopilot_stop_by_verify = True
-             self.stop_project(silent=True)
-             self._autopilot_stop_by_verify = False
-         steps = self._get_active_steps()
-         changed = False
-         for s in steps:
-             if s.get("status") == "running":
-                 s["status"] = "pending"
-                 changed = True
-         self._autopilot_step_idx = None
-         if changed:
-             self._set_active_steps(steps)
-         else:
-             self._refresh_steps_tree()
-         if not silent and was_running:
-             self.log_write("\n⏹ [АВТОПИЛОТ] Выполнение шагов остановлено пользователем.\n", "log_reason")
-             self.status_var.set("⏹ Автопилот остановлен.")
+ def stop_autopilot(self, silent: bool = False):
+         was_running = self._autopilot_running
+         stopped_idx = self._autopilot_step_idx
+         self._autopilot_running = False
+         self._autopilot_phase = "idle"
+         self._autopilot_phase_note = ""
+         self._autopilot_pending_commit = None
+         self._autopilot_cancel_verify_timer()
+         self._autopilot_clear_pending_prompt()
+         if self._autopilot_stop_by_verify or was_running:
+             self._autopilot_stop_by_verify = True
+             self.stop_project(silent=True)
+             self._autopilot_stop_by_verify = False
+         steps = self._get_active_steps()
+         changed = False
+         for s in steps:
+             if s.get("status") == "running":
+                 s["status"] = "pending"
+                 changed = True
+         self._autopilot_step_idx = None
+         if changed:
+             self._set_active_steps(steps)
+         else:
+             self._refresh_steps_tree()
+         if not silent and was_running:
+             self.log_write("\n⏹ [АВТОПИЛОТ] Выполнение шагов остановлено пользователем.\n", "log_reason")
+             self.status_var.set("⏹ Автопилот остановлен.")
+             self._render_autopilot_board_in_editor(focus_idx=stopped_idx)
```

```diff
@@ Изменение #6 @@
- if idx >= len(steps):
-             self._autopilot_running = False
-             self._autopilot_phase = "idle"
-             self._autopilot_step_idx = None
-             self._refresh_steps_tree()
-             self.bell()
-             self.log_write("\n🎉 [АВТОПИЛОТ] ВСЕ ШАГИ ПЛАНА УСПЕШНО ВЫПОЛНЕНЫ!\n", "log_ok")
-             self.status_var.set("🎉 Автопилот: все шаги успешно выполнены!")
-             return
-         step = steps[idx]
-         step["status"] = "running"
-         step["error"] = ""
-         self._autopilot_step_idx = idx
-         self._autopilot_need_rounds = 0
-         self._autopilot_pending_commit = None
-         self._set_active_steps(steps)
+ if idx >= len(steps):
+             self._autopilot_running = False
+             self._autopilot_phase = "idle"
+             self._autopilot_phase_note = ""
+             self._autopilot_step_idx = None
+             self._refresh_steps_tree()
+             self._render_autopilot_board_in_editor(focus_idx=max(0, len(steps) - 1), scroll_prev_green=True)
+             self.bell()
+             self.log_write("\n🎉 [АВТОПИЛОТ] ВСЕ ШАГИ ПЛАНА УСПЕШНО ВЫПОЛНЕНЫ!\n", "log_ok")
+             self.status_var.set("🎉 Автопилот: все шаги успешно выполнены!")
+             return
+         step = steps[idx]
+         step["status"] = "running"
+         step["error"] = ""
+         self._autopilot_step_idx = idx
+         self._autopilot_need_rounds = 0
+         self._autopilot_pending_commit = None
+         self._autopilot_phase_note = "📦 Подготовка контекста и отправка промпта в Google AI Studio..."
+         self._set_active_steps(steps)
+         self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
```

```diff
@@ Изменение #7 @@
- self._autopilot_phase = "waiting_ai"
-         self._autopilot_enqueue_prompt(prompt_text, expect_reply=True)
-         self.log_write(f"📤 [АВТОПИЛОТ] Промпт шага #{idx + 1} поставлен в очередь отправки в Google AI Studio...\n", "log_info")
+ self._autopilot_phase = "waiting_ai"
+         self._autopilot_phase_note = "📤 Промпт шага поставлен в очередь отправки в Google AI Studio..."
+         self._autopilot_enqueue_prompt(prompt_text, expect_reply=True)
+         self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
+         self.log_write(f"📤 [АВТОПИЛОТ] Промпт шага #{idx + 1} поставлен в очередь отправки в Google AI Studio...\n", "log_info")
```

```diff
@@ Изменение #8 @@
- bundle = f"Вот запрошенный код ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + reply_rule
-         self.log_write(f"🔁 [АВТОПИЛОТ] ИИ запросил код — автоматически отправляю в AI Studio: {', '.join(collected_names)}\n", "log_info")
-         self._autopilot_enqueue_prompt(bundle, expect_reply=True)
+ bundle = f"Вот запрошенный код ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + reply_rule
+         self.log_write(f"🔁 [АВТОПИЛОТ] ИИ запросил код — автоматически отправляю в AI Studio: {', '.join(collected_names)}\n", "log_info")
+         self._autopilot_phase_note = f"🔁 Отправлен запрошенный ИИ код ({len(collected_names)} шт.) — жду ответ..."
+         self._autopilot_enqueue_prompt(bundle, expect_reply=True)
+         self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
```

```diff
@@ Изменение #9 @@
- self.log_write(f"✅ [АВТОПИЛОТ] Код шага #{self._autopilot_step_idx + 1} применён (изменено блоков: {applied}).\n", "log_ok")
-         self._autopilot_start_verification()
+ self.log_write(f"✅ [АВТОПИЛОТ] Код шага #{self._autopilot_step_idx + 1} применён (изменено блоков: {applied}).\n", "log_ok")
+         self._autopilot_phase_note = f"✅ Код применён (блоков: {applied}) — запуск проверки..."
+         self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
+         self._autopilot_start_verification()
```

```diff
@@ Изменение #10 @@
- self._autopilot_phase = "verifying_build"
-         self.log_write(f"🔨 [АВТОПИЛОТ] Запускаю проверку сборки ({os.path.basename(target)})...\n", "log_info")
+ self._autopilot_phase = "verifying_build"
+         self._autopilot_phase_note = f"🔨 Проверка сборки ({os.path.basename(target)})..."
+         self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
+         self.log_write(f"🔨 [АВТОПИЛОТ] Запускаю проверку сборки ({os.path.basename(target)})...\n", "log_info")
```

```diff
@@ Изменение #11 @@
- self._autopilot_phase = "verifying_run"
-         self._autopilot_stop_by_verify = False
-         self._autopilot_run_ok_scheduled = False
-         self._autopilot_cancel_verify_timer()
-         self.log_write(f"▶️ [АВТОПИЛОТ] Пробный запуск проекта для проверки ({os.path.basename(target)})...\n", "log_info")
+ self._autopilot_phase = "verifying_run"
+         self._autopilot_phase_note = f"▶️ Пробный запуск проекта ({os.path.basename(target)})..."
+         self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._autopilot_cancel_verify_timer()
+         self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
+         self.log_write(f"▶️ [АВТОПИЛОТ] Пробный запуск проекта для проверки ({os.path.basename(target)})...\n", "log_info")
```

```diff
@@ Изменение #12 @@
- if idx < len(steps):
-             steps[idx]["status"] = "done"
-             steps[idx]["error"] = ""
-             self._set_active_steps(steps)
-             self.log_write(f"🟢 [АВТОПИЛОТ] ШАГ #{idx + 1} ВЫПОЛНЕН: {steps[idx]['title']}\n", "log_ok")
+ self._autopilot_phase_note = ""
+         if idx < len(steps):
+             steps[idx]["status"] = "done"
+             steps[idx]["error"] = ""
+             self._set_active_steps(steps)
+             self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
+             self.log_write(f"🟢 [АВТОПИЛОТ] ШАГ #{idx + 1} ВЫПОЛНЕН: {steps[idx]['title']}\n", "log_ok")
```

```diff
@@ Изменение #13 @@
- self._autopilot_running = False
-         self._autopilot_phase = "idle"
-         idx = self._autopilot_step_idx
-         self._autopilot_step_idx = None
-         steps = self._get_active_steps()
-         if idx is not None and 0 <= idx < len(steps):
-             steps[idx]["status"] = "error"
-             steps[idx]["error"] = reason
-             self._set_active_steps(steps)
-             self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] Ошибка на шаге #{idx + 1} ({steps[idx]['title']}):\n   ↳ {reason}\n", "log_err")
-             self.status_var.set(f"🔴 Автопилот остановлен на шаге #{idx + 1}: {reason[:80]}")
-         else:
-             self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] {reason}\n", "log_err")
-             self.status_var.set(f"🔴 Автопилот остановлен: {reason[:80]}")
-         self.bell()
+ self._autopilot_running = False
+         self._autopilot_phase = "idle"
+         self._autopilot_phase_note = ""
+         idx = self._autopilot_step_idx
+         self._autopilot_step_idx = None
+         steps = self._get_active_steps()
+         if idx is not None and 0 <= idx < len(steps):
+             steps[idx]["status"] = "error"
+             steps[idx]["error"] = reason
+             self._set_active_steps(steps)
+             self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
+             self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] Ошибка на шаге #{idx + 1} ({steps[idx]['title']}):\n   ↳ {reason}\n", "log_err")
+             self.status_var.set(f"🔴 Автопилот остановлен на шаге #{idx + 1}: {reason[:80]}")
+         else:
+             self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] {reason}\n", "log_err")
+             self.status_var.set(f"🔴 Автопилот остановлен: {reason[:80]}")
+         self.bell()
```

```diff
@@ Изменение #14 @@
- self.reload_project()
-         if self.file_diffs:
-             self.open_changes_log_here()
-         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
+ self.reload_project()
+         if self.file_diffs and not self._autopilot_running:
+             self.open_changes_log_here()
+         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
```

---

## ⚡ Изменения от 2026-12-19 16:16:12
**Коммит:** Исправление зависания авто-отправки ответов в Tampermonkey v4.2
> Исправлен сброс таймера отправки из-за обновления бейджа каждые 1.2с, фильтрация только ответов модели (без user-сообщений и мыслей) и добавлена гарантированная проверка стабильности ответа по таймеру.
**Файлы (1):** main.py | **Применено:** 2 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- BROWSER_JS_SCRIPT = r"""// ==UserScript==
- // @name         AI Studio -> AutoReplacer Bridge
- // @namespace    http://tampermonkey.net/
- // @version      4.1
- // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
- // @match        https://aistudio.google.com/*
- // @grant        GM_xmlhttpRequest
- // @grant        GM_setClipboard
- // @connect      127.0.0.1
- // @connect      localhost
- // ==/UserScript==
- (function() {
-     'use strict';
-     const BASE_URL = "http://127.0.0.1:17321";
-     let lastSentSig = "";
-     let lastHandledPromptId = "";
-     let idleTimer = null;
-     let injectBusy = false;
-     let awaitingAutopilotReply = false;
-     let promptSentAt = 0;
-     let turnBeforeSend = null;
-     let turnCountBeforeSend = 0;
-     let turnTextBeforeSend = "";
-     let bridgeOnline = false;
-     const expandedTurns = new WeakSet();
-     function showToast(msg, color = "#0e639c") {
-         let t = document.createElement("div");
-         t.textContent = msg;
-         t.style = `position:fixed;bottom:70px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:440px;`;
-         document.body.appendChild(t);
-         setTimeout(() => t.remove(), 3500);
-     }
-     function updateBadge(online, extraText = "") {
-         bridgeOnline = online;
-         const badge = document.getElementById("ai-bridge-status-badge");
-         if (!badge) return;
-         if (extraText) {
-             badge.textContent = extraText;
-             badge.style.background = "#1f6f54";
-         } else if (online) {
-             badge.textContent = "🟢 Bridge v4.1";
-             badge.style.background = "#184d2c";
-         } else {
-             badge.textContent = "🔴 Bridge offline";
-             badge.style.background = "#6e2222";
-         }
-     }
-     function isModelStillGenerating() {
-         const runBtns = Array.from(document.querySelectorAll('ms-run-button button, run-button button, button.run-button'));
-         for (const b of runBtns) {
-             if (b.offsetParent === null || b.closest("ms-chat-turn")) continue;
-             const txt = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).trim().toLowerCase();
-             if (txt.includes("stop") || txt.includes("останов") || b.classList.contains("stop")) {
-                 return true;
-             }
-         }
-         const stopBtns = Array.from(document.querySelectorAll('button[aria-label*="Stop" i], button[aria-label*="Остановить" i]'));
-         for (const b of stopBtns) {
-             if (b.offsetParent !== null) return true;
-         }
-         return false;
-     }
-     function getModelTurns() {
-         const selectors = [
-             "ms-chat-turn",
-             "[data-turn-role='model']",
-             ".chat-turn-container"
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel)).filter(el => {
-                 const txt = (el.textContent || "").trim();
-                 return txt.length > 5 && !el.querySelector("textarea");
-             });
-             if (els.length > 0) return els;
-         }
-         return [];
-     }
-     function getLatestModelTurn() {
-         const els = getModelTurns();
-         return els.length ? els[els.length - 1] : null;
-     }
-     function isBlockCollapsed(blk) {
-         const pre = blk.querySelector("pre, code");
-         if (!pre) return true;
-         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
-         return false;
-     }
-     function expandCollapsedCodeBlocks(turnEl) {
-         if (!turnEl) return 0;
-         let clicked = 0;
-         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
-         for (const blk of codeBlocks) {
-             if (!isBlockCollapsed(blk)) continue;
-             const btns = Array.from(blk.querySelectorAll("button"));
-             for (const b of btns) {
-                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
-                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (
-                     label.includes("more_vert") || label.includes("download") ||
-                     label.includes("copy") || label.includes("run") ||
-                     label.includes("play") || label.includes("скачат") || label.includes("копир")
-                 ) continue;
-                 if (
-                     label.includes("expand") || label.includes("arrow_down") ||
-                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
-                 ) {
-                     b.click();
-                     clicked++;
-                     break;
-                 }
-             }
-         }
-         return clicked;
-     }
-     function extractTurnPayload(turnEl) {
-         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
-         const chunks = [];
-         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
-         let node;
-         while ((node = walker.nextNode())) {
-             if (node.tagName === "PRE") {
-                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
-             } else if (
-                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
-                 node.children.length <= 3 &&
-                 !node.closest("pre, code") &&
-                 !node.querySelector("pre, code")
-             ) {
-                 const t = (node.innerText || node.textContent || "").trim();
-                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
-                     chunks.push(t);
-                 }
-             }
-         }
-         const combined = chunks.join("\n\n");
-         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
-         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
-         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
-         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
-         if (codeCandidate) {
-             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
-             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
-             if (rMatches.length > 0) {
-                 const lastS = sMatches[sMatches.length - 1].index;
-                 const lastR = rMatches[rMatches.length - 1].index;
-                 if (rMatches.length >= sMatches.length && lastR > lastS) {
-                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
-                 }
-                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
-             }
-             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
-         }
-         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
-         if (!bestText) return { kind: "", text: "", blockCount: 0 };
-         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
-         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
-             return { kind: "plan", text: bestText, blockCount: stepLines.length };
-         }
-         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
-             return { kind: "need_code", text: bestText, blockCount: 1 };
-         }
-         return { kind: "text", text: bestText, blockCount: 0 };
-     }
-     function computePayloadSignature(kind, text) {
-         if (kind === "code") {
-             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
-             const parts = [];
-             let m;
-             while ((m = rx.exec(text)) !== null) {
-                 parts.push(m[1].trim() + ":::" + m[2].trim());
-             }
-             return "code:" + parts.join("|||");
-         }
-         return kind + ":" + text.trim().slice(0, 4000);
-     }
-     function httpGetJson(path, onOk, onErr) {
-         const url = BASE_URL + path;
-         if (typeof GM_xmlhttpRequest === "function") {
-             GM_xmlhttpRequest({
-                 method: "GET",
-                 url: url,
-                 timeout: 3000,
-                 onload: (resp) => {
-                     if (resp.status === 200 && resp.responseText) {
-                         try { onOk(JSON.parse(resp.responseText)); return; } catch (e) {}
-                     }
-                     if (onErr) onErr();
-                 },
-                 onerror: () => { if (onErr) onErr(); },
-                 ontimeout: () => { if (onErr) onErr(); }
-             });
-         } else {
-             fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(onOk).catch(() => { if (onErr) onErr(); });
-         }
-     }
-     function postJson(path, obj, onOk, onErr) {
-         const url = BASE_URL + path;
-         const body = JSON.stringify(obj);
-         if (typeof GM_xmlhttpRequest === "function") {
-             GM_xmlhttpRequest({
-                 method: "POST",
-                 url: url,
-                 headers: { "Content-Type": "application/json;charset=utf-8" },
-                 data: body,
-                 timeout: 8000,
-                 onload: (resp) => { if (onOk) onOk(resp); },
-                 onerror: () => { if (onErr) onErr(); },
-                 ontimeout: () => { if (onErr) onErr(); }
-             });
-         } else {
-             fetch(url, {
-                 method: "POST",
-                 headers: { "Content-Type": "application/json;charset=utf-8" },
-                 body: body
-             }).then(r => r.ok ? (onOk && onOk(r)) : (onErr && onErr())).catch(() => { if (onErr) onErr(); });
-         }
-     }
-     function fallbackClipboard(payload, label) {
-         if (typeof GM_setClipboard === "function") {
-             try {
-                 GM_setClipboard(payload, "text");
-                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
-                 return;
-             } catch (e) {}
-         }
-         if (navigator.clipboard && navigator.clipboard.writeText) {
-             navigator.clipboard.writeText(payload).then(() => {
-                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
-             }).catch(() => {});
-         }
-     }
-     function pushToApp(force = false, alreadyExpanded = false) {
-         if (!force && isModelStillGenerating()) return;
-         const latestTurn = getLatestModelTurn();
-         if (!latestTurn) return;
-         if (!force && awaitingAutopilotReply) {
-             const curCount = getModelTurns().length;
-             const curRaw = (latestTurn.textContent || "").trim();
-             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
-             if (!isNewTurn && (Date.now() - promptSentAt < 60000)) return;
-         }
-         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
-             expandedTurns.add(latestTurn);
-             const openedNow = expandCollapsedCodeBlocks(latestTurn);
-             if (openedNow > 0) {
-                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
-                 setTimeout(() => pushToApp(force, true), 500);
-                 return;
-             }
-         }
-         const res = extractTurnPayload(latestTurn);
-         if (!res.kind || res.kind === "incomplete_code") {
-             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
-             return;
-         }
-         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
-         const sig = computePayloadSignature(res.kind, res.text);
-         if (!sig) return;
-         if (!force && sig === lastSentSig) return;
-         lastSentSig = sig;
-         awaitingAutopilotReply = false;
-         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
-         const labels = {
-             code: `код (${res.blockCount} блок.)`,
-             plan: `план шагов (${res.blockCount} шт.)`,
-             need_code: "запрос методов/файлов",
-             text: "текстовый ответ"
-         };
-         postJson(
-             "/ai_event",
-             { kind: res.kind, text: payloadText, sig: sig, manual: force },
-             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
-             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
-         );
-     }
-     function findPromptInput() {
-         const selectors = [
-             'ms-prompt-input-wrapper textarea',
-             'ms-autosize-textarea textarea',
-             'ms-chunk-editor footer textarea',
-             'footer textarea',
-             'textarea[aria-label*="Type something" i]',
-             'textarea[aria-label*="prompt" i]',
-             'textarea[aria-label*="Введите" i]',
-             'textarea[placeholder]',
-             'ms-prompt-input-wrapper [contenteditable="true"]',
-             'div[contenteditable="true"][role="textbox"]'
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (const el of els) {
-                 if (el.offsetParent === null || el.disabled || el.readOnly) continue;
-                 const aria = (el.getAttribute("aria-label") || "").toLowerCase();
-                 if (aria.includes("system instruction") || aria.includes("системн")) continue;
-                 if (el.closest("ms-system-instructions")) continue;
-                 const r = el.getBoundingClientRect();
-                 if (r.width > 100 && r.height > 15) return el;
-             }
-         }
-         return null;
-     }
-     function setPromptText(el, text) {
-         el.focus();
-         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
-             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
-             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
-             if (setter) setter.call(el, text);
-             else el.value = text;
-             try {
-                 el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: "" }));
-             } catch (e) {
-                 el.dispatchEvent(new Event("input", { bubbles: true }));
-             }
-             el.dispatchEvent(new Event("change", { bubbles: true }));
-             el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
-         } else {
-             el.textContent = text;
-             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
-         }
-     }
-     function findRunButton() {
-         const selectors = [
-             'ms-run-button button[type="submit"]',
-             'ms-run-button button',
-             'run-button button',
-             'button.run-button',
-             'button[aria-label="Run" i]',
-             'button[aria-label*="Run" i]',
-             'button[aria-label*="Send" i]',
-             'button[aria-label*="Отправ" i]',
-             'button[aria-label*="Выполн" i]'
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (const b of els) {
-                 if (b.offsetParent === null || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
-                 if (b.closest("ms-chat-turn")) continue;
-                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов") || lbl.includes("rerun")) continue;
-                 return b;
-             }
-         }
-         return null;
-     }
-     function injectAndSendPrompt(promptId, promptText, expectReply) {
-         const inputEl = findPromptInput();
-         if (!inputEl) {
-             injectBusy = false;
-             updateBadge(bridgeOnline);
-             showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
-             postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio (откройте чат)." });
-             return;
-         }
-         updateBadge(true, "🤖 Вставляю шаг...");
-         turnBeforeSend = getLatestModelTurn();
-         turnCountBeforeSend = getModelTurns().length;
-         turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
-         setPromptText(inputEl, promptText);
-         function markDispatched(msg) {
-             awaitingAutopilotReply = Boolean(expectReply);
-             promptSentAt = Date.now();
-             injectBusy = false;
-             updateBadge(true);
-             postJson("/ack_prompt", { id: promptId });
-             showToast(msg, "#1f6f54");
-         }
-         function tryClick(attempt) {
-             const runBtn = findRunButton();
-             if (runBtn) {
-                 runBtn.click();
-                 markDispatched("🤖 Автопилот: промпт вставлен и отправлен в AI Studio!");
-                 return;
-             }
-             if (attempt < 5) {
-                 setTimeout(() => tryClick(attempt + 1), 350);
-                 return;
-             }
-             inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
-             markDispatched("🤖 Автопилот: промпт отправлен (Ctrl+Enter)!");
-         }
-         setTimeout(() => tryClick(1), 350);
-     }
-     function pollNextPrompt() {
-         const busy = (injectBusy || isModelStillGenerating()) ? 1 : 0;
-         httpGetJson(
-             `/next_prompt?busy=${busy}`,
-             (data) => {
-                 updateBadge(true);
-                 if (!busy && data && data.id && data.text && data.id !== lastHandledPromptId) {
-                     lastHandledPromptId = data.id;
-                     injectBusy = true;
-                     injectAndSendPrompt(data.id, data.text, data.expect_reply !== false);
-                 }
-             },
-             () => updateBadge(false)
-         );
-     }
-     setTimeout(() => {
-         const t = getLatestModelTurn();
-         if (t) {
-             expandedTurns.add(t);
-             const initRes = extractTurnPayload(t);
-             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
-         }
-     }, 1500);
-     const oldWrap = document.getElementById("ai-bridge-wrap");
-     if (oldWrap) oldWrap.remove();
-     const oldBtn = document.getElementById("ai-bridge-push-btn");
-     if (oldBtn) oldBtn.remove();
-     const wrap = document.createElement("div");
-     wrap.id = "ai-bridge-wrap";
-     wrap.style = "position:fixed;bottom:16px;right:20px;display:flex;align-items:center;gap:6px;z-index:999999;";
-     const badge = document.createElement("div");
-     badge.id = "ai-bridge-status-badge";
-     badge.textContent = "⚪ Подключаюсь...";
-     badge.style = "background:#333;color:#fff;padding:8px 10px;border-radius:8px;font-family:sans-serif;font-size:12px;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.4);user-select:none;";
-     wrap.appendChild(badge);
-     const btn = document.createElement("button");
-     btn.id = "ai-bridge-push-btn";
-     btn.textContent = "⚡ Отправить в AI Bridge";
-     btn.style = "background:#0e639c;color:#fff;border:none;padding:9px 14px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
-     btn.onclick = () => pushToApp(true, false);
-     wrap.appendChild(btn);
-     document.body.appendChild(wrap);
-     const observer = new MutationObserver(() => {
-         clearTimeout(idleTimer);
-         idleTimer = setTimeout(() => pushToApp(false, false), 1800);
-     });
-     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
-     setInterval(pollNextPrompt, 1200);
-     pollNextPrompt();
-     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.1 активен!");
- })();"""
- BROWSER_JS_GUIDE = f"""===========================================================================
- 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.1)
- ===========================================================================
- ✅ САМ JS-СКРИПТ v4.1 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
- Этот скрипт двусторонне соединяет Google AI Studio с программой через
- локальный порт http://127.0.0.1:17321:
- • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
- • В режиме «Авто-шаги (Autopilot)» САМ забирает промпт шага из программы, вставляет его
-   в поле ввода Google AI Studio и нажимает Run!
- • Показывает живой индикатор связи «🟢 Bridge v4.1» в правом нижнем углу AI Studio.
+ BROWSER_JS_SCRIPT = r"""// ==UserScript==
+ // @name         AI Studio -> AutoReplacer Bridge
+ // @namespace    http://tampermonkey.net/
+ // @version      4.2
+ // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
+ // @match        https://aistudio.google.com/*
+ // @grant        GM_xmlhttpRequest
+ // @grant        GM_setClipboard
+ // @connect      127.0.0.1
+ // @connect      localhost
+ // ==/UserScript==
+ (function() {
+     'use strict';
+     const BASE_URL = "http://127.0.0.1:17321";
+     let lastSentSig = "";
+     let lastHandledPromptId = "";
+     let idleTimer = null;
+     let injectBusy = false;
+     let awaitingAutopilotReply = false;
+     let promptSentAt = 0;
+     let turnBeforeSend = null;
+     let turnCountBeforeSend = 0;
+     let turnTextBeforeSend = "";
+     let bridgeOnline = false;
+     let wasGenerating = false;
+     let lastObsTurn = null;
+     let lastObsLen = -1;
+     let lastObsStableAt = 0;
+     const expandedTurns = new WeakSet();
+     function showToast(msg, color = "#0e639c") {
+         let t = document.createElement("div");
+         t.className = "ai-bridge-toast";
+         t.textContent = msg;
+         t.style = `position:fixed;bottom:70px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:440px;`;
+         document.body.appendChild(t);
+         setTimeout(() => t.remove(), 3500);
+     }
+     function updateBadge(online, extraText = "") {
+         bridgeOnline = online;
+         const badge = document.getElementById("ai-bridge-status-badge");
+         if (!badge) return;
+         let nextTxt, nextBg;
+         if (extraText) {
+             nextTxt = extraText;
+             nextBg = "#1f6f54";
+         } else if (online) {
+             nextTxt = "🟢 Bridge v4.2";
+             nextBg = "#184d2c";
+         } else {
+             nextTxt = "🔴 Bridge offline";
+             nextBg = "#6e2222";
+         }
+         // Не трогаем DOM, если статус не изменился (чтобы не дёргать MutationObserver!)
+         if (badge.textContent !== nextTxt) badge.textContent = nextTxt;
+         if (badge.dataset.bg !== nextBg) {
+             badge.style.background = nextBg;
+             badge.dataset.bg = nextBg;
+         }
+     }
+     function isModelStillGenerating() {
+         const runBtns = Array.from(document.querySelectorAll('ms-run-button button, run-button button, button.run-button'));
+         for (const b of runBtns) {
+             if (b.offsetParent === null || b.closest("ms-chat-turn")) continue;
+             const txt = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).trim().toLowerCase();
+             if (txt.includes("stop") || txt.includes("останов") || b.classList.contains("stop")) {
+                 return true;
+             }
+         }
+         const stopBtns = Array.from(document.querySelectorAll('button[aria-label*="Stop" i], button[aria-label*="Остановить" i]'));
+         for (const b of stopBtns) {
+             if (b.offsetParent !== null) return true;
+         }
+         return false;
+     }
+     function isUserTurn(el) {
+         if (!el) return false;
+         const role = (el.getAttribute("data-turn-role") || "").toLowerCase();
+         if (role === "user") return true;
+         if (el.querySelector('[data-turn-role="User"], [data-turn-role="user"], .chat-turn-container.user')) return true;
+         return false;
+     }
+     function getModelTurns() {
+         const strictSelectors = [
+             'ms-chat-turn:has([data-turn-role="Model"])',
+             'ms-chat-turn:has([data-turn-role="model"])',
+             'ms-chat-turn:has(.chat-turn-container.model)',
+             '[data-turn-role="Model"]',
+             '[data-turn-role="model"]',
+             '.chat-turn-container.model'
+         ];
+         for (const sel of strictSelectors) {
+             try {
+                 const els = Array.from(document.querySelectorAll(sel)).filter(el => {
+                     if (isUserTurn(el) || el.querySelector("textarea")) return false;
+                     return (el.textContent || "").trim().length > 5;
+                 });
+                 if (els.length > 0) return els;
+             } catch (e) {}
+         }
+         // Запасной фильтр: ms-chat-turn, кроме user-сообщений
+         return Array.from(document.querySelectorAll("ms-chat-turn")).filter(el => {
+             if (isUserTurn(el) || el.querySelector("textarea")) return false;
+             return (el.textContent || "").trim().length > 5;
+         });
+     }
+     function getLatestModelTurn() {
+         const els = getModelTurns();
+         return els.length ? els[els.length - 1] : null;
+     }
+     function isInsideThought(node) {
+         return Boolean(node && node.closest && node.closest("ms-thought-chunk, .thought-container, [class*='thought-panel']"));
+     }
+     function isBlockCollapsed(blk) {
+         const pre = blk.querySelector("pre, code");
+         if (!pre) return true;
+         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
+         return false;
+     }
+     function expandCollapsedCodeBlocks(turnEl) {
+         if (!turnEl) return 0;
+         let clicked = 0;
+         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
+         for (const blk of codeBlocks) {
+             if (isInsideThought(blk) || !isBlockCollapsed(blk)) continue;
+             const btns = Array.from(blk.querySelectorAll("button"));
+             for (const b of btns) {
+                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
+                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (
+                     label.includes("more_vert") || label.includes("download") ||
+                     label.includes("copy") || label.includes("run") ||
+                     label.includes("play") || label.includes("скачат") || label.includes("копир")
+                 ) continue;
+                 if (
+                     label.includes("expand") || label.includes("arrow_down") ||
+                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
+                 ) {
+                     b.click();
+                     clicked++;
+                     break;
+                 }
+             }
+         }
+         return clicked;
+     }
+     function extractTurnPayload(turnEl) {
+         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
+         const chunks = [];
+         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
+         let node;
+         while ((node = walker.nextNode())) {
+             if (isInsideThought(node)) continue;
+             if (node.tagName === "PRE") {
+                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
+             } else if (
+                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
+                 node.children.length <= 3 &&
+                 !node.closest("pre, code") &&
+                 !node.querySelector("pre, code")
+             ) {
+                 const t = (node.innerText || node.textContent || "").trim();
+                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
+                     chunks.push(t);
+                 }
+             }
+         }
+         const combined = chunks.join("\n\n");
+         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
+         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
+         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
+         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
+         if (codeCandidate) {
+             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
+             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
+             if (rMatches.length > 0) {
+                 const lastS = sMatches[sMatches.length - 1].index;
+                 const lastR = rMatches[rMatches.length - 1].index;
+                 if (rMatches.length >= sMatches.length && lastR > lastS) {
+                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
+                 }
+                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
+             }
+             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
+         }
+         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
+         if (!bestText) return { kind: "", text: "", blockCount: 0 };
+         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
+         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
+             return { kind: "plan", text: bestText, blockCount: stepLines.length };
+         }
+         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
+             return { kind: "need_code", text: bestText, blockCount: 1 };
+         }
+         return { kind: "text", text: bestText, blockCount: 0 };
+     }
+     function computePayloadSignature(kind, text) {
+         if (kind === "code") {
+             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
+             const parts = [];
+             let m;
+             while ((m = rx.exec(text)) !== null) {
+                 parts.push(m[1].trim() + ":::" + m[2].trim());
+             }
+             return "code:" + parts.join("|||");
+         }
+         return kind + ":" + text.trim().slice(0, 4000);
+     }
+     function httpGetJson(path, onOk, onErr) {
+         const url = BASE_URL + path;
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "GET",
+                 url: url,
+                 timeout: 3000,
+                 onload: (resp) => {
+                     if (resp.status === 200 && resp.responseText) {
+                         try { onOk(JSON.parse(resp.responseText)); return; } catch (e) {}
+                     }
+                     if (onErr) onErr();
+                 },
+                 onerror: () => { if (onErr) onErr(); },
+                 ontimeout: () => { if (onErr) onErr(); }
+             });
+         } else {
+             fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(onOk).catch(() => { if (onErr) onErr(); });
+         }
+     }
+     function postJson(path, obj, onOk, onErr) {
+         const url = BASE_URL + path;
+         const body = JSON.stringify(obj);
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "POST",
+                 url: url,
+                 headers: { "Content-Type": "application/json;charset=utf-8" },
+                 data: body,
+                 timeout: 8000,
+                 onload: (resp) => { if (onOk) onOk(resp); },
+                 onerror: () => { if (onErr) onErr(); },
+                 ontimeout: () => { if (onErr) onErr(); }
+             });
+         } else {
+             fetch(url, {
+                 method: "POST",
+                 headers: { "Content-Type": "application/json;charset=utf-8" },
+                 body: body
+             }).then(r => r.ok ? (onOk && onOk(r)) : (onErr && onErr())).catch(() => { if (onErr) onErr(); });
+         }
+     }
+     function fallbackClipboard(payload, label) {
+         if (typeof GM_setClipboard === "function") {
+             try {
+                 GM_setClipboard(payload, "text");
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+                 return;
+             } catch (e) {}
+         }
+         if (navigator.clipboard && navigator.clipboard.writeText) {
+             navigator.clipboard.writeText(payload).then(() => {
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+             }).catch(() => {});
+         }
+     }
+     function pushToApp(force = false, alreadyExpanded = false) {
+         if (!force && isModelStillGenerating()) return;
+         const latestTurn = getLatestModelTurn();
+         if (!latestTurn) return;
+         if (!force && awaitingAutopilotReply) {
+             const curCount = getModelTurns().length;
+             const curRaw = (latestTurn.textContent || "").trim();
+             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
+             if (!isNewTurn && (Date.now() - promptSentAt < 60000)) return;
+         }
+         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
+             expandedTurns.add(latestTurn);
+             const openedNow = expandCollapsedCodeBlocks(latestTurn);
+             if (openedNow > 0) {
+                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
+                 setTimeout(() => pushToApp(force, true), 450);
+                 return;
+             }
+         }
+         const res = extractTurnPayload(latestTurn);
+         if (!res.kind || res.kind === "incomplete_code") {
+             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
+             return;
+         }
+         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
+         const sig = computePayloadSignature(res.kind, res.text);
+         if (!sig) return;
+         if (!force && sig === lastSentSig) return;
+         lastSentSig = sig;
+         awaitingAutopilotReply = false;
+         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
+         const labels = {
+             code: `код (${res.blockCount} блок.)`,
+             plan: `план шагов (${res.blockCount} шт.)`,
+             need_code: "запрос методов/файлов",
+             text: "текстовый ответ"
+         };
+         postJson(
+             "/ai_event",
+             { kind: res.kind, text: payloadText, sig: sig, manual: force },
+             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
+             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
+         );
+     }
+     function findPromptInput() {
+         const selectors = [
+             'ms-prompt-input-wrapper textarea',
+             'ms-autosize-textarea textarea',
+             'ms-chunk-editor footer textarea',
+             'footer textarea',
+             'textarea[aria-label*="Type something" i]',
+             'textarea[aria-label*="prompt" i]',
+             'textarea[aria-label*="Введите" i]',
+             'textarea[placeholder]',
+             'ms-prompt-input-wrapper [contenteditable="true"]',
+             'div[contenteditable="true"][role="textbox"]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const el of els) {
+                 if (el.offsetParent === null || el.disabled || el.readOnly) continue;
+                 const aria = (el.getAttribute("aria-label") || "").toLowerCase();
+                 if (aria.includes("system instruction") || aria.includes("системн")) continue;
+                 if (el.closest("ms-system-instructions")) continue;
+                 const r = el.getBoundingClientRect();
+                 if (r.width > 100 && r.height > 15) return el;
+             }
+         }
+         return null;
+     }
+     function setPromptText(el, text) {
+         el.focus();
+         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
+             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
+             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
+             if (setter) setter.call(el, text);
+             else el.value = text;
+             try {
+                 el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: "" }));
+             } catch (e) {
+                 el.dispatchEvent(new Event("input", { bubbles: true }));
+             }
+             el.dispatchEvent(new Event("change", { bubbles: true }));
+             el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
+         } else {
+             el.textContent = text;
+             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
+         }
+     }
+     function findRunButton() {
+         const selectors = [
+             'ms-run-button button[type="submit"]',
+             'ms-run-button button',
+             'run-button button',
+             'button.run-button',
+             'button[aria-label="Run" i]',
+             'button[aria-label*="Run" i]',
+             'button[aria-label*="Send" i]',
+             'button[aria-label*="Отправ" i]',
+             'button[aria-label*="Выполн" i]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const b of els) {
+                 if (b.offsetParent === null || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
+                 if (b.closest("ms-chat-turn")) continue;
+                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов") || lbl.includes("rerun")) continue;
+                 return b;
+             }
+         }
+         return null;
+     }
+     function injectAndSendPrompt(promptId, promptText, expectReply) {
+         const inputEl = findPromptInput();
+         if (!inputEl) {
+             injectBusy = false;
+             updateBadge(bridgeOnline);
+             showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
+             postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio (откройте чат)." });
+             return;
+         }
+         updateBadge(true, "🤖 Вставляю шаг...");
+         turnBeforeSend = getLatestModelTurn();
+         turnCountBeforeSend = getModelTurns().length;
+         turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
+         setPromptText(inputEl, promptText);
+         function markDispatched(msg) {
+             awaitingAutopilotReply = Boolean(expectReply);
+             promptSentAt = Date.now();
+             injectBusy = false;
+             updateBadge(true);
+             postJson("/ack_prompt", { id: promptId });
+             showToast(msg, "#1f6f54");
+         }
+         function tryClick(attempt) {
+             const runBtn = findRunButton();
+             if (runBtn) {
+                 runBtn.click();
+                 markDispatched("🤖 Автопилот: промпт вставлен и отправлен в AI Studio!");
+                 return;
+             }
+             if (attempt < 5) {
+                 setTimeout(() => tryClick(attempt + 1), 350);
+                 return;
+             }
+             inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
+             markDispatched("🤖 Автопилот: промпт отправлен (Ctrl+Enter)!");
+         }
+         setTimeout(() => tryClick(1), 350);
+     }
+     function checkStableTurnAndPoll() {
+         const gen = isModelStillGenerating();
+         // Гарантированная проверка завершения генерации по таймеру (не зависит от MutationObserver!)
+         if (!gen && !injectBusy) {
+             const latestTurn = getLatestModelTurn();
+             if (latestTurn) {
+                 const curLen = (latestTurn.textContent || "").length;
+                 if (latestTurn !== lastObsTurn || curLen !== lastObsLen) {
+                     lastObsTurn = latestTurn;
+                     lastObsLen = curLen;
+                     lastObsStableAt = Date.now();
+                 } else if (wasGenerating || (Date.now() - lastObsStableAt >= 900)) {
+                     pushToApp(false, false);
+                 }
+             }
+         }
+         wasGenerating = gen;
+         const busy = (injectBusy || gen) ? 1 : 0;
+         httpGetJson(
+             `/next_prompt?busy=${busy}`,
+             (data) => {
+                 updateBadge(true);
+                 if (!busy && data && data.id && data.text && data.id !== lastHandledPromptId) {
+                     lastHandledPromptId = data.id;
+                     injectBusy = true;
+                     injectAndSendPrompt(data.id, data.text, data.expect_reply !== false);
+                 }
+             },
+             () => updateBadge(false)
+         );
+     }
+     setTimeout(() => {
+         const t = getLatestModelTurn();
+         if (t) {
+             expandedTurns.add(t);
+             lastObsTurn = t;
+             lastObsLen = (t.textContent || "").length;
+             lastObsStableAt = Date.now();
+             const initRes = extractTurnPayload(t);
+             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
+         }
+     }, 1500);
+     const oldWrap = document.getElementById("ai-bridge-wrap");
+     if (oldWrap) oldWrap.remove();
+     const oldBtn = document.getElementById("ai-bridge-push-btn");
+     if (oldBtn) oldBtn.remove();
+     const wrap = document.createElement("div");
+     wrap.id = "ai-bridge-wrap";
+     wrap.style = "position:fixed;bottom:16px;right:20px;display:flex;align-items:center;gap:6px;z-index:999999;";
+     const badge = document.createElement("div");
+     badge.id = "ai-bridge-status-badge";
+     badge.textContent = "⚪ Подключаюсь...";
+     badge.style = "background:#333;color:#fff;padding:8px 10px;border-radius:8px;font-family:sans-serif;font-size:12px;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.4);user-select:none;";
+     wrap.appendChild(badge);
+     const btn = document.createElement("button");
+     btn.id = "ai-bridge-push-btn";
+     btn.textContent = "⚡ Отправить в AI Bridge";
+     btn.style = "background:#0e639c;color:#fff;border:none;padding:9px 14px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
+     btn.onclick = () => pushToApp(true, false);
+     wrap.appendChild(btn);
+     document.body.appendChild(wrap);
+     const observer = new MutationObserver((mutations) => {
+         const external = mutations.some(m => {
+             const tgt = m.target && m.target.nodeType === 1 ? m.target : (m.target && m.target.parentElement);
+             return !(tgt && tgt.closest && tgt.closest("#ai-bridge-wrap, .ai-bridge-toast"));
+         });
+         if (!external) return;
+         clearTimeout(idleTimer);
+         idleTimer = setTimeout(() => pushToApp(false, false), 1400);
+     });
+     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
+     setInterval(checkStableTurnAndPoll, 1000);
+     checkStableTurnAndPoll();
+     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.2 активен!");
+ })();"""
+ BROWSER_JS_GUIDE = f"""===========================================================================
+ 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.2)
+ ===========================================================================
+ ✅ САМ JS-СКРИПТ v4.2 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
+ Этот скрипт двусторонне соединяет Google AI Studio с программой через
+ локальный порт http://127.0.0.1:17321:
+ • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
+ • В режиме «Авто-шаги (Autopilot)» САМ забирает промпт шага из программы, вставляет его
+   в поле ввода Google AI Studio и нажимает Run!
+ • Показывает живой индикатор связи «🟢 Bridge v4.2» в правом нижнем углу AI Studio.
```

```diff
@@ Изменение #2 @@
- self.auto_git_tags_var = tk.BooleanVar(value=False)
-         self._project_git_prefs = {}
-         self._suppress_pref_save = False
-         self._project_steps = {}
-         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
-         self._autopilot_running = False
-         self._autopilot_step_idx = None
-         self._autopilot_phase = "idle"
-         self._autopilot_need_rounds = 0
-         self._autopilot_pending_commit = None
-         self._autopilot_prompt_lock = threading.Lock()
-         self._autopilot_pending_prompt = None
-         self._autopilot_verify_timer_id = None
-         self._autopilot_stop_by_verify = False
-         self._autopilot_run_ok_scheduled = False
-         self._browser_last_ping = 0.0
-         self._project_git_prefs = {}
-         self._suppress_pref_save = False
-         self._project_steps = {}
-         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
-         self._autopilot_running = False
-         self._autopilot_step_idx = None
-         self._autopilot_phase = "idle"
-         self._autopilot_need_rounds = 0
-         self._autopilot_pending_commit = None
-         self._autopilot_prompt_lock = threading.Lock()
-         self._autopilot_pending_prompt = None
-         self._autopilot_verify_timer_id = None
-         self._autopilot_stop_by_verify = False
-         self._autopilot_run_ok_scheduled = False
-         self._browser_last_ping = 0.0
+ self.auto_git_tags_var = tk.BooleanVar(value=False)
+         self._project_git_prefs = {}
+         self._suppress_pref_save = False
+         self._project_steps = {}
+         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
+         self._autopilot_running = False
+         self._autopilot_step_idx = None
+         self._autopilot_phase = "idle"
+         self._autopilot_need_rounds = 0
+         self._autopilot_pending_commit = None
+         self._autopilot_prompt_lock = threading.Lock()
+         self._autopilot_pending_prompt = None
+         self._autopilot_verify_timer_id = None
+         self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._browser_last_ping = 0.0
```

---

## ⚡ Изменения от 2026-12-19 16:12:52
**Коммит:** Шаг 2: Удалить тестовую переменную _autopilot_test_var
> Удалена тестовая переменная self._autopilot_test_var из AIBridgeApp.__init__.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._browser_last_ping = 0.0
-         self._autopilot_test_var = "ok"
-         self.search_var = tk.StringVar()
+ self._browser_last_ping = 0.0
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-19 16:11:53
**Коммит:** Шаг 1: Добавить тестовую переменную _autopilot_test_var
> Добавлена тестовая переменная self._autopilot_test_var = "ok" в AIBridgeApp.__init__ для проверки Автопилота.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._browser_last_ping = 0.0
-         self.search_var = tk.StringVar()
+ self._browser_last_ping = 0.0
+         self._autopilot_test_var = "ok"
+         self.search_var = tk.StringVar()
```

---

## ⚡ Изменения от 2026-12-19 16:10:32
**Коммит:** Исправление двустороннего моста Tampermonkey v4.1 и авто-вставки промпта
> Исправлено определение занятости ИИ и селекторы поля ввода/кнопки Run в Google AI Studio, добавлен всегда активный опрос /next_prompt с подтверждением /ack_prompt, бейдж статуса связи в браузере и защита порта 17321 от залипания.
**Файлы (1):** main.py | **Применено:** 3 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- BROWSER_JS_SCRIPT = r"""// ==UserScript==
- // @name         AI Studio -> AutoReplacer Bridge
- // @namespace    http://tampermonkey.net/
- // @version      4.0
- // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
- // @match        https://aistudio.google.com/*
- // @grant        GM_xmlhttpRequest
- // @grant        GM_setClipboard
- // @connect      127.0.0.1
- // @connect      localhost
- // ==/UserScript==
- (function() {
-     'use strict';
-     const BASE_URL = "http://127.0.0.1:17321";
-     let lastSentSig = "";
-     let lastHandledPromptId = "";
-     let idleTimer = null;
-     let injectBusy = false;
-     let awaitingAutopilotReply = false;
-     let promptSentAt = 0;
-     let turnBeforeSend = null;
-     let turnCountBeforeSend = 0;
-     let turnTextBeforeSend = "";
-     const expandedTurns = new WeakSet();
-     function showToast(msg, color = "#0e639c") {
-         let t = document.createElement("div");
-         t.textContent = msg;
-         t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:420px;`;
-         document.body.appendChild(t);
-         setTimeout(() => t.remove(), 3500);
-     }
-     function isModelStillGenerating() {
-         const stopBtn = document.querySelector(
-             'button[aria-label*="Stop" i], button[aria-label*="Cancel" i], button[aria-label*="Остановить" i], ms-run-button .stoppable, ms-run-button button.stop'
-         );
-         return Boolean(stopBtn && stopBtn.offsetParent !== null);
-     }
-     function getModelTurns() {
-         const selectors = [
-             "ms-chat-turn",
-             "[data-turn-role='model']",
-             ".chat-turn-container"
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel)).filter(el => {
-                 const txt = (el.textContent || "").trim();
-                 return txt.length > 5 && !el.querySelector("textarea");
-             });
-             if (els.length > 0) return els;
-         }
-         return [];
-     }
-     function getLatestModelTurn() {
-         const els = getModelTurns();
-         return els.length ? els[els.length - 1] : null;
-     }
-     function isBlockCollapsed(blk) {
-         const pre = blk.querySelector("pre, code");
-         if (!pre) return true;
-         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
-         return false;
-     }
-     function expandCollapsedCodeBlocks(turnEl) {
-         if (!turnEl) return 0;
-         let clicked = 0;
-         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
-         for (const blk of codeBlocks) {
-             if (!isBlockCollapsed(blk)) continue;
-             const btns = Array.from(blk.querySelectorAll("button"));
-             for (const b of btns) {
-                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
-                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (
-                     label.includes("more_vert") || label.includes("download") ||
-                     label.includes("copy") || label.includes("run") ||
-                     label.includes("play") || label.includes("скачат") || label.includes("копир")
-                 ) continue;
-                 if (
-                     label.includes("expand") || label.includes("arrow_down") ||
-                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
-                 ) {
-                     b.click();
-                     clicked++;
-                     break;
-                 }
-             }
-         }
-         return clicked;
-     }
-     function extractTurnPayload(turnEl) {
-         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
-         const chunks = [];
-         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
-         let node;
-         while ((node = walker.nextNode())) {
-             if (node.tagName === "PRE") {
-                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
-             } else if (
-                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
-                 node.children.length <= 3 &&
-                 !node.closest("pre, code") &&
-                 !node.querySelector("pre, code")
-             ) {
-                 const t = (node.innerText || node.textContent || "").trim();
-                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
-                     chunks.push(t);
-                 }
-             }
-         }
-         const combined = chunks.join("\n\n");
-         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
-         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
-         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
-         // 1. SEARCH/REPLACE блоки
-         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
-         if (codeCandidate) {
-             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
-             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
-             if (rMatches.length > 0) {
-                 const lastS = sMatches[sMatches.length - 1].index;
-                 const lastR = rMatches[rMatches.length - 1].index;
-                 if (rMatches.length >= sMatches.length && lastR > lastS) {
-                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
-                 }
-                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
-             }
-             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
-         }
-         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
-         if (!bestText) return { kind: "", text: "", blockCount: 0 };
-         // 2. План шагов (PLAN_STEPS: или >=2 строк STEP N:)
-         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
-         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
-             return { kind: "plan", text: bestText, blockCount: stepLines.length };
-         }
-         // 3. Запрос методов / файлов (NEED_METHODS: / NEED_FILES:)
-         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
-             return { kind: "need_code", text: bestText, blockCount: 1 };
-         }
-         return { kind: "text", text: bestText, blockCount: 0 };
-     }
-     function computePayloadSignature(kind, text) {
-         if (kind === "code") {
-             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
-             const parts = [];
-             let m;
-             while ((m = rx.exec(text)) !== null) {
-                 parts.push(m[1].trim() + ":::" + m[2].trim());
-             }
-             return "code:" + parts.join("|||");
-         }
-         return kind + ":" + text.trim().slice(0, 4000);
-     }
-     function postJson(path, obj, onOk, onErr) {
-         if (typeof GM_xmlhttpRequest !== "function") {
-             if (onErr) onErr();
-             return;
-         }
-         GM_xmlhttpRequest({
-             method: "POST",
-             url: BASE_URL + path,
-             headers: { "Content-Type": "application/json;charset=utf-8" },
-             data: JSON.stringify(obj),
-             timeout: 8000,
-             onload: (resp) => { if (onOk) onOk(resp); },
-             onerror: () => { if (onErr) onErr(); },
-             ontimeout: () => { if (onErr) onErr(); }
-         });
-     }
-     function fallbackClipboard(payload, label) {
-         if (typeof GM_setClipboard === "function") {
-             try {
-                 GM_setClipboard(payload, "text");
-                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
-                 return;
-             } catch (e) {}
-         }
-         if (navigator.clipboard && navigator.clipboard.writeText) {
-             navigator.clipboard.writeText(payload).then(() => {
-                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
-             }).catch(() => {});
-         }
-     }
-     function pushToApp(force = false, alreadyExpanded = false) {
-         if (!force && isModelStillGenerating()) return;
-         const latestTurn = getLatestModelTurn();
-         if (!latestTurn) return;
-         // Если ждём ответ на только что отправленный авто-шаг — убеждаемся, что ответ новый
-         if (!force && awaitingAutopilotReply) {
-             const curCount = getModelTurns().length;
-             const curRaw = (latestTurn.textContent || "").trim();
-             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
-             if (!isNewTurn) {
-                 if (Date.now() - promptSentAt < 60000) return;
-             }
-         }
-         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
-             expandedTurns.add(latestTurn);
-             const openedNow = expandCollapsedCodeBlocks(latestTurn);
-             if (openedNow > 0) {
-                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
-                 setTimeout(() => pushToApp(force, true), 500);
-                 return;
-             }
-         }
-         const res = extractTurnPayload(latestTurn);
-         if (!res.kind || res.kind === "incomplete_code") {
-             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
-             return;
-         }
-         // Обычный текст отправляем ТОЛЬКО если Автопилот ждёт ответ на текущий шаг
-         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
-         const sig = computePayloadSignature(res.kind, res.text);
-         if (!sig) return;
-         if (!force && sig === lastSentSig) return;
-         lastSentSig = sig;
-         awaitingAutopilotReply = false;
-         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
-         const labels = {
-             code: `код (${res.blockCount} блок.)`,
-             plan: `план шагов (${res.blockCount} шт.)`,
-             need_code: "запрос методов/файлов",
-             text: "текстовый ответ"
-         };
-         postJson(
-             "/ai_event",
-             { kind: res.kind, text: payloadText, sig: sig, manual: force },
-             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
-             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
-         );
-     }
-     function findPromptInput() {
-         const selectors = [
-             'ms-prompt-input-wrapper textarea',
-             'ms-autosize-textarea textarea',
-             'footer textarea',
-             'textarea[aria-label*="prompt" i]',
-             'textarea[aria-label*="Type" i]',
-             'textarea[aria-label*="Введите" i]',
-             'textarea[placeholder]',
-             'ms-prompt-input-wrapper [contenteditable="true"]',
-             'div[contenteditable="true"][role="textbox"]'
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (const el of els) {
-                 if (el.offsetParent !== null && !el.disabled && !el.readOnly) {
-                     const r = el.getBoundingClientRect();
-                     if (r.width > 100 && r.height > 15) return el;
-                 }
-             }
-         }
-         return null;
-     }
-     function setPromptText(el, text) {
-         el.focus();
-         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
-             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
-             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
-             if (setter) setter.call(el, text);
-             else el.value = text;
-             el.dispatchEvent(new Event("input", { bubbles: true }));
-             el.dispatchEvent(new Event("change", { bubbles: true }));
-         } else {
-             el.textContent = text;
-             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
-         }
-     }
-     function findRunButton() {
-         const selectors = [
-             'ms-run-button button[type="submit"]',
-             'ms-run-button button:not([disabled])',
-             'button[aria-label="Run" i]',
-             'button[aria-label*="Run" i]',
-             'button[aria-label*="Send" i]',
-             'button[aria-label*="Отправ" i]',
-             'button[aria-label*="Выполн" i]',
-             'button.run-button'
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (const b of els) {
-                 if (b.offsetParent === null || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
-                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов")) continue;
-                 return b;
-             }
-         }
-         return null;
-     }
-     function injectAndSendPrompt(promptText, expectReply) {
-         const inputEl = findPromptInput();
-         if (!inputEl) {
-             injectBusy = false;
-             showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
-             postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio" });
-             return;
-         }
-         turnBeforeSend = getLatestModelTurn();
-         turnCountBeforeSend = getModelTurns().length;
-         turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
-         setPromptText(inputEl, promptText);
-         function tryClick(attempt) {
-             const runBtn = findRunButton();
-             if (runBtn) {
-                 runBtn.click();
-                 awaitingAutopilotReply = Boolean(expectReply);
-                 promptSentAt = Date.now();
-                 injectBusy = false;
-                 showToast("🤖 Автопилот: промпт отправлен в AI Studio!", "#1f6f54");
-                 return;
-             }
-             if (attempt < 3) {
-                 setTimeout(() => tryClick(attempt + 1), 350);
-                 return;
-             }
-             // Запасной способ: Ctrl+Enter в поле ввода
-             inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
-             awaitingAutopilotReply = Boolean(expectReply);
-             promptSentAt = Date.now();
-             injectBusy = false;
-             showToast("🤖 Автопилот: отправлено (Ctrl+Enter)!", "#1f6f54");
-         }
-         setTimeout(() => tryClick(1), 300);
-     }
-     function pollNextPrompt() {
-         if (injectBusy || isModelStillGenerating() || typeof GM_xmlhttpRequest !== "function") return;
-         GM_xmlhttpRequest({
-             method: "GET",
-             url: BASE_URL + "/next_prompt",
-             timeout: 3000,
-             onload: (resp) => {
-                 if (resp.status !== 200 || !resp.responseText) return;
-                 try {
-                     const data = JSON.parse(resp.responseText);
-                     if (data && data.id && data.text && data.id !== lastHandledPromptId) {
-                         lastHandledPromptId = data.id;
-                         injectBusy = true;
-                         injectAndSendPrompt(data.text, data.expect_reply !== false);
-                     }
-                 } catch (e) {}
-             }
-         });
-     }
-     setTimeout(() => {
-         const t = getLatestModelTurn();
-         if (t) {
-             expandedTurns.add(t);
-             const initRes = extractTurnPayload(t);
-             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
-         }
-     }, 1500);
-     const oldBtn = document.getElementById("ai-bridge-push-btn");
-     if (oldBtn) oldBtn.remove();
-     const btn = document.createElement("button");
-     btn.id = "ai-bridge-push-btn";
-     btn.textContent = "⚡ Отправить в AI Bridge";
-     btn.style = "position:fixed;bottom:18px;right:20px;background:#0e639c;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
-     btn.onclick = () => pushToApp(true, false);
-     document.body.appendChild(btn);
-     const observer = new MutationObserver(() => {
-         clearTimeout(idleTimer);
-         idleTimer = setTimeout(() => pushToApp(false, false), 1800);
-     });
-     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
-     setInterval(pollNextPrompt, 1200);
-     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.0 активен!");
- })();"""
- BROWSER_JS_GUIDE = f"""===========================================================================
- 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.0)
- ===========================================================================
- ✅ САМ JS-СКРИПТ v4.0 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
- Этот скрипт двусторонне соединяет Google AI Studio с программой через
- локальный порт http://127.0.0.1:17321:
- • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
- • В режиме «Авто-шаги (Autopilot)» САМ вставляет промпт шага и запрошенные классы/методы
-   в поле ввода Google AI Studio и нажимает Run!
- Также в правом нижнем углу сайта AI Studio появится синяя кнопка:
- [⚡ Отправить в AI Bridge] — на случай, если захотите отправить ответ вручную.
+ BROWSER_JS_SCRIPT = r"""// ==UserScript==
+ // @name         AI Studio -> AutoReplacer Bridge
+ // @namespace    http://tampermonkey.net/
+ // @version      4.1
+ // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
+ // @match        https://aistudio.google.com/*
+ // @grant        GM_xmlhttpRequest
+ // @grant        GM_setClipboard
+ // @connect      127.0.0.1
+ // @connect      localhost
+ // ==/UserScript==
+ (function() {
+     'use strict';
+     const BASE_URL = "http://127.0.0.1:17321";
+     let lastSentSig = "";
+     let lastHandledPromptId = "";
+     let idleTimer = null;
+     let injectBusy = false;
+     let awaitingAutopilotReply = false;
+     let promptSentAt = 0;
+     let turnBeforeSend = null;
+     let turnCountBeforeSend = 0;
+     let turnTextBeforeSend = "";
+     let bridgeOnline = false;
+     const expandedTurns = new WeakSet();
+     function showToast(msg, color = "#0e639c") {
+         let t = document.createElement("div");
+         t.textContent = msg;
+         t.style = `position:fixed;bottom:70px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:440px;`;
+         document.body.appendChild(t);
+         setTimeout(() => t.remove(), 3500);
+     }
+     function updateBadge(online, extraText = "") {
+         bridgeOnline = online;
+         const badge = document.getElementById("ai-bridge-status-badge");
+         if (!badge) return;
+         if (extraText) {
+             badge.textContent = extraText;
+             badge.style.background = "#1f6f54";
+         } else if (online) {
+             badge.textContent = "🟢 Bridge v4.1";
+             badge.style.background = "#184d2c";
+         } else {
+             badge.textContent = "🔴 Bridge offline";
+             badge.style.background = "#6e2222";
+         }
+     }
+     function isModelStillGenerating() {
+         const runBtns = Array.from(document.querySelectorAll('ms-run-button button, run-button button, button.run-button'));
+         for (const b of runBtns) {
+             if (b.offsetParent === null || b.closest("ms-chat-turn")) continue;
+             const txt = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).trim().toLowerCase();
+             if (txt.includes("stop") || txt.includes("останов") || b.classList.contains("stop")) {
+                 return true;
+             }
+         }
+         const stopBtns = Array.from(document.querySelectorAll('button[aria-label*="Stop" i], button[aria-label*="Остановить" i]'));
+         for (const b of stopBtns) {
+             if (b.offsetParent !== null) return true;
+         }
+         return false;
+     }
+     function getModelTurns() {
+         const selectors = [
+             "ms-chat-turn",
+             "[data-turn-role='model']",
+             ".chat-turn-container"
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel)).filter(el => {
+                 const txt = (el.textContent || "").trim();
+                 return txt.length > 5 && !el.querySelector("textarea");
+             });
+             if (els.length > 0) return els;
+         }
+         return [];
+     }
+     function getLatestModelTurn() {
+         const els = getModelTurns();
+         return els.length ? els[els.length - 1] : null;
+     }
+     function isBlockCollapsed(blk) {
+         const pre = blk.querySelector("pre, code");
+         if (!pre) return true;
+         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
+         return false;
+     }
+     function expandCollapsedCodeBlocks(turnEl) {
+         if (!turnEl) return 0;
+         let clicked = 0;
+         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
+         for (const blk of codeBlocks) {
+             if (!isBlockCollapsed(blk)) continue;
+             const btns = Array.from(blk.querySelectorAll("button"));
+             for (const b of btns) {
+                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
+                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (
+                     label.includes("more_vert") || label.includes("download") ||
+                     label.includes("copy") || label.includes("run") ||
+                     label.includes("play") || label.includes("скачат") || label.includes("копир")
+                 ) continue;
+                 if (
+                     label.includes("expand") || label.includes("arrow_down") ||
+                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
+                 ) {
+                     b.click();
+                     clicked++;
+                     break;
+                 }
+             }
+         }
+         return clicked;
+     }
+     function extractTurnPayload(turnEl) {
+         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
+         const chunks = [];
+         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
+         let node;
+         while ((node = walker.nextNode())) {
+             if (node.tagName === "PRE") {
+                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
+             } else if (
+                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
+                 node.children.length <= 3 &&
+                 !node.closest("pre, code") &&
+                 !node.querySelector("pre, code")
+             ) {
+                 const t = (node.innerText || node.textContent || "").trim();
+                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
+                     chunks.push(t);
+                 }
+             }
+         }
+         const combined = chunks.join("\n\n");
+         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
+         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
+         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
+         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
+         if (codeCandidate) {
+             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
+             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
+             if (rMatches.length > 0) {
+                 const lastS = sMatches[sMatches.length - 1].index;
+                 const lastR = rMatches[rMatches.length - 1].index;
+                 if (rMatches.length >= sMatches.length && lastR > lastS) {
+                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
+                 }
+                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
+             }
+             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
+         }
+         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
+         if (!bestText) return { kind: "", text: "", blockCount: 0 };
+         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
+         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
+             return { kind: "plan", text: bestText, blockCount: stepLines.length };
+         }
+         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
+             return { kind: "need_code", text: bestText, blockCount: 1 };
+         }
+         return { kind: "text", text: bestText, blockCount: 0 };
+     }
+     function computePayloadSignature(kind, text) {
+         if (kind === "code") {
+             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
+             const parts = [];
+             let m;
+             while ((m = rx.exec(text)) !== null) {
+                 parts.push(m[1].trim() + ":::" + m[2].trim());
+             }
+             return "code:" + parts.join("|||");
+         }
+         return kind + ":" + text.trim().slice(0, 4000);
+     }
+     function httpGetJson(path, onOk, onErr) {
+         const url = BASE_URL + path;
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "GET",
+                 url: url,
+                 timeout: 3000,
+                 onload: (resp) => {
+                     if (resp.status === 200 && resp.responseText) {
+                         try { onOk(JSON.parse(resp.responseText)); return; } catch (e) {}
+                     }
+                     if (onErr) onErr();
+                 },
+                 onerror: () => { if (onErr) onErr(); },
+                 ontimeout: () => { if (onErr) onErr(); }
+             });
+         } else {
+             fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(onOk).catch(() => { if (onErr) onErr(); });
+         }
+     }
+     function postJson(path, obj, onOk, onErr) {
+         const url = BASE_URL + path;
+         const body = JSON.stringify(obj);
+         if (typeof GM_xmlhttpRequest === "function") {
+             GM_xmlhttpRequest({
+                 method: "POST",
+                 url: url,
+                 headers: { "Content-Type": "application/json;charset=utf-8" },
+                 data: body,
+                 timeout: 8000,
+                 onload: (resp) => { if (onOk) onOk(resp); },
+                 onerror: () => { if (onErr) onErr(); },
+                 ontimeout: () => { if (onErr) onErr(); }
+             });
+         } else {
+             fetch(url, {
+                 method: "POST",
+                 headers: { "Content-Type": "application/json;charset=utf-8" },
+                 body: body
+             }).then(r => r.ok ? (onOk && onOk(r)) : (onErr && onErr())).catch(() => { if (onErr) onErr(); });
+         }
+     }
+     function fallbackClipboard(payload, label) {
+         if (typeof GM_setClipboard === "function") {
+             try {
+                 GM_setClipboard(payload, "text");
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+                 return;
+             } catch (e) {}
+         }
+         if (navigator.clipboard && navigator.clipboard.writeText) {
+             navigator.clipboard.writeText(payload).then(() => {
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+             }).catch(() => {});
+         }
+     }
+     function pushToApp(force = false, alreadyExpanded = false) {
+         if (!force && isModelStillGenerating()) return;
+         const latestTurn = getLatestModelTurn();
+         if (!latestTurn) return;
+         if (!force && awaitingAutopilotReply) {
+             const curCount = getModelTurns().length;
+             const curRaw = (latestTurn.textContent || "").trim();
+             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
+             if (!isNewTurn && (Date.now() - promptSentAt < 60000)) return;
+         }
+         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
+             expandedTurns.add(latestTurn);
+             const openedNow = expandCollapsedCodeBlocks(latestTurn);
+             if (openedNow > 0) {
+                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
+                 setTimeout(() => pushToApp(force, true), 500);
+                 return;
+             }
+         }
+         const res = extractTurnPayload(latestTurn);
+         if (!res.kind || res.kind === "incomplete_code") {
+             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
+             return;
+         }
+         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
+         const sig = computePayloadSignature(res.kind, res.text);
+         if (!sig) return;
+         if (!force && sig === lastSentSig) return;
+         lastSentSig = sig;
+         awaitingAutopilotReply = false;
+         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
+         const labels = {
+             code: `код (${res.blockCount} блок.)`,
+             plan: `план шагов (${res.blockCount} шт.)`,
+             need_code: "запрос методов/файлов",
+             text: "текстовый ответ"
+         };
+         postJson(
+             "/ai_event",
+             { kind: res.kind, text: payloadText, sig: sig, manual: force },
+             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
+             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
+         );
+     }
+     function findPromptInput() {
+         const selectors = [
+             'ms-prompt-input-wrapper textarea',
+             'ms-autosize-textarea textarea',
+             'ms-chunk-editor footer textarea',
+             'footer textarea',
+             'textarea[aria-label*="Type something" i]',
+             'textarea[aria-label*="prompt" i]',
+             'textarea[aria-label*="Введите" i]',
+             'textarea[placeholder]',
+             'ms-prompt-input-wrapper [contenteditable="true"]',
+             'div[contenteditable="true"][role="textbox"]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const el of els) {
+                 if (el.offsetParent === null || el.disabled || el.readOnly) continue;
+                 const aria = (el.getAttribute("aria-label") || "").toLowerCase();
+                 if (aria.includes("system instruction") || aria.includes("системн")) continue;
+                 if (el.closest("ms-system-instructions")) continue;
+                 const r = el.getBoundingClientRect();
+                 if (r.width > 100 && r.height > 15) return el;
+             }
+         }
+         return null;
+     }
+     function setPromptText(el, text) {
+         el.focus();
+         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
+             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
+             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
+             if (setter) setter.call(el, text);
+             else el.value = text;
+             try {
+                 el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: "" }));
+             } catch (e) {
+                 el.dispatchEvent(new Event("input", { bubbles: true }));
+             }
+             el.dispatchEvent(new Event("change", { bubbles: true }));
+             el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
+         } else {
+             el.textContent = text;
+             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
+         }
+     }
+     function findRunButton() {
+         const selectors = [
+             'ms-run-button button[type="submit"]',
+             'ms-run-button button',
+             'run-button button',
+             'button.run-button',
+             'button[aria-label="Run" i]',
+             'button[aria-label*="Run" i]',
+             'button[aria-label*="Send" i]',
+             'button[aria-label*="Отправ" i]',
+             'button[aria-label*="Выполн" i]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const b of els) {
+                 if (b.offsetParent === null || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
+                 if (b.closest("ms-chat-turn")) continue;
+                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов") || lbl.includes("rerun")) continue;
+                 return b;
+             }
+         }
+         return null;
+     }
+     function injectAndSendPrompt(promptId, promptText, expectReply) {
+         const inputEl = findPromptInput();
+         if (!inputEl) {
+             injectBusy = false;
+             updateBadge(bridgeOnline);
+             showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
+             postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio (откройте чат)." });
+             return;
+         }
+         updateBadge(true, "🤖 Вставляю шаг...");
+         turnBeforeSend = getLatestModelTurn();
+         turnCountBeforeSend = getModelTurns().length;
+         turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
+         setPromptText(inputEl, promptText);
+         function markDispatched(msg) {
+             awaitingAutopilotReply = Boolean(expectReply);
+             promptSentAt = Date.now();
+             injectBusy = false;
+             updateBadge(true);
+             postJson("/ack_prompt", { id: promptId });
+             showToast(msg, "#1f6f54");
+         }
+         function tryClick(attempt) {
+             const runBtn = findRunButton();
+             if (runBtn) {
+                 runBtn.click();
+                 markDispatched("🤖 Автопилот: промпт вставлен и отправлен в AI Studio!");
+                 return;
+             }
+             if (attempt < 5) {
+                 setTimeout(() => tryClick(attempt + 1), 350);
+                 return;
+             }
+             inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
+             markDispatched("🤖 Автопилот: промпт отправлен (Ctrl+Enter)!");
+         }
+         setTimeout(() => tryClick(1), 350);
+     }
+     function pollNextPrompt() {
+         const busy = (injectBusy || isModelStillGenerating()) ? 1 : 0;
+         httpGetJson(
+             `/next_prompt?busy=${busy}`,
+             (data) => {
+                 updateBadge(true);
+                 if (!busy && data && data.id && data.text && data.id !== lastHandledPromptId) {
+                     lastHandledPromptId = data.id;
+                     injectBusy = true;
+                     injectAndSendPrompt(data.id, data.text, data.expect_reply !== false);
+                 }
+             },
+             () => updateBadge(false)
+         );
+     }
+     setTimeout(() => {
+         const t = getLatestModelTurn();
+         if (t) {
+             expandedTurns.add(t);
+             const initRes = extractTurnPayload(t);
+             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
+         }
+     }, 1500);
+     const oldWrap = document.getElementById("ai-bridge-wrap");
+     if (oldWrap) oldWrap.remove();
+     const oldBtn = document.getElementById("ai-bridge-push-btn");
+     if (oldBtn) oldBtn.remove();
+     const wrap = document.createElement("div");
+     wrap.id = "ai-bridge-wrap";
+     wrap.style = "position:fixed;bottom:16px;right:20px;display:flex;align-items:center;gap:6px;z-index:999999;";
+     const badge = document.createElement("div");
+     badge.id = "ai-bridge-status-badge";
+     badge.textContent = "⚪ Подключаюсь...";
+     badge.style = "background:#333;color:#fff;padding:8px 10px;border-radius:8px;font-family:sans-serif;font-size:12px;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.4);user-select:none;";
+     wrap.appendChild(badge);
+     const btn = document.createElement("button");
+     btn.id = "ai-bridge-push-btn";
+     btn.textContent = "⚡ Отправить в AI Bridge";
+     btn.style = "background:#0e639c;color:#fff;border:none;padding:9px 14px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
+     btn.onclick = () => pushToApp(true, false);
+     wrap.appendChild(btn);
+     document.body.appendChild(wrap);
+     const observer = new MutationObserver(() => {
+         clearTimeout(idleTimer);
+         idleTimer = setTimeout(() => pushToApp(false, false), 1800);
+     });
+     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
+     setInterval(pollNextPrompt, 1200);
+     pollNextPrompt();
+     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.1 активен!");
+ })();"""
+ BROWSER_JS_GUIDE = f"""===========================================================================
+ 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.1)
+ ===========================================================================
+ ✅ САМ JS-СКРИПТ v4.1 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
+ Этот скрипт двусторонне соединяет Google AI Studio с программой через
+ локальный порт http://127.0.0.1:17321:
+ • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
+ • В режиме «Авто-шаги (Autopilot)» САМ забирает промпт шага из программы, вставляет его
+   в поле ввода Google AI Studio и нажимает Run!
+ • Показывает живой индикатор связи «🟢 Bridge v4.1» в правом нижнем углу AI Studio.
```

```diff
@@ Изменение #2 @@
- def _start_browser_bridge_server(self):
-         """Двусторонний локальный HTTP-мост (127.0.0.1:17321) для авто-применения и Автопилота."""
-         app_ref = self
-         class BridgeHandler(BaseHTTPRequestHandler):
-             def _send_cors(self, code=200, ctype="application/json; charset=utf-8"):
-                 self.send_response(code)
-                 self.send_header("Access-Control-Allow-Origin", "*")
-                 self.send_header("Access-Control-Allow-Private-Network", "true")
-                 self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
-                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
-                 self.send_header("Content-Type", ctype)
-                 self.end_headers()
-             def do_OPTIONS(self):
-                 self._send_cors(200)
-             def do_GET(self):
-                 if self.path.startswith("/next_prompt"):
-                     app_ref._browser_last_ping = time.time()
-                     payload = {"id": "", "text": "", "expect_reply": True}
-                     with app_ref._autopilot_prompt_lock:
-                         p = app_ref._autopilot_pending_prompt
-                         if p and not p.get("dispatched"):
-                             p["dispatched"] = True
-                             payload = {
-                                 "id": p["id"],
-                                 "text": p["text"],
-                                 "expect_reply": p.get("expect_reply", True),
-                             }
-                     self._send_cors(200)
-                     self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
-                 else:
-                     self._send_cors(404)
-                     self.wfile.write(b'{"error":"not_found"}')
-             def do_POST(self):
-                 length = int(self.headers.get("Content-Length", 0))
-                 body = self.rfile.read(length).decode("utf-8", errors="replace")
-                 app_ref._browser_last_ping = time.time()
-                 if self.path == "/apply":
-                     self._send_cors(200)
-                     self.wfile.write(b'{"status":"ok"}')
-                     if body.strip():
-                         app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
-                 elif self.path == "/ai_event":
-                     self._send_cors(200)
-                     self.wfile.write(b'{"status":"ok"}')
-                     try:
-                         data = json.loads(body) if body.strip() else {}
-                     except Exception:
-                         data = {"kind": "code", "text": body}
-                     app_ref.after(10, lambda d=data: app_ref._handle_browser_ai_event(d))
-                 elif self.path == "/browser_error":
-                     self._send_cors(200)
-                     self.wfile.write(b'{"status":"ok"}')
-                     try:
-                         data = json.loads(body) if body.strip() else {}
-                         err_msg = data.get("error", "Неизвестная ошибка браузерного скрипта")
-                     except Exception:
-                         err_msg = body.strip() or "Ошибка браузерного скрипта"
-                     app_ref.after(10, lambda m=err_msg: app_ref._handle_browser_bridge_error(m))
-                 else:
-                     self._send_cors(404)
-                     self.wfile.write(b'{"error":"not_found"}')
-             def log_message(self, format, *args):
-                 pass
-         def run_srv():
-             try:
-                 srv = ThreadingHTTPServer(("127.0.0.1", 17321), BridgeHandler)
-                 srv.serve_forever()
-             except Exception:
-                 pass
-         threading.Thread(target=run_srv, daemon=True).start()
+ def _start_browser_bridge_server(self):
+         """Двусторонний локальный HTTP-мост (127.0.0.1:17321) для авто-применения и Автопилота."""
+         app_ref = self
+         class ReusableThreadingHTTPServer(ThreadingHTTPServer):
+             allow_reuse_address = True
+         class BridgeHandler(BaseHTTPRequestHandler):
+             def _send_cors(self, code=200, ctype="application/json; charset=utf-8"):
+                 self.send_response(code)
+                 self.send_header("Access-Control-Allow-Origin", "*")
+                 self.send_header("Access-Control-Allow-Private-Network", "true")
+                 self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
+                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
+                 self.send_header("Cache-Control", "no-store")
+                 self.send_header("Content-Type", ctype)
+                 self.end_headers()
+             def do_OPTIONS(self):
+                 self._send_cors(200)
+             def do_GET(self):
+                 if self.path.startswith("/next_prompt"):
+                     app_ref._browser_last_ping = time.time()
+                     is_busy = "busy=1" in self.path
+                     payload = {"id": "", "text": "", "expect_reply": True}
+                     if not is_busy:
+                         now_ts = time.time()
+                         with app_ref._autopilot_prompt_lock:
+                             p = app_ref._autopilot_pending_prompt
+                             if p and (not p.get("dispatched") or (now_ts - p.get("dispatched_at", 0.0) > 10.0)):
+                                 p["dispatched"] = True
+                                 p["dispatched_at"] = now_ts
+                                 payload = {
+                                     "id": p["id"],
+                                     "text": p["text"],
+                                     "expect_reply": p.get("expect_reply", True),
+                                 }
+                     self._send_cors(200)
+                     self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
+                 else:
+                     self._send_cors(404)
+                     self.wfile.write(b'{"error":"not_found"}')
+             def do_POST(self):
+                 length = int(self.headers.get("Content-Length", 0))
+                 body = self.rfile.read(length).decode("utf-8", errors="replace")
+                 app_ref._browser_last_ping = time.time()
+                 if self.path == "/apply":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     if body.strip():
+                         app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
+                 elif self.path == "/ack_prompt":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     try:
+                         data = json.loads(body) if body.strip() else {}
+                         ack_id = data.get("id", "")
+                     except Exception:
+                         ack_id = ""
+                     cleared = False
+                     with app_ref._autopilot_prompt_lock:
+                         p = app_ref._autopilot_pending_prompt
+                         if p and (not ack_id or p.get("id") == ack_id):
+                             app_ref._autopilot_pending_prompt = None
+                             cleared = True
+                     if cleared:
+                         app_ref.after(10, lambda: app_ref.log_write("🚀 [АВТОПИЛОТ] Скрипт Tampermonkey вставил промпт в Google AI Studio и нажал Run!\n", "log_ok"))
+                 elif self.path == "/ai_event":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     try:
+                         data = json.loads(body) if body.strip() else {}
+                     except Exception:
+                         data = {"kind": "code", "text": body}
+                     app_ref.after(10, lambda d=data: app_ref._handle_browser_ai_event(d))
+                 elif self.path == "/browser_error":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     try:
+                         data = json.loads(body) if body.strip() else {}
+                         err_msg = data.get("error", "Неизвестная ошибка браузерного скрипта")
+                     except Exception:
+                         err_msg = body.strip() or "Ошибка браузерного скрипта"
+                     app_ref.after(10, lambda m=err_msg: app_ref._handle_browser_bridge_error(m))
+                 else:
+                     self._send_cors(404)
+                     self.wfile.write(b'{"error":"not_found"}')
+             def log_message(self, format, *args):
+                 pass
+         def run_srv():
+             try:
+                 srv = ReusableThreadingHTTPServer(("127.0.0.1", 17321), BridgeHandler)
+                 srv.serve_forever()
+             except Exception as ex:
+                 app_ref.after(800, lambda e=str(ex): app_ref.log_write(
+                     f"❌ [Браузерный мост :17321] Не удалось запустить сервер ({e}). Закройте второе окно AI Bridge и перезапустите программу!\n",
+                     "log_err",
+                 ))
+         threading.Thread(target=run_srv, daemon=True).start()
```

```diff
@@ Изменение #3 @@
- def _autopilot_enqueue_prompt(self, prompt_text: str, expect_reply: bool = True):
-         with self._autopilot_prompt_lock:
-             self._autopilot_pending_prompt = {
-                 "id": f"ap_{int(time.time() * 1000)}_{id(prompt_text) & 0xffff}",
-                 "text": prompt_text,
-                 "dispatched": False,
-                 "expect_reply": expect_reply,
-             }
+ def _autopilot_enqueue_prompt(self, prompt_text: str, expect_reply: bool = True):
+         with self._autopilot_prompt_lock:
+             self._autopilot_pending_prompt = {
+                 "id": f"ap_{int(time.time() * 1000)}_{id(prompt_text) & 0xffff}",
+                 "text": prompt_text,
+                 "dispatched": False,
+                 "dispatched_at": 0.0,
+                 "expect_reply": expect_reply,
+             }
```

---

## ⚡ Изменения от 2026-12-19 16:03:42
**Коммит:** Персональные Git-настройки проектов и Автопилот по шагам (v4.0)
> Сделаны отдельные настройки Авто-Push/Pull/Tags для каждого проекта, добавлена левая панель Авто-шагов (зелёный/жёлтый/красный, сохранение, авто-сборка и авто-запуск с остановкой), двусторонний браузерный мост v4.0 и формат PLAN_STEPS в шпаргалках ИИ.
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.auto_git_push_var = tk.BooleanVar(value=False)
-         self.auto_git_pull_var = tk.BooleanVar(value=True)
-         self.auto_git_tags_var = tk.BooleanVar(value=False)
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.auto_git_push_var = tk.BooleanVar(value=False)
+         self.auto_git_pull_var = tk.BooleanVar(value=True)
+         self.auto_git_tags_var = tk.BooleanVar(value=False)
+         self._project_git_prefs = {}
+         self._suppress_pref_save = False
+         self._project_steps = {}
+         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
+         self._autopilot_running = False
+         self._autopilot_step_idx = None
+         self._autopilot_phase = "idle"
+         self._autopilot_need_rounds = 0
+         self._autopilot_pending_commit = None
+         self._autopilot_prompt_lock = threading.Lock()
+         self._autopilot_pending_prompt = None
+         self._autopilot_verify_timer_id = None
+         self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._browser_last_ping = 0.0
```

---

## ⚡ Изменения от 2026-12-19 15:45:21
**Коммит:** Персональные Git-настройки проектов и Автопилот по шагам (v4.0)
> Сделаны отдельные настройки Авто-Push/Pull/Tags для каждого проекта, добавлена левая панель Авто-шагов (зелёный/жёлтый/красный, сохранение, авто-сборка и авто-запуск с остановкой), двусторонний браузерный мост v4.0 и формат PLAN_STEPS в шпаргалках ИИ.
**Файлы (1):** main.py | **Применено:** 15 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- import json
- import sys
- from datetime import datetime
- import base64
- import threading
- import subprocess
- import webbrowser
- import urllib.request
- import urllib.error
- from http.server import BaseHTTPRequestHandler, HTTPServer
+ import json
+ import sys
+ import time
+ from datetime import datetime
+ import base64
+ import threading
+ import subprocess
+ import webbrowser
+ import urllib.request
+ import urllib.error
+ from http.server import BaseHTTPRequestHandler, HTTPServer
+ try:
+     from http.server import ThreadingHTTPServer
+ except ImportError:
+     ThreadingHTTPServer = HTTPServer
```

```diff
@@ Изменение #2 @@
- BROWSER_JS_SCRIPT = r"""// ==UserScript==
- // @name         AI Studio -> AutoReplacer Bridge
- // @namespace    http://tampermonkey.net/
- // @version      3.5
- // @description  Авто-мост из Google AI Studio в AI Studio Bridge (COMMIT_TITLE/DESC без дублей!)
- // @match        https://aistudio.google.com/*
- // @grant        GM_xmlhttpRequest
- // @grant        GM_setClipboard
- // @connect      127.0.0.1
- // @connect      localhost
- // ==/UserScript==
- (function() {
-     'use strict';
-     let lastSentSig = "";
-     let idleTimer = null;
-     const expandedTurns = new WeakSet();
-     function showToast(msg, color = "#0e639c") {
-         let t = document.createElement("div");
-         t.textContent = msg;
-         t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);`;
-         document.body.appendChild(t);
-         setTimeout(() => t.remove(), 3500);
-     }
-     function isModelStillGenerating() {
-         const stopBtn = document.querySelector(
-             'button[aria-label*="Stop" i], button[aria-label*="Cancel" i], button[aria-label*="Остановить" i], ms-run-button .stoppable, ms-run-button button.stop'
-         );
-         return Boolean(stopBtn && stopBtn.offsetParent !== null);
-     }
-     function getLatestModelTurn() {
-         const selectors = [
-             "ms-chat-turn",
-             "[data-turn-role='model']",
-             ".chat-turn-container"
-         ];
-         for (const sel of selectors) {
-             const els = Array.from(document.querySelectorAll(sel));
-             for (let i = els.length - 1; i >= 0; i--) {
-                 const txt = (els[i].textContent || "").trim();
-                 if (txt.length > 5 && !els[i].querySelector("textarea")) {
-                     return els[i];
-                 }
-             }
-         }
-         return null;
-     }
-     function isBlockCollapsed(blk) {
-         const pre = blk.querySelector("pre, code");
-         if (!pre) return true;
-         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
-         return false;
-     }
-     function expandCollapsedCodeBlocks(turnEl) {
-         if (!turnEl) return 0;
-         let clicked = 0;
-         // Ищем СТРОГО теги ms-code-block, не трогая кнопки меню чата (⋮)
-         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
-         for (const blk of codeBlocks) {
-             if (!isBlockCollapsed(blk)) continue;
-             const btns = Array.from(blk.querySelectorAll("button"));
-             for (const b of btns) {
-                 // Никогда не нажимаем кнопки с выпадающим меню (⋮)
-                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
-                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
-                 if (
-                     label.includes("more_vert") ||
-                     label.includes("download") ||
-                     label.includes("copy") ||
-                     label.includes("run") ||
-                     label.includes("play") ||
-                     label.includes("скачат") ||
-                     label.includes("копир")
-                 ) continue;
-                 if (
-                     label.includes("expand") ||
-                     label.includes("arrow_down") ||
-                     label.includes("expand_more") ||
-                     label.includes("chevron") ||
-                     label.includes("разверн")
-                 ) {
-                     b.click();
-                     clicked++;
-                     break;
-                 }
-             }
-         }
-         return clicked;
-     }
-     function extractTextSmart(turnEl) {
-         if (!turnEl) return "";
-         const chunks = [];
-         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
-         let node;
-         while ((node = walker.nextNode())) {
-             if (node.tagName === "PRE") {
-                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
-             } else if (
-                 /^(P|H1|H2|H3|H4|DIV|SPAN)$/.test(node.tagName) &&
-                 node.children.length <= 3 &&
-                 !node.closest("pre, code") &&
-                 !node.querySelector("pre, code")
-             ) {
-                 const t = (node.innerText || node.textContent || "").trim();
-                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT)\s*:/i.test(t) && t.length < 500) chunks.push(t);
-             }
-         }
-         const combined = chunks.join("\n\n");
-         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
-         if (sLineTest.test(combined)) return combined;
-         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
-         if (sLineTest.test(visText)) return visText;
-         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
-         return sLineTest.test(rawText) ? rawText : "";
-     }
-     function computeBlocksSignature(text) {
-         const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
-         const parts = [];
-         let m;
-         while ((m = rx.exec(text)) !== null) {
-             parts.push(m[1].trim() + ":::" + m[2].trim());
-         }
-         return parts.join("|||");
-     }
-     function fallbackClipboard(payload, blockCount) {
-         if (typeof GM_setClipboard === "function") {
-             try {
-                 GM_setClipboard(payload, "text");
-                 showToast(`⚡ Отправлено через буфер (${blockCount} блок.)!`, "#2ea043");
-                 return;
-             } catch (e) {}
-         }
-         if (navigator.clipboard && navigator.clipboard.writeText) {
-             navigator.clipboard.writeText(payload).then(() => {
-                 showToast(`⚡ Отправлено через буфер (${blockCount} блок.)!`, "#2ea043");
-             }).catch(() => {});
-         }
-     }
-     function pushToApp(force = false, alreadyExpanded = false) {
-         if (!force && isModelStillGenerating()) return;
-         const latestTurn = getLatestModelTurn();
-         if (!latestTurn) return;
-         // Раскрываем свернутые ms-code-block ТОЛЬКО 1 раз для каждого ответа (или по кнопке force)
-         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
-             expandedTurns.add(latestTurn);
-             const openedNow = expandCollapsedCodeBlocks(latestTurn);
-             if (openedNow > 0) {
-                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
-                 setTimeout(() => pushToApp(force, true), 500);
-                 return;
-             }
-         }
-         let fullText = extractTextSmart(latestTurn);
-         if (!fullText) {
-             if (force) showToast("⚠️ В последнем ответе не найдено блоков SEARCH/REPLACE", "#a86e20");
-             return;
-         }
-         const sMatches = [...fullText.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
-         const rMatches = [...fullText.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
-         if (rMatches.length === 0) {
-             if (force) showToast("⏳ ИИ ещё печатает первый блок...", "#a86e20");
-             return;
-         }
-         const lastS = sMatches[sMatches.length - 1].index;
-         const lastR = rMatches[rMatches.length - 1].index;
-         if (!force && (rMatches.length < sMatches.length || lastR < lastS)) return;
-         const sig = computeBlocksSignature(fullText);
-         if (!sig) return;
-         if (!force && sig === lastSentSig) return;
-         lastSentSig = sig;
-         const payload = force ? (fullText + `\n<!-- push_${Date.now()} -->`) : fullText;
-         if (typeof GM_xmlhttpRequest === "function") {
-             GM_xmlhttpRequest({
-                 method: "POST",
-                 url: "http://127.0.0.1:17321/apply",
-                 headers: { "Content-Type": "text/plain;charset=utf-8" },
-                 data: payload,
-                 timeout: 5000,
-                 onload: () => showToast(`⚡ Отправлено в AI Bridge (${rMatches.length} блок.)!`, "#2ea043"),
-                 onerror: () => fallbackClipboard(payload, rMatches.length),
-                 ontimeout: () => fallbackClipboard(payload, rMatches.length)
-             });
-         } else {
-             fallbackClipboard(payload, rMatches.length);
-         }
-     }
-     setTimeout(() => {
-         const t = getLatestModelTurn();
-         if (t) {
-             expandedTurns.add(t);
-             const initText = extractTextSmart(t);
-             if (initText) lastSentSig = computeBlocksSignature(initText);
-         }
-     }, 1500);
-     const oldBtn = document.getElementById("ai-bridge-push-btn");
-     if (oldBtn) oldBtn.remove();
-     const btn = document.createElement("button");
-     btn.id = "ai-bridge-push-btn";
-     btn.textContent = "⚡ Отправить в AI Bridge";
-     btn.style = "position:fixed;bottom:18px;right:20px;background:#0e639c;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
-     btn.onclick = () => pushToApp(true, false);
-     document.body.appendChild(btn);
-     const observer = new MutationObserver(() => {
-         clearTimeout(idleTimer);
-         idleTimer = setTimeout(() => pushToApp(false, false), 1800);
-     });
-     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
-     showToast("🟢 Авто-мост AI Bridge v3.5 активен!");
- })();"""
- BROWSER_JS_GUIDE = f"""===========================================================================
- 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ АВТО-ОТПРАВКУ ИЗ БРАУЗЕРА В ПРОГРАММУ
- ===========================================================================
- ✅ САМ JS-СКРИПТ УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
- Этот скрипт соединяет вкладку Google AI Studio с вашей программой напрямую
- через локальный порт http://127.0.0.1:17321/apply.
- Как только ИИ допишет ответ с блоками SEARCH/REPLACE — браузер САМ через
- 1 секунду перешлет код в программу, и файлы обновятся вообще без нажатия Copy!
- Также в правом нижнем углу сайта AI Studio появится синяя кнопка:
- [⚡ Отправить в AI Bridge] — на случай, если захотите отправить ответ вручную.
+ BROWSER_JS_SCRIPT = r"""// ==UserScript==
+ // @name         AI Studio -> AutoReplacer Bridge
+ // @namespace    http://tampermonkey.net/
+ // @version      4.0
+ // @description  Двусторонний авто-мост + Автопилот по шагам между Google AI Studio и AI Studio Bridge
+ // @match        https://aistudio.google.com/*
+ // @grant        GM_xmlhttpRequest
+ // @grant        GM_setClipboard
+ // @connect      127.0.0.1
+ // @connect      localhost
+ // ==/UserScript==
+ (function() {
+     'use strict';
+     const BASE_URL = "http://127.0.0.1:17321";
+     let lastSentSig = "";
+     let lastHandledPromptId = "";
+     let idleTimer = null;
+     let injectBusy = false;
+     let awaitingAutopilotReply = false;
+     let promptSentAt = 0;
+     let turnBeforeSend = null;
+     let turnCountBeforeSend = 0;
+     let turnTextBeforeSend = "";
+     const expandedTurns = new WeakSet();
+     function showToast(msg, color = "#0e639c") {
+         let t = document.createElement("div");
+         t.textContent = msg;
+         t.style = `position:fixed;bottom:65px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:420px;`;
+         document.body.appendChild(t);
+         setTimeout(() => t.remove(), 3500);
+     }
+     function isModelStillGenerating() {
+         const stopBtn = document.querySelector(
+             'button[aria-label*="Stop" i], button[aria-label*="Cancel" i], button[aria-label*="Остановить" i], ms-run-button .stoppable, ms-run-button button.stop'
+         );
+         return Boolean(stopBtn && stopBtn.offsetParent !== null);
+     }
+     function getModelTurns() {
+         const selectors = [
+             "ms-chat-turn",
+             "[data-turn-role='model']",
+             ".chat-turn-container"
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel)).filter(el => {
+                 const txt = (el.textContent || "").trim();
+                 return txt.length > 5 && !el.querySelector("textarea");
+             });
+             if (els.length > 0) return els;
+         }
+         return [];
+     }
+     function getLatestModelTurn() {
+         const els = getModelTurns();
+         return els.length ? els[els.length - 1] : null;
+     }
+     function isBlockCollapsed(blk) {
+         const pre = blk.querySelector("pre, code");
+         if (!pre) return true;
+         if (pre.offsetParent === null || pre.clientHeight < 5) return true;
+         return false;
+     }
+     function expandCollapsedCodeBlocks(turnEl) {
+         if (!turnEl) return 0;
+         let clicked = 0;
+         const codeBlocks = turnEl.querySelectorAll("ms-code-block");
+         for (const blk of codeBlocks) {
+             if (!isBlockCollapsed(blk)) continue;
+             const btns = Array.from(blk.querySelectorAll("button"));
+             for (const b of btns) {
+                 if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
+                 const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (
+                     label.includes("more_vert") || label.includes("download") ||
+                     label.includes("copy") || label.includes("run") ||
+                     label.includes("play") || label.includes("скачат") || label.includes("копир")
+                 ) continue;
+                 if (
+                     label.includes("expand") || label.includes("arrow_down") ||
+                     label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
+                 ) {
+                     b.click();
+                     clicked++;
+                     break;
+                 }
+             }
+         }
+         return clicked;
+     }
+     function extractTurnPayload(turnEl) {
+         if (!turnEl) return { kind: "", text: "", blockCount: 0 };
+         const chunks = [];
+         const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
+         let node;
+         while ((node = walker.nextNode())) {
+             if (node.tagName === "PRE") {
+                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
+             } else if (
+                 /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
+                 node.children.length <= 3 &&
+                 !node.closest("pre, code") &&
+                 !node.querySelector("pre, code")
+             ) {
+                 const t = (node.innerText || node.textContent || "").trim();
+                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|STEP\s+\d+|NEED_METHODS|NEED_FILES)\s*:/i.test(t) && t.length < 800) {
+                     chunks.push(t);
+                 }
+             }
+         }
+         const combined = chunks.join("\n\n");
+         const visText = (turnEl.innerText || "").replace(/\r\n/g, "\n");
+         const rawText = (turnEl.textContent || "").replace(/\r\n/g, "\n");
+         const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;
+         // 1. SEARCH/REPLACE блоки
+         const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : (sLineTest.test(rawText) ? rawText : ""));
+         if (codeCandidate) {
+             const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
+             const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
+             if (rMatches.length > 0) {
+                 const lastS = sMatches[sMatches.length - 1].index;
+                 const lastR = rMatches[rMatches.length - 1].index;
+                 if (rMatches.length >= sMatches.length && lastR > lastS) {
+                     return { kind: "code", text: codeCandidate, blockCount: rMatches.length };
+                 }
+                 return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length };
+             }
+             return { kind: "incomplete_code", text: codeCandidate, blockCount: 0 };
+         }
+         const bestText = (combined.trim().length > 15 ? combined : visText).trim();
+         if (!bestText) return { kind: "", text: "", blockCount: 0 };
+         // 2. План шагов (PLAN_STEPS: или >=2 строк STEP N:)
+         const stepLines = bestText.match(/^[ \t]*(?:STEP|ШАГ)\s*\d+\s*[:.)]/gim) || [];
+         if (/^[ \t]*PLAN_STEPS\s*:/im.test(bestText) || stepLines.length >= 2) {
+             return { kind: "plan", text: bestText, blockCount: stepLines.length };
+         }
+         // 3. Запрос методов / файлов (NEED_METHODS: / NEED_FILES:)
+         if (/^[ \t]*(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
+             return { kind: "need_code", text: bestText, blockCount: 1 };
+         }
+         return { kind: "text", text: bestText, blockCount: 0 };
+     }
+     function computePayloadSignature(kind, text) {
+         if (kind === "code") {
+             const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
+             const parts = [];
+             let m;
+             while ((m = rx.exec(text)) !== null) {
+                 parts.push(m[1].trim() + ":::" + m[2].trim());
+             }
+             return "code:" + parts.join("|||");
+         }
+         return kind + ":" + text.trim().slice(0, 4000);
+     }
+     function postJson(path, obj, onOk, onErr) {
+         if (typeof GM_xmlhttpRequest !== "function") {
+             if (onErr) onErr();
+             return;
+         }
+         GM_xmlhttpRequest({
+             method: "POST",
+             url: BASE_URL + path,
+             headers: { "Content-Type": "application/json;charset=utf-8" },
+             data: JSON.stringify(obj),
+             timeout: 8000,
+             onload: (resp) => { if (onOk) onOk(resp); },
+             onerror: () => { if (onErr) onErr(); },
+             ontimeout: () => { if (onErr) onErr(); }
+         });
+     }
+     function fallbackClipboard(payload, label) {
+         if (typeof GM_setClipboard === "function") {
+             try {
+                 GM_setClipboard(payload, "text");
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+                 return;
+             } catch (e) {}
+         }
+         if (navigator.clipboard && navigator.clipboard.writeText) {
+             navigator.clipboard.writeText(payload).then(() => {
+                 showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
+             }).catch(() => {});
+         }
+     }
+     function pushToApp(force = false, alreadyExpanded = false) {
+         if (!force && isModelStillGenerating()) return;
+         const latestTurn = getLatestModelTurn();
+         if (!latestTurn) return;
+         // Если ждём ответ на только что отправленный авто-шаг — убеждаемся, что ответ новый
+         if (!force && awaitingAutopilotReply) {
+             const curCount = getModelTurns().length;
+             const curRaw = (latestTurn.textContent || "").trim();
+             const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
+             if (!isNewTurn) {
+                 if (Date.now() - promptSentAt < 60000) return;
+             }
+         }
+         if (!alreadyExpanded && (force || !expandedTurns.has(latestTurn))) {
+             expandedTurns.add(latestTurn);
+             const openedNow = expandCollapsedCodeBlocks(latestTurn);
+             if (openedNow > 0) {
+                 if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
+                 setTimeout(() => pushToApp(force, true), 500);
+                 return;
+             }
+         }
+         const res = extractTurnPayload(latestTurn);
+         if (!res.kind || res.kind === "incomplete_code") {
+             if (force) showToast("⏳ ИИ ещё печатает или не найдено блоков кода/шагов", "#a86e20");
+             return;
+         }
+         // Обычный текст отправляем ТОЛЬКО если Автопилот ждёт ответ на текущий шаг
+         if (res.kind === "text" && !awaitingAutopilotReply && !force) return;
+         const sig = computePayloadSignature(res.kind, res.text);
+         if (!sig) return;
+         if (!force && sig === lastSentSig) return;
+         lastSentSig = sig;
+         awaitingAutopilotReply = false;
+         const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
+         const labels = {
+             code: `код (${res.blockCount} блок.)`,
+             plan: `план шагов (${res.blockCount} шт.)`,
+             need_code: "запрос методов/файлов",
+             text: "текстовый ответ"
+         };
+         postJson(
+             "/ai_event",
+             { kind: res.kind, text: payloadText, sig: sig, manual: force },
+             () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
+             () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
+         );
+     }
+     function findPromptInput() {
+         const selectors = [
+             'ms-prompt-input-wrapper textarea',
+             'ms-autosize-textarea textarea',
+             'footer textarea',
+             'textarea[aria-label*="prompt" i]',
+             'textarea[aria-label*="Type" i]',
+             'textarea[aria-label*="Введите" i]',
+             'textarea[placeholder]',
+             'ms-prompt-input-wrapper [contenteditable="true"]',
+             'div[contenteditable="true"][role="textbox"]'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const el of els) {
+                 if (el.offsetParent !== null && !el.disabled && !el.readOnly) {
+                     const r = el.getBoundingClientRect();
+                     if (r.width > 100 && r.height > 15) return el;
+                 }
+             }
+         }
+         return null;
+     }
+     function setPromptText(el, text) {
+         el.focus();
+         if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
+             const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
+             const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
+             if (setter) setter.call(el, text);
+             else el.value = text;
+             el.dispatchEvent(new Event("input", { bubbles: true }));
+             el.dispatchEvent(new Event("change", { bubbles: true }));
+         } else {
+             el.textContent = text;
+             el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
+         }
+     }
+     function findRunButton() {
+         const selectors = [
+             'ms-run-button button[type="submit"]',
+             'ms-run-button button:not([disabled])',
+             'button[aria-label="Run" i]',
+             'button[aria-label*="Run" i]',
+             'button[aria-label*="Send" i]',
+             'button[aria-label*="Отправ" i]',
+             'button[aria-label*="Выполн" i]',
+             'button.run-button'
+         ];
+         for (const sel of selectors) {
+             const els = Array.from(document.querySelectorAll(sel));
+             for (const b of els) {
+                 if (b.offsetParent === null || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
+                 const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
+                 if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов")) continue;
+                 return b;
+             }
+         }
+         return null;
+     }
+     function injectAndSendPrompt(promptText, expectReply) {
+         const inputEl = findPromptInput();
+         if (!inputEl) {
+             injectBusy = false;
+             showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
+             postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio" });
+             return;
+         }
+         turnBeforeSend = getLatestModelTurn();
+         turnCountBeforeSend = getModelTurns().length;
+         turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";
+         setPromptText(inputEl, promptText);
+         function tryClick(attempt) {
+             const runBtn = findRunButton();
+             if (runBtn) {
+                 runBtn.click();
+                 awaitingAutopilotReply = Boolean(expectReply);
+                 promptSentAt = Date.now();
+                 injectBusy = false;
+                 showToast("🤖 Автопилот: промпт отправлен в AI Studio!", "#1f6f54");
+                 return;
+             }
+             if (attempt < 3) {
+                 setTimeout(() => tryClick(attempt + 1), 350);
+                 return;
+             }
+             // Запасной способ: Ctrl+Enter в поле ввода
+             inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
+             awaitingAutopilotReply = Boolean(expectReply);
+             promptSentAt = Date.now();
+             injectBusy = false;
+             showToast("🤖 Автопилот: отправлено (Ctrl+Enter)!", "#1f6f54");
+         }
+         setTimeout(() => tryClick(1), 300);
+     }
+     function pollNextPrompt() {
+         if (injectBusy || isModelStillGenerating() || typeof GM_xmlhttpRequest !== "function") return;
+         GM_xmlhttpRequest({
+             method: "GET",
+             url: BASE_URL + "/next_prompt",
+             timeout: 3000,
+             onload: (resp) => {
+                 if (resp.status !== 200 || !resp.responseText) return;
+                 try {
+                     const data = JSON.parse(resp.responseText);
+                     if (data && data.id && data.text && data.id !== lastHandledPromptId) {
+                         lastHandledPromptId = data.id;
+                         injectBusy = true;
+                         injectAndSendPrompt(data.text, data.expect_reply !== false);
+                     }
+                 } catch (e) {}
+             }
+         });
+     }
+     setTimeout(() => {
+         const t = getLatestModelTurn();
+         if (t) {
+             expandedTurns.add(t);
+             const initRes = extractTurnPayload(t);
+             if (initRes.kind) lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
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
+         idleTimer = setTimeout(() => pushToApp(false, false), 1800);
+     });
+     observer.observe(document.body, { childList: true, subtree: true, characterData: true });
+     setInterval(pollNextPrompt, 1200);
+     showToast("🟢 Авто-мост + Автопилот AI Bridge v4.0 активен!");
+ })();"""
+ BROWSER_JS_GUIDE = f"""===========================================================================
+ 🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.0)
+ ===========================================================================
+ ✅ САМ JS-СКРИПТ v4.0 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)
+ Этот скрипт двусторонне соединяет Google AI Studio с программой через
+ локальный порт http://127.0.0.1:17321:
+ • Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
+ • В режиме «Авто-шаги (Autopilot)» САМ вставляет промпт шага и запрошенные классы/методы
+   в поле ввода Google AI Studio и нажимает Run!
+ Также в правом нижнем углу сайта AI Studio появится синяя кнопка:
+ [⚡ Отправить в AI Bridge] — на случай, если захотите отправить ответ вручную.
```

```diff
@@ Изменение #3 @@
- 5. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
- • НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
-   ответь БЕЗ блоков SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (я соберу их в 1 клик кнопками
-   «Копировать методы из ответа» / «Копировать файлы из ответа»):
-   - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
- {_BT}text
- NEED_METHODS:
- путь/к/файлу.cs::ИмяКласса.ИмяМетода
- путь/к/файлу.py::ИмяМетода
- {_BT}
-   - Запрос файлов целиком:
- {_BT}text
- NEED_FILES:
- путь/к/файлу1.cs
- путь/к/файлу2.cs
- {_BT}
- -------------------------------------------------------------------
- Мое задание: """
+ 5. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
+ • НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
+   ответь БЕЗ блоков SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (программа соберёт и отправит их автоматически):
+   - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
+ {_BT}text
+ NEED_METHODS:
+ путь/к/файлу.cs::ИмяКласса.ИмяМетода
+ путь/к/файлу.py::ИмяМетода
+ {_BT}
+   - Запрос файлов целиком:
+ {_BT}text
+ NEED_FILES:
+ путь/к/файлу1.cs
+ путь/к/файлу2.cs
+ {_BT}
+ 6. РАЗБИЕНИЕ ЗАДАЧИ НА АВТО-ШАГИ (если я прошу составить план / разбить задачу на шаги):
+ • Ответь БЕЗ блоков SEARCH/REPLACE — ТОЛЬКО блоком PLAN_STEPS (программа загрузит шаги и сама по очереди
+   отправит тебе указанные методы/классы/файлы для каждого шага):
+ {_BT}text
+ PLAN_STEPS:
+ STEP 1: Краткое описание шага 1 | METHODS: путь/к/файлу.cs::Класс.Метод1, путь/к/файлу.cs::Класс.Метод2 | FILES: путь/к/файлу2.cs
+ STEP 2: Краткое описание шага 2 | METHODS: путь/к/файлу.py::ИмяМетода
+ STEP 3: Краткое описание шага 3 | FILES: Program.cs
+ {_BT}
+ -------------------------------------------------------------------
+ Мое задание: """
```

```diff
@@ Изменение #4 @@
- 6. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
- • НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
-   ответь БЕЗ блоков коммита и SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (я соберу их в 1 клик кнопками
-   «Копировать методы из ответа» / «Копировать файлы из ответа»):
-   - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
- {_BT}text
- NEED_METHODS:
- путь/к/файлу.cs::ИмяКласса.ИмяМетода
- путь/к/файлу.py::ИмяМетода
- {_BT}
-   - Запрос файлов целиком:
- {_BT}text
- NEED_FILES:
- путь/к/файлу1.cs
- путь/к/файлу2.cs
- {_BT}
- -------------------------------------------------------------------
- Мое задание: """
+ 6. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
+ • НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
+   ответь БЕЗ блоков коммита и SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (программа соберёт и отправит их автоматически):
+   - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
+ {_BT}text
+ NEED_METHODS:
+ путь/к/файлу.cs::ИмяКласса.ИмяМетода
+ путь/к/файлу.py::ИмяМетода
+ {_BT}
+   - Запрос файлов целиком:
+ {_BT}text
+ NEED_FILES:
+ путь/к/файлу1.cs
+ путь/к/файлу2.cs
+ {_BT}
+ 7. РАЗБИЕНИЕ ЗАДАЧИ НА АВТО-ШАГИ (если я прошу составить план / разбить задачу на шаги):
+ • Ответь БЕЗ блоков коммита и SEARCH/REPLACE — ТОЛЬКО блоком PLAN_STEPS (программа загрузит шаги и сама по очереди
+   отправит тебе указанные методы/классы/файлы для каждого шага):
+ {_BT}text
+ PLAN_STEPS:
+ STEP 1: Краткое описание шага 1 | METHODS: путь/к/файлу.cs::Класс.Метод1, путь/к/файлу.cs::Класс.Метод2 | FILES: путь/к/файлу2.cs
+ STEP 2: Краткое описание шага 2 | METHODS: путь/к/файлу.py::ИмяМетода
+ STEP 3: Краткое описание шага 3 | FILES: Program.cs
+ {_BT}
+ -------------------------------------------------------------------
+ Мое задание: """
```

```diff
@@ Изменение #5 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.auto_git_push_var = tk.BooleanVar(value=False)
-         self.auto_git_pull_var = tk.BooleanVar(value=True)
-         self.auto_git_tags_var = tk.BooleanVar(value=False)
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.auto_git_push_var = tk.BooleanVar(value=False)
+         self.auto_git_pull_var = tk.BooleanVar(value=True)
+         self.auto_git_tags_var = tk.BooleanVar(value=False)
+         self._project_git_prefs = {}
+         self._suppress_pref_save = False
+         self._project_steps = {}
+         self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
+         self._autopilot_running = False
+         self._autopilot_step_idx = None
+         self._autopilot_phase = "idle"
+         self._autopilot_need_rounds = 0
+         self._autopilot_pending_commit = None
+         self._autopilot_prompt_lock = threading.Lock()
+         self._autopilot_pending_prompt = None
+         self._autopilot_verify_timer_id = None
+         self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._browser_last_ping = 0.0
```

```diff
@@ Изменение #6 @@
- # Автосохранение галочек и выбранного DbContext при любом переключении
-         for var in (
-             self.auto_apply_var,
-             self.auto_git_push_var,
-             self.auto_git_pull_var,
-             self.auto_git_tags_var,
-             self.search_case_var,
-             self.search_whole_var,
-             self.smart_search_var,
-         ):
-             var.trace_add("write", lambda *_: self._save_config())
-         self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())
-         self._resize_after_id = None
-         self.bind("<Configure>", self._on_window_configure)
-         self.protocol("WM_DELETE_WINDOW", self._on_close)
-         self._last_seen_clipboard = self.get_clipboard()
-         self._start_browser_bridge_server()
-         self.after(500, self._watch_clipboard)
-         self.after(700, self._refresh_github_status_async)
-         self.after(2200, self._periodic_auto_pull_tick)
+ # Автосохранение глобальных галочек и персональных Git-настроек активного проекта
+         for var in (
+             self.auto_apply_var,
+             self.search_case_var,
+             self.search_whole_var,
+             self.smart_search_var,
+             self.step_verify_mode_var,
+         ):
+             var.trace_add("write", lambda *_: (not self._suppress_pref_save) and self._save_config())
+         for g_var in (
+             self.auto_git_push_var,
+             self.auto_git_pull_var,
+             self.auto_git_tags_var,
+         ):
+             g_var.trace_add("write", lambda *_: self._on_git_pref_changed())
+         self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())
+         self._resize_after_id = None
+         self.bind("<Configure>", self._on_window_configure)
+         self.protocol("WM_DELETE_WINDOW", self._on_close)
+         self._last_seen_clipboard = self.get_clipboard()
+         self._start_browser_bridge_server()
+         self.after(500, self._watch_clipboard)
+         self.after(700, self._refresh_github_status_async)
+         self.after(1500, self._update_bridge_indicator_tick)
+         self.after(2200, self._periodic_auto_pull_tick)
```

```diff
@@ Изменение #7 @@
- def _start_browser_bridge_server(self):
-         """Локальный HTTP-мост (127.0.0.1:17321): принимает код напрямую из браузера без буфера обмена!"""
-         app_ref = self
-         class BridgeHandler(BaseHTTPRequestHandler):
-             def _send_cors(self, code=200):
-                 self.send_response(code)
-                 self.send_header("Access-Control-Allow-Origin", "*")
-                 self.send_header("Access-Control-Allow-Private-Network", "true")
-                 self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
-                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
-                 self.end_headers()
-             def do_OPTIONS(self):
-                 self._send_cors(200)
-             def do_POST(self):
-                 if self.path == "/apply":
-                     length = int(self.headers.get("Content-Length", 0))
-                     body = self.rfile.read(length).decode("utf-8", errors="replace")
-                     self._send_cors(200)
-                     self.wfile.write(b'{"status":"ok"}')
-                     if body.strip():
-                         app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
-                 else:
-                     self._send_cors(404)
-             def log_message(self, format, *args):
-                 pass
-         def run_srv():
-             try:
-                 srv = HTTPServer(("127.0.0.1", 17321), BridgeHandler)
-                 srv.serve_forever()
-             except Exception:
-                 pass
-         threading.Thread(target=run_srv, daemon=True).start()
-     def _apply_from_browser_push(self, text: str):
-         if not self.auto_apply_var.get():
-             return
-         norm = text.replace('\r\n', '\n')
-         sig = self._get_blocks_signature(norm)
-         is_manual_push = "<!-- push_" in norm
-         if sig and not is_manual_push and sig in self._processed_signatures:
-             return
-         if sig:
-             self._processed_signatures.add(sig)
-         self.apply_from_clipboard(is_auto=True, direct_text=text)
-         if self.modified_files:
-             self.bell()
-             self.status_var.set("🌐 [НАПРЯМУЮ ИЗ БРАУЗЕРА] " + self.status_var.get())
+ def _start_browser_bridge_server(self):
+         """Двусторонний локальный HTTP-мост (127.0.0.1:17321) для авто-применения и Автопилота."""
+         app_ref = self
+         class BridgeHandler(BaseHTTPRequestHandler):
+             def _send_cors(self, code=200, ctype="application/json; charset=utf-8"):
+                 self.send_response(code)
+                 self.send_header("Access-Control-Allow-Origin", "*")
+                 self.send_header("Access-Control-Allow-Private-Network", "true")
+                 self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
+                 self.send_header("Access-Control-Allow-Headers", "Content-Type")
+                 self.send_header("Content-Type", ctype)
+                 self.end_headers()
+             def do_OPTIONS(self):
+                 self._send_cors(200)
+             def do_GET(self):
+                 if self.path.startswith("/next_prompt"):
+                     app_ref._browser_last_ping = time.time()
+                     payload = {"id": "", "text": "", "expect_reply": True}
+                     with app_ref._autopilot_prompt_lock:
+                         p = app_ref._autopilot_pending_prompt
+                         if p and not p.get("dispatched"):
+                             p["dispatched"] = True
+                             payload = {
+                                 "id": p["id"],
+                                 "text": p["text"],
+                                 "expect_reply": p.get("expect_reply", True),
+                             }
+                     self._send_cors(200)
+                     self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
+                 else:
+                     self._send_cors(404)
+                     self.wfile.write(b'{"error":"not_found"}')
+             def do_POST(self):
+                 length = int(self.headers.get("Content-Length", 0))
+                 body = self.rfile.read(length).decode("utf-8", errors="replace")
+                 app_ref._browser_last_ping = time.time()
+                 if self.path == "/apply":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     if body.strip():
+                         app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
+                 elif self.path == "/ai_event":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     try:
+                         data = json.loads(body) if body.strip() else {}
+                     except Exception:
+                         data = {"kind": "code", "text": body}
+                     app_ref.after(10, lambda d=data: app_ref._handle_browser_ai_event(d))
+                 elif self.path == "/browser_error":
+                     self._send_cors(200)
+                     self.wfile.write(b'{"status":"ok"}')
+                     try:
+                         data = json.loads(body) if body.strip() else {}
+                         err_msg = data.get("error", "Неизвестная ошибка браузерного скрипта")
+                     except Exception:
+                         err_msg = body.strip() or "Ошибка браузерного скрипта"
+                     app_ref.after(10, lambda m=err_msg: app_ref._handle_browser_bridge_error(m))
+                 else:
+                     self._send_cors(404)
+                     self.wfile.write(b'{"error":"not_found"}')
+             def log_message(self, format, *args):
+                 pass
+         def run_srv():
+             try:
+                 srv = ThreadingHTTPServer(("127.0.0.1", 17321), BridgeHandler)
+                 srv.serve_forever()
+             except Exception:
+                 pass
+         threading.Thread(target=run_srv, daemon=True).start()
+     def _apply_from_browser_push(self, text: str):
+         if not self.auto_apply_var.get() and not self._autopilot_running:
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
+     def _handle_browser_bridge_error(self, err_msg: str):
+         self.log_write(f"❌ [Браузерный мост] {err_msg}\n", "log_err")
+         if self._autopilot_running:
+             self._autopilot_fail_step(f"Ошибка браузера: {err_msg}")
+     def _handle_browser_ai_event(self, data: dict):
+         kind = (data.get("kind") or "").strip().lower()
+         text = (data.get("text") or "").replace('\r\n', '\n')
+         is_manual = bool(data.get("manual"))
+         if not text.strip():
+             return
+         if kind == "plan":
+             parsed = self._parse_plan_steps_from_text(text)
+             if parsed:
+                 if self._autopilot_running and not is_manual:
+                     self.log_write("ℹ️ [АВТОПИЛОТ] Получен PLAN_STEPS во время выполнения шага — проигнорировано.\n", "log_info")
+                     return
+                 self._set_active_steps(parsed)
+                 self.bell()
+                 self.log_write(f"\n📋 [АВТО-ШАГИ] Автоматически загружен план из AI Studio: {len(parsed)} шаг(ов)!\n", "log_ok")
+                 for i, st in enumerate(parsed, 1):
+                     self.log_write(f"   {i}. {st['title']}\n", "log_info")
+                 self.status_var.set(f"📋 Загружено авто-шагов из AI Studio: {len(parsed)} шт. — нажмите «▶ Старт»!")
+             return
+         if kind == "need_code":
+             if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+                 self._autopilot_handle_ai_need_request(text)
+             else:
+                 self.log_write("ℹ️ [AI Bridge] Получен запрос NEED_METHODS/NEED_FILES (Автопилот не запущен — используйте кнопки копирования).\n", "log_info")
+             return
+         if kind == "code":
+             self._apply_from_browser_push(text)
+             return
+         if kind == "text":
+             if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+                 preview = " ".join(text.strip().split())[:180]
+                 self._autopilot_fail_step(f"ИИ ответил текстом без блоков SEARCH/REPLACE и без NEED_METHODS/NEED_FILES: {preview}")
+     # ================= ПЕРСОНАЛЬНЫЕ НАСТРОЙКИ GIT ПО ПРОЕКТАМ =================
+     def _norm_proj_key(self, proj_path: str | None) -> str:
+         if not proj_path:
+             return ""
+         return os.path.normcase(os.path.abspath(proj_path))
+     def _load_project_git_prefs(self, proj_path: str | None, fallback_push: bool = False, fallback_pull: bool = True, fallback_tags: bool = False):
+         key = self._norm_proj_key(proj_path)
+         prefs = self._project_git_prefs.get(key)
+         if prefs is None:
+             prefs = {
+                 "auto_git_push": fallback_push,
+                 "auto_git_pull": fallback_pull,
+                 "auto_git_tags": fallback_tags,
+             }
+             if key:
+                 self._project_git_prefs[key] = dict(prefs)
+         self._suppress_pref_save = True
+         try:
+             self.auto_git_push_var.set(bool(prefs.get("auto_git_push", False)))
+             self.auto_git_pull_var.set(bool(prefs.get("auto_git_pull", True)))
+             self.auto_git_tags_var.set(bool(prefs.get("auto_git_tags", False)))
+         finally:
+             self._suppress_pref_save = False
+     def _on_git_pref_changed(self):
+         if self._suppress_pref_save:
+             return
+         key = self._norm_proj_key(self.active_project)
+         if key:
+             self._project_git_prefs[key] = {
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
+                 "auto_git_tags": self.auto_git_tags_var.get(),
+             }
+         self._save_config()
+     # ================= АВТО-ШАГИ (AUTOPILOT) =================
+     def _update_bridge_indicator_tick(self):
+         try:
+             connected = (time.time() - self._browser_last_ping) < 5.0
+             if hasattr(self, "bridge_status_lbl"):
+                 if connected:
+                     self.bridge_status_lbl.config(text="🟢 AI Studio", fg="#7ee787")
+                 else:
+                     self.bridge_status_lbl.config(text="⚪ Нет моста", fg="#8b949e")
+         except Exception:
+             pass
+         self.after(2000, self._update_bridge_indicator_tick)
+     def _get_active_steps(self) -> list[dict]:
+         key = self._norm_proj_key(self.active_project)
+         if not key:
+             return []
+         return self._project_steps.setdefault(key, [])
+     def _set_active_steps(self, steps: list[dict]):
+         key = self._norm_proj_key(self.active_project)
+         if not key:
+             return
+         self._project_steps[key] = steps
+         self._refresh_steps_tree()
+         self._save_config()
+     def _refresh_steps_tree(self):
+         if not hasattr(self, "steps_tree"):
+             return
+         sel_idx = self._get_selected_step_index()
+         self.steps_tree.delete(*self.steps_tree.get_children())
+         steps = self._get_active_steps()
+         done_cnt = sum(1 for s in steps if s.get("status") == "done")
+         err_cnt = sum(1 for s in steps if s.get("status") == "error")
+         run_tag = " ⚡" if self._autopilot_running else ""
+         err_part = f" | 🔴{err_cnt}" if err_cnt else ""
+         self.steps_title_lbl.config(text=f"🤖 АВТО-ШАГИ ({done_cnt}/{len(steps)}{err_part}){run_tag}")
+         icon_map = {
+             "pending": ("⬜", "step_pending"),
+             "running": ("🟡", "step_running"),
+             "done": ("🟢", "step_done"),
+             "error": ("🔴", "step_error"),
+         }
+         iids = []
+         for idx, st in enumerate(steps):
+             ico, tag = icon_map.get(st.get("status", "pending"), ("⬜", "step_pending"))
+             extra = []
+             if st.get("methods"):
+                 extra.append(f"🔧{len(st['methods'])}")
+             if st.get("files"):
+                 extra.append(f"📄{len(st['files'])}")
+             suf = f" [{' '.join(extra)}]" if extra else ""
+             lbl = f"{ico} {idx + 1}. {st.get('title', '')}{suf}"
+             iid = self.steps_tree.insert("", tk.END, text=lbl, values=(idx,), tags=(tag,))
+             iids.append(iid)
+         if sel_idx is not None and 0 <= sel_idx < len(iids):
+             self.steps_tree.selection_set(iids[sel_idx])
+         elif self._autopilot_step_idx is not None and 0 <= self._autopilot_step_idx < len(iids):
+             self.steps_tree.see(iids[self._autopilot_step_idx])
+     def _get_selected_step_index(self) -> int | None:
+         if not hasattr(self, "steps_tree"):
+             return None
+         sel = self.steps_tree.selection()
+         if not sel:
+             return None
+         vals = self.steps_tree.item(sel[0], "values")
+         if not vals:
+             return None
+         try:
+             return int(vals[0])
+         except Exception:
+             return None
+     def _parse_plan_steps_from_text(self, raw_text: str) -> list[dict]:
+         """Парсит PLAN_STEPS: (STEP 1: ... | METHODS: ... | FILES: ...) или обычный нумерованный список шагов."""
+         text = (raw_text or "").replace('\r\n', '\n')
+         lines = text.split('\n')
+         has_plan_hdr = bool(re.search(r'^\s*PLAN_STEPS\s*:', text, re.IGNORECASE | re.MULTILINE))
+         scan_lines = []
+         if has_plan_hdr:
+             in_plan = False
+             for ln in lines:
+                 s = ln.strip()
+                 if re.match(r'^PLAN_STEPS\s*:', s, re.IGNORECASE):
+                     in_plan = True
+                     continue
+                 if in_plan:
+                     if s.startswith('```'):
+                         if scan_lines:
+                             in_plan = False
+                         continue
+                     if s:
+                         scan_lines.append(s)
+         else:
+             scan_lines = [ln.strip() for ln in lines if ln.strip()]
+         steps = []
+         step_rx = re.compile(r'^(?:[-*•]\s*)?(?:(?:STEP|ШАГ)\s*\d+\s*[:.)\-–—]\s*|\d+\s*[.)]\s+)(.+)$', re.IGNORECASE)
+         for s in scan_lines:
+             if s.startswith('```'):
+                 continue
+             m = step_rx.match(s)
+             if not m:
+                 continue
+             body = m.group(1).strip()
+             if not body:
+                 continue
+             parts = [p.strip() for p in body.split('|')]
+             title = parts[0].strip(' `*')
+             methods, files = [], []
+             for seg in parts[1:]:
+                 if re.match(r'^METHODS?\s*:', seg, re.IGNORECASE):
+                     val = re.sub(r'^METHODS?\s*:', '', seg, flags=re.IGNORECASE).strip()
+                     methods.extend([x.strip(' `') for x in re.split(r'[,;]+', val) if x.strip(' `') and x.strip(' `').lower() not in ('нет', 'none', '-')])
+                 elif re.match(r'^FILES?\s*:', seg, re.IGNORECASE):
+                     val = re.sub(r'^FILES?\s*:', '', seg, flags=re.IGNORECASE).strip()
+                     files.extend([x.strip(' `') for x in re.split(r'[,;]+', val) if x.strip(' `') and x.strip(' `').lower() not in ('нет', 'none', '-')])
+             if title:
+                 steps.append({
+                     "id": f"st_{len(steps) + 1}_{int(time.time() * 1000)}",
+                     "title": title,
+                     "methods": methods,
+                     "files": files,
+                     "status": "pending",
+                     "error": "",
+                 })
+         return steps
+     def import_steps_from_clipboard(self):
+         raw_clip = self.get_clipboard().replace('\r\n', '\n')
+         if not raw_clip.strip():
+             messagebox.showinfo("Буфер пуст", "Сначала скопируйте план шагов от ИИ (PLAN_STEPS или нумерованный список).")
+             return
+         parsed = self._parse_plan_steps_from_text(raw_clip)
+         if not parsed:
+             messagebox.showwarning("Шаги не найдены", "В буфере обмена не обнаружен список шагов (формат STEP 1: ... или 1. ...).")
+             return
+         self.stop_autopilot(silent=True)
+         self._set_active_steps(parsed)
+         self.log_write(f"\n📋 [АВТО-ШАГИ] Загружено из буфера: {len(parsed)} шаг(ов).\n", "log_ok")
+         self.status_var.set(f"📋 Загружено авто-шагов: {len(parsed)} шт. — нажмите «▶ Старт»!")
+     def copy_plan_prompt(self):
+         if not self.files_cache:
+             self.reload_project()
+         win = tk.Toplevel(self)
+         win.title("📝 Разбить задачу на авто-шаги")
+         win.geometry("620x320")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
+         tk.Label(win, text="Опишите большую задачу (ИИ разобьёт её на шаги с нужными методами и классами):", bg="#252526", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=12, pady=8).pack(fill=tk.X)
+         body = tk.Frame(win, bg="#1e1e1e", padx=12, pady=10)
+         body.pack(fill=tk.BOTH, expand=True)
+         task_txt = tk.Text(body, height=8, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10), wrap=tk.WORD, padx=8, pady=8)
+         task_txt.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
+         task_txt.focus_set()
+         def build_prompt() -> str:
+             t = task_txt.get("1.0", tk.END).strip()
+             skeletons = [self._extract_file_skeleton(rp, cd) for rp, cd in self.files_cache.items()]
+             return (
+                 "Вот полная архитектурная структура проекта (файлы, классы, поля, свойства и сигнатуры методов):\n\n"
+                 + "\n\n".join(skeletons)
+                 + "\n\n-------------------------------------------------------------------\n"
+                 "🤖 РАЗБЕЙ ЗАДАЧУ НА АВТО-ШАГИ (ТОЛЬКО ПЛАН, БЕЗ КОДА И БЕЗ ОБЪЯСНЕНИЙ!)\n"
+                 "-------------------------------------------------------------------\n"
+                 "1. НЕ пиши блоки SEARCH/REPLACE сейчас — только пошаговый план.\n"
+                 "2. Для КАЖДОГО шага укажи точные существующие методы/классы (METHODS) и/или файлы (FILES) из карты проекта, "
+                 "которые программа должна автоматически передать тебе на этом шаге.\n"
+                 "3. Ответь СТРОГО в таком формате:\n\n"
+                 "```text\n"
+                 "PLAN_STEPS:\n"
+                 "STEP 1: Краткое чёткое описание шага 1 | METHODS: путь/файла::Класс.Метод1, путь/файла::Метод2 | FILES: путь/файла2\n"
+                 "STEP 2: Краткое чёткое описание шага 2 | METHODS: путь/файла::ДругойМетод\n"
+                 "```\n"
+                 "-------------------------------------------------------------------\n"
+                 f"Большое задание: {t}"
+             )
+         def send_to_ai():
+             if not task_txt.get("1.0", tk.END).strip():
+                 messagebox.showwarning("Пусто", "Введите текст задания!", parent=win)
+                 return
+             pr = build_prompt()
+             self.set_clipboard(pr)
+             win.destroy()
+             if (time.time() - self._browser_last_ping) < 6.0:
+                 self._autopilot_enqueue_prompt(pr, expect_reply=False)
+                 self.log_write("\n📝 [АВТО-ШАГИ] Запрос на разбиение задачи отправлен в AI Studio (и скопирован в буфер).\n", "log_info")
+                 self.status_var.set("📝 Промпт плана отправлен в AI Studio — жду PLAN_STEPS!")
+             else:
+                 self.log_write("\n📋 [АВТО-ШАГИ] Промпт для разбиения на шаги скопирован в буфер (вставьте Ctrl+V в AI Studio).\n", "log_info")
+                 self.status_var.set("📋 Промпт плана скопирован в буфер (Ctrl+V в AI Studio)!")
+         def copy_only():
+             pr = build_prompt()
+             self.set_clipboard(pr)
+             win.destroy()
+             self.status_var.set("📋 Промпт для разбиения задачи на шаги скопирован в буфер (Ctrl+V)!")
+         row = tk.Frame(body, bg="#1e1e1e")
+         row.pack(fill=tk.X)
+         bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}
+         tk.Button(row, text="🚀 Отправить в AI Studio", bg="#1f6f54", fg="white", activebackground="#29916e", command=send_to_ai, **bs_d).pack(side=tk.LEFT)
+         tk.Button(row, text="📋 Только скопировать", bg="#0e639c", fg="white", activebackground="#1479bd", command=copy_only, **bs_d).pack(side=tk.LEFT, padx=8)
+         tk.Button(row, text="Отмена", bg="#333337", fg="#cccccc", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
+     def _on_step_select(self, event=None):
+         idx = self._get_selected_step_index()
+         steps = self._get_active_steps()
+         if idx is None or idx >= len(steps):
+             return
+         st = steps[idx]
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         st_ru = {"pending": "⬜ Ожидает", "running": "🟡 В процессе", "done": "🟢 Выполнен", "error": "🔴 Ошибка"}.get(st.get("status", "pending"), "⬜ Ожидает")
+         self.view_mode_lbl.config(text=f"🤖 Шаг #{idx + 1} — {st_ru}")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, f"=== 🤖 АВТО-ШАГ #{idx + 1} ({st_ru}) ===\n\n", "header")
+         self.editor.insert(tk.END, f"Задача:\n{st.get('title', '')}\n\n")
+         self.editor.insert(tk.END, "Запрашиваемые методы/классы (METHODS):\n", "header")
+         self.editor.insert(tk.END, (", ".join(st.get("methods") or []) or "— (будет отправлена карта проекта)") + "\n\n")
+         self.editor.insert(tk.END, "Запрашиваемые файлы (FILES):\n", "header")
+         self.editor.insert(tk.END, (", ".join(st.get("files") or []) or "—") + "\n\n")
+         if st.get("error"):
+             self.editor.insert(tk.END, "=== 🔴 ОШИБКА ШАГА ===\n", "header")
+             self.editor.insert(tk.END, st["error"] + "\n", "diff_del")
+     def _on_step_double_click(self, event=None):
+         idx = self._get_selected_step_index()
+         if idx is not None:
+             self._edit_step_dialog(idx)
+     def _on_step_right_click(self, event):
+         iid = self.steps_tree.identify_row(event.y)
+         if iid:
+             self.steps_tree.selection_set(iid)
+             self.steps_menu.post(event.x_root, event.y_root)
+     def _add_step_dialog(self):
+         self._edit_step_dialog(None)
+     def _edit_step_dialog(self, idx: int | None):
+         steps = self._get_active_steps()
+         cur = steps[idx] if (idx is not None and 0 <= idx < len(steps)) else None
+         win = tk.Toplevel(self)
+         win.title("✏️ Редактировать шаг" if cur else "➕ Новый авто-шаг")
+         win.geometry("560x310")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
+         body = tk.Frame(win, bg="#1e1e1e", padx=12, pady=10)
+         body.pack(fill=tk.BOTH, expand=True)
+         tk.Label(body, text="Описание задачи шага:", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         title_ent = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
+         title_ent.pack(fill=tk.X, pady=(3, 8))
+         if cur:
+             title_ent.insert("1.0", cur.get("title", ""))
+         tk.Label(body, text="Методы / классы через запятую (напр. main.py::AIBridgeApp._build_ui):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
+         meth_var = tk.StringVar(value=", ".join(cur.get("methods", [])) if cur else "")
+         tk.Entry(body, textvariable=meth_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).pack(fill=tk.X, ipady=4, pady=(2, 8))
+         tk.Label(body, text="Файлы целиком через запятую (опционально, напр. Program.cs):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
+         file_var = tk.StringVar(value=", ".join(cur.get("files", [])) if cur else "")
+         tk.Entry(body, textvariable=file_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).pack(fill=tk.X, ipady=4, pady=(2, 10))
+         def save_step():
+             t = title_ent.get("1.0", tk.END).strip()
+             if not t:
+                 messagebox.showwarning("Пусто", "Введите описание шага!", parent=win)
+                 return
+             m_list = [x.strip() for x in re.split(r'[,;]+', meth_var.get()) if x.strip()]
+             f_list = [x.strip() for x in re.split(r'[,;]+', file_var.get()) if x.strip()]
+             if cur is not None:
+                 cur["title"] = t
+                 cur["methods"] = m_list
+                 cur["files"] = f_list
+             else:
+                 steps.append({
+                     "id": f"st_{len(steps) + 1}_{int(time.time() * 1000)}",
+                     "title": t,
+                     "methods": m_list,
+                     "files": f_list,
+                     "status": "pending",
+                     "error": "",
+                 })
+             self._set_active_steps(steps)
+             win.destroy()
+         row = tk.Frame(body, bg="#1e1e1e")
+         row.pack(fill=tk.X)
+         bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 5, "cursor": "hand2"}
+         tk.Button(row, text="💾 Сохранить", bg="#1f6f54", fg="white", command=save_step, **bs_d).pack(side=tk.LEFT)
+         tk.Button(row, text="Отмена", bg="#333337", fg="#cccccc", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
+         title_ent.focus_set()
+     def _set_step_status(self, new_status: str):
+         idx = self._get_selected_step_index()
+         steps = self._get_active_steps()
+         if idx is None or idx >= len(steps):
+             return
+         steps[idx]["status"] = new_status
+         if new_status != "error":
+             steps[idx]["error"] = ""
+         self._set_active_steps(steps)
+         self._on_step_select()
+     def _move_step(self, delta: int):
+         idx = self._get_selected_step_index()
+         steps = self._get_active_steps()
+         if idx is None or self._autopilot_running:
+             return
+         ni = idx + delta
+         if 0 <= ni < len(steps):
+             steps[idx], steps[ni] = steps[ni], steps[idx]
+             self._set_active_steps(steps)
+             children = self.steps_tree.get_children()
+             if 0 <= ni < len(children):
+                 self.steps_tree.selection_set(children[ni])
+     def _delete_step(self):
+         idx = self._get_selected_step_index()
+         steps = self._get_active_steps()
+         if idx is None or idx >= len(steps):
+             return
+         if self._autopilot_running and self._autopilot_step_idx == idx:
+             self.stop_autopilot(silent=True)
+         steps.pop(idx)
+         self._set_active_steps(steps)
+     def _clear_all_steps(self):
+         steps = self._get_active_steps()
+         if not steps:
+             return
+         if messagebox.askyesno("Очистить шаги", f"Удалить все авто-шаги ({len(steps)} шт.) для текущего проекта?"):
+             self.stop_autopilot(silent=True)
+             self._set_active_steps([])
+     def _autopilot_enqueue_prompt(self, prompt_text: str, expect_reply: bool = True):
+         with self._autopilot_prompt_lock:
+             self._autopilot_pending_prompt = {
+                 "id": f"ap_{int(time.time() * 1000)}_{id(prompt_text) & 0xffff}",
+                 "text": prompt_text,
+                 "dispatched": False,
+                 "expect_reply": expect_reply,
+             }
+     def _autopilot_clear_pending_prompt(self):
+         with self._autopilot_prompt_lock:
+             self._autopilot_pending_prompt = None
+     def _autopilot_cancel_verify_timer(self):
+         if self._autopilot_verify_timer_id is not None:
+             try:
+                 self.after_cancel(self._autopilot_verify_timer_id)
+             except Exception:
+                 pass
+             self._autopilot_verify_timer_id = None
+     def start_autopilot(self, start_from_idx: int | None = None):
+         steps = self._get_active_steps()
+         if not steps:
+             messagebox.showinfo("Нет шагов", "Список авто-шагов пуст! Нажмите «📝 Промпт» или «📥 Из буфера», чтобы загрузить шаги.")
+             return
+         if start_from_idx is None:
+             target_idx = next((i for i, s in enumerate(steps) if s.get("status") != "done"), None)
+             if target_idx is None:
+                 if messagebox.askyesno("Все шаги выполнены", "Все шаги уже отмечены зелёным (выполнены).\nСбросить статусы и запустить заново с шага 1?"):
+                     for s in steps:
+                         s["status"] = "pending"
+                         s["error"] = ""
+                     self._set_active_steps(steps)
+                     target_idx = 0
+                 else:
+                     return
+         else:
+             target_idx = start_from_idx
+             for i in range(target_idx, len(steps)):
+                 if steps[i].get("status") == "error":
+                     steps[i]["status"] = "pending"
+                     steps[i]["error"] = ""
+         if (time.time() - self._browser_last_ping) > 8.0:
+             self.log_write(
+                 "\n⚠️ [АВТОПИЛОТ] Мост с Google AI Studio v4.0 ещё не отвечает! "
+                 "Обновите Tampermonkey-скрипт (кнопка «🌐 Скрипт») и откройте вкладку AI Studio — промпт отправится автоматически сразу при подключении.\n",
+                 "log_reason",
+             )
+         self._autopilot_running = True
+         self._autopilot_phase = "idle"
+         self._autopilot_pending_commit = None
+         self._autopilot_run_step(target_idx)
+     def stop_autopilot(self, silent: bool = False):
+         was_running = self._autopilot_running
+         self._autopilot_running = False
+         self._autopilot_phase = "idle"
+         self._autopilot_pending_commit = None
+         self._autopilot_cancel_verify_timer()
+         self._autopilot_clear_pending_prompt()
+         if self._autopilot_stop_by_verify or was_running:
+             self._autopilot_stop_by_verify = True
+             self.stop_project(silent=True)
+             self._autopilot_stop_by_verify = False
+         steps = self._get_active_steps()
+         changed = False
+         for s in steps:
+             if s.get("status") == "running":
+                 s["status"] = "pending"
+                 changed = True
+         self._autopilot_step_idx = None
+         if changed:
+             self._set_active_steps(steps)
+         else:
+             self._refresh_steps_tree()
+         if not silent and was_running:
+             self.log_write("\n⏹ [АВТОПИЛОТ] Выполнение шагов остановлено пользователем.\n", "log_reason")
+             self.status_var.set("⏹ Автопилот остановлен.")
+     def _autopilot_run_step(self, idx: int):
+         if not self._autopilot_running:
+             return
+         steps = self._get_active_steps()
+         while idx < len(steps) and steps[idx].get("status") == "done":
+             idx += 1
+         if idx >= len(steps):
+             self._autopilot_running = False
+             self._autopilot_phase = "idle"
+             self._autopilot_step_idx = None
+             self._refresh_steps_tree()
+             self.bell()
+             self.log_write("\n🎉 [АВТОПИЛОТ] ВСЕ ШАГИ ПЛАНА УСПЕШНО ВЫПОЛНЕНЫ!\n", "log_ok")
+             self.status_var.set("🎉 Автопилот: все шаги успешно выполнены!")
+             return
+         step = steps[idx]
+         step["status"] = "running"
+         step["error"] = ""
+         self._autopilot_step_idx = idx
+         self._autopilot_need_rounds = 0
+         self._autopilot_pending_commit = None
+         self._set_active_steps(steps)
+         now_t = datetime.now().strftime("%H:%M:%S")
+         self.log_write(f"\n{'═' * 70}\n🕒 [{now_t}] 🟡 [АВТОПИЛОТ] ЗАПУСК ШАГА #{idx + 1}/{len(steps)}: {step['title']}\n", "log_head")
+         self.status_var.set(f"🟡 Автопилот — Шаг #{idx + 1}/{len(steps)}: {step['title'][:65]}")
+         self.reload_project()
+         # Собираем запрошенные для шага методы/классы и файлы; если чего-то нет — сразу ошибка (красный) и стоп!
+         code_parts = []
+         missing_all = []
+         if step.get("methods"):
+             m_req = "NEED_METHODS:\n" + "\n".join(step["methods"])
+             found_m, miss_m = self._extract_and_resolve_requested_methods(
+                 m_req, self.active_project, self.files_cache, self.struct_cache
+             )
+             if miss_m:
+                 missing_all.extend(miss_m)
+             elif not found_m:
+                 missing_all.extend(step["methods"])
+             else:
+                 for it in found_m:
+                     rel_p = it["rel_path"]
+                     content = self.files_cache.get(rel_p, "")
+                     lines = content.split('\n')
+                     s_ln = max(1, min(int(it["start"]), len(lines)))
+                     e_ln = max(s_ln, min(int(it["end"]), len(lines)))
+                     real_s = s_ln
+                     while real_s > 1:
+                         prev = lines[real_s - 2].strip()
+                         if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
+                             real_s -= 1
+                         else:
+                             break
+                     snip = '\n'.join(lines[real_s - 1:e_ln]).rstrip('\n')
+                     lang = self._guess_code_lang(rel_p)
+                     k_ru = "класс" if it["kind"] == "class" else "метод"
+                     code_parts.append(f"FILE: {rel_p} ({k_ru} {it['label']}, стр. {real_s}-{e_ln})\n```{lang}\n{snip}\n```")
+         if step.get("files"):
+             f_req = "NEED_FILES:\n" + "\n".join(step["files"])
+             found_f, miss_f = self._extract_and_resolve_requested_files(
+                 f_req, self.active_project, self.files_cache, self.struct_cache
+             )
+             if miss_f:
+                 missing_all.extend(miss_f)
+             elif not found_f:
+                 missing_all.extend(step["files"])
+             else:
+                 for rel_p in found_f:
+                     content = self.files_cache.get(rel_p)
+                     if content is None:
+                         missing_all.append(rel_p)
+                         continue
+                     lang = self._guess_code_lang(rel_p)
+                     code_parts.append(f"FILE: {rel_p}\n```{lang}\n{content.rstrip()}\n```")
+         if missing_all:
+             self._autopilot_fail_step(f"Не найдены указанные в шаге классы/методы/файлы: {', '.join(missing_all)}")
+             return
+         done_summary = [f"  - Шаг {i + 1} (выполнен): {s['title']}" for i, s in enumerate(steps[:idx]) if s.get("status") == "done"]
+         plan_ctx = ""
+         if done_summary:
+             plan_ctx = "Уже выполненные шаги:\n" + "\n".join(done_summary) + "\n\n"
+         if code_parts:
+             context_block = "Актуальный код нужных классов/методов/файлов для этого шага:\n\n" + "\n\n".join(code_parts)
+             self.log_write(f"📦 [АВТОПИЛОТ] Подготовлено блоков контекста для AI Studio: {len(code_parts)} шт.\n", "log_info")
+         else:
+             skeletons = [self._extract_file_skeleton(rp, cd) for rp, cd in self.files_cache.items()]
+             context_block = "Актуальная архитектурная карта проекта:\n\n" + "\n\n".join(skeletons)
+             self.log_write("🗺️ [АВТОПИЛОТ] Методы не заданы — отправляю карту проекта в AI Studio.\n", "log_info")
+         sheet = self._get_active_cheatsheet()
+         prompt_text = (
+             f"{plan_ctx}"
+             f"{context_block}\n\n"
+             f"{sheet}"
+             f"Выполни ТОЛЬКО ШАГ {idx + 1} из {len(steps)}: {step['title']}"
+         )
+         self._autopilot_phase = "waiting_ai"
+         self._autopilot_enqueue_prompt(prompt_text, expect_reply=True)
+         self.log_write(f"📤 [АВТОПИЛОТ] Промпт шага #{idx + 1} поставлен в очередь отправки в Google AI Studio...\n", "log_info")
+     def _autopilot_handle_ai_need_request(self, raw_text: str):
+         if not self._autopilot_running or self._autopilot_step_idx is None:
+             return
+         self._autopilot_need_rounds += 1
+         if self._autopilot_need_rounds > 4:
+             self._autopilot_fail_step("Превышен лимит повторных запросов кода ИИ на одном шаге (>4).")
+             return
+         self.reload_project()
+         has_nm = bool(re.search(r'^\s*NEED_METHODS\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
+         has_nf = bool(re.search(r'^\s*NEED_FILES\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
+         parts = []
+         missing_all = []
+         collected_names = []
+         if has_nm or not has_nf:
+             found_m, miss_m = self._extract_and_resolve_requested_methods(
+                 raw_text, self.active_project, self.files_cache, self.struct_cache
+             )
+             missing_all.extend(miss_m)
+             for it in found_m:
+                 rel_p = it["rel_path"]
+                 content = self.files_cache.get(rel_p, "")
+                 lines = content.split('\n')
+                 s_ln = max(1, min(int(it["start"]), len(lines)))
+                 e_ln = max(s_ln, min(int(it["end"]), len(lines)))
+                 real_s = s_ln
+                 while real_s > 1:
+                     prev = lines[real_s - 2].strip()
+                     if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
+                         real_s -= 1
+                     else:
+                         break
+                 snip = '\n'.join(lines[real_s - 1:e_ln]).rstrip('\n')
+                 lang = self._guess_code_lang(rel_p)
+                 k_ru = "класс" if it["kind"] == "class" else "метод"
+                 parts.append(f"FILE: {rel_p} ({k_ru} {it['label']}, стр. {real_s}-{e_ln})\n```{lang}\n{snip}\n```")
+                 collected_names.append(f"{rel_p}::{it['label']}")
+         if has_nf:
+             found_f, miss_f = self._extract_and_resolve_requested_files(
+                 raw_text, self.active_project, self.files_cache, self.struct_cache
+             )
+             missing_all.extend(miss_f)
+             for rel_p in found_f:
+                 content = self.files_cache.get(rel_p)
+                 if content is None:
+                     missing_all.append(rel_p)
+                     continue
+                 lang = self._guess_code_lang(rel_p)
+                 parts.append(f"FILE: {rel_p}\n```{lang}\n{content.rstrip()}\n```")
+                 collected_names.append(rel_p)
+         if missing_all or not parts:
+             miss_str = ", ".join(missing_all) if missing_all else "не удалось распознать ни одного метода/класса/файла"
+             self._autopilot_fail_step(f"ИИ запросил отсутствующие в проекте элементы: {miss_str}")
+             return
+         if self.auto_git_push_var.get():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         bundle = f"Вот запрошенный код ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + reply_rule
+         self.log_write(f"🔁 [АВТОПИЛОТ] ИИ запросил код — автоматически отправляю в AI Studio: {', '.join(collected_names)}\n", "log_info")
+         self._autopilot_enqueue_prompt(bundle, expect_reply=True)
+     def _autopilot_on_apply_finished(self, result_info: dict):
+         if not self._autopilot_running or self._autopilot_step_idx is None:
+             return
+         failed = int(result_info.get("failed", 0))
+         applied = int(result_info.get("applied", 0))
+         already = int(result_info.get("already", 0))
+         errors = result_info.get("errors") or []
+         if failed > 0:
+             reason = "; ".join(errors[:3]) if errors else f"Не применено блоков: {failed}"
+             self._autopilot_fail_step(f"Ошибка применения кода: {reason}")
+             return
+         if applied == 0 and already == 0:
+             self._autopilot_fail_step("Ответ ИИ не внёс ни одного изменения (0 блоков применено).")
+             return
+         if result_info.get("modified_files"):
+             self._autopilot_pending_commit = (
+                 result_info.get("commit_title", ""),
+                 result_info.get("commit_desc", ""),
+             )
+         self.log_write(f"✅ [АВТОПИЛОТ] Код шага #{self._autopilot_step_idx + 1} применён (изменено блоков: {applied}).\n", "log_ok")
+         self._autopilot_start_verification()
+     def _autopilot_start_verification(self):
+         if not self._autopilot_running or self._autopilot_step_idx is None:
+             return
+         mode_lbl = self.step_verify_mode_var.get()
+         if mode_lbl == "Без проверки":
+             self._autopilot_complete_current_step()
+             return
+         kind, target, cwd = self._find_run_target()
+         if not kind:
+             self.log_write("ℹ️ [АВТОПИЛОТ] Цель сборки (.csproj / main.py) не найдена — пропускаю проверку.\n", "log_info")
+             self._autopilot_complete_current_step()
+             return
+         self._autopilot_phase = "verifying_build"
+         self.log_write(f"🔨 [АВТОПИЛОТ] Запускаю проверку сборки ({os.path.basename(target)})...\n", "log_info")
+         def on_build_done(rc: int, err_cnt: int):
+             if not self._autopilot_running or self._autopilot_phase != "verifying_build":
+                 return
+             if rc != 0 or err_cnt > 0:
+                 err_msgs = [f"{e.get('code', '')} {e.get('file', '')}:{e.get('line', 0)} {e.get('msg', '')}".strip() for e in self.build_errors[:3]]
+                 summary = " | ".join(err_msgs) or f"код выхода {rc}"
+                 self._autopilot_fail_step(f"Ошибка сборки проекта ({err_cnt} ош.): {summary}")
+                 return
+             self.log_write("✅ [АВТОПИЛОТ] Сборка прошла без ошибок!\n", "log_ok")
+             if mode_lbl == "Только сборка":
+                 self._autopilot_complete_current_step()
+             else:
+                 self._autopilot_start_run_smoke_test(kind, target, cwd)
+         if kind == "dotnet":
+             self._run_background_cmd(
+                 ["dotnet", "build", target, "--nologo", "-v", "minimal"],
+                 cwd,
+                 f"🔨 Авто-проверка сборки C#: {os.path.basename(target)}",
+                 is_run=False,
+                 open_browser=False,
+                 on_finished=on_build_done,
+             )
+         else:
+             py_exe = os.path.join(cwd, ".venv", "Scripts", "python.exe")
+             if not os.path.isfile(py_exe):
+                 py_exe = sys.executable or "python"
+             self._run_background_cmd(
+                 [py_exe, "-m", "py_compile", target],
+                 cwd,
+                 f"🔨 Авто-проверка синтаксиса Python: {os.path.basename(target)}",
+                 is_run=False,
+                 open_browser=False,
+                 on_finished=on_build_done,
+             )
+     def _autopilot_start_run_smoke_test(self, kind: str, target: str, cwd: str):
+         if not self._autopilot_running:
+             return
+         self._autopilot_phase = "verifying_run"
+         self._autopilot_stop_by_verify = False
+         self._autopilot_run_ok_scheduled = False
+         self._autopilot_cancel_verify_timer()
+         self.log_write(f"▶️ [АВТОПИЛОТ] Пробный запуск проекта для проверки ({os.path.basename(target)})...\n", "log_info")
+         def finish_run_success(note: str):
+             if not self._autopilot_running or self._autopilot_phase != "verifying_run":
+                 return
+             self._autopilot_cancel_verify_timer()
+             if self.build_errors:
+                 err_msgs = [f"{e.get('code', '')} {e.get('msg', '')}".strip() for e in self.build_errors[:2]]
+                 self._autopilot_stop_by_verify = True
+                 self.stop_project(silent=True)
+                 self._autopilot_stop_by_verify = False
+                 self._autopilot_fail_step(f"Ошибка при запуске проекта: {' | '.join(err_msgs)}")
+                 return
+             self.log_write(f"✅ [АВТОПИЛОТ] {note} — останавливаю проект и перехожу дальше.\n", "log_ok")
+             self._autopilot_stop_by_verify = True
+             self.stop_project(silent=True)
+             self._autopilot_stop_by_verify = False
+             self._autopilot_complete_current_step()
+         def on_run_ready(url_msg: str):
+             if not self._autopilot_running or self._autopilot_phase != "verifying_run" or self._autopilot_run_ok_scheduled:
+                 return
+             self._autopilot_run_ok_scheduled = True
+             self._autopilot_cancel_verify_timer()
+             self._autopilot_verify_timer_id = self.after(1500, lambda u=url_msg: finish_run_success(f"Проект успешно запустился ({u})"))
+         def on_run_finished(rc: int, err_cnt: int):
+             self._autopilot_cancel_verify_timer()
+             if self._autopilot_stop_by_verify or not self._autopilot_running or self._autopilot_phase != "verifying_run":
+                 return
+             if rc == 0 and err_cnt == 0:
+                 finish_run_success("Проект успешно запустился и корректно завершился (код 0)")
+             else:
+                 err_msgs = [f"{e.get('code', '')} {e.get('msg', '')}".strip() for e in self.build_errors[:3]]
+                 summary = " | ".join(err_msgs) or f"процесс аварийно завершился с кодом {rc}"
+                 self._autopilot_fail_step(f"Ошибка запуска проекта: {summary}")
+         if kind == "dotnet":
+             exe_name = os.path.splitext(os.path.basename(target))[0] + ".exe"
+             try:
+                 flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
+                 subprocess.run(["taskkill", "/F", "/IM", exe_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags)
+             except Exception:
+                 pass
+             self._run_background_cmd(
+                 ["dotnet", "run", "--no-build", "--project", target],
+                 cwd,
+                 f"▶️ Авто-проверка запуска C#: {os.path.basename(target)}",
+                 is_run=True,
+                 open_browser=False,
+                 on_finished=on_run_finished,
+                 on_run_ready=on_run_ready,
+             )
+             self._autopilot_verify_timer_id = self.after(6500, lambda: finish_run_success("Проект стабильно запустился без ошибок"))
+         else:
+             py_exe = os.path.join(cwd, ".venv", "Scripts", "python.exe")
+             if not os.path.isfile(py_exe):
+                 py_exe = sys.executable or "python"
+             self._run_background_cmd(
+                 [py_exe, target],
+                 cwd,
+                 f"▶️ Авто-проверка запуска Python: {os.path.basename(target)}",
+                 is_run=True,
+                 open_browser=False,
+                 on_finished=on_run_finished,
+                 on_run_ready=on_run_ready,
+             )
+             self._autopilot_verify_timer_id = self.after(4500, lambda: finish_run_success("Скрипт Python запустился без ошибок"))
+     def _autopilot_complete_current_step(self):
+         if not self._autopilot_running or self._autopilot_step_idx is None:
+             return
+         idx = self._autopilot_step_idx
+         steps = self._get_active_steps()
+         if idx < len(steps):
+             steps[idx]["status"] = "done"
+             steps[idx]["error"] = ""
+             self._set_active_steps(steps)
+             self.log_write(f"🟢 [АВТОПИЛОТ] ШАГ #{idx + 1} ВЫПОЛНЕН: {steps[idx]['title']}\n", "log_ok")
+         if self._autopilot_pending_commit and self.auto_git_push_var.get():
+             c_title, c_desc = self._autopilot_pending_commit
+             self._autopilot_pending_commit = None
+             self._git_commit_and_push_async(c_title, c_desc, is_auto=True)
+         else:
+             self._autopilot_pending_commit = None
+         self._autopilot_phase = "idle"
+         next_idx = idx + 1
+         self.after(1400, lambda ni=next_idx: self._autopilot_run_step(ni))
+     def _autopilot_fail_step(self, reason: str):
+         self._autopilot_cancel_verify_timer()
+         self._autopilot_clear_pending_prompt()
+         self._autopilot_pending_commit = None
+         self._autopilot_running = False
+         self._autopilot_phase = "idle"
+         idx = self._autopilot_step_idx
+         self._autopilot_step_idx = None
+         steps = self._get_active_steps()
+         if idx is not None and 0 <= idx < len(steps):
+             steps[idx]["status"] = "error"
+             steps[idx]["error"] = reason
+             self._set_active_steps(steps)
+             self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] Ошибка на шаге #{idx + 1} ({steps[idx]['title']}):\n   ↳ {reason}\n", "log_err")
+             self.status_var.set(f"🔴 Автопилот остановлен на шаге #{idx + 1}: {reason[:80]}")
+         else:
+             self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] {reason}\n", "log_err")
+             self.status_var.set(f"🔴 Автопилот остановлен: {reason[:80]}")
+         self.bell()
```

```diff
@@ Изменение #8 @@
- # --- КОЛОНКА 1 (СЛЕВА): ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ VISUAL STUDIO ---
-         left_frame = tk.Frame(main_paned, bg="#1f1f22")
-         main_paned.add(left_frame, minsize=180, width=290, stretch="never")
-         tk.Label(left_frame, text="Обозреватель решений", bg="#2d2d30", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)
-         tree_scroll = ttk.Scrollbar(left_frame)
-         tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
-         self.tree = ttk.Treeview(left_frame, yscrollcommand=tree_scroll.set, show="tree")
-         self.tree.pack(fill=tk.BOTH, expand=True)
-         tree_scroll.config(command=self.tree.yview)
-         self.tree.tag_configure("root_sln", foreground="#ffffff", font=("Segoe UI", 9, "bold"))
-         self.tree.tag_configure("folder", foreground="#dcb67a", font=("Segoe UI", 9))
-         self.tree.tag_configure("file_cs", foreground="#86c691", font=("Segoe UI", 9))
-         self.tree.tag_configure("file_other", foreground="#dcdcdc", font=("Segoe UI", 9))
-         self.tree.tag_configure("file_mod", foreground="#4ec9b0", font=("Segoe UI", 9, "bold"))
-         self.tree.tag_configure("class_node", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
-         self.tree.tag_configure("method", foreground="#dcdcaa", font=("Consolas", 9))
-         self.tree.tag_configure("method_mod", foreground="#ffb86c", background="#3b2e1e", font=("Consolas", 9, "bold"))
-         self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
-         self.tree.bind("<Button-3>", self.on_tree_right_click)
-         self.tree_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
-         self.tree_menu.add_command(label="📄 Копировать весь файл (Путь + Код)", command=lambda: self.copy_selected_item(force_whole_file=True))
-         self.tree_menu.add_command(label="📦 Копировать выбранный класс / метод", command=lambda: self.copy_selected_item(force_whole_file=False))
-         self.tree_menu.add_separator()
-         self.tree_menu.add_command(label="📋 Копировать файл + Шпаргалку ИИ", command=self.copy_selected_file_with_cheatsheet)
+ # --- КОЛОНКА 1 (СЛЕВА): ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ + АВТО-ШАГИ (AUTOPILOT) ---
+         left_frame = tk.Frame(main_paned, bg="#1f1f22")
+         main_paned.add(left_frame, minsize=200, width=300, stretch="never")
+         self.left_paned = tk.PanedWindow(left_frame, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.left_paned.pack(fill=tk.BOTH, expand=True)
+         self.left_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
+         # Верх левой колонки: Обозреватель решений
+         tree_pane = tk.Frame(self.left_paned, bg="#1f1f22")
+         self.left_paned.add(tree_pane, minsize=140, height=420, stretch="always")
+         tk.Label(tree_pane, text="Обозреватель решений", bg="#2d2d30", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)
+         tree_scroll = ttk.Scrollbar(tree_pane)
+         tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.tree = ttk.Treeview(tree_pane, yscrollcommand=tree_scroll.set, show="tree")
+         self.tree.pack(fill=tk.BOTH, expand=True)
+         tree_scroll.config(command=self.tree.yview)
+         self.tree.tag_configure("root_sln", foreground="#ffffff", font=("Segoe UI", 9, "bold"))
+         self.tree.tag_configure("folder", foreground="#dcb67a", font=("Segoe UI", 9))
+         self.tree.tag_configure("file_cs", foreground="#86c691", font=("Segoe UI", 9))
+         self.tree.tag_configure("file_other", foreground="#dcdcdc", font=("Segoe UI", 9))
+         self.tree.tag_configure("file_mod", foreground="#4ec9b0", font=("Segoe UI", 9, "bold"))
+         self.tree.tag_configure("class_node", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
+         self.tree.tag_configure("method", foreground="#dcdcaa", font=("Consolas", 9))
+         self.tree.tag_configure("method_mod", foreground="#ffb86c", background="#3b2e1e", font=("Consolas", 9, "bold"))
+         self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
+         self.tree.bind("<Button-3>", self.on_tree_right_click)
+         self.tree_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.tree_menu.add_command(label="📄 Копировать весь файл (Путь + Код)", command=lambda: self.copy_selected_item(force_whole_file=True))
+         self.tree_menu.add_command(label="📦 Копировать выбранный класс / метод", command=lambda: self.copy_selected_item(force_whole_file=False))
+         self.tree_menu.add_separator()
+         self.tree_menu.add_command(label="📋 Копировать файл + Шпаргалку ИИ", command=self.copy_selected_file_with_cheatsheet)
+         # Низ левой колонки: Авто-шаги (Autopilot)
+         steps_pane = tk.Frame(self.left_paned, bg="#1b1c20")
+         self.left_paned.add(steps_pane, minsize=140, height=260, stretch="never")
+         st_hdr = tk.Frame(steps_pane, bg="#252730")
+         st_hdr.pack(side=tk.TOP, fill=tk.X)
+         self.steps_title_lbl = tk.Label(st_hdr, text="🤖 АВТО-ШАГИ (0/0)", bg="#252730", fg="#4ec9b0", font=("Segoe UI", 8, "bold"), anchor="w", padx=8, pady=5)
+         self.steps_title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
+         self.bridge_status_lbl = tk.Label(st_hdr, text="⚪ Нет моста", bg="#252730", fg="#8b949e", font=("Segoe UI", 7, "bold"), padx=6)
+         self.bridge_status_lbl.pack(side=tk.RIGHT)
+         st_bar1 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=3)
+         st_bar1.pack(side=tk.TOP, fill=tk.X)
+         s_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 6, "pady": 2, "cursor": "hand2"}
+         tk.Button(st_bar1, text="▶ Старт", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=self.start_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(st_bar1, text="⏹ Стоп", bg="#8c2323", fg="white", activebackground="#b02c2c", command=self.stop_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(st_bar1, text="📥 Буфер", bg="#0f7474", fg="white", activebackground="#159191", command=self.import_steps_from_clipboard, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Button(st_bar1, text="📝 План", bg="#433866", fg="white", activebackground="#554780", command=self.copy_plan_prompt, **s_bs).pack(side=tk.LEFT)
+         st_bar2 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=2)
+         st_bar2.pack(side=tk.TOP, fill=tk.X)
+         tk.Label(st_bar2, text="Тест:", bg="#1f2127", fg="#aaaaaa", font=("Segoe UI", 7, "bold")).pack(side=tk.LEFT, padx=(0, 3))
+         verify_cb = ttk.Combobox(
+             st_bar2,
+             textvariable=self.step_verify_mode_var,
+             values=("Сборка + запуск", "Только сборка", "Без проверки"),
+             state="readonly",
+             width=15,
+             font=("Segoe UI", 8),
+         )
+         verify_cb.pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(st_bar2, text="🗑", bg="#30343e", fg="#ffaaaa", activebackground="#4b2929", command=self._clear_all_steps, **s_bs).pack(side=tk.RIGHT)
+         tk.Button(st_bar2, text="➕", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self._add_step_dialog, **s_bs).pack(side=tk.RIGHT, padx=(0, 3))
+         st_scroll = ttk.Scrollbar(steps_pane)
+         st_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.steps_tree = ttk.Treeview(steps_pane, yscrollcommand=st_scroll.set, show="tree")
+         self.steps_tree.pack(fill=tk.BOTH, expand=True)
+         st_scroll.config(command=self.steps_tree.yview)
+         self.steps_tree.tag_configure("step_pending", foreground="#cccccc", font=("Segoe UI", 8))
+         self.steps_tree.tag_configure("step_running", foreground="#ffd166", background="#3b3214", font=("Segoe UI", 8, "bold"))
+         self.steps_tree.tag_configure("step_done", foreground="#7ee787", background="#183323", font=("Segoe UI", 8, "bold"))
+         self.steps_tree.tag_configure("step_error", foreground="#ff7b72", background="#3d1c1e", font=("Segoe UI", 8, "bold"))
+         self.steps_tree.bind("<<TreeviewSelect>>", self._on_step_select)
+         self.steps_tree.bind("<Double-1>", self._on_step_double_click)
+         self.steps_tree.bind("<Button-3>", self._on_step_right_click)
+         self.steps_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         self.steps_menu.add_command(label="▶ Запустить с этого шага", command=lambda: self.start_autopilot(self._get_selected_step_index()))
+         self.steps_menu.add_command(label="✏️ Редактировать шаг", command=self._on_step_double_click)
+         self.steps_menu.add_separator()
+         self.steps_menu.add_command(label="↻ Сбросить статус (в ожидание)", command=lambda: self._set_step_status("pending"))
+         self.steps_menu.add_command(label="🟢 Отметить выполненным", command=lambda: self._set_step_status("done"))
+         self.steps_menu.add_separator()
+         self.steps_menu.add_command(label="⬆️ Поднять выше", command=lambda: self._move_step(-1))
+         self.steps_menu.add_command(label="⬇️ Опустить ниже", command=lambda: self._move_step(1))
+         self.steps_menu.add_command(label="🗑 Удалить шаг", command=self._delete_step)
```

```diff
@@ Изменение #9 @@
- def _load_config(self):
-         cur = os.path.abspath(".")
-         if os.path.exists(CONFIG_FILE):
-             try:
-                 with open(CONFIG_FILE, "r", encoding="utf-8") as f:
-                     d = json.load(f)
-                     self.projects = [p for p in d.get("projects", []) if os.path.isdir(p)]
-                     self.active_project = d.get("active")
-                     self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.auto_git_push_var.set(d.get("auto_git_push", False))
-                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
-                     self.auto_git_tags_var.set(d.get("auto_git_tags", False))
-                     self.search_case_var.set(d.get("search_case", False))
-                     self.search_whole_var.set(d.get("search_whole", False))
-                     self.smart_search_var.set(d.get("smart_search", True))
-                     self._saved_contexts = d.get("selected_contexts", {})
-                     self.github_auth_mode = d.get("github_auth_mode", "browser")
-                     self.github_token = d.get("github_token", "")
-                     self.github_user = d.get("github_user", "")
-                     self.github_email = d.get("github_email", "")
-                     self._saved_layout = {
-                         "geometry": d.get("geometry"),
-                         "zoomed": d.get("zoomed", False),
-                         "left_width": d.get("left_width", 290),
-                         "right_width": d.get("right_width", 320),
-                         "log_height": d.get("log_height", 210),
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
-         self.after(120, self._restore_sashes)
-         self.after(400, self._restore_sashes)
+ def _load_config(self):
+         cur = os.path.abspath(".")
+         legacy_push, legacy_pull, legacy_tags = False, True, False
+         self._suppress_pref_save = True
+         try:
+             if os.path.exists(CONFIG_FILE):
+                 try:
+                     with open(CONFIG_FILE, "r", encoding="utf-8") as f:
+                         d = json.load(f)
+                         self.projects = [p for p in d.get("projects", []) if os.path.isdir(p)]
+                         self.active_project = d.get("active")
+                         self.auto_apply_var.set(d.get("auto_apply", True))
+                         legacy_push = bool(d.get("auto_git_push", False))
+                         legacy_pull = bool(d.get("auto_git_pull", True))
+                         legacy_tags = bool(d.get("auto_git_tags", False))
+                         raw_prefs = d.get("project_git_prefs", {})
+                         if isinstance(raw_prefs, dict):
+                             self._project_git_prefs = {
+                                 self._norm_proj_key(k): dict(v)
+                                 for k, v in raw_prefs.items()
+                                 if isinstance(v, dict)
+                             }
+                         raw_steps = d.get("project_steps", {})
+                         if isinstance(raw_steps, dict):
+                             self._project_steps = {}
+                             for k, st_list in raw_steps.items():
+                                 if isinstance(st_list, list):
+                                     cleaned = []
+                                     for st in st_list:
+                                         if isinstance(st, dict) and st.get("title"):
+                                             sc = dict(st)
+                                             if sc.get("status") == "running":
+                                                 sc["status"] = "pending"
+                                             cleaned.append(sc)
+                                     self._project_steps[self._norm_proj_key(k)] = cleaned
+                         v_mode = d.get("step_verify_mode", "Сборка + запуск")
+                         if v_mode in ("Сборка + запуск", "Только сборка", "Без проверки"):
+                             self.step_verify_mode_var.set(v_mode)
+                         self.search_case_var.set(d.get("search_case", False))
+                         self.search_whole_var.set(d.get("search_whole", False))
+                         self.smart_search_var.set(d.get("smart_search", True))
+                         self._saved_contexts = d.get("selected_contexts", {})
+                         self.github_auth_mode = d.get("github_auth_mode", "browser")
+                         self.github_token = d.get("github_token", "")
+                         self.github_user = d.get("github_user", "")
+                         self.github_email = d.get("github_email", "")
+                         self._saved_layout = {
+                             "geometry": d.get("geometry"),
+                             "zoomed": d.get("zoomed", False),
+                             "left_width": d.get("left_width", 300),
+                             "right_width": d.get("right_width", 320),
+                             "log_height": d.get("log_height", 210),
+                             "steps_height": d.get("steps_height", 260),
+                         }
+                 except Exception:
+                     pass
+         finally:
+             self._suppress_pref_save = False
+         if not self.projects:
+             self.projects.append(cur)
+         if not self.active_project or self.active_project not in self.projects:
+             self.active_project = self.projects[0]
+         self._load_project_git_prefs(self.active_project, legacy_push, legacy_pull, legacy_tags)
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
+         self._refresh_steps_tree()
+         self.after(120, self._restore_sashes)
+         self.after(400, self._restore_sashes)
```

```diff
@@ Изменение #10 @@
- def _on_sash_dragged(self):
-         """Запоминаем ширину/высоту панелей ТОЛЬКО когда пользователь сам двигает разделитель."""
-         if self.active_view_mode != "code" or not self._layout_restored or self.winfo_width() <= 500:
-             return
-         try:
-             total_w = self.main_paned.winfo_width()
-             total_h = self.center_paned.winfo_height()
-             s0 = self.main_paned.sash_coord(0)[0]
-             s1 = self.main_paned.sash_coord(1)[0]
-             sc = self.center_paned.sash_coord(0)[1]
-             self._saved_layout["left_width"] = max(180, s0)
-             self._saved_layout["right_width"] = max(180, total_w - s1)
-             self._saved_layout["log_height"] = max(110, total_h - sc)
-             self._save_config()
-         except Exception:
-             pass
-     def _restore_sashes(self):
-         if self.active_view_mode != "code":
-             return
-         self.update_idletasks()
-         try:
-             total_w = self.main_paned.winfo_width()
-             total_h = self.center_paned.winfo_height()
-             if total_w > 500 and total_h > 300:
-                 lw = max(180, min(int(self._saved_layout.get("left_width") or 290), total_w - 420))
-                 rw = max(180, min(int(self._saved_layout.get("right_width") or 320), total_w - lw - 240))
-                 lh = max(110, min(int(self._saved_layout.get("log_height") or 210), total_h - 180))
-                 self.main_paned.sash_place(0, lw, 0)
-                 self.main_paned.sash_place(1, total_w - rw, 0)
-                 self.center_paned.sash_place(0, 0, total_h - lh)
-                 self._layout_restored = True
-         except Exception:
-             pass
-     def _save_config(self):
-         try:
-             if self._layout_restored and self.winfo_width() > 500:
-                 is_zoomed = (self.state() == "zoomed")
-                 self._saved_layout["zoomed"] = is_zoomed
-                 if not is_zoomed:
-                     self._saved_layout["geometry"] = self.geometry()
-             data = {
-                 "projects": self.projects,
-                 "active": self.active_project,
-                 "auto_apply": self.auto_apply_var.get(),
-                 "auto_git_push": self.auto_git_push_var.get(),
-                 "auto_git_pull": self.auto_git_pull_var.get(),
-                 "auto_git_tags": self.auto_git_tags_var.get(),
-                 "search_case": self.search_case_var.get(),
-                 "search_whole": self.search_whole_var.get(),
-                 "smart_search": self.smart_search_var.get(),
-                 "selected_contexts": self._saved_contexts,
-                 "github_auth_mode": self.github_auth_mode,
-                 "github_token": self.github_token,
-                 "github_user": self.github_user,
-                 "github_email": self.github_email,
-                 "geometry": self._saved_layout.get("geometry"),
-                 "zoomed": self._saved_layout.get("zoomed", False),
-                 "left_width": self._saved_layout.get("left_width", 290),
-                 "right_width": self._saved_layout.get("right_width", 320),
-                 "log_height": self._saved_layout.get("log_height", 210),
-             }
-             with open(CONFIG_FILE, "w", encoding="utf-8") as f:
-                 json.dump(data, f, ensure_ascii=False, indent=2)
-         except Exception:
-             pass
-     def _on_close(self):
-         self.stop_project(silent=True)
-         self._save_config()
-         self.destroy()
+ def _on_sash_dragged(self):
+         """Запоминаем ширину/высоту панелей ТОЛЬКО когда пользователь сам двигает разделитель."""
+         if self.active_view_mode != "code" or not self._layout_restored or self.winfo_width() <= 500:
+             return
+         try:
+             total_w = self.main_paned.winfo_width()
+             total_h = self.center_paned.winfo_height()
+             s0 = self.main_paned.sash_coord(0)[0]
+             s1 = self.main_paned.sash_coord(1)[0]
+             sc = self.center_paned.sash_coord(0)[1]
+             self._saved_layout["left_width"] = max(200, s0)
+             self._saved_layout["right_width"] = max(180, total_w - s1)
+             self._saved_layout["log_height"] = max(110, total_h - sc)
+             left_h = self.left_paned.winfo_height()
+             if left_h > 260:
+                 sl = self.left_paned.sash_coord(0)[1]
+                 self._saved_layout["steps_height"] = max(140, left_h - sl)
+             self._save_config()
+         except Exception:
+             pass
+     def _restore_sashes(self):
+         if self.active_view_mode != "code":
+             return
+         self.update_idletasks()
+         try:
+             total_w = self.main_paned.winfo_width()
+             total_h = self.center_paned.winfo_height()
+             if total_w > 500 and total_h > 300:
+                 lw = max(200, min(int(self._saved_layout.get("left_width") or 300), total_w - 420))
+                 rw = max(180, min(int(self._saved_layout.get("right_width") or 320), total_w - lw - 240))
+                 lh = max(110, min(int(self._saved_layout.get("log_height") or 210), total_h - 180))
+                 self.main_paned.sash_place(0, lw, 0)
+                 self.main_paned.sash_place(1, total_w - rw, 0)
+                 self.center_paned.sash_place(0, 0, total_h - lh)
+                 left_h = self.left_paned.winfo_height()
+                 if left_h > 280:
+                     sh = max(140, min(int(self._saved_layout.get("steps_height") or 260), left_h - 140))
+                     self.left_paned.sash_place(0, 0, left_h - sh)
+                 self._layout_restored = True
+         except Exception:
+             pass
+     def _save_config(self):
+         try:
+             if self._layout_restored and self.winfo_width() > 500:
+                 is_zoomed = (self.state() == "zoomed")
+                 self._saved_layout["zoomed"] = is_zoomed
+                 if not is_zoomed:
+                     self._saved_layout["geometry"] = self.geometry()
+             if self.active_project and not self._suppress_pref_save:
+                 self._project_git_prefs[self._norm_proj_key(self.active_project)] = {
+                     "auto_git_push": self.auto_git_push_var.get(),
+                     "auto_git_pull": self.auto_git_pull_var.get(),
+                     "auto_git_tags": self.auto_git_tags_var.get(),
+                 }
+             data = {
+                 "projects": self.projects,
+                 "active": self.active_project,
+                 "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
+                 "auto_git_tags": self.auto_git_tags_var.get(),
+                 "project_git_prefs": self._project_git_prefs,
+                 "project_steps": self._project_steps,
+                 "step_verify_mode": self.step_verify_mode_var.get(),
+                 "search_case": self.search_case_var.get(),
+                 "search_whole": self.search_whole_var.get(),
+                 "smart_search": self.smart_search_var.get(),
+                 "selected_contexts": self._saved_contexts,
+                 "github_auth_mode": self.github_auth_mode,
+                 "github_token": self.github_token,
+                 "github_user": self.github_user,
+                 "github_email": self.github_email,
+                 "geometry": self._saved_layout.get("geometry"),
+                 "zoomed": self._saved_layout.get("zoomed", False),
+                 "left_width": self._saved_layout.get("left_width", 300),
+                 "right_width": self._saved_layout.get("right_width", 320),
+                 "log_height": self._saved_layout.get("log_height", 210),
+                 "steps_height": self._saved_layout.get("steps_height", 260),
+             }
+             with open(CONFIG_FILE, "w", encoding="utf-8") as f:
+                 json.dump(data, f, ensure_ascii=False, indent=2)
+         except Exception:
+             pass
+     def _on_close(self):
+         self.stop_autopilot(silent=True)
+         self.stop_project(silent=True)
+         self._save_config()
+         self.destroy()
```

```diff
@@ Изменение #11 @@
- def switch_project(self, proj_path):
-         self.active_project = proj_path
-         self.modified_methods.clear()
-         self.modified_files.clear()
-         self.file_diffs.clear()
-         self.last_ai_commit_title = ""
-         self.last_ai_commit_desc = ""
-         self._git_branch_filter = None
-         self._git_selected_sha = None
-         self._git_show_local_changes = False
-         self.search_var.set("")
-         self._update_git_pull_button_ui(conflicts=0, behind=0)
-         self._save_config()
-         self._render_project_tabs()
-         self.reload_project()
-         if self.active_view_mode == "git":
-             self.refresh_git_fork_view()
-         self.status_var.set(f"Активный проект: {proj_path}")
-         self.after(400, lambda: self._git_sync_pull_async(is_auto=True, silent_auth=True))
+ def switch_project(self, proj_path):
+         if self._autopilot_running and self._norm_proj_key(proj_path) != self._norm_proj_key(self.active_project):
+             self.stop_autopilot(silent=True)
+         self.active_project = proj_path
+         self._load_project_git_prefs(proj_path)
+         self.modified_methods.clear()
+         self.modified_files.clear()
+         self.file_diffs.clear()
+         self.last_ai_commit_title = ""
+         self.last_ai_commit_desc = ""
+         self._git_branch_filter = None
+         self._git_selected_sha = None
+         self._git_show_local_changes = False
+         self.search_var.set("")
+         self._update_git_pull_button_ui(conflicts=0, behind=0)
+         self._save_config()
+         self._render_project_tabs()
+         self.reload_project()
+         self._refresh_steps_tree()
+         if self.active_view_mode == "git":
+             self.refresh_git_fork_view()
+         self.status_var.set(f"Активный проект: {proj_path}")
+         if self.auto_git_pull_var.get():
+             self.after(400, lambda: self._git_sync_pull_async(is_auto=True, silent_auth=True))
```

```diff
@@ Изменение #12 @@
- def _parse_process_line(self, line: str, base_dir: str, is_run: bool):
-         clean = line.rstrip("\r\n")
-         if not clean.strip():
-             return
-         m_cs = re.match(r'^\s*(.+?)\((\d+)(?:,(\d+))?\)\s*:\s*(error)\s+([A-Z0-9]+)\s*:\s*(.+?)(?:\s+\[[^\]]+\.csproj\])?$', clean, re.IGNORECASE)
-         if m_cs:
-             fpath, ln, col, _, code, msg = m_cs.groups()
-             rel_f = self._resolve_abs_to_rel(fpath, base_dir)
-             self._add_build_error(code.upper(), rel_f, int(ln), int(col or 0), msg.strip())
-             self.log_write(clean + "\n", "log_err")
-             return
-         m_msb = re.match(r'^\s*([^:]+)\s*:\s*error\s+([A-Z0-9]+)\s*:\s*(.+)$', clean, re.IGNORECASE)
-         if m_msb:
-             _, code, msg = m_msb.groups()
-             self._add_build_error(code.upper(), "", 0, 0, msg.strip())
-             self.log_write(clean + "\n", "log_err")
-             return
-         m_rt = re.search(r'\bin\s+(.+?\.(?:cs|cshtml)):line\s+(\d+)', clean)
-         if m_rt:
-             rel_f = self._resolve_abs_to_rel(m_rt.group(1), base_dir)
-             self._add_build_error("RUNTIME", rel_f, int(m_rt.group(2)), 0, clean.strip())
-             self.log_write(clean + "\n", "log_err")
-             return
-         m_py = re.match(r'^\s*File\s+"([^"]+)",\s+line\s+(\d+)', clean)
-         if m_py:
-             rel_f = self._resolve_abs_to_rel(m_py.group(1), base_dir)
-             self._add_build_error("PYTHON", rel_f, int(m_py.group(2)), 0, clean.strip())
-             self.log_write(clean + "\n", "log_err")
-             return
-         if re.search(r'\b(Unhandled exception|fail:|SyntaxError|Exception:|Error:)\b', clean, re.IGNORECASE) and not clean.strip().startswith("0 Error"):
-             if "fail:" in clean.lower() or "unhandled exception" in clean.lower() or "syntaxerror" in clean.lower():
-                 self._add_build_error("EXCEPTION", "", 0, 0, clean.strip())
-                 self.log_write(clean + "\n", "log_err")
-                 return
-         if is_run and not self._opened_run_url:
-             m_url = re.search(r'Now listening on:\s*(https?://[^\s]+)', clean, re.IGNORECASE)
-             if m_url:
-                 url = m_url.group(1).strip()
-                 self._opened_run_url = True
-                 self.log_write(f"🌐 Сервер запущен! Открываю {url}\n", "log_ok")
-                 self.status_var.set(f"▶️ Сервер работает: {url} (для остановки нажмите ⏹ Стоп)")
-                 webbrowser.open(url)
-                 return
-         tag = "log_ok" if ("Build succeeded" in clean or "Сборка успешно завершена" in clean) else ""
-         self.log_write(clean + "\n", tag)
-     def _run_background_cmd(self, cmd: list[str], cwd: str, title: str, is_run: bool = False):
-         self.stop_project(silent=True)
-         self.clear_errors()
-         self._opened_run_url = False
-         now_t = datetime.now().strftime("%H:%M:%S")
-         if self.log_box.get("1.0", tk.END).strip():
-             self.log_write("\n" + "═" * 60 + "\n", "log_head")
-         self.log_write(f"🕒 [{now_t}] {title}\n$ {' '.join(cmd)}\n", "log_head")
-         self.status_var.set(f"⏳ {title}...")
-         def worker():
-             flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
-             env = os.environ.copy()
-             env["PYTHONUNBUFFERED"] = "1"
-             env["DOTNET_CLI_UI_LANGUAGE"] = "en"
-             try:
-                 proc = subprocess.Popen(
-                     cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
-                     text=True, encoding="utf-8", errors="replace",
-                     creationflags=flags, env=env
-                 )
-                 self.run_proc = proc
-                 for raw_line in iter(proc.stdout.readline, ""):
-                     self.after(0, lambda l=raw_line: self._parse_process_line(l, cwd, is_run))
-                 rc = proc.wait()
-                 self.run_proc = None
-                 def on_done():
-                     if rc == 0 and not self.build_errors:
-                         self.err_box.insert(tk.END, "✅ Ошибок нет! Сборка прошла успешно.\n", "err_ok")
-                         self.log_write("✅ Готово (код выхода: 0)\n", "log_ok")
-                         self.status_var.set(f"✅ {title} — успешно! Ошибок: 0")
-                     else:
-                         self.log_write(f"⛔ Завершено с кодом: {rc} (Ошибок: {len(self.build_errors)})\n", "log_err")
-                         self.status_var.set(f"🔴 {title} — найдено ошибок: {len(self.build_errors)} (можно скопировать для ИИ)")
-                 self.after(0, on_done)
-             except FileNotFoundError:
-                 self.after(0, lambda: self._add_build_error("ENV", "", 0, 0, f"Не найдена команда '{cmd[0]}'. Убедитесь, что .NET SDK / Python установлен в PATH."))
-             except Exception as ex:
-                 self.after(0, lambda e=str(ex): self._add_build_error("RUN", "", 0, 0, e))
-         threading.Thread(target=worker, daemon=True).start()
+ def _parse_process_line(self, line: str, base_dir: str, is_run: bool, open_browser: bool = True, on_run_ready=None):
+         clean = line.rstrip("\r\n")
+         if not clean.strip():
+             return
+         m_cs = re.match(r'^\s*(.+?)\((\d+)(?:,(\d+))?\)\s*:\s*(error)\s+([A-Z0-9]+)\s*:\s*(.+?)(?:\s+\[[^\]]+\.csproj\])?$', clean, re.IGNORECASE)
+         if m_cs:
+             fpath, ln, col, _, code, msg = m_cs.groups()
+             rel_f = self._resolve_abs_to_rel(fpath, base_dir)
+             self._add_build_error(code.upper(), rel_f, int(ln), int(col or 0), msg.strip())
+             self.log_write(clean + "\n", "log_err")
+             return
+         m_msb = re.match(r'^\s*([^:]+)\s*:\s*error\s+([A-Z0-9]+)\s*:\s*(.+)$', clean, re.IGNORECASE)
+         if m_msb:
+             _, code, msg = m_msb.groups()
+             self._add_build_error(code.upper(), "", 0, 0, msg.strip())
+             self.log_write(clean + "\n", "log_err")
+             return
+         m_rt = re.search(r'\bin\s+(.+?\.(?:cs|cshtml)):line\s+(\d+)', clean)
+         if m_rt:
+             rel_f = self._resolve_abs_to_rel(m_rt.group(1), base_dir)
+             self._add_build_error("RUNTIME", rel_f, int(m_rt.group(2)), 0, clean.strip())
+             self.log_write(clean + "\n", "log_err")
+             return
+         m_py = re.match(r'^\s*File\s+"([^"]+)",\s+line\s+(\d+)', clean)
+         if m_py:
+             rel_f = self._resolve_abs_to_rel(m_py.group(1), base_dir)
+             self._add_build_error("PYTHON", rel_f, int(m_py.group(2)), 0, clean.strip())
+             self.log_write(clean + "\n", "log_err")
+             return
+         if re.search(
+             r'\b(Unhandled exception|fail:|crit:|SyntaxError|IndentationError|ImportError|ModuleNotFoundError|NameError|AttributeError|TypeError|ValueError|RuntimeError|TclError|Exception:|Error:)\b',
+             clean,
+             re.IGNORECASE,
+         ) and not clean.strip().startswith("0 Error"):
+             low_c = clean.lower()
+             if any(k in low_c for k in ("fail:", "crit:", "unhandled exception", "syntaxerror", "indentationerror", "importerror", "modulenotfounderror", "nameerror", "attributeerror", "typeerror", "valueerror", "runtimeerror", "tclerror")):
+                 self._add_build_error("EXCEPTION", "", 0, 0, clean.strip())
+                 self.log_write(clean + "\n", "log_err")
+                 return
+         if is_run and not self._opened_run_url:
+             m_url = re.search(r'Now listening on:\s*(https?://[^\s]+)', clean, re.IGNORECASE)
+             if m_url:
+                 url = m_url.group(1).strip()
+                 self._opened_run_url = True
+                 self.log_write(f"🌐 Сервер запущен! {url}\n", "log_ok")
+                 self.status_var.set(f"▶️ Сервер работает: {url} (для остановки нажмите ⏹ Стоп)")
+                 if open_browser:
+                     webbrowser.open(url)
+                 if on_run_ready:
+                     on_run_ready(url)
+                 return
+             if "application started." in clean.lower() and on_run_ready:
+                 self._opened_run_url = True
+                 on_run_ready("Application started")
+                 return
+         tag = "log_ok" if ("Build succeeded" in clean or "Сборка успешно завершена" in clean) else ""
+         self.log_write(clean + "\n", tag)
+     def _run_background_cmd(
+         self,
+         cmd: list[str],
+         cwd: str,
+         title: str,
+         is_run: bool = False,
+         open_browser: bool = True,
+         on_finished=None,
+         on_run_ready=None,
+     ):
+         self.stop_project(silent=True)
+         self.clear_errors()
+         self._opened_run_url = False
+         now_t = datetime.now().strftime("%H:%M:%S")
+         if self.log_box.get("1.0", tk.END).strip():
+             self.log_write("\n" + "═" * 60 + "\n", "log_head")
+         self.log_write(f"🕒 [{now_t}] {title}\n$ {' '.join(cmd)}\n", "log_head")
+         self.status_var.set(f"⏳ {title}...")
+         def worker():
+             flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
+             env = os.environ.copy()
+             env["PYTHONUNBUFFERED"] = "1"
+             env["DOTNET_CLI_UI_LANGUAGE"] = "en"
+             try:
+                 proc = subprocess.Popen(
+                     cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
+                     text=True, encoding="utf-8", errors="replace",
+                     creationflags=flags, env=env
+                 )
+                 self.run_proc = proc
+                 for raw_line in iter(proc.stdout.readline, ""):
+                     self.after(0, lambda l=raw_line: self._parse_process_line(l, cwd, is_run, open_browser=open_browser, on_run_ready=on_run_ready))
+                 rc = proc.wait()
+                 self.run_proc = None
+                 def on_done():
+                     if rc == 0 and not self.build_errors:
+                         self.err_box.insert(tk.END, "✅ Ошибок нет! Сборка прошла успешно.\n", "err_ok")
+                         self.log_write("✅ Готово (код выхода: 0)\n", "log_ok")
+                         self.status_var.set(f"✅ {title} — успешно! Ошибок: 0")
+                     elif not self._autopilot_stop_by_verify:
+                         self.log_write(f"⛔ Завершено с кодом: {rc} (Ошибок: {len(self.build_errors)})\n", "log_err")
+                         self.status_var.set(f"🔴 {title} — найдено ошибок: {len(self.build_errors)} (можно скопировать для ИИ)")
+                     if on_finished:
+                         on_finished(rc, len(self.build_errors))
+                 self.after(0, on_done)
+             except FileNotFoundError:
+                 def on_fnf():
+                     self._add_build_error("ENV", "", 0, 0, f"Не найдена команда '{cmd[0]}'. Убедитесь, что .NET SDK / Python установлен в PATH.")
+                     if on_finished:
+                         on_finished(-1, len(self.build_errors))
+                 self.after(0, on_fnf)
+             except Exception as ex:
+                 def on_ex(e=str(ex)):
+                     self._add_build_error("RUN", "", 0, 0, e)
+                     if on_finished:
+                         on_finished(-2, len(self.build_errors))
+                 self.after(0, on_ex)
+         threading.Thread(target=worker, daemon=True).start()
```

```diff
@@ Изменение #13 @@
- applied, already, failed, log_entries, failed_files = 0, 0, 0, [], set()
-         if switched_to:
-             log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))
+ applied, already, failed, log_entries, failed_files, fail_reasons = 0, 0, 0, [], set(), []
+         if switched_to:
+             log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))
```

```diff
@@ Изменение #14 @@
- if not is_alr:
-                         failed += 1
-                         if hint:
-                             failed_files.add(hint)
-                         log_entries.append((f"❌ #{i} {f'[{hint}] ' if hint else ''}— НЕ ПРИМЕНЕН!\n", "log_err"))
-                         log_entries.append((f"   ↳ Причина: {self._diagnose_failure(hint, s_clean, r_clean, files_content)}\n", "log_reason"))
-         else:
-             all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
-             if not all_defs:
-                 now_t = datetime.now().strftime("%H:%M:%S")
-                 self.log_write(f"\n🕒 [{now_t}] ❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
-                 return
-             log_entries.append(("🧠 УМНАЯ ЗАМЕНА ЦЕЛЫХ КЛАССОВ / ФУНКЦИЙ\n", "log_head"))
-             for idx, d in enumerate(all_defs, 1):
-                 match_info = None
-                 for fname, struct in self.struct_cache.items():
-                     for item in struct:
-                         if item['raw_name'] == d['name'] and item['kind'] == d['kind']:
-                             match_info = (fname, item)
-                             break
-                     if match_info:
-                         break
-                 if not match_info:
-                     failed += 1
-                     log_entries.append((f"❌ #{idx} [{d['kind']} {d['name']}] — НЕ НАЙДЕН в проекте!\n", "log_err"))
-                     continue
+ if not is_alr:
+                         failed += 1
+                         if hint:
+                             failed_files.add(hint)
+                         diag_reason = self._diagnose_failure(hint, s_clean, r_clean, files_content)
+                         fail_reasons.append(f"{hint or f'блок #{i}'}: {diag_reason}")
+                         log_entries.append((f"❌ #{i} {f'[{hint}] ' if hint else ''}— НЕ ПРИМЕНЕН!\n", "log_err"))
+                         log_entries.append((f"   ↳ Причина: {diag_reason}\n", "log_reason"))
+         else:
+             all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
+             if not all_defs:
+                 now_t = datetime.now().strftime("%H:%M:%S")
+                 self.log_write(f"\n🕒 [{now_t}] ❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
+                 res_empty = {"applied": 0, "already": 0, "failed": 1, "errors": ["В ответе нет ни блоков SEARCH/REPLACE, ни классов/функций."]}
+                 if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+                     self._autopilot_on_apply_finished(res_empty)
+                 return res_empty
+             log_entries.append(("🧠 УМНАЯ ЗАМЕНА ЦЕЛЫХ КЛАССОВ / ФУНКЦИЙ\n", "log_head"))
+             for idx, d in enumerate(all_defs, 1):
+                 match_info = None
+                 for fname, struct in self.struct_cache.items():
+                     for item in struct:
+                         if item['raw_name'] == d['name'] and item['kind'] == d['kind']:
+                             match_info = (fname, item)
+                             break
+                     if match_info:
+                         break
+                 if not match_info:
+                     failed += 1
+                     fail_reasons.append(f"{d['kind']} {d['name']} не найден в проекте")
+                     log_entries.append((f"❌ #{idx} [{d['kind']} {d['name']}] — НЕ НАЙДЕН в проекте!\n", "log_err"))
+                     continue
```

```diff
@@ Изменение #15 @@
- self.reload_project()
-         if self.file_diffs:
-             self.open_changes_log_here()
-         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
-         if self.modified_files and self.auto_git_push_var.get():
-             self._git_commit_and_push_async(commit_title, commit_desc, is_auto=True)
+ self.reload_project()
+         if self.file_diffs:
+             self.open_changes_log_here()
+         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
+         result_info = {
+             "applied": applied,
+             "already": already,
+             "failed": failed,
+             "errors": fail_reasons,
+             "modified_files": sorted(self.modified_files),
+             "commit_title": commit_title,
+             "commit_desc": commit_desc,
+         }
+         if self._autopilot_running and self._autopilot_phase == "waiting_ai":
+             self._autopilot_on_apply_finished(result_info)
+         elif self.modified_files and self.auto_git_push_var.get():
+             self._git_commit_and_push_async(commit_title, commit_desc, is_auto=True)
+         return result_info
```

---

## ⚡ Изменения от 2026-12-19 15:29:27
**Коммит:** Автоматическая генерация и отправка Git-тегов (Tags) на GitHub
> Добавлен переключатель «Авто-Tags» на панели, в настройках GitHub и окне коммита с сохранением в конфиг, а также автогенерация версий тегов (v1.0.x) и их отправка на GitHub при Push.
**Файлы (1):** main.py | **Применено:** 12 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.auto_git_push_var = tk.BooleanVar(value=False)
-         self.auto_git_pull_var = tk.BooleanVar(value=True)
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.auto_git_push_var = tk.BooleanVar(value=False)
+         self.auto_git_pull_var = tk.BooleanVar(value=True)
+         self.auto_git_tags_var = tk.BooleanVar(value=False)
```

```diff
@@ Изменение #2 @@
- for var in (
-             self.auto_apply_var,
-             self.auto_git_push_var,
-             self.auto_git_pull_var,
-             self.search_case_var,
-             self.search_whole_var,
-             self.smart_search_var,
-         ):
+ for var in (
+             self.auto_apply_var,
+             self.auto_git_push_var,
+             self.auto_git_pull_var,
+             self.auto_git_tags_var,
+             self.search_case_var,
+             self.search_whole_var,
+             self.smart_search_var,
+         ):
```

```diff
@@ Изменение #3 @@
- tk.Checkbutton(g3_r2, text="Авто-Push", variable=self.auto_git_push_var, fg="#7ee787", **cb_st).pack(side=tk.LEFT, padx=(0, 4))
-         tk.Checkbutton(g3_r2, text="Авто-Pull", variable=self.auto_git_pull_var, fg="#9cdcfe", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
-         self.github_btn = tk.Button(g3_r2, text="🐙 GitHub", bg="#30343e", fg="#ffffff", activebackground="#3e4350", command=self.open_github_settings_dialog, **bs)
+ tk.Checkbutton(g3_r2, text="Авто-Push", variable=self.auto_git_push_var, fg="#7ee787", **cb_st).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Checkbutton(g3_r2, text="Авто-Pull", variable=self.auto_git_pull_var, fg="#9cdcfe", **cb_st).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Checkbutton(g3_r2, text="🏷️ Авто-Tags", variable=self.auto_git_tags_var, fg="#f2cc60", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
+         self.github_btn = tk.Button(g3_r2, text="🐙 GitHub", bg="#30343e", fg="#ffffff", activebackground="#3e4350", command=self.open_github_settings_dialog, **bs)
```

```diff
@@ Изменение #4 @@
- self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.auto_git_push_var.set(d.get("auto_git_push", False))
-                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
-                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
-                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
-                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
-                     self.search_case_var.set(d.get("search_case", False))
+ self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
+                     self.auto_git_tags_var.set(d.get("auto_git_tags", False))
+                     self.search_case_var.set(d.get("search_case", False))
```

```diff
@@ Изменение #5 @@
- "auto_apply": self.auto_apply_var.get(),
-                 "auto_git_push": self.auto_git_push_var.get(),
-                 "auto_git_pull": self.auto_git_pull_var.get(),
-                 "auto_git_pull": self.auto_git_pull_var.get(),
-                 "auto_git_pull": self.auto_git_pull_var.get(),
-                 "auto_git_pull": self.auto_git_pull_var.get(),
-                 "search_case": self.search_case_var.get(),
+ "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
+                 "auto_git_tags": self.auto_git_tags_var.get(),
+                 "search_case": self.search_case_var.get(),
```

```diff
@@ Изменение #6 @@
- def _git_commit_and_push_async(self, title: str, desc: str = "", is_auto: bool = False):
-         cwd = self.active_project
-         if not cwd or not os.path.isdir(cwd):
-             return
-         clean_title = (title or "").strip() or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
-         clean_desc = (desc or "").strip()
-         prefix = "🐙 [АВТО-PUSH]" if is_auto else "🚀 [GIT PUSH]"
+ def _compute_next_auto_tag(self, cwd: str, include_remote: bool = False) -> str:
+         """Вычисляет следующую версию тега (v1.0.0 -> v1.0.1 и т.д.) по локальным и (опц.) удалённым тегам."""
+         all_tags: set[str] = set()
+         rc_l, out_l = self._run_git(["tag", "-l"], cwd=cwd, timeout=10)
+         if rc_l == 0 and out_l:
+             for ln in out_l.splitlines():
+                 t = ln.strip()
+                 if t:
+                     all_tags.add(t)
+         if include_remote:
+             rc_r, out_r = self._run_git(
+                 ["ls-remote", "--tags", "--refs", "origin"],
+                 cwd=cwd,
+                 use_auth=True,
+                 silent_auth=True,
+                 timeout=20,
+             )
+             if rc_r == 0 and out_r:
+                 for ln in out_r.splitlines():
+                     parts = ln.strip().split()
+                     if len(parts) >= 2 and parts[1].startswith("refs/tags/"):
+                         t = parts[1][len("refs/tags/"):].strip()
+                         if t:
+                             all_tags.add(t)
+         ver_rx = re.compile(r'^([vV]?)(\d+(?:\.\d+){1,3})$')
+         best_key = None
+         best_prefix = "v"
+         best_parts = None
+         for t in all_tags:
+             m = ver_rx.match(t)
+             if not m:
+                 continue
+             pref = m.group(1)
+             nums = [int(x) for x in m.group(2).split('.')]
+             cmp_key = tuple(nums + [0] * (4 - len(nums))) + (len(nums),)
+             if best_key is None or cmp_key > best_key:
+                 best_key = cmp_key
+                 best_prefix = pref
+                 best_parts = nums
+         all_low = {t.casefold() for t in all_tags}
+         if best_parts is None:
+             new_parts = [1, 0, 0]
+             best_prefix = "v"
+         else:
+             new_parts = list(best_parts)
+             new_parts[-1] += 1
+         while True:
+             cand = f"{best_prefix}{'.'.join(str(x) for x in new_parts)}"
+             if cand.casefold() not in all_low:
+                 return cand
+             new_parts[-1] += 1
+     def _create_and_push_tag_inside_lock(
+         self,
+         cwd: str,
+         title: str = "",
+         desc: str = "",
+         custom_tag: str = "",
+     ) -> tuple[bool, str, str]:
+         """Создаёт аннотированный тег на HEAD и отправляет его на origin. Возвращает (ok, tag_name, msg)."""
+         rc_pt, out_pt = self._run_git(["tag", "--points-at", "HEAD"], cwd=cwd, timeout=10)
+         head_tags = [ln.strip() for ln in (out_pt or "").splitlines() if ln.strip()] if rc_pt == 0 else []
+         desired_tag = re.sub(r'\s+', '-', (custom_tag or "").strip())
+         if not desired_tag and head_tags:
+             existing_tag = head_tags[-1]
+             rc_tp, out_tp = self._run_git(
+                 ["push", "origin", f"refs/tags/{existing_tag}"],
+                 cwd=cwd,
+                 use_auth=True,
+                 timeout=60,
+             )
+             if rc_tp == 0:
+                 return True, existing_tag, f"Тег {existing_tag} уже стоит на текущем коммите и синхронизирован с GitHub."
+             return False, existing_tag, f"Не удалось отправить тег {existing_tag}: {out_tp.strip()}"
+         tag_name = desired_tag or self._compute_next_auto_tag(cwd, include_remote=True)
+         tag_msg = (title or "").strip() or f"Release {tag_name}"
+         if (desc or "").strip():
+             tag_msg = f"{tag_msg}\n\n{desc.strip()}"
+         rc_ex, out_ex = self._run_git(["tag", "-l", tag_name], cwd=cwd, timeout=10)
+         already_local = bool(rc_ex == 0 and any(ln.strip() == tag_name for ln in out_ex.splitlines()))
+         if not already_local:
+             tag_args = self._build_git_identity_args(cwd) + ["tag", "-a", tag_name, "-m", tag_msg]
+             rc_mk, out_mk = self._run_git(tag_args, cwd=cwd, timeout=20)
+             if rc_mk != 0:
+                 return False, tag_name, f"Ошибка создания тега {tag_name}: {out_mk.strip()}"
+         rc_tp, out_tp = self._run_git(
+             ["push", "origin", f"refs/tags/{tag_name}"],
+             cwd=cwd,
+             use_auth=True,
+             timeout=60,
+         )
+         if rc_tp == 0:
+             return True, tag_name, f"Создан и отправлен тег {tag_name} на GitHub!"
+         return False, tag_name, f"Тег {tag_name} создан локально, но ошибка отправки на GitHub: {out_tp.strip()}"
+     def _git_commit_and_push_async(
+         self,
+         title: str,
+         desc: str = "",
+         is_auto: bool = False,
+         create_tag: bool | None = None,
+         custom_tag: str = "",
+     ):
+         cwd = self.active_project
+         if not cwd or not os.path.isdir(cwd):
+             return
+         should_tag = self.auto_git_tags_var.get() if create_tag is None else bool(create_tag)
+         clean_title = (title or "").strip() or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
+         clean_desc = (desc or "").strip()
+         prefix = "🐙 [АВТО-PUSH]" if is_auto else "🚀 [GIT PUSH]"
```

```diff
@@ Изменение #7 @@
- if rc_p == 0:
-                     self.after(0, lambda br=branch, t=clean_title: (
-                         self._update_git_pull_button_ui(conflicts=0, behind=0),
-                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok"),
-                         self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}"),
-                         self.active_view_mode == "git" and self.refresh_git_fork_view(),
-                     ))
+ if rc_p == 0:
+                     tag_ok, tag_name, tag_msg = None, "", ""
+                     if should_tag:
+                         tag_ok, tag_name, tag_msg = self._create_and_push_tag_inside_lock(
+                             cwd, clean_title, clean_desc, custom_tag=custom_tag
+                         )
+                     def _finish_push_ui(
+                         br=branch,
+                         t=clean_title,
+                         t_ok=tag_ok,
+                         t_name=tag_name,
+                         t_msg=tag_msg,
+                     ):
+                         self._update_git_pull_button_ui(conflicts=0, behind=0)
+                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok")
+                         if t_ok is True:
+                             self.log_write(f"🏷️ [GitHub Tag] {t_msg}\n", "log_ok")
+                             self.status_var.set(f"🚀 [GitHub] Push в {br} [🏷️ {t_name}]: {t[:55]}")
+                         elif t_ok is False:
+                             self.log_write(f"⚠️ [GitHub Tag] {t_msg}\n", "log_err")
+                             self.status_var.set(f"🚀 [GitHub] Push в {br} (ошибка тега {t_name} — см. лог)")
+                         else:
+                             self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}")
+                         if self.active_view_mode == "git":
+                             self.refresh_git_fork_view()
+                     self.after(0, _finish_push_ui)
```

```diff
@@ Изменение #8 @@
- win = tk.Toplevel(self)
-         win.title("🚀 Commit & Push на GitHub")
-         win.geometry("620x430")
-         win.configure(bg="#1e1e1e")
-         win.transient(self)
-         win.grab_set()
+ win = tk.Toplevel(self)
+         win.title("🚀 Commit & Push на GitHub")
+         win.geometry("620x475")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
```

```diff
@@ Изменение #9 @@
- if self.last_ai_commit_desc:
-             desc_txt.insert("1.0", self.last_ai_commit_desc)
-         tk.Label(body, text="Изменённые файлы (git status):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
-         st_box = tk.Text(body, height=6, bg="#181818", fg="#cccccc", relief=tk.FLAT, font=("Consolas", 8), padx=6, pady=4)
-         st_box.pack(fill=tk.BOTH, expand=True, pady=(4, 10))
-         if info["dirty_files"]:
-             st_box.insert("1.0", "\n".join(info["dirty_files"]))
-         else:
-             st_box.insert("1.0", "Нет новых локальных изменений (если есть неотправленные коммиты, они будут отправлены через Push).")
-         st_box.config(state=tk.DISABLED)
-         btn_row = tk.Frame(body, bg="#1e1e1e")
-         btn_row.pack(fill=tk.X)
-         def do_push(event=None):
-             t = title_var.get().strip()
-             d = desc_txt.get("1.0", tk.END).strip()
-             if not t:
-                 messagebox.showwarning("Пустой заголовок", "Введите название коммита!", parent=win)
-                 return
-             self.last_ai_commit_title = t
-             self.last_ai_commit_desc = d
-             win.destroy()
-             self._git_commit_and_push_async(t, d, is_auto=False)
+ if self.last_ai_commit_desc:
+             desc_txt.insert("1.0", self.last_ai_commit_desc)
+         auto_next_tag = self._compute_next_auto_tag(self.active_project, include_remote=False)
+         tag_row = tk.Frame(body, bg="#252526", padx=8, pady=6)
+         tag_row.pack(fill=tk.X, pady=(0, 10))
+         push_tag_var = tk.BooleanVar(value=self.auto_git_tags_var.get())
+         tag_ver_var = tk.StringVar(value=auto_next_tag)
+         tag_ent = tk.Entry(
+             tag_row,
+             textvariable=tag_ver_var,
+             bg="#333337",
+             fg="#f2cc60",
+             disabledbackground="#222226",
+             disabledforeground="#666666",
+             insertbackground="white",
+             relief=tk.FLAT,
+             font=("Consolas", 9, "bold"),
+             width=16,
+         )
+         def _toggle_tag_ent():
+             tag_ent.config(state=tk.NORMAL if push_tag_var.get() else tk.DISABLED)
+         tk.Checkbutton(
+             tag_row,
+             text="🏷️ Создать и отправить тег версии на GitHub:",
+             variable=push_tag_var,
+             command=_toggle_tag_ent,
+             bg="#252526",
+             fg="#f2cc60",
+             selectcolor="#1e1e1e",
+             activebackground="#252526",
+             activeforeground="#ffffff",
+             font=("Segoe UI", 8, "bold"),
+             cursor="hand2",
+         ).pack(side=tk.LEFT)
+         tag_ent.pack(side=tk.LEFT, ipady=3, padx=(8, 6))
+         tk.Label(tag_row, text="(авто-генерация)", bg="#252526", fg="#888888", font=("Segoe UI", 8)).pack(side=tk.LEFT)
+         _toggle_tag_ent()
+         tk.Label(body, text="Изменённые файлы (git status):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
+         st_box = tk.Text(body, height=6, bg="#181818", fg="#cccccc", relief=tk.FLAT, font=("Consolas", 8), padx=6, pady=4)
+         st_box.pack(fill=tk.BOTH, expand=True, pady=(4, 10))
+         if info["dirty_files"]:
+             st_box.insert("1.0", "\n".join(info["dirty_files"]))
+         else:
+             st_box.insert("1.0", "Нет новых локальных изменений (если есть неотправленные коммиты, они будут отправлены через Push).")
+         st_box.config(state=tk.DISABLED)
+         btn_row = tk.Frame(body, bg="#1e1e1e")
+         btn_row.pack(fill=tk.X)
+         def do_push(event=None):
+             t = title_var.get().strip()
+             d = desc_txt.get("1.0", tk.END).strip()
+             if not t:
+                 messagebox.showwarning("Пустой заголовок", "Введите название коммита!", parent=win)
+                 return
+             use_tag = push_tag_var.get()
+             entered_tag = tag_ver_var.get().strip()
+             custom_t = entered_tag if (entered_tag and entered_tag != auto_next_tag) else ""
+             self.last_ai_commit_title = t
+             self.last_ai_commit_desc = d
+             win.destroy()
+             self._git_commit_and_push_async(t, d, is_auto=False, create_tag=use_tag, custom_tag=custom_t)
```

```diff
@@ Изменение #10 @@
- win = tk.Toplevel(self)
-         win.title("🐙 GitHub & Git — Вход и авто-пуш")
-         win.geometry("700x660")
-         win.configure(bg="#1e1e1e")
+ win = tk.Toplevel(self)
+         win.title("🐙 GitHub & Git — Вход и авто-пуш")
+         win.geometry("700x695")
+         win.configure(bg="#1e1e1e")
```

```diff
@@ Изменение #11 @@
- tk.Checkbutton(
-             repo_box,
-             text="⬇️ Автоматически делать Pull при новых коммитах на GitHub и открывать помощник конфликтов (как в Fork)",
-             variable=self.auto_git_pull_var,
-             bg="#252526",
-             fg="#9cdcfe",
-             selectcolor="#1e1e1e",
-             activebackground="#252526",
-             font=("Segoe UI", 8, "bold"),
-             cursor="hand2",
-         ).pack(anchor="w", pady=(3, 0))
+ tk.Checkbutton(
+             repo_box,
+             text="⬇️ Автоматически делать Pull при новых коммитах на GitHub и открывать помощник конфликтов (как в Fork)",
+             variable=self.auto_git_pull_var,
+             bg="#252526",
+             fg="#9cdcfe",
+             selectcolor="#1e1e1e",
+             activebackground="#252526",
+             font=("Segoe UI", 8, "bold"),
+             cursor="hand2",
+         ).pack(anchor="w", pady=(3, 0))
+         tk.Checkbutton(
+             repo_box,
+             text="🏷️ Автоматически генерировать и заливать тег версии (v1.0.x) на GitHub при каждом Push",
+             variable=self.auto_git_tags_var,
+             bg="#252526",
+             fg="#f2cc60",
+             selectcolor="#1e1e1e",
+             activebackground="#252526",
+             font=("Segoe UI", 8, "bold"),
+             cursor="hand2",
+         ).pack(anchor="w", pady=(3, 0))
```

```diff
@@ Изменение #12 @@
- def _git_push_branch_async(self, branch_name: str):
-         cwd = self.active_project
-         if not cwd:
-             return
-         self.log_write(f"\n🚀 [GitHub] Отправляю ветку «{branch_name}» на origin...\n", "log_info")
-         def worker():
-             with self._git_lock:
-                 rc, out = self._run_git(["push", "-u", "origin", branch_name], cwd=cwd, use_auth=True, timeout=90)
-             self.after(0, lambda: (
-                 self.log_write(f"{'✅' if rc == 0 else '❌'} [GitHub Push {branch_name}] {out.strip()}\n", "log_ok" if rc == 0 else "log_err"),
-                 self.refresh_git_fork_view(),
-             ))
-         threading.Thread(target=worker, daemon=True).start()
+ def _git_push_branch_async(self, branch_name: str):
+         cwd = self.active_project
+         if not cwd:
+             return
+         should_tag = self.auto_git_tags_var.get()
+         self.log_write(f"\n🚀 [GitHub] Отправляю ветку «{branch_name}» на origin...\n", "log_info")
+         def worker():
+             tag_ok, tag_msg = None, ""
+             with self._git_lock:
+                 rc, out = self._run_git(["push", "-u", "origin", branch_name], cwd=cwd, use_auth=True, timeout=90)
+                 if rc == 0 and should_tag:
+                     rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                     cur_br = out_br.strip() if rc_br == 0 else ""
+                     if cur_br == branch_name:
+                         tag_ok, _, tag_msg = self._create_and_push_tag_inside_lock(
+                             cwd,
+                             title=self.last_ai_commit_title or f"Push {branch_name}",
+                             desc=self.last_ai_commit_desc,
+                         )
+                     else:
+                         rc_t, out_t = self._run_git(["push", "origin", "--tags"], cwd=cwd, use_auth=True, timeout=60)
+                         tag_ok = (rc_t == 0)
+                         tag_msg = "Локальные теги отправлены на GitHub!" if rc_t == 0 else f"Ошибка отправки тегов: {out_t.strip()}"
+             def _done():
+                 self.log_write(f"{'✅' if rc == 0 else '❌'} [GitHub Push {branch_name}] {out.strip()}\n", "log_ok" if rc == 0 else "log_err")
+                 if tag_ok is True:
+                     self.log_write(f"🏷️ [GitHub Tag] {tag_msg}\n", "log_ok")
+                 elif tag_ok is False:
+                     self.log_write(f"⚠️ [GitHub Tag] {tag_msg}\n", "log_err")
+                 self.refresh_git_fork_view()
+             self.after(0, _done)
+         threading.Thread(target=worker, daemon=True).start()
```

---

## ⚡ Изменения от 2026-12-19 15:19:56
**Коммит:** Копирование методов из ответа ИИ, обновление инструкций и парсинг C#
> Переименована кнопка «Копировать файлы из ответа», добавлена кнопка «Копировать методы из ответа» с обновлением шпаргалок ИИ, улучшены чтение файлов (BOM/CP1251/регистр расширений) и парсер структуры C# (.NET/top-level методы, строки и комментарии).
**Файлы (1):** main.py | **Применено:** 11 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- _S_TAG = "<" * 7 + " SEARCH"
- _D_TAG = "=" * 7
- _R_TAG = ">" * 7 + " REPLACE"
- _BT = "`" * 3
- _S_TAG = "<" * 7 + " SEARCH"
- _D_TAG = "=" * 7
- _R_TAG = ">" * 7 + " REPLACE"
- _BT = "`" * 3
- AI_CHEATSHEET = f"""-------------------------------------------------------------------
- 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (ТОЛЬКО КОД — БЕЗ РУССКОГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
- -------------------------------------------------------------------
- 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать любой текст и объяснения на русском или английском языке вне блоков кода!
-    НЕ пиши приветствий, вступлений, описаний того, что ты сделал, и выводов.
-    Если мне понадобится объяснение — я сам попрошу его следующим сообщением.
- 2. Твой ответ должен состоять ТОЛЬКО из блоков кода {_BT}...{_BT} (ноль слов до, между и после блоков).
- 3. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок в тройные кавычки ({_BT}код{_BT}) и первой
-    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
- {_BT}csharp
- FILE: путь/к/файлу.cs
- {_S_TAG}
- (точные старые строчки кода из файла)
- {_D_TAG}
- (новые строчки кода)
- {_R_TAG}
- {_BT}
- 4. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
- • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
-   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
- • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
-   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
- • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
- -------------------------------------------------------------------
- Мое задание: """
- AI_CHEATSHEET_COMMIT = f"""-------------------------------------------------------------------
- 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (КОММИТ + КОД — БЕЗ ЛИШНЕГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
- -------------------------------------------------------------------
- 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать приветствия, вступления, длинные объяснения и выводы!
- 2. В самом начале ответа напиши ТОЛЬКО один короткий блок с названием коммита и описанием изменений (1–2 предложения) строго в таком формате:
- {_BT}text
- COMMIT_TITLE: Краткое название коммита (до 70 символов)
- COMMIT_DESC: Краткое описание сделанных изменений в 1–2 предложениях.
- {_BT}
- 3. Сразу после блока коммита — ТОЛЬКО блоки кода {_BT}...{_BT} (ноль лишних слов между и после блоков).
- 4. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок кода в тройные кавычки ({_BT}код{_BT}) и первой
-    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
- {_BT}csharp
- FILE: путь/к/файлу.cs
- {_S_TAG}
- (точные старые строчки кода из файла)
- {_D_TAG}
- (новые строчки кода)
- {_R_TAG}
- {_BT}
- 5. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
- • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
-   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
- • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
-   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
- • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
- -------------------------------------------------------------------
- Мое задание: """
- AI_CHEATSHEET_COMMIT = f"""-------------------------------------------------------------------
- 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (КОММИТ + КОД — БЕЗ ЛИШНЕГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
- -------------------------------------------------------------------
- 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать приветствия, вступления, длинные объяснения и выводы!
- 2. В самом начале ответа напиши ТОЛЬКО один короткий блок с названием коммита и описанием изменений (1–2 предложения) строго в таком формате:
- {_BT}text
- COMMIT_TITLE: Краткое название коммита (до 70 символов)
- COMMIT_DESC: Краткое описание сделанных изменений в 1–2 предложениях.
- {_BT}
- 3. Сразу после блока коммита — ТОЛЬКО блоки кода {_BT}...{_BT} (ноль лишних слов между и после блоков).
- 4. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок кода в тройные кавычки ({_BT}код{_BT}) и первой
-    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
- {_BT}csharp
- FILE: путь/к/файлу.cs
- {_S_TAG}
- (точные старые строчки кода из файла)
- {_D_TAG}
- (новые строчки кода)
- {_R_TAG}
- {_BT}
- 5. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
- • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
-   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
- • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
-   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
- • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
- -------------------------------------------------------------------
- Мое задание: """
+ _S_TAG = "<" * 7 + " SEARCH"
+ _D_TAG = "=" * 7
+ _R_TAG = ">" * 7 + " REPLACE"
+ _BT = "`" * 3
+ AI_CHEATSHEET = f"""-------------------------------------------------------------------
+ 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (ТОЛЬКО КОД — БЕЗ РУССКОГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
+ -------------------------------------------------------------------
+ 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать любой текст и объяснения на русском или английском языке вне блоков кода!
+    НЕ пиши приветствий, вступлений, описаний того, что ты сделал, и выводов.
+    Если мне понадобится объяснение — я сам попрошу его следующим сообщением.
+ 2. Твой ответ должен состоять ТОЛЬКО из блоков кода {_BT}...{_BT} (ноль слов до, между и после блоков).
+ 3. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок в тройные кавычки ({_BT}код{_BT}) и первой
+    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
+ {_BT}csharp
+ FILE: путь/к/файлу.cs
+ {_S_TAG}
+ (точные старые строчки кода из файла)
+ {_D_TAG}
+ (новые строчки кода)
+ {_R_TAG}
+ {_BT}
+ 4. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
+ • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
+   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
+ • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
+   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
+ • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
+ 5. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
+ • НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
+   ответь БЕЗ блоков SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (я соберу их в 1 клик кнопками
+   «Копировать методы из ответа» / «Копировать файлы из ответа»):
+   - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
+ {_BT}text
+ NEED_METHODS:
+ путь/к/файлу.cs::ИмяКласса.ИмяМетода
+ путь/к/файлу.py::ИмяМетода
+ {_BT}
+   - Запрос файлов целиком:
+ {_BT}text
+ NEED_FILES:
+ путь/к/файлу1.cs
+ путь/к/файлу2.cs
+ {_BT}
+ -------------------------------------------------------------------
+ Мое задание: """
+ AI_CHEATSHEET_COMMIT = f"""-------------------------------------------------------------------
+ 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (КОММИТ + КОД — БЕЗ ЛИШНЕГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
+ -------------------------------------------------------------------
+ 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать приветствия, вступления, длинные объяснения и выводы!
+ 2. В самом начале ответа напиши ТОЛЬКО один короткий блок с названием коммита и описанием изменений (1–2 предложения) строго в таком формате:
+ {_BT}text
+ COMMIT_TITLE: Краткое название коммита (до 70 символов)
+ COMMIT_DESC: Краткое описание сделанных изменений в 1–2 предложениях.
+ {_BT}
+ 3. Сразу после блока коммита — ТОЛЬКО блоки кода {_BT}...{_BT} (ноль лишних слов между и после блоков).
+ 4. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок кода в тройные кавычки ({_BT}код{_BT}) и первой
+    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
+ {_BT}csharp
+ FILE: путь/к/файлу.cs
+ {_S_TAG}
+ (точные старые строчки кода из файла)
+ {_D_TAG}
+ (новые строчки кода)
+ {_R_TAG}
+ {_BT}
+ 5. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
+ • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
+   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
+ • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
+   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
+ • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
+ 6. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
+ • НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
+   ответь БЕЗ блоков коммита и SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (я соберу их в 1 клик кнопками
+   «Копировать методы из ответа» / «Копировать файлы из ответа»):
+   - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
+ {_BT}text
+ NEED_METHODS:
+ путь/к/файлу.cs::ИмяКласса.ИмяМетода
+ путь/к/файлу.py::ИмяМетода
+ {_BT}
+   - Запрос файлов целиком:
+ {_BT}text
+ NEED_FILES:
+ путь/к/файлу1.cs
+ путь/к/файлу2.cs
+ {_BT}
+ -------------------------------------------------------------------
+ Мое задание: """
```

```diff
@@ Изменение #2 @@
- def find_brace_block_end(lines: list[str], start_idx: int) -> int:
-     depth = 0
-     found_open = False
-     for i in range(start_idx, len(lines)):
-         code_part = lines[i].split('//')[0]
-         for ch in code_part:
-             if ch == '{':
-                 depth += 1
-                 found_open = True
-             elif ch == '}':
-                 depth -= 1
-                 if found_open and depth == 0:
-                     return i + 1
-     return min(start_idx + 1, len(lines))
+ def read_text_file_smart(abs_path: str) -> str:
+     """Читает текстовый файл: UTF-8 (со снятием BOM), затем CP1251, иначе UTF-8 replace."""
+     with open(abs_path, 'rb') as f:
+         raw = f.read()
+     for enc in ('utf-8-sig', 'cp1251'):
+         try:
+             return raw.decode(enc).replace('\r\n', '\n').replace('\r', '\n')
+         except UnicodeDecodeError:
+             continue
+     return raw.decode('utf-8', errors='replace').replace('\r\n', '\n').replace('\r', '\n')
+ def _strip_c_comments_and_strings_line(
+     line: str,
+     in_block_comment: bool = False,
+     in_verbatim_str: bool = False,
+     raw_quote_cnt: int = 0,
+ ) -> tuple[str, bool, bool, int]:
+     """Удаляет комментарии (//, /* */) и содержимое строковых/символьных литералов для C#/C++/Java/JS/TS."""
+     out = []
+     i = 0
+     n = len(line)
+     while i < n:
+         if in_block_comment:
+             end_c = line.find('*/', i)
+             if end_c == -1:
+                 break
+             in_block_comment = False
+             i = end_c + 2
+             out.append(' ')
+             continue
+         if raw_quote_cnt > 0:
+             found_end = False
+             while i < n:
+                 if line[i] == '"':
+                     j = i
+                     while j < n and line[j] == '"':
+                         j += 1
+                     if (j - i) >= raw_quote_cnt:
+                         raw_quote_cnt = 0
+                         i = j
+                         out.append('""')
+                         found_end = True
+                         break
+                     i = j
+                 else:
+                     i += 1
+             if not found_end:
+                 break
+             continue
+         if in_verbatim_str:
+             if line[i] == '"':
+                 if i + 1 < n and line[i + 1] == '"':
+                     i += 2
+                     continue
+                 in_verbatim_str = False
+                 out.append('""')
+                 i += 1
+                 continue
+             i += 1
+             continue
+         ch = line[i]
+         nxt = line[i + 1] if i + 1 < n else ''
+         if ch == '/' and nxt == '/':
+             break
+         if ch == '/' and nxt == '*':
+             in_block_comment = True
+             i += 2
+             continue
+         if (ch == '@' and nxt == '"') or (i + 2 < n and line[i:i + 3] in ('$@"', '@$"')):
+             in_verbatim_str = True
+             i += 2 if (ch == '@' and nxt == '"') else 3
+             continue
+         if ch == '"':
+             j = i
+             while j < n and line[j] == '"':
+                 j += 1
+             q_run = j - i
+             if q_run >= 3:
+                 k = j
+                 closed_same = False
+                 while k < n:
+                     if line[k] == '"':
+                         m = k
+                         while m < n and line[m] == '"':
+                             m += 1
+                         if (m - k) >= q_run:
+                             i = m
+                             out.append('""')
+                             closed_same = True
+                             break
+                         k = m
+                     else:
+                         k += 1
+                 if not closed_same:
+                     raw_quote_cnt = q_run
+                     break
+                 continue
+             if q_run == 2:
+                 out.append('""')
+                 i = j
+                 continue
+             i = j
+             while i < n:
+                 if line[i] == '\\':
+                     i += 2
+                     continue
+                 if line[i] == '"':
+                     i += 1
+                     break
+                 i += 1
+             out.append('""')
+             continue
+         if ch == "'":
+             prev_is_digit = i > 0 and line[i - 1].isdigit()
+             if not prev_is_digit:
+                 j = i + 1
+                 found_close = False
+                 while j < n:
+                     if line[j] == '\\':
+                         j += 2
+                         continue
+                     if line[j] == "'":
+                         j += 1
+                         found_close = True
+                         break
+                     j += 1
+                 if found_close:
+                     out.append("''")
+                     i = j
+                     continue
+         out.append(ch)
+         i += 1
+     return ''.join(out), in_block_comment, in_verbatim_str, raw_quote_cnt
+ def find_brace_block_end(lines: list[str], start_idx: int) -> int:
+     depth = 0
+     found_open = False
+     in_blk = False
+     in_verb = False
+     raw_q = 0
+     for i in range(start_idx, len(lines)):
+         code_part, in_blk, in_verb, raw_q = _strip_c_comments_and_strings_line(
+             lines[i], in_blk, in_verb, raw_q
+         )
+         for ch in code_part:
+             if ch == '{':
+                 depth += 1
+                 found_open = True
+             elif ch == '}':
+                 depth -= 1
+                 if found_open and depth <= 0:
+                     return i + 1
+             elif ch == ';' and not found_open and depth == 0:
+                 return i + 1
+     return len(lines) if found_open else min(start_idx + 1, len(lines))
```

```diff
@@ Изменение #3 @@
- def parse_code_structure(code_str: str, ext: str):
-     """Парсит классы и методы (Python, C#, C++, Java, JS/TS)."""
-     items = []
-     if ext == '.py':
-         try:
-             tree = ast.parse(code_str)
-             for node in tree.body:
-                 if isinstance(node, ast.ClassDef):
-                     end_ln = getattr(node, 'end_lineno', node.lineno + 5)
-                     cls_item = {'name': f"📦 {node.name}", 'raw_name': node.name, 'kind': 'class', 'start': node.lineno, 'end': end_ln, 'children': []}
-                     for sub in node.body:
-                         if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
-                             sub_end = getattr(sub, 'end_lineno', sub.lineno + 3)
-                             cls_item['children'].append({'name': f"🔧 {sub.name}()", 'raw_name': sub.name, 'kind': 'func', 'start': sub.lineno, 'end': sub_end})
-                     items.append(cls_item)
-                 elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
-                     end_ln = getattr(node, 'end_lineno', node.lineno + 5)
-                     items.append({'name': f"🔧 {node.name}()", 'raw_name': node.name, 'kind': 'func', 'start': node.lineno, 'end': end_ln, 'children': []})
-             return items
-         except Exception:
-             pass
-     lines = code_str.split('\n')
-     cls_rx = re.compile(r'^\s*(?:(?:public|private|protected|internal|static|sealed|abstract|partial|export|default)\s+)*(?:class|struct|interface|record)\s+([A-Za-z_][A-Za-z0-9_]*)')
-     fn_rx = re.compile(r'^\s*(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new)\s+)+(?:[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\s]*\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(')
-     for idx, line in enumerate(lines, 1):
-         m_cls = cls_rx.match(line)
-         if m_cls:
-             end_ln = find_brace_block_end(lines, idx - 1) if ext != '.py' else find_indent_block_end(lines, idx - 1)
-             cls_item = {'name': f"📦 {m_cls.group(1)}", 'raw_name': m_cls.group(1), 'kind': 'class', 'start': idx, 'end': end_ln, 'children': []}
-             if ext != '.py':
-                 for m_idx in range(idx + 1, min(end_ln, len(lines) + 1)):
-                     m_fn = fn_rx.match(lines[m_idx - 1])
-                     if m_fn and m_fn.group(1) not in ('if', 'for', 'foreach', 'while', 'switch', 'catch', 'using', 'lock'):
-                         cls_item['children'].append({'name': f"🔧 {m_fn.group(1)}()", 'raw_name': m_fn.group(1), 'kind': 'func', 'start': m_idx, 'end': find_brace_block_end(lines, m_idx - 1)})
-             items.append(cls_item)
-     return items
+ def parse_code_structure(code_str: str, ext: str):
+     """Парсит классы и методы (Python, C#, C++, Java, JS/TS), включая top-level методы C# и вложенные типы."""
+     items = []
+     if ext == '.py':
+         try:
+             tree = ast.parse(code_str)
+             for node in tree.body:
+                 if isinstance(node, ast.ClassDef):
+                     end_ln = getattr(node, 'end_lineno', node.lineno + 5)
+                     cls_item = {'name': f"📦 {node.name}", 'raw_name': node.name, 'kind': 'class', 'start': node.lineno, 'end': end_ln, 'children': []}
+                     for sub in node.body:
+                         if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
+                             sub_end = getattr(sub, 'end_lineno', sub.lineno + 3)
+                             cls_item['children'].append({'name': f"🔧 {sub.name}()", 'raw_name': sub.name, 'kind': 'func', 'start': sub.lineno, 'end': sub_end})
+                     items.append(cls_item)
+                 elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
+                     end_ln = getattr(node, 'end_lineno', node.lineno + 5)
+                     items.append({'name': f"🔧 {node.name}()", 'raw_name': node.name, 'kind': 'func', 'start': node.lineno, 'end': end_ln, 'children': []})
+             return items
+         except Exception:
+             pass
+     lines = code_str.split('\n')
+     clean_lines = []
+     in_blk = False
+     in_verb = False
+     raw_q = 0
+     for ln in lines:
+         cl, in_blk, in_verb, raw_q = _strip_c_comments_and_strings_line(ln, in_blk, in_verb, raw_q)
+         clean_lines.append(cl)
+     cls_rx = re.compile(
+         r'^\s*(?:\[[^\]]*\]\s*)*'
+         r'(?:(?:public|private|protected|internal|static|sealed|abstract|partial|readonly|ref|file|unsafe|new|export|default|declare)\s+)*'
+         r'(record\s+(?:class|struct)|class|struct|interface|record|enum)\s+([A-Za-z_][A-Za-z0-9_]*)'
+     )
+     member_fn_rx = re.compile(
+         r'^\s*(?:\[[^\]]*\]\s*)*'
+         r'(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new|extern|unsafe|partial|abstract|readonly|export|default)\s+)*'
+         r'(?:(?:\([^)]*\)|[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\*\s]*?)\s+)?'
+         r'(?:[A-Za-z_][A-Za-z0-9_]*\.)?'
+         r'([A-Za-z_~][A-Za-z0-9_]*)(?:<[^>()]+>)?\s*\('
+     )
+     top_cs_fn_rx = re.compile(
+         r'^\s*(?:\[[^\]]*\]\s*)*'
+         r'(?:(?:static|async|unsafe|extern)\s+)*'
+         r'(?:(?:\([^)]*\)|[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\*]*)\s+)'
+         r'([A-Za-z_][A-Za-z0-9_]*)(?:<[^>()]+>)?\s*\('
+     )
+     top_js_fn_rx = re.compile(
+         r'^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*\('
+     )
+     skip_kw = {
+         'if', 'for', 'foreach', 'while', 'switch', 'catch', 'using', 'lock', 'fixed',
+         'return', 'throw', 'new', 'typeof', 'nameof', 'sizeof', 'checked', 'unchecked',
+         'await', 'yield', 'else', 'do', 'try', 'case', 'where', 'delegate', 'class',
+         'struct', 'interface', 'record', 'enum', 'namespace', 'get', 'set', 'init',
+         'add', 'remove', 'var', 'const', 'let', 'function',
+     }
+     def _is_top_func_header(start_i: int) -> bool:
+         joined = ' '.join(clean_lines[start_i:min(start_i + 6, len(clean_lines))])
+         p_open = joined.find('(')
+         if p_open == -1:
+             return False
+         p_depth = 0
+         p_close = -1
+         for k in range(p_open, len(joined)):
+             if joined[k] == '(':
+                 p_depth += 1
+             elif joined[k] == ')':
+                 p_depth -= 1
+                 if p_depth == 0:
+                     p_close = k
+                     break
+         if p_close == -1:
+             return False
+         after = joined[p_close + 1:].lstrip()
+         while after.startswith('where '):
+             m_w = re.match(r'^where\s+[A-Za-z_][A-Za-z0-9_]*\s*:[^{;=]+', after)
+             if not m_w:
+                 break
+             after = after[m_w.end():].lstrip()
+         return after.startswith('{') or after.startswith('=>')
+     def _parse_class_block(start_i: int, end_ln: int, m_cls_obj):
+         type_kw = m_cls_obj.group(1)
+         cls_name = m_cls_obj.group(2)
+         cls_item = {
+             'name': f"📦 {cls_name}",
+             'raw_name': cls_name,
+             'kind': 'class',
+             'start': start_i + 1,
+             'end': end_ln,
+             'children': [],
+         }
+         nested_items = []
+         if not type_kw.startswith('enum'):
+             rel_depth = 0
+             skip_until = 0
+             for i in range(start_i, min(end_ln, len(lines))):
+                 cl = clean_lines[i]
+                 if i > start_i and rel_depth == 1 and (i + 1) > skip_until:
+                     m_nested = cls_rx.match(cl)
+                     if m_nested:
+                         sub_end = find_brace_block_end(lines, i)
+                         nested_items.extend(_parse_class_block(i, sub_end, m_nested))
+                         skip_until = sub_end
+                     elif '(' in cl:
+                         before_p = cl.split('(', 1)[0]
+                         if (
+                             ('=' not in before_p or 'operator' in before_p)
+                             and not re.search(r'\bdelegate\b', before_p)
+                             and not re.search(r'\{\s*(?:get|set|init)\b', cl)
+                         ):
+                             m_fn = member_fn_rx.match(cl)
+                             if m_fn:
+                                 fn_name = m_fn.group(1)
+                                 first_tok = before_p.strip().split()[0] if before_p.strip() else ''
+                                 if fn_name not in skip_kw and first_tok not in skip_kw:
+                                     fn_end = find_brace_block_end(lines, i)
+                                     cls_item['children'].append({
+                                         'name': f"🔧 {fn_name}()",
+                                         'raw_name': fn_name,
+                                         'kind': 'func',
+                                         'start': i + 1,
+                                         'end': fn_end,
+                                     })
+                                     skip_until = fn_end
+                 rel_depth += cl.count('{') - cl.count('}')
+         return [cls_item] + nested_items
+     idx = 0
+     file_depth = 0
+     while idx < len(lines):
+         cl = clean_lines[idx]
+         m_cls = cls_rx.match(cl)
+         if m_cls:
+             end_ln = find_brace_block_end(lines, idx) if ext != '.py' else find_indent_block_end(lines, idx)
+             items.extend(_parse_class_block(idx, end_ln, m_cls))
+             for k in range(idx, min(end_ln, len(lines))):
+                 file_depth += clean_lines[k].count('{') - clean_lines[k].count('}')
+             idx = max(end_ln, idx + 1)
+             continue
+         if ext == '.cs' and file_depth == 0 and '(' in cl:
+             before_p = cl.split('(', 1)[0]
+             if '=' not in before_p and not before_p.rstrip().endswith('.'):
+                 first_tok = before_p.strip().split()[0] if before_p.strip() else ''
+                 m_top = top_cs_fn_rx.match(cl)
+                 if m_top and m_top.group(1) not in skip_kw and first_tok not in skip_kw and _is_top_func_header(idx):
+                     fn_name = m_top.group(1)
+                     fn_end = find_brace_block_end(lines, idx)
+                     items.append({
+                         'name': f"🔧 {fn_name}()",
+                         'raw_name': fn_name,
+                         'kind': 'func',
+                         'start': idx + 1,
+                         'end': fn_end,
+                         'children': [],
+                     })
+                     for k in range(idx, min(fn_end, len(lines))):
+                         file_depth += clean_lines[k].count('{') - clean_lines[k].count('}')
+                     idx = max(fn_end, idx + 1)
+                     continue
+         elif ext in ('.js', '.ts', '.tsx', '.jsx') and file_depth == 0:
+             m_js = top_js_fn_rx.match(cl)
+             if m_js:
+                 fn_name = m_js.group(1)
+                 fn_end = find_brace_block_end(lines, idx)
+                 items.append({
+                     'name': f"🔧 {fn_name}()",
+                     'raw_name': fn_name,
+                     'kind': 'func',
+                     'start': idx + 1,
+                     'end': fn_end,
+                     'children': [],
+                 })
+                 for k in range(idx, min(fn_end, len(lines))):
+                     file_depth += clean_lines[k].count('{') - clean_lines[k].count('}')
+                 idx = max(fn_end, idx + 1)
+                 continue
+         file_depth += cl.count('{') - cl.count('}')
+         idx += 1
+     return items
```

```diff
@@ Изменение #4 @@
- def _read_project_files_quick(self, proj_path: str) -> dict:
-         res = {}
-         if not proj_path or not os.path.isdir(proj_path):
-             return res
-         for root, dirs, files in os.walk(proj_path):
-             dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
-             for file in files:
-                 if file in IGNORE_FILES or not file.endswith(CODE_EXTS):
-                     continue
-                 abs_p = os.path.join(root, file)
-                 try:
-                     if os.path.getsize(abs_p) > MAX_FILE_SIZE:
-                         continue
-                     rel_p = os.path.relpath(abs_p, proj_path).replace('\\', '/')
-                     with open(abs_p, 'r', encoding='utf-8') as f:
-                         res[rel_p] = f.read().replace('\r\n', '\n')
-                 except Exception:
-                     pass
-         return res
+ def _read_project_files_quick(self, proj_path: str) -> dict:
+         res = {}
+         if not proj_path or not os.path.isdir(proj_path):
+             return res
+         for root, dirs, files in os.walk(proj_path):
+             dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
+             for file in files:
+                 if file in IGNORE_FILES or not file.lower().endswith(CODE_EXTS):
+                     continue
+                 abs_p = os.path.join(root, file)
+                 try:
+                     if os.path.getsize(abs_p) > MAX_FILE_SIZE:
+                         continue
+                     rel_p = os.path.relpath(abs_p, proj_path).replace('\\', '/')
+                     res[rel_p] = read_text_file_smart(abs_p)
+                 except Exception:
+                     pass
+         return res
```

```diff
@@ Изменение #5 @@
- # Блок 1: ИИ-МОСТ
-         g1_r1, g1_r2 = make_ribbon_group("ИИ-МОСТ", "#1f8ad6")
-         tk.Button(g1_r1, text="⚡ Применить", bg="#0e639c", fg="white", activebackground="#1479bd", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 4))
-         tk.Button(g1_r1, text="📥 Файлы из ответа", bg="#0f7474", fg="white", activebackground="#159191", command=self.collect_requested_files_from_clipboard, **bs).pack(side=tk.LEFT)
-         tk.Checkbutton(g1_r2, text="Авто-применение", variable=self.auto_apply_var, fg="#4ec9b0", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
-         tk.Button(g1_r2, text="🌐 Скрипт", command=self.show_and_copy_browser_script, **btn_sec, **bs).pack(side=tk.RIGHT)
+ # Блок 1: ИИ-МОСТ
+         g1_r1, g1_r2 = make_ribbon_group("ИИ-МОСТ", "#1f8ad6")
+         tk.Button(g1_r1, text="⚡ Применить", bg="#0e639c", fg="white", activebackground="#1479bd", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g1_r1, text="📥 Копировать файлы из ответа", bg="#0f7474", fg="white", activebackground="#159191", command=self.collect_requested_files_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g1_r1, text="🌐 Скрипт", command=self.show_and_copy_browser_script, **btn_sec, **bs).pack(side=tk.RIGHT)
+         tk.Checkbutton(g1_r2, text="Авто-применение", variable=self.auto_apply_var, fg="#4ec9b0", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
+         tk.Button(g1_r2, text="🔧 Копировать методы из ответа", bg="#1f6a8a", fg="white", activebackground="#2784ab", command=self.collect_requested_methods_from_clipboard, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
```

```diff
@@ Изменение #6 @@
- def reload_project(self):
-         self.files_cache.clear()
-         self.struct_cache.clear()
-         if self.active_project and os.path.isdir(self.active_project):
-             for root, dirs, files in os.walk(self.active_project):
-                 dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
-                 for file in sorted(files):
-                     if file in IGNORE_FILES or not file.endswith(CODE_EXTS):
-                         continue
-                     abs_p = os.path.join(root, file)
-                     try:
-                         if os.path.getsize(abs_p) > MAX_FILE_SIZE:
-                             continue
-                         rel_p = os.path.relpath(abs_p, self.active_project).replace('\\', '/')
-                         with open(abs_p, 'r', encoding='utf-8', errors='replace') as f:
-                             content = f.read().replace('\r\n', '\n')
-                         self.files_cache[rel_p] = content
-                         ext = os.path.splitext(rel_p)[1].lower()
-                         if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
-                             try:
-                                 self.struct_cache[rel_p] = parse_code_structure(content, ext)
-                             except Exception:
-                                 self.struct_cache[rel_p] = []
-                     except Exception:
-                         pass
-         self.refresh_tree()
-         self.run_class_search()
-         self._refresh_ef_contexts_bar()
+ def reload_project(self):
+         self.files_cache.clear()
+         self.struct_cache.clear()
+         if self.active_project and os.path.isdir(self.active_project):
+             for root, dirs, files in os.walk(self.active_project):
+                 dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
+                 for file in sorted(files):
+                     if file in IGNORE_FILES or not file.lower().endswith(CODE_EXTS):
+                         continue
+                     abs_p = os.path.join(root, file)
+                     try:
+                         if os.path.getsize(abs_p) > MAX_FILE_SIZE:
+                             continue
+                         rel_p = os.path.relpath(abs_p, self.active_project).replace('\\', '/')
+                         content = read_text_file_smart(abs_p)
+                         self.files_cache[rel_p] = content
+                         ext = os.path.splitext(rel_p)[1].lower()
+                         if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
+                             try:
+                                 self.struct_cache[rel_p] = parse_code_structure(content, ext)
+                             except Exception:
+                                 self.struct_cache[rel_p] = []
+                     except Exception:
+                         pass
+         self.refresh_tree()
+         self.run_class_search()
+         self._refresh_ef_contexts_bar()
```

```diff
@@ Изменение #7 @@
- out.append(f"  📦 class {node.name}{base_str}:")
-                         init_fields = []
-                         for sub in node.body:
-                             if isinstance(sub, ast.AnnAssign) and isinstance(sub.target, ast.Name):
-                                 t_str = ast.unparse(sub.annotation) if sub.annotation else "Any"
-                                 out.append(f"    • [Поле] {sub.target.id}: {t_str}")
-                             elif isinstance(sub, ast.Assign):
-                                 for t in sub.targets:
-                                     if isinstance(t, ast.Name):
-                                         out.append(f"    • [Поле] {t.id}")
-                             elif isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
-                                 if sub.name == "__init__":
-                                     for stmt in ast.walk(sub):
-                                         if isinstance(stmt, (ast.Assign, ast.AnnAssign)):
-                                             targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
-                                             for tg in targets:
-                                                 if isinstance(tg, ast.Attribute) and isinstance(tg.value,
-                                                                                                 ast.Name) and tg.value.id == "self":
-                                                     if tg.attr not in init_fields:
-                                                         init_fields.append(tg.attr)
-                                 args_str = ast.unparse(sub.args) if hasattr(ast, "unparse") else "..."
-                                 ret_str = f" -> {ast.unparse(sub.returns)}" if getattr(sub, "returns", None) else ""
-                                 pref = "async def" if isinstance(sub, ast.AsyncFunctionDef) else "def"
-                                 out.append(f"    🔧 {pref} {sub.name}({args_str}){ret_str}")
-                         for f_name in init_fields:
-                             out.insert(2, f"    • [Поле] self.{f_name}")
+ cls_hdr_idx = len(out)
+                         out.append(f"  📦 class {node.name}{base_str}:")
+                         init_fields = []
+                         for sub in node.body:
+                             if isinstance(sub, ast.AnnAssign) and isinstance(sub.target, ast.Name):
+                                 t_str = ast.unparse(sub.annotation) if sub.annotation else "Any"
+                                 out.append(f"    • [Поле] {sub.target.id}: {t_str}")
+                             elif isinstance(sub, ast.Assign):
+                                 for t in sub.targets:
+                                     if isinstance(t, ast.Name):
+                                         out.append(f"    • [Поле] {t.id}")
+                             elif isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
+                                 if sub.name == "__init__":
+                                     for stmt in ast.walk(sub):
+                                         if isinstance(stmt, (ast.Assign, ast.AnnAssign)):
+                                             targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
+                                             for tg in targets:
+                                                 if isinstance(tg, ast.Attribute) and isinstance(tg.value, ast.Name) and tg.value.id == "self":
+                                                     if tg.attr not in init_fields:
+                                                         init_fields.append(tg.attr)
+                                 args_str = ast.unparse(sub.args) if hasattr(ast, "unparse") else "..."
+                                 ret_str = f" -> {ast.unparse(sub.returns)}" if getattr(sub, "returns", None) else ""
+                                 pref = "async def" if isinstance(sub, ast.AsyncFunctionDef) else "def"
+                                 out.append(f"    🔧 {pref} {sub.name}({args_str}){ret_str}")
+                         for f_name in reversed(init_fields):
+                             out.insert(cls_hdr_idx + 1, f"    • [Поле] self.{f_name}")
```

```diff
@@ Изменение #8 @@
- type_rx = re.compile(
-                 r'^\s*((?:(?:public|private|protected|internal|static|sealed|abstract|partial|export|default)\s+)*'
-                 r'(class|struct|interface|record|enum)\s+([A-Za-z_][A-Za-z0-9_<>]*)(?:\s*:\s*([^{;]+))?)'
-             )
-             idx = 0
-             while idx < len(lines):
-                 line = lines[idx]
-                 m_type = type_rx.match(line)
-                 if m_type:
-                     full_hdr = " ".join(m_type.group(1).strip().split())
-                     kind = m_type.group(2)
-                     end_ln = find_brace_block_end(lines, idx)
-                     # Собираем атрибуты над классом ([Area], [Route], [ApiController])
-                     cls_attrs = []
-                     k = idx - 1
-                     while k >= 0 and lines[k].strip().startswith('['):
-                         cls_attrs.insert(0, lines[k].strip())
-                         k -= 1
-                     attr_prefix = (" ".join(cls_attrs) + " ") if cls_attrs else ""
-                     out.append(f"  📦 {attr_prefix}{full_hdr}")
-                     if kind == 'enum':
-                         body_txt = " ".join(l.split('//')[0].strip() for l in lines[idx + 1:end_ln])
-                         body_txt = body_txt.strip('{} ').strip()
-                         if body_txt:
-                             out.append(f"    • [Значения] {body_txt[:140]}")
-                         idx = max(end_ln, idx + 1)
-                         continue
-                     # Сканируем только уровень самого класса (rel_depth == 1), пропуская внутренности методов
-                     rel_depth = 0
-                     pending_attrs = []
-                     for i in range(idx, end_ln):
-                         code_line = lines[i].split('//')[0].strip()
-                         if not code_line:
-                             continue
-                         if i == idx:
-                             rel_depth += code_line.count('{') - code_line.count('}')
-                             continue
-                         if rel_depth == 1:
-                             if code_line.startswith('['):
-                                 pending_attrs.append(code_line)
-                                 continue
-                             at_str = (" ".join(pending_attrs) + " ") if pending_attrs else ""
-                             # Свойство C# ({ get; set; })
-                             if re.search(r'\{\s*(?:get|set|init)\b', code_line):
-                                 prop_sig = code_line.split('{')[0].strip()
-                                 out.append(f"    • [Свойство] {at_str}{prop_sig} {{ get; set; }}")
-                                 pending_attrs.clear()
-                             # Метод или конструктор
-                             elif '(' in code_line and (
-                                     '=' not in code_line.split('(')[0]
-                                     or 'operator ' in code_line.split('(')[0]
-                             ):
-                                 sig_parts = [code_line]
-                                 k_ln = i
-                                 while ')' not in sig_parts[-1] and k_ln + 1 < end_ln:
-                                     k_ln += 1
-                                     nxt = lines[k_ln].split('//')[0].strip()
-                                     if nxt:
-                                         sig_parts.append(nxt)
-                                 full_sig = " ".join(sig_parts)
-                                 full_sig = full_sig.split('{')[0].split('=>')[0].strip().rstrip(';')
-                                 if full_sig and not full_sig.startswith(
-                                         ('if ', 'for ', 'foreach ', 'while ', 'switch ', 'catch ')):
-                                     out.append(f"    🔧 {at_str}{full_sig}")
-                                 pending_attrs.clear()
-                             # Выражение-свойство (public string Name => ...)
-                             elif '=>' in code_line and '(' not in code_line.split('=>')[0]:
-                                 prop_sig = code_line.split('=>')[0].strip()
-                                 out.append(f"    • [Свойство] {at_str}{prop_sig}")
-                                 pending_attrs.clear()
-                             # Поле класса (private readonly AppDbContext _context;)
-                             elif code_line.endswith(';') and not code_line.startswith(('using ', 'return ')):
-                                 field_sig = code_line.split('=')[0].strip().rstrip(';')
-                                 out.append(f"    • [Поле] {at_str}{field_sig}")
-                                 pending_attrs.clear()
-                             elif not code_line.startswith('{'):
-                                 pending_attrs.clear()
-                         rel_depth += code_line.count('{') - code_line.count('}')
-                     idx = max(end_ln, idx + 1)
-                     continue
-                 idx += 1
-             return "\n".join(out)
+ clean_lines = []
+             in_blk = False
+             in_verb = False
+             raw_q = 0
+             for ln in lines:
+                 cl, in_blk, in_verb, raw_q = _strip_c_comments_and_strings_line(ln, in_blk, in_verb, raw_q)
+                 clean_lines.append(cl)
+             type_rx = re.compile(
+                 r'^\s*((?:(?:public|private|protected|internal|static|sealed|abstract|partial|readonly|ref|file|unsafe|new|export|default|declare)\s+)*'
+                 r'(record\s+(?:class|struct)|class|struct|interface|record|enum)\s+([A-Za-z_][A-Za-z0-9_<>]*)(?:\s*:\s*([^{;]+))?)'
+             )
+             idx = 0
+             while idx < len(lines):
+                 line = clean_lines[idx]
+                 m_type = type_rx.match(line)
+                 if m_type:
+                     full_hdr = " ".join(m_type.group(1).strip().split())
+                     kind = m_type.group(2)
+                     end_ln = find_brace_block_end(lines, idx)
+                     # Собираем атрибуты над классом ([Area], [Route], [ApiController])
+                     cls_attrs = []
+                     k = idx - 1
+                     while k >= 0 and lines[k].strip().startswith('['):
+                         cls_attrs.insert(0, lines[k].strip())
+                         k -= 1
+                     attr_prefix = (" ".join(cls_attrs) + " ") if cls_attrs else ""
+                     out.append(f"  📦 {attr_prefix}{full_hdr}")
+                     if kind == 'enum':
+                         body_txt = " ".join(cl.strip() for cl in clean_lines[idx + 1:end_ln])
+                         body_txt = body_txt.strip('{} ').strip()
+                         if body_txt:
+                             out.append(f"    • [Значения] {body_txt[:140]}")
+                         idx = max(end_ln, idx + 1)
+                         continue
+                     # Сканируем только уровень самого класса (rel_depth == 1), пропуская внутренности методов
+                     rel_depth = 0
+                     pending_attrs = []
+                     for i in range(idx, min(end_ln, len(lines))):
+                         code_line = clean_lines[i].strip()
+                         if not code_line:
+                             continue
+                         if i == idx:
+                             rel_depth += code_line.count('{') - code_line.count('}')
+                             continue
+                         if rel_depth == 1:
+                             raw_stripped = lines[i].strip()
+                             if raw_stripped.startswith('['):
+                                 pending_attrs.append(raw_stripped)
+                                 continue
+                             at_str = (" ".join(pending_attrs) + " ") if pending_attrs else ""
+                             # Свойство C# ({ get; set; })
+                             if re.search(r'\{\s*(?:get|set|init)\b', code_line):
+                                 prop_sig = code_line.split('{')[0].strip()
+                                 out.append(f"    • [Свойство] {at_str}{prop_sig} {{ get; set; }}")
+                                 pending_attrs.clear()
+                             # Метод или конструктор
+                             elif '(' in code_line and (
+                                     '=' not in code_line.split('(')[0]
+                                     or 'operator ' in code_line.split('(')[0]
+                             ):
+                                 sig_parts = [code_line]
+                                 k_ln = i
+                                 while ')' not in sig_parts[-1] and k_ln + 1 < min(end_ln, len(lines)):
+                                     k_ln += 1
+                                     nxt = clean_lines[k_ln].strip()
+                                     if nxt:
+                                         sig_parts.append(nxt)
+                                 full_sig = " ".join(sig_parts)
+                                 full_sig = full_sig.split('{')[0].split('=>')[0].strip().rstrip(';')
+                                 if full_sig and not full_sig.startswith(
+                                         ('if ', 'for ', 'foreach ', 'while ', 'switch ', 'catch ')):
+                                     out.append(f"    🔧 {at_str}{full_sig}")
+                                 pending_attrs.clear()
+                             # Выражение-свойство (public string Name => ...)
+                             elif '=>' in code_line and '(' not in code_line.split('=>')[0]:
+                                 prop_sig = code_line.split('=>')[0].strip()
+                                 out.append(f"    • [Свойство] {at_str}{prop_sig}")
+                                 pending_attrs.clear()
+                             # Поле класса (private readonly AppDbContext _context;)
+                             elif code_line.endswith(';') and not code_line.startswith(('using ', 'return ')):
+                                 field_sig = code_line.split('=')[0].strip().rstrip(';')
+                                 out.append(f"    • [Поле] {at_str}{field_sig}")
+                                 pending_attrs.clear()
+                             elif not code_line.startswith('{'):
+                                 pending_attrs.clear()
+                         rel_depth += code_line.count('{') - code_line.count('}')
+                     idx = max(end_ln, idx + 1)
+                     continue
+                 idx += 1
+             # Добавляем top-level функции вне классов (например, локальные методы в Program.cs)
+             for item in self.struct_cache.get(rel_path) or parse_code_structure(content, ext):
+                 if item.get('kind') == 'func':
+                     s_i = max(0, int(item['start']) - 1)
+                     e_i = min(len(lines), max(s_i + 1, min(int(item['end']), s_i + 5)))
+                     sig_parts = []
+                     for k_ln in range(s_i, e_i):
+                         part = clean_lines[k_ln].strip()
+                         if part:
+                             sig_parts.append(part)
+                         if ')' in part:
+                             break
+                     full_sig = " ".join(sig_parts).split('{')[0].split('=>')[0].strip().rstrip(';')
+                     if full_sig:
+                         out.append(f"  🔧 {full_sig}")
+             return "\n".join(out)
```

```diff
@@ Изменение #9 @@
- found, seen_found = [], set()
-         missing, seen_missing = [], set()
-         last_dir = None
-         for line in raw_text.split('\n'):
+ parse_text = raw_text
+         if re.search(r'^\s*NEED_FILES\s*:', raw_text, re.IGNORECASE | re.MULTILINE):
+             nf_lines = []
+             in_nf = False
+             for ln in raw_text.split('\n'):
+                 s = ln.strip()
+                 if re.match(r'^NEED_FILES\s*:', s, re.IGNORECASE):
+                     in_nf = True
+                     after = re.sub(r'^NEED_FILES\s*:', '', s, flags=re.IGNORECASE).strip()
+                     if after:
+                         nf_lines.append(after)
+                     continue
+                 if in_nf:
+                     if s.startswith('```') or re.match(r'^(?:NEED_METHODS|COMMIT_TITLE|COMMIT_DESC)\s*:', s, re.IGNORECASE):
+                         in_nf = False
+                         continue
+                     nf_lines.append(ln)
+             if nf_lines:
+                 parse_text = '\n'.join(nf_lines)
+         found, seen_found = [], set()
+         missing, seen_missing = [], set()
+         last_dir = None
+         for line in parse_text.split('\n'):
```

```diff
@@ Изменение #10 @@
- if (
-             (self._last_collected_bundle and raw_clip.strip() == self._last_collected_bundle.strip())
-             or raw_clip.lstrip().startswith("Вот запрошенные файлы (")
-         ):
-             self.status_var.set("ℹ️ Собранные файлы уже в буфере обмена — просто нажмите Ctrl+V в чате с ИИ!")
-             return
+ if (
+             (self._last_collected_bundle and raw_clip.strip() == self._last_collected_bundle.strip())
+             or raw_clip.lstrip().startswith(("Вот запрошенные файлы (", "Вот запрошенные методы ("))
+         ):
+             self.status_var.set("ℹ️ Собранный код уже в буфере обмена — просто нажмите Ctrl+V в чате с ИИ!")
+             return
```

```diff
@@ Изменение #11 @@
- miss_note = f" | ❌ Не найдено: {len(missing_mentions)}" if missing_mentions else ""
-         self.status_var.set(
-             f"📥 Собрано файлов: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ){miss_note} — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
-         )
+ miss_note = f" | ❌ Не найдено: {len(missing_mentions)}" if missing_mentions else ""
+         self.status_var.set(
+             f"📥 Собрано файлов: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ){miss_note} — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
+         )
+     def _build_struct_map_quick(self, files_map: dict[str, str]) -> dict:
+         s_map = {}
+         for rel_p, content in files_map.items():
+             ext = os.path.splitext(rel_p)[1].lower()
+             if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
+                 try:
+                     s_map[rel_p] = parse_code_structure(content, ext)
+                 except Exception:
+                     s_map[rel_p] = []
+         return s_map
+     def _extract_and_resolve_requested_methods(
+         self,
+         raw_text: str,
+         proj_path: str | None,
+         files_map: dict[str, str],
+         struct_map: dict | None = None,
+     ) -> tuple[list[dict], list[str]]:
+         if struct_map is None:
+             struct_map = self._build_struct_map_quick(files_map)
+         files_keys = list(files_map.keys())
+         proj_name = os.path.basename(proj_path.rstrip('/\\')).casefold() if proj_path else ""
+         by_name: dict[str, list[dict]] = {}
+         class_names_set: set[str] = set()
+         for rel_p, items in struct_map.items():
+             for it in items:
+                 kind = it.get('kind', 'func')
+                 rname = it.get('raw_name', '')
+                 if not rname:
+                     continue
+                 if kind == 'class':
+                     class_names_set.add(rname.casefold())
+                     cls_entry = {
+                         'rel_path': rel_p,
+                         'class_name': rname,
+                         'method_name': '',
+                         'raw_name': rname,
+                         'kind': 'class',
+                         'start': int(it['start']),
+                         'end': int(it['end']),
+                         'label': rname,
+                     }
+                     by_name.setdefault(rname.casefold(), []).append(cls_entry)
+                     for sub in it.get('children', []):
+                         sname = sub.get('raw_name', '')
+                         if not sname:
+                             continue
+                         sub_entry = {
+                             'rel_path': rel_p,
+                             'class_name': rname,
+                             'method_name': sname,
+                             'raw_name': sname,
+                             'kind': sub.get('kind', 'func'),
+                             'start': int(sub['start']),
+                             'end': int(sub['end']),
+                             'label': f"{rname}.{sname}",
+                         }
+                         by_name.setdefault(sname.casefold(), []).append(sub_entry)
+                 else:
+                     fn_entry = {
+                         'rel_path': rel_p,
+                         'class_name': '',
+                         'method_name': rname,
+                         'raw_name': rname,
+                         'kind': 'func',
+                         'start': int(it['start']),
+                         'end': int(it['end']),
+                         'label': rname,
+                     }
+                     by_name.setdefault(rname.casefold(), []).append(fn_entry)
+         all_exts = tuple(dict.fromkeys(CODE_EXTS + ('.config', '.yml', '.yaml', '.txt', '.sln', '.props')))
+         ext_set = {e.lower() for e in all_exts} | {'.user', '.xpi', '.exe', '.dll', '.pdb', '.png', '.jpg', '.svg', '.ico', '.log'}
+         ext_pat = "|".join(re.escape(e.lstrip('.')) for e in sorted(all_exts, key=len, reverse=True))
+         file_rx = re.compile(
+             rf'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))(?![A-Za-z0-9_])',
+             re.IGNORECASE,
+         )
+         explicit_pair_rx = re.compile(
+             rf'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))\s*(?:::|->|→)\s*([A-Za-z_~][A-Za-z0-9_.]*(?:\s*\([^)]*\))?)',
+             re.IGNORECASE,
+         )
+         dotted_rx = re.compile(
+             r'(?<![A-Za-z0-9_./\\])([A-Za-z_][A-Za-z0-9_]*)\.([A-Za-z_~][A-Za-z0-9_]*)(\s*\([^)]*\))?(?![A-Za-z0-9_])'
+         )
+         call_rx = re.compile(r'(?<![A-Za-z0-9_.])([A-Za-z_~][A-Za-z0-9_]*)\s*\(')
+         stop_words = {
+             'file', 'method', 'methods', 'class', 'def', 'async', 'return', 'self', 'this',
+             'true', 'false', 'none', 'null', 'void', 'string', 'int', 'bool', 'var', 'public',
+             'private', 'protected', 'internal', 'static', 'override', 'virtual', 'text', 'code',
+             'search', 'replace', 'need_methods', 'need_files', 'commit_title', 'commit_desc',
+             'http', 'https', 'json', 'csharp', 'python', 'html', 'css', 'sql',
+         }
+         def resolve_symbol(
+             sym_name: str,
+             explicit_file: str | None = None,
+             ctx_file: str | None = None,
+             class_hint: str | None = None,
+             prefer_func: bool = True,
+             allow_class: bool = True,
+         ) -> list[dict]:
+             clean_s = sym_name.strip().rstrip('()').strip()
+             if not clean_s or clean_s.lower() in stop_words:
+                 return []
+             cands = list(by_name.get(clean_s.casefold(), []))
+             if not cands:
+                 return []
+             if not allow_class:
+                 cands = [c for c in cands if c['kind'] != 'class']
+                 if not cands:
+                     return []
+             if explicit_file:
+                 ef_low = explicit_file.casefold()
+                 cands = [c for c in cands if c['rel_path'].casefold() == ef_low]
+                 if not cands:
+                     return []
+             elif ctx_file:
+                 cf_low = ctx_file.casefold()
+                 ctx_hits = [c for c in cands if c['rel_path'].casefold() == cf_low]
+                 if ctx_hits:
+                     cands = ctx_hits
+             if class_hint:
+                 ch_low = class_hint.casefold()
+                 cl_hits = [c for c in cands if c['class_name'].casefold() == ch_low and c['kind'] != 'class']
+                 if cl_hits:
+                     cands = cl_hits
+                 else:
+                     return []
+             exact_case = [c for c in cands if c['raw_name'] == clean_s]
+             if exact_case:
+                 cands = exact_case
+             if prefer_func:
+                 fn_only = [c for c in cands if c['kind'] != 'class']
+                 if fn_only:
+                     cands = fn_only
+             return cands[:5]
+         def extract_name_from_token(tok: str) -> tuple[str | None, str | None, bool]:
+             s = tok.strip()
+             if not s or '/' in s or '\\' in s:
+                 return None, None, False
+             if '.' in s and '(' not in s and ('.' + s.rsplit('.', 1)[1].lower()) in ext_set:
+                 return None, None, False
+             had_parens = '(' in s
+             if had_parens:
+                 s = s.split('(', 1)[0].strip()
+             parts = s.split()
+             if not parts:
+                 return None, None, False
+             last = re.sub(r'<[^>]*>$', '', parts[-1].strip()).strip()
+             if '.' in last:
+                 left, right = last.rsplit('.', 1)
+                 left = left.rsplit('.', 1)[-1]
+                 if ('.' + right.lower()) in ext_set:
+                     return None, None, False
+                 if left.lower() in ('self', 'this', 'base', 'super', 'cls'):
+                     return None, right, had_parens
+                 return left, right, had_parens
+             if re.match(r'^[A-Za-z_~][A-Za-z0-9_]*$', last):
+                 return None, last, had_parens
+             return None, None, False
+         found: list[dict] = []
+         seen_keys: set[tuple[str, int, int]] = set()
+         missing: list[str] = []
+         seen_missing: set[str] = set()
+         def add_found(items_list: list[dict]) -> bool:
+             added = False
+             for item in items_list:
+                 key = (item['rel_path'], item['start'], item['end'])
+                 if key not in seen_keys:
+                     seen_keys.add(key)
+                     found.append(item)
+                 added = True
+             return added
+         def add_missing(label: str):
+             norm = label.strip()
+             if norm and norm.casefold() not in seen_missing:
+                 seen_missing.add(norm.casefold())
+                 missing.append(norm)
+         # Выделяем секцию NEED_METHODS:, если ИИ использовал структурированный формат
+         has_need_block = bool(re.search(r'^\s*NEED_METHODS\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
+         target_lines = []
+         if has_need_block:
+             in_nm = False
+             for ln in raw_text.split('\n'):
+                 s = ln.strip()
+                 if re.match(r'^NEED_METHODS\s*:', s, re.IGNORECASE):
+                     in_nm = True
+                     after = re.sub(r'^NEED_METHODS\s*:', '', s, flags=re.IGNORECASE).strip()
+                     if after:
+                         target_lines.append(after)
+                     continue
+                 if in_nm:
+                     if s.startswith('```') or re.match(r'^(?:NEED_FILES|COMMIT_TITLE|COMMIT_DESC)\s*:', s, re.IGNORECASE):
+                         in_nm = False
+                         continue
+                     if s:
+                         target_lines.append(ln)
+         lines_to_scan = target_lines if (has_need_block and target_lines) else raw_text.split('\n')
+         ctx_file = None
+         for raw_line in lines_to_scan:
+             line = re.sub(r'^\s*(?:METHOD\s*:\s*)', '', raw_line, flags=re.IGNORECASE)
+             line_tokens = {w.casefold() for w in re.findall(r'[A-Za-z0-9_]{2,}', line)}
+             # Определяем файловый контекст строки
+             line_file = None
+             for fm in file_rx.finditer(line):
+                 before = line[max(0, fm.start() - 8):fm.start()].lower()
+                 if before.endswith(('http://', 'https://')):
+                     continue
+                 f_res = self._resolve_requested_file_in_keys(fm.group(1), files_keys, proj_name, None, None, line_tokens)
+                 if f_res:
+                     line_file = f_res
+                     ctx_file = f_res
+                     break
+             line_rem = line
+             matched_on_line = False
+             # 1. Явные пары: путь/к/файлу.cs::Класс.Метод или файл.py -> метод
+             def _handle_explicit(m):
+                 nonlocal matched_on_line
+                 f_raw, sym_raw = m.group(1), m.group(2)
+                 f_res = self._resolve_requested_file_in_keys(f_raw, files_keys, proj_name, None, None, line_tokens)
+                 sym_clean = re.sub(r'\s*\([^)]*\)\s*$', '', sym_raw).strip()
+                 if '.' in sym_clean:
+                     cls_h, m_name = sym_clean.rsplit('.', 1)
+                     cls_h = cls_h.rsplit('.', 1)[-1]
+                     hits = resolve_symbol(m_name, explicit_file=f_res, class_hint=cls_h, prefer_func=True, allow_class=False) if f_res else []
+                 else:
+                     hits = resolve_symbol(sym_clean, explicit_file=f_res, prefer_func=True, allow_class=True) if f_res else []
+                 if hits:
+                     add_found(hits)
+                     matched_on_line = True
+                 else:
+                     add_missing(f"{f_raw}::{sym_clean}")
+                 return ' ' * (m.end() - m.start())
+             line_rem = explicit_pair_rx.sub(_handle_explicit, line_rem)
+             # 2. Обращения вида ClassName.MethodName или self.method_name
+             def _handle_dotted(m):
+                 nonlocal matched_on_line
+                 left, right, parens = m.group(1), m.group(2), m.group(3)
+                 if ('.' + right.lower()) in ext_set:
+                     return m.group(0)
+                 if left.lower() in ('self', 'this', 'base', 'super', 'cls'):
+                     hits = resolve_symbol(right, ctx_file=line_file or ctx_file, prefer_func=True, allow_class=False)
+                     if hits:
+                         add_found(hits)
+                         matched_on_line = True
+                         return ' ' * (m.end() - m.start())
+                     return m.group(0)
+                 if left.casefold() in class_names_set:
+                     hits = resolve_symbol(right, ctx_file=line_file or ctx_file, class_hint=left, prefer_func=True, allow_class=False)
+                     if hits:
+                         add_found(hits)
+                         matched_on_line = True
+                         return ' ' * (m.end() - m.start())
+                     if has_need_block or parens:
+                         add_missing(f"{left}.{right}")
+                         return ' ' * (m.end() - m.start())
+                 return m.group(0)
+             line_rem = dotted_rx.sub(_handle_dotted, line_rem)
+             # 3. Имена в `...` или **...**
+             def _handle_markup(m):
+                 nonlocal matched_on_line
+                 inner = m.group(1) or m.group(2) or ""
+                 cls_h, sym_n, had_p = extract_name_from_token(inner)
+                 if sym_n:
+                     hits = resolve_symbol(
+                         sym_n,
+                         ctx_file=line_file or ctx_file,
+                         class_hint=cls_h,
+                         prefer_func=True,
+                         allow_class=(not had_p and cls_h is None),
+                     )
+                     if hits:
+                         add_found(hits)
+                         matched_on_line = True
+                         return ' ' * (m.end() - m.start())
+                     if has_need_block:
+                         add_missing(f"{cls_h}.{sym_n}" if cls_h else sym_n)
+                 return m.group(0)
+             line_rem = re.sub(r'`([^`\n]+)`|\*\*([^*\n]+)\*\*', _handle_markup, line_rem)
+             # 4. Вызовы/сигнатуры со скобками: MethodName()
+             for cm in call_rx.finditer(line_rem):
+                 hits = resolve_symbol(cm.group(1), ctx_file=line_file or ctx_file, prefer_func=True, allow_class=False)
+                 if hits:
+                     add_found(hits)
+                     matched_on_line = True
+             # 5. Простые идентификаторы в блоке NEED_METHODS: или в маркированных списках (- / * / 1.)
+             is_bullet = bool(re.match(r'^\s*(?:[-*•–—]|\d+[.)])\s+', line))
+             if has_need_block or is_bullet:
+                 cleaned_list = re.sub(r'^\s*(?:[-*•–—]|\d+[.)])\s+', '', line_rem)
+                 cleaned_list = file_rx.sub(' ', cleaned_list)
+                 toks = re.findall(r'\b([A-Za-z_~][A-Za-z0-9_]{2,})\b', cleaned_list)
+                 for tok in toks:
+                     if tok.lower() in stop_words:
+                         continue
+                     hits = resolve_symbol(tok, ctx_file=line_file or ctx_file, prefer_func=True, allow_class=has_need_block)
+                     if hits:
+                         add_found(hits)
+                         matched_on_line = True
+                 if has_need_block and not matched_on_line:
+                     plain_cand = cleaned_list.strip(' ,;:`*')
+                     if plain_cand and re.search(r'[A-Za-z_]', plain_cand):
+                         add_missing(plain_cand)
+         # 6. Запасной поиск по всему тексту, если ничего не нашлось в структурированных форматах
+         if not found and not has_need_block:
+             cleaned_all = file_rx.sub(' ', raw_text)
+             for tok in re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{2,})\b', cleaned_all):
+                 if tok.lower() in stop_words:
+                     continue
+                 hits = resolve_symbol(tok, prefer_func=True, allow_class=False)
+                 if hits:
+                     add_found(hits)
+             if not found:
+                 for tok in re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{2,})\b', cleaned_all):
+                     if tok.lower() in stop_words:
+                         continue
+                     hits = resolve_symbol(tok, prefer_func=False, allow_class=True)
+                     if hits:
+                         add_found(hits)
+         return found, missing
+     def collect_requested_methods_from_clipboard(self):
+         raw_clip = self.get_clipboard().replace('\r\n', '\n')
+         if not raw_clip.strip():
+             self.status_var.set("⚠️ Буфер обмена пуст! Скопируйте ответ ИИ со списком нужных методов.")
+             messagebox.showinfo("Буфер пуст", "Сначала скопируйте сообщение нейросети со списком методов, затем нажмите эту кнопку.")
+             return
+         if (
+             (self._last_collected_bundle and raw_clip.strip() == self._last_collected_bundle.strip())
+             or raw_clip.lstrip().startswith(("Вот запрошенные методы (", "Вот запрошенные файлы ("))
+         ):
+             self.status_var.set("ℹ️ Собранные методы уже в буфере обмена — просто нажмите Ctrl+V в чате с ИИ!")
+             return
+         self.reload_project()
+         found_items, missing_mentions = self._extract_and_resolve_requested_methods(
+             raw_clip, self.active_project, self.files_cache, self.struct_cache
+         )
+         # Авто-переключение вкладки проекта, если нужные методы находятся в другом открытом проекте
+         switched_to = None
+         if len(self.projects) > 1 and (not found_items or missing_mentions):
+             best_proj = self.active_project
+             best_count = len(found_items)
+             for proj_path in self.projects:
+                 if proj_path == self.active_project:
+                     continue
+                 p_files = self._read_project_files_quick(proj_path)
+                 p_struct = self._build_struct_map_quick(p_files)
+                 cand_found, _ = self._extract_and_resolve_requested_methods(raw_clip, proj_path, p_files, p_struct)
+                 if len(cand_found) > best_count:
+                     best_count = len(cand_found)
+                     best_proj = proj_path
+             if best_proj != self.active_project:
+                 self.switch_project(best_proj)
+                 switched_to = os.path.basename(best_proj.rstrip('/\\'))
+                 found_items, missing_mentions = self._extract_and_resolve_requested_methods(
+                     raw_clip, self.active_project, self.files_cache, self.struct_cache
+                 )
+         now_t = datetime.now().strftime("%H:%M:%S")
+         if self.log_box.get("1.0", tk.END).strip():
+             self.log_write("\n" + "═" * 70 + "\n", "log_head")
+         if not found_items:
+             self.log_write(f"🕒 [{now_t}] 🔧 ПОИСК МЕТОДОВ ИЗ ОТВЕТА ИИ: совпадений не найдено.\n", "log_err")
+             if missing_mentions:
+                 self.log_write(f"❌ Упомянуты, но не найдены в проекте: {', '.join(missing_mentions)}\n", "log_reason")
+             else:
+                 self.log_write("ℹ️ В тексте из буфера не обнаружено названий методов/классов проекта.\n", "log_info")
+             self.status_var.set("⚠️ Не удалось найти методы проекта в тексте из буфера обмена.")
+             return
+         collected = []
+         parts = []
+         total_lines = 0
+         for item in found_items:
+             rel_path = item['rel_path']
+             content = self.files_cache.get(rel_path)
+             if content is None:
+                 continue
+             lines = content.split('\n')
+             start_ln = max(1, min(int(item['start']), len(lines)))
+             end_ln = max(start_ln, min(int(item['end']), len(lines)))
+             # Подхватываем декораторы Python (@...) и атрибуты C# ([...]) прямо над методом
+             real_start = start_ln
+             while real_start > 1:
+                 prev = lines[real_start - 2].strip()
+                 if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
+                     real_start -= 1
+                 else:
+                     break
+             snippet = '\n'.join(lines[real_start - 1:end_ln]).rstrip('\n')
+             ln_cnt = snippet.count('\n') + 1 if snippet else 0
+             total_lines += ln_cnt
+             lang = self._guess_code_lang(rel_path)
+             kind_ru = "класс" if item['kind'] == 'class' else "метод"
+             parts.append(
+                 f"FILE: {rel_path} ({kind_ru} {item['label']}, стр. {real_start}-{end_ln})\n"
+                 f"```{lang}\n{snippet}\n```"
+             )
+             collected.append((rel_path, item['label'], real_start, end_ln, ln_cnt))
+         if self.auto_git_push_var.get():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         bundle = (
+             f"Вот запрошенные методы ({len(collected)} шт.):\n\n"
+             + "\n\n".join(parts)
+             + reply_rule
+         )
+         total_kb = len(bundle.encode("utf-8")) / 1024.0
+         self._last_collected_bundle = bundle
+         self.set_clipboard(bundle)
+         if switched_to:
+             self.log_write(f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info")
+         self.log_write(
+             f"🕒 [{now_t}] 🔧 СОБРАНО МЕТОДОВ ИЗ ОТВЕТА ИИ: {len(collected)} шт. | Не найдено: {len(missing_mentions)} | {total_lines} стр. ({total_kb:.1f} КБ)\n",
+             "log_head",
+         )
+         self.log_write("-" * 70 + "\n", "log_head")
+         for idx, (rel_path, label, s_ln, e_ln, ln_cnt) in enumerate(collected, 1):
+             self.log_write(f"✅ {idx:2d}. {rel_path} :: {label} (стр. {s_ln}-{e_ln}, {ln_cnt} стр.)\n", "log_ok")
+         for miss in missing_mentions:
+             self.log_write(f"❌ Не найден: {miss}\n", "log_err")
+         self.log_write("📋 Готовый пакет методов скопирован в буфер обмена — просто нажмите Ctrl+V в чате!\n", "log_info")
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(
+             text=f"🔧 Собрано методов для ИИ: {len(collected)} шт. ({total_kb:.1f} КБ) — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
+         )
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(
+             tk.END,
+             f"=== 🔧 СОБРАНО МЕТОДОВ: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ) — УЖЕ В БУФЕРЕ (Ctrl+V)! ===\n",
+             "header",
+         )
+         for idx, (rel_path, label, s_ln, e_ln, ln_cnt) in enumerate(collected, 1):
+             self.editor.insert(tk.END, f"+ {idx:2d}. {rel_path} :: {label} (стр. {s_ln}-{e_ln}, {ln_cnt} стр.)\n", "diff_add")
+         if missing_mentions:
+             self.editor.insert(tk.END, "\n=== ❌ НЕ НАЙДЕНО В ПРОЕКТЕ ===\n", "header")
+             for miss in missing_mentions:
+                 self.editor.insert(tk.END, f"- {miss}\n", "diff_del")
+         self.editor.insert(tk.END, f"\n{'=' * 70}\n=== 📋 ТЕКСТ, СКОПИРОВАННЫЙ В БУФЕР ОБМЕНА ===\n\n", "header")
+         self.editor.insert(tk.END, bundle)
+         miss_note = f" | ❌ Не найдено: {len(missing_mentions)}" if missing_mentions else ""
+         self.status_var.set(
+             f"🔧 Собрано методов: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ){miss_note} — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
+         )
```

---

## ⚡ Изменения от 2026-12-14 15:12:00
**Коммит:** Вынос кнопок навигации редактора в верхний блок Ribbon и компактная строка заголовка
> Кнопки «Назад» и «К реализации (F12)» перенесены в отдельный блок «НАВИГАЦИЯ» на верхней ленте, а дублирующие кнопки шпаргалок убраны из панели редактора. Панель заголовка файла и Sticky-строка объединены в одну компактную полосу, освободив больше места для кода.
**Файлы (1):** main.py | **Применено:** 5 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- # Блок 5: ИСТОРИЯ И ОТКАТ
-         g5_r1, g5_r2 = make_ribbon_group("ИСТОРИЯ", "#8b949e")
-         tk.Button(g5_r1, text="📜 Лог правок", bg="#6b4616", fg="white", activebackground="#85581c", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=(0, 4))
-         tk.Button(g5_r1, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT)
-         tk.Button(g5_r2, text="↗️ Открыть в Windows", command=self.open_changes_log_external, **btn_sec, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
+ # Блок 5: ИСТОРИЯ И ОТКАТ
+         g5_r1, g5_r2 = make_ribbon_group("ИСТОРИЯ", "#8b949e")
+         tk.Button(g5_r1, text="📜 Лог правок", bg="#6b4616", fg="white", activebackground="#85581c", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g5_r1, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT)
+         tk.Button(g5_r2, text="↗️ Открыть в Windows", command=self.open_changes_log_external, **btn_sec, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
+         # Блок 6: НАВИГАЦИЯ ПО КОДУ
+         g6_r1, g6_r2 = make_ribbon_group("НАВИГАЦИЯ", "#569cd6")
+         tk.Button(g6_r1, text="➡️ К реализации (F12)", bg="#0e639c", fg="#ffffff", activebackground="#1479bd", command=self.goto_definition_at_cursor, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
+         tk.Button(g6_r2, text="◀ Назад (Alt+←)", command=self.navigate_back, **btn_sec, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
```

```diff
@@ Изменение #2 @@
- ed_top = tk.Frame(editor_frame, bg="#252526")
-         ed_top.pack(side=tk.TOP, fill=tk.X)
-         tk.Button(ed_top, text="◀ Назад", bg="#333337", fg="#dcdcdc", activebackground="#45454a", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.navigate_back, cursor="hand2").pack(side=tk.LEFT, padx=(6, 2), pady=4)
-         tk.Button(ed_top, text="➡️ К реализации (F12)", bg="#0e639c", fg="#ffffff", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=self.goto_definition_at_cursor, cursor="hand2").pack(side=tk.LEFT, padx=(2, 6), pady=4)
-         self.view_mode_lbl = tk.Label(ed_top, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6", font=("Segoe UI", 9, "bold"), padx=6, pady=6)
-         self.view_mode_lbl.pack(side=tk.LEFT)
-         tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=(2, 8), pady=4)
-         tk.Button(ed_top, text="Шпаргалка (Коммит)", bg="#4b3f72", fg="#ffffff", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_commit_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=2, pady=4)
-         # Одна прилипающая строка сверху (Sticky Line как в PyCharm: цикл -> метод -> класс)
-         self.sticky_var = tk.StringVar(value="")
-         self.sticky_btn = tk.Button(
-             editor_frame, textvariable=self.sticky_var,
-             bg="#26262a", fg="#dcdcaa", activebackground="#33333a", activeforeground="#ffffff",
-             relief=tk.FLAT, anchor="w", font=("Consolas", 9, "bold"),
-             padx=12, pady=3, cursor="hand2", command=self.on_sticky_click
-         )
-         self.sticky_btn.pack(side=tk.TOP, fill=tk.X)
-         tk.Frame(editor_frame, bg="#38383d", height=1).pack(side=tk.TOP, fill=tk.X)
+ # Одна компактная строка-заголовок + Sticky Line (без лишних кнопок, экономит место для кода)
+         ed_slim = tk.Frame(editor_frame, bg="#252526")
+         ed_slim.pack(side=tk.TOP, fill=tk.X)
+         self.view_mode_lbl = tk.Label(
+             ed_slim, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6",
+             font=("Segoe UI", 8, "bold"), padx=8, pady=3, anchor="w"
+         )
+         self.view_mode_lbl.pack(side=tk.LEFT)
+         self.sticky_var = tk.StringVar(value="")
+         self.sticky_btn = tk.Button(
+             ed_slim, textvariable=self.sticky_var,
+             bg="#252526", fg="#dcdcaa", activebackground="#33333a", activeforeground="#ffffff",
+             relief=tk.FLAT, anchor="w", font=("Consolas", 8, "bold"),
+             padx=8, pady=2, cursor="hand2", command=self.on_sticky_click
+         )
+         self.sticky_btn.pack(side=tk.LEFT, fill=tk.X, expand=True)
+         tk.Frame(editor_frame, bg="#333640", height=1).pack(side=tk.TOP, fill=tk.X)
```

```diff
@@ Изменение #3 @@
- else:
-             self.view_mode_lbl.config(text=f"📄 {rel_path} (стр. {target_line})  |  Ctrl+Клик по методу — к реализации")
+ else:
+             self.view_mode_lbl.config(text=f"📄 {rel_path} (стр. {target_line})")
```

```diff
@@ Изменение #4 @@
- def show_cheatsheet_in_editor(self):
-         if self.active_view_mode != "code":
-             self.show_code_view()
-         self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов (только код)")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, AI_CHEATSHEET)
-     def copy_cheatsheet_only(self):
-         self.set_clipboard(AI_CHEATSHEET)
-         self.status_var.set("📖 Шпаргалка (только код) скопирована в буфер!")
-     def show_commit_cheatsheet_in_editor(self):
-         if self.active_view_mode != "code":
-             self.show_code_view()
-         self.view_mode_lbl.config(text="📝 Шпаргалка для ИИ (Название коммита + 1–2 предложения + код)")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, AI_CHEATSHEET_COMMIT)
-     def copy_commit_cheatsheet_only(self):
-         self.show_commit_cheatsheet_in_editor()
-         self.set_clipboard(AI_CHEATSHEET_COMMIT)
-         self.status_var.set("📝 Шпаргалка с коммитом (COMMIT_TITLE + COMMIT_DESC) скопирована в буфер!")
-     def show_and_copy_browser_script(self):
-         if self.active_view_mode != "code":
-             self.show_code_view()
-         self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
+ def show_cheatsheet_in_editor(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов (только код)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, AI_CHEATSHEET)
+     def copy_cheatsheet_only(self):
+         self.show_cheatsheet_in_editor()
+         self.set_clipboard(AI_CHEATSHEET)
+         self.status_var.set("📖 Шпаргалка (только код) скопирована в буфер!")
+     def show_commit_cheatsheet_in_editor(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(text="📝 Шпаргалка для ИИ (Название коммита + 1–2 предложения + код)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, AI_CHEATSHEET_COMMIT)
+     def copy_commit_cheatsheet_only(self):
+         self.show_commit_cheatsheet_in_editor()
+         self.set_clipboard(AI_CHEATSHEET_COMMIT)
+         self.status_var.set("📝 Шпаргалка с коммитом (COMMIT_TITLE + COMMIT_DESC) скопирована в буфер!")
+     def show_and_copy_browser_script(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
```

```diff
@@ Изменение #5 @@
- def open_changes_log_here(self):
-         if self.active_view_mode != "code":
-             self.show_code_view()
-         log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
-         self.view_mode_lbl.config(text=f"📜 Файл изменений: {CHANGES_LOG_FILE}")
+ def open_changes_log_here(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.current_file = None
+         self.sticky_target_line = None
+         self.sticky_var.set("")
+         log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
+         self.view_mode_lbl.config(text=f"📜 Файл изменений: {CHANGES_LOG_FILE}")
```

---

## ⚡ Изменения от 2026-12-14 15:09:09
**Коммит:** Безопасный Авто-Pull без скрытия файлов в stash и фикс дублирования блоков
> Убрано автоматическое выполнение git stash push -u при фоновом Авто-Pull, чтобы локальные и неотслеживаемые файлы никогда не пропадали из папки проекта. Увеличен лимит MAX_FILE_SIZE до 2 МБ, исправлено дублирование коротких блоков в JS-скрипте (v3.5) и добавлена дедупликация блоков в apply_from_clipboard.
**Файлы (1):** main.py | **Применено:** 7 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- // @version      3.4
- // @description  Авто-мост из Google AI Studio в AI Studio Bridge (с поддержкой COMMIT_TITLE/COMMIT_DESC!)
+ // @version      3.5
+ // @description  Авто-мост из Google AI Studio в AI Studio Bridge (COMMIT_TITLE/DESC без дублей!)
```

```diff
@@ Изменение #2 @@
- if (node.tagName === "PRE") {
-                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
-             } else if (/^(P|H1|H2|H3|H4|DIV|SPAN)$/.test(node.tagName) && node.children.length <= 3) {
-                 const t = (node.innerText || node.textContent || "").trim();
-                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT)\s*:/i.test(t) && t.length < 500) chunks.push(t);
-             }
+ if (node.tagName === "PRE") {
+                 chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
+             } else if (
+                 /^(P|H1|H2|H3|H4|DIV|SPAN)$/.test(node.tagName) &&
+                 node.children.length <= 3 &&
+                 !node.closest("pre, code") &&
+                 !node.querySelector("pre, code")
+             ) {
+                 const t = (node.innerText || node.textContent || "").trim();
+                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT)\s*:/i.test(t) && t.length < 500) chunks.push(t);
+             }
```

```diff
@@ Изменение #3 @@
- showToast("🟢 Авто-мост AI Bridge v3.4 активен!");
+ showToast("🟢 Авто-мост AI Bridge v3.5 активен!");
```

```diff
@@ Изменение #4 @@
- rel_p = os.path.relpath(abs_p, self.active_project).replace('\\', '/')
-                         with open(abs_p, 'r', encoding='utf-8') as f:
-                             content = f.read().replace('\r\n', '\n')
-                         self.files_cache[rel_p] = content
-                         ext = os.path.splitext(rel_p)[1].lower()
-                         if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
-                             self.struct_cache[rel_p] = parse_code_structure(content, ext)
-                     except Exception:
-                         pass
+ rel_p = os.path.relpath(abs_p, self.active_project).replace('\\', '/')
+                         with open(abs_p, 'r', encoding='utf-8', errors='replace') as f:
+                             content = f.read().replace('\r\n', '\n')
+                         self.files_cache[rel_p] = content
+                         ext = os.path.splitext(rel_p)[1].lower()
+                         if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
+                             try:
+                                 self.struct_cache[rel_p] = parse_code_structure(content, ext)
+                             except Exception:
+                                 self.struct_cache[rel_p] = []
+                     except Exception:
+                         pass
```

```diff
@@ Изменение #5 @@
- rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
-         is_dirty = bool(rc_st == 0 and out_st.strip())
-         stashed = False
-         if is_dirty:
-             rc_sh, out_sh = self._run_git(["stash", "push", "-u", "-m", "AI Bridge auto-pull"], cwd=cwd, timeout=30)
-             if rc_sh == 0 and "no local changes" not in out_sh.lower():
-                 stashed = True
+ rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
+         dirty_lines = [ln for ln in out_st.splitlines() if ln.strip()] if rc_st == 0 else []
+         tracked_dirty = [ln for ln in dirty_lines if not ln.startswith("??")]
+         # В фоновом Авто-Pull НИКОГДА не прячем несохранённые правки в stash — просто показываем бейдж ↓N
+         if is_auto and tracked_dirty:
+             return "behind_only", [], str(behind)
+         stashed = False
+         if tracked_dirty:
+             rc_sh, out_sh = self._run_git(["stash", "push", "-m", "AI Bridge auto-pull"], cwd=cwd, timeout=30)
+             if rc_sh == 0 and "no local changes" not in out_sh.lower():
+                 stashed = True
```

```diff
@@ Изменение #6 @@
- blocks = []
-         prev_end = 0
+ blocks = []
+         seen_blk_keys = set()
+         prev_end = 0
```

```diff
@@ Изменение #7 @@
- blocks.append((hint_file, search_body, replace_body))
-             prev_end = m.end()
+ blk_key = (hint_file.casefold(), search_body.strip(), replace_body.strip())
+             if blk_key not in seen_blk_keys:
+                 seen_blk_keys.add(blk_key)
+                 blocks.append((hint_file, search_body, replace_body))
+             prev_end = m.end()
```

---

## ⚡ Изменения от 2026-12-14 14:51:29
**Коммит:** Интерфейс в стиле Word Ribbon и просмотр веток/графа Git как в Fork
> Переработана верхняя панель на логические блоки с подписями в стиле Microsoft Word Ribbon (ИИ-Мост, Для ИИ, Git и GitHub, Проект, История). Добавлен встроенный просмотр веток, цветного графа коммитов, локальных изменений и diff файлов в стиле Fork с переключением, созданием и слиянием веток.
**Файлы (1):** main.py | **Применено:** 13 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self._conflict_win = None
-         self._pending_stash_pop = False
-         self._auto_pull_busy = False
+ self._conflict_win = None
+         self._pending_stash_pop = False
+         self._auto_pull_busy = False
+         self.active_view_mode = "code"
+         self._git_commits_data = []
+         self._git_filtered_commits = []
+         self._git_selected_sha = None
+         self._git_branch_filter = None
+         self._git_show_local_changes = False
+         self._git_current_branch = "main"
+         self._git_sel_rect_id = None
+         self._git_search_var = tk.StringVar()
+         self._git_search_after_id = None
+         self._git_canvas_resize_id = None
```

```diff
@@ Изменение #2 @@
- def _build_ui(self):
-         # 1. ВКЛАДКИ ПРОЕКТОВ (СВЕРХУ КАК В FORK)
-         top_frame = tk.Frame(self, bg="#181818", height=40)
-         top_frame.pack(side=tk.TOP, fill=tk.X)
-         self.tabs_container = tk.Frame(top_frame, bg="#181818")
-         self.tabs_container.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=4)
-         tk.Button(top_frame, text="➕ Открыть проект", bg="#2d2d2d", fg="#ffffff", activebackground="#3e3e42", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=12, pady=4, command=self.add_project_dialog, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)
-         # 2. ПАНЕЛЬ КНОПОК
-         toolbar = tk.Frame(self, bg="#252526", pady=4, padx=10)
-         self.toolbar = toolbar
-         toolbar.pack(side=tk.TOP, fill=tk.X)
-         bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 4, "cursor": "hand2"}
-         tb_row1 = tk.Frame(toolbar, bg="#252526")
-         tb_row1.pack(side=tk.TOP, fill=tk.X, pady=(0, 3))
-         tb_row2 = tk.Frame(toolbar, bg="#252526")
-         tb_row2.pack(side=tk.TOP, fill=tk.X)
-         tk.Button(tb_row1, text="⚡ ПРИМЕНИТЬ ИЗ БУФЕРА", bg="#0e639c", fg="white", activebackground="#1177bb", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 6))
-         tk.Checkbutton(tb_row1, text="🟢 Авто-применение", variable=self.auto_apply_var, bg="#252526", fg="#4ec9b0", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(2, 8))
-         tk.Button(tb_row1, text="📥 Найти файлы из ответа", bg="#007f7f", fg="white", activebackground="#009e9e", command=self.collect_requested_files_from_clipboard, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row1, text="📄 Копировать файл/класс", bg="#68217a", fg="white", activebackground="#823099", command=self.copy_selected_item, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row1, text="📋 Весь проект + Шпаргалка", bg="#2ea043", fg="white", activebackground="#3fb950", command=self.copy_project_with_prompt, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row1, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row1, text="📝 Шпаргалка (Коммит)", bg="#4b3f72", fg="#ffffff", activebackground="#605191", command=self.copy_commit_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row1, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
-         tk.Button(tb_row2, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=(10, 4))
-         tk.Button(tb_row2, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Checkbutton(tb_row2, text="🐙 Авто-коммит + Push", variable=self.auto_git_push_var, bg="#252526", fg="#7ee787", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(10, 2))
-         tk.Checkbutton(tb_row2, text="⬇️ Авто-Pull", variable=self.auto_git_pull_var, bg="#252526", fg="#9cdcfe", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(2, 4))
-         self.git_pull_btn = tk.Button(tb_row2, text="⬇️ Pull", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self._on_git_pull_button_click, **bs)
-         self.git_pull_btn.pack(side=tk.LEFT, padx=3)
-         tk.Button(tb_row2, text="🚀 Commit & Push", bg="#1f6f54", fg="#ffffff", activebackground="#29916e", command=self.open_manual_commit_dialog, **bs).pack(side=tk.LEFT, padx=3)
-         self.github_btn = tk.Button(tb_row2, text="🐙 GitHub", bg="#3a3d41", fg="#ffffff", activebackground="#4b4e52", command=self.open_github_settings_dialog, **bs)
-         self.github_btn.pack(side=tk.LEFT, padx=3)
-         tk.Button(tb_row2, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
+ def _build_ui(self):
+         # 1. ВКЛАДКИ ПРОЕКТОВ И ПЕРЕКЛЮЧАТЕЛЬ РЕЖИМОВ (СВЕРХУ КАК В FORK)
+         top_frame = tk.Frame(self, bg="#16171a", height=40)
+         top_frame.pack(side=tk.TOP, fill=tk.X)
+         self.tabs_container = tk.Frame(top_frame, bg="#16171a")
+         self.tabs_container.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6, pady=4)
+         tk.Button(
+             top_frame, text="➕ Открыть проект", bg="#2b2e36", fg="#e6edf3",
+             activebackground="#3a3f4a", relief=tk.FLAT, font=("Segoe UI", 9, "bold"),
+             padx=12, pady=4, command=self.add_project_dialog, cursor="hand2"
+         ).pack(side=tk.RIGHT, padx=(4, 8), pady=4)
+         mode_sw = tk.Frame(top_frame, bg="#22252c", highlightbackground="#343844", highlightthickness=1)
+         mode_sw.pack(side=tk.RIGHT, padx=6, pady=4)
+         self.mode_code_btn = tk.Button(
+             mode_sw, text="💻 Код", bg="#0e639c", fg="#ffffff", activebackground="#1177bb",
+             relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=11, pady=3,
+             command=self.show_code_view, cursor="hand2"
+         )
+         self.mode_code_btn.pack(side=tk.LEFT)
+         self.mode_git_btn = tk.Button(
+             mode_sw, text="🌿 Git / Ветки", bg="#22252c", fg="#b0b8c4", activebackground="#343946",
+             relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=11, pady=3,
+             command=self.show_git_fork_view, cursor="hand2"
+         )
+         self.mode_git_btn.pack(side=tk.LEFT)
+         # 2. ЛЕНТА КОМАНД ПО БЛОКАМ (В СТИЛЕ MICROSOFT WORD RIBBON)
+         toolbar = tk.Frame(self, bg="#1c1e23")
+         self.toolbar = toolbar
+         toolbar.pack(side=tk.TOP, fill=tk.X)
+         ribbon_inner = tk.Frame(toolbar, bg="#1c1e23", padx=8, pady=5)
+         ribbon_inner.pack(side=tk.TOP, fill=tk.X)
+         tk.Frame(toolbar, bg="#30343e", height=1).pack(side=tk.BOTTOM, fill=tk.X)
+         card_bg = "#24272e"
+         btn_sec = {"bg": "#30343e", "fg": "#e6edf3", "activebackground": "#3e4350", "activeforeground": "#ffffff"}
+         bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 8, "pady": 4, "cursor": "hand2"}
+         cb_st = {
+             "bg": card_bg, "selectcolor": "#16181d", "activebackground": card_bg,
+             "activeforeground": "#ffffff", "font": ("Segoe UI", 8, "bold"), "cursor": "hand2",
+         }
+         def make_ribbon_group(title: str, accent: str):
+             card = tk.Frame(ribbon_inner, bg=card_bg, highlightbackground="#333742", highlightthickness=1)
+             card.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 7))
+             tk.Frame(card, bg=accent, height=2).pack(side=tk.TOP, fill=tk.X)
+             body = tk.Frame(card, bg=card_bg, padx=6, pady=4)
+             body.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
+             r1 = tk.Frame(body, bg=card_bg)
+             r1.pack(side=tk.TOP, fill=tk.X, pady=(0, 3))
+             r2 = tk.Frame(body, bg=card_bg)
+             r2.pack(side=tk.TOP, fill=tk.X)
+             tk.Label(card, text=title, bg="#1f2228", fg="#8b949e", font=("Segoe UI", 7, "bold"), pady=2).pack(side=tk.BOTTOM, fill=tk.X)
+             return r1, r2
+         # Блок 1: ИИ-МОСТ
+         g1_r1, g1_r2 = make_ribbon_group("ИИ-МОСТ", "#1f8ad6")
+         tk.Button(g1_r1, text="⚡ Применить", bg="#0e639c", fg="white", activebackground="#1479bd", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g1_r1, text="📥 Файлы из ответа", bg="#0f7474", fg="white", activebackground="#159191", command=self.collect_requested_files_from_clipboard, **bs).pack(side=tk.LEFT)
+         tk.Checkbutton(g1_r2, text="Авто-применение", variable=self.auto_apply_var, fg="#4ec9b0", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
+         tk.Button(g1_r2, text="🌐 Скрипт", command=self.show_and_copy_browser_script, **btn_sec, **bs).pack(side=tk.RIGHT)
+         # Блок 2: КОПИРОВАНИЕ ДЛЯ ИИ
+         g2_r1, g2_r2 = make_ribbon_group("КОПИРОВАНИЕ ДЛЯ ИИ", "#2ea043")
+         tk.Button(g2_r1, text="📋 Весь проект", bg="#238636", fg="white", activebackground="#2ea043", command=self.copy_project_with_prompt, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g2_r1, text="📄 Файл / класс", command=self.copy_selected_item, **btn_sec, **bs).pack(side=tk.LEFT)
+         tk.Button(g2_r2, text="📖 Шпаргалка", command=self.copy_cheatsheet_only, **btn_sec, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g2_r2, text="📝 С коммитом", bg="#433866", fg="#ffffff", activebackground="#554780", command=self.copy_commit_cheatsheet_only, **bs).pack(side=tk.LEFT)
+         # Блок 3: GIT И GITHUB (FORK)
+         g3_r1, g3_r2 = make_ribbon_group("GIT И GITHUB (FORK)", "#8957e5")
+         self.ribbon_git_view_btn = tk.Button(g3_r1, text="🌿 Ветки и Граф", bg="#4f3d8a", fg="white", activebackground="#634dab", command=self.toggle_git_fork_view, **bs)
+         self.ribbon_git_view_btn.pack(side=tk.LEFT, padx=(0, 4))
+         self.git_pull_btn = tk.Button(g3_r1, text="⬇️ Pull", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self._on_git_pull_button_click, **bs)
+         self.git_pull_btn.pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g3_r1, text="🚀 Commit & Push", bg="#1f6f54", fg="#ffffff", activebackground="#29916e", command=self.open_manual_commit_dialog, **bs).pack(side=tk.LEFT)
+         tk.Checkbutton(g3_r2, text="Авто-Push", variable=self.auto_git_push_var, fg="#7ee787", **cb_st).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Checkbutton(g3_r2, text="Авто-Pull", variable=self.auto_git_pull_var, fg="#9cdcfe", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
+         self.github_btn = tk.Button(g3_r2, text="🐙 GitHub", bg="#30343e", fg="#ffffff", activebackground="#3e4350", command=self.open_github_settings_dialog, **bs)
+         self.github_btn.pack(side=tk.RIGHT)
+         # Блок 4: СБОРКА И ЗАПУСК
+         g4_r1, g4_r2 = make_ribbon_group("СБОРКА И ЗАПУСК", "#d29922")
+         tk.Button(g4_r1, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#756820", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g4_r1, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g4_r1, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT)
+         tk.Button(g4_r2, text="🔄 Обновить файлы", command=self.reload_project, **btn_sec, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
+         # Блок 5: ИСТОРИЯ И ОТКАТ
+         g5_r1, g5_r2 = make_ribbon_group("ИСТОРИЯ", "#8b949e")
+         tk.Button(g5_r1, text="📜 Лог правок", bg="#6b4616", fg="white", activebackground="#85581c", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(g5_r1, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT)
+         tk.Button(g5_r2, text="↗️ Открыть в Windows", command=self.open_changes_log_external, **btn_sec, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)
```

```diff
@@ Изменение #3 @@
- # 3. ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
-         main_paned = tk.PanedWindow(self, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
-         self.main_paned = main_paned
-         main_paned.pack(fill=tk.BOTH, expand=True)
-         main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
+ # 3. КОНТЕЙНЕР РАБОЧЕЙ ОБЛАСТИ (ПЕРЕКЛЮЧЕНИЕ МЕЖДУ РЕДАКТОРОМ КОДА И GIT FORK VIEW)
+         self.workspace_container = tk.Frame(self, bg="#1e1e1e")
+         self.workspace_container.pack(fill=tk.BOTH, expand=True)
+         # ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ КОДА: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
+         main_paned = tk.PanedWindow(self.workspace_container, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         self.main_paned = main_paned
+         main_paned.pack(fill=tk.BOTH, expand=True)
+         main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))
```

```diff
@@ Изменение #4 @@
- # Статус-бар
-         self.status_var = tk.StringVar(value="Готов к работе! Вводите слово в поиске справа, чтобы найти нужные классы.")
-         tk.Label(self, textvariable=self.status_var, bg="#007acc", fg="white", font=("Segoe UI", 9), anchor="w", padx=10, pady=3).pack(side=tk.BOTTOM, fill=tk.X)
-         self.show_cheatsheet_in_editor()
+ # Встроенный Fork-интерфейс просмотра веток и графа коммитов
+         self._build_git_fork_view()
+         # Статус-бар
+         self.status_var = tk.StringVar(value="Готов к работе! Вводите слово в поиске справа, чтобы найти нужные классы.")
+         tk.Label(self, textvariable=self.status_var, bg="#007acc", fg="white", font=("Segoe UI", 9), anchor="w", padx=10, pady=3).pack(side=tk.BOTTOM, fill=tk.X)
+         self.show_cheatsheet_in_editor()
```

```diff
@@ Изменение #5 @@
- def _open_file_in_editor(self, rel_path: str, target_line: int = 1, save_history: bool = True):
-         content = self.files_cache.get(rel_path)
+ def _open_file_in_editor(self, rel_path: str, target_line: int = 1, save_history: bool = True):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         content = self.files_cache.get(rel_path)
```

```diff
@@ Изменение #6 @@
- def _on_sash_dragged(self):
-         """Запоминаем ширину/высоту панелей ТОЛЬКО когда пользователь сам двигает разделитель."""
-         if not self._layout_restored or self.winfo_width() <= 500:
-             return
+ def _on_sash_dragged(self):
+         """Запоминаем ширину/высоту панелей ТОЛЬКО когда пользователь сам двигает разделитель."""
+         if self.active_view_mode != "code" or not self._layout_restored or self.winfo_width() <= 500:
+             return
```

```diff
@@ Изменение #7 @@
- def _restore_sashes(self):
-         self.update_idletasks()
+ def _restore_sashes(self):
+         if self.active_view_mode != "code":
+             return
+         self.update_idletasks()
```

```diff
@@ Изменение #8 @@
- def switch_project(self, proj_path):
-         self.active_project = proj_path
-         self.modified_methods.clear()
-         self.modified_files.clear()
-         self.file_diffs.clear()
-         self.last_ai_commit_title = ""
-         self.last_ai_commit_desc = ""
-         self.search_var.set("")
-         self._update_git_pull_button_ui(conflicts=0, behind=0)
-         self._save_config()
-         self._render_project_tabs()
-         self.reload_project()
-         self.status_var.set(f"Активный проект: {proj_path}")
-         self.after(400, lambda: self._git_sync_pull_async(is_auto=True, silent_auth=True))
+ def switch_project(self, proj_path):
+         self.active_project = proj_path
+         self.modified_methods.clear()
+         self.modified_files.clear()
+         self.file_diffs.clear()
+         self.last_ai_commit_title = ""
+         self.last_ai_commit_desc = ""
+         self._git_branch_filter = None
+         self._git_selected_sha = None
+         self._git_show_local_changes = False
+         self.search_var.set("")
+         self._update_git_pull_button_ui(conflicts=0, behind=0)
+         self._save_config()
+         self._render_project_tabs()
+         self.reload_project()
+         if self.active_view_mode == "git":
+             self.refresh_git_fork_view()
+         self.status_var.set(f"Активный проект: {proj_path}")
+         self.after(400, lambda: self._git_sync_pull_async(is_auto=True, silent_auth=True))
```

```diff
@@ Изменение #9 @@
- def show_cheatsheet_in_editor(self):
-         self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов (только код)")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, AI_CHEATSHEET)
-     def copy_cheatsheet_only(self):
-         self.set_clipboard(AI_CHEATSHEET)
-         self.status_var.set("📖 Шпаргалка (только код) скопирована в буфер!")
-     def show_commit_cheatsheet_in_editor(self):
-         self.view_mode_lbl.config(text="📝 Шпаргалка для ИИ (Название коммита + 1–2 предложения + код)")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, AI_CHEATSHEET_COMMIT)
-     def copy_commit_cheatsheet_only(self):
-         self.show_commit_cheatsheet_in_editor()
-         self.set_clipboard(AI_CHEATSHEET_COMMIT)
-         self.status_var.set("📝 Шпаргалка с коммитом (COMMIT_TITLE + COMMIT_DESC) скопирована в буфер!")
-     def show_and_copy_browser_script(self):
-         self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
+ def show_cheatsheet_in_editor(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов (только код)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, AI_CHEATSHEET)
+     def copy_cheatsheet_only(self):
+         self.set_clipboard(AI_CHEATSHEET)
+         self.status_var.set("📖 Шпаргалка (только код) скопирована в буфер!")
+     def show_commit_cheatsheet_in_editor(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.view_mode_lbl.config(text="📝 Шпаргалка для ИИ (Название коммита + 1–2 предложения + код)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, AI_CHEATSHEET_COMMIT)
+     def copy_commit_cheatsheet_only(self):
+         self.show_commit_cheatsheet_in_editor()
+         self.set_clipboard(AI_CHEATSHEET_COMMIT)
+         self.status_var.set("📝 Шпаргалка с коммитом (COMMIT_TITLE + COMMIT_DESC) скопирована в буфер!")
+     def show_and_copy_browser_script(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
```

```diff
@@ Изменение #10 @@
- btn_text = f"🐙 GitHub (@{user_lbl})" if (connected and user_lbl) else "🐙 GitHub (Войти)"
-             self.after(0, lambda t=btn_text, c=connected: self._update_github_button_ui(t, c))
+ btn_text = f"🐙 @{user_lbl}" if (connected and user_lbl) else "🐙 Войти"
+             self.after(0, lambda t=btn_text, c=connected: self._update_github_button_ui(t, c))
```

```diff
@@ Изменение #11 @@
- if rc_p == 0:
-                     self.after(0, lambda br=branch, t=clean_title: (
-                         self._update_git_pull_button_ui(conflicts=0, behind=0),
-                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok"),
-                         self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}"),
-                     ))
+ if rc_p == 0:
+                     self.after(0, lambda br=branch, t=clean_title: (
+                         self._update_git_pull_button_ui(conflicts=0, behind=0),
+                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok"),
+                         self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}"),
+                         self.active_view_mode == "git" and self.refresh_git_fork_view(),
+                     ))
```

```diff
@@ Изменение #12 @@
- if outcome == "pulled":
-                         self._update_git_pull_button_ui(conflicts=0, behind=0)
-                         tag_p = "⬇️ [АВТО-PULL]" if is_auto else "⬇️ [PULL]"
-                         self.log_write(f"✅ {tag_p} {details}\n", "log_ok")
-                         self.reload_project()
-                         self.status_var.set(f"✅ {tag_p} {details}")
-                         if is_auto:
-                             self.bell()
+ if outcome == "pulled":
+                         self._update_git_pull_button_ui(conflicts=0, behind=0)
+                         tag_p = "⬇️ [АВТО-PULL]" if is_auto else "⬇️ [PULL]"
+                         self.log_write(f"✅ {tag_p} {details}\n", "log_ok")
+                         self.reload_project()
+                         if self.active_view_mode == "git":
+                             self.refresh_git_fork_view()
+                         self.status_var.set(f"✅ {tag_p} {details}")
+                         if is_auto:
+                             self.bell()
```

```diff
@@ Изменение #13 @@
- def open_changes_log_here(self):
-         log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
+ # ================= ПРОСМОТР ВЕТОК, ГРАФА КОММИТОВ И DIFF (КАК В FORK) =================
+     def show_code_view(self):
+         if self.active_view_mode == "code":
+             return
+         self.active_view_mode = "code"
+         self.git_fork_frame.pack_forget()
+         self.main_paned.pack(fill=tk.BOTH, expand=True)
+         self.mode_code_btn.config(bg="#0e639c", fg="#ffffff")
+         self.mode_git_btn.config(bg="#22252c", fg="#b0b8c4")
+         self.ribbon_git_view_btn.config(bg="#4f3d8a", text="🌿 Ветки и Граф")
+         self.after(40, self._restore_sashes)
+     def show_git_fork_view(self):
+         if self.active_view_mode != "git":
+             self.active_view_mode = "git"
+             self.main_paned.pack_forget()
+             self.git_fork_frame.pack(fill=tk.BOTH, expand=True)
+             self.mode_code_btn.config(bg="#22252c", fg="#b0b8c4")
+             self.mode_git_btn.config(bg="#4f3d8a", fg="#ffffff")
+             self.ribbon_git_view_btn.config(bg="#684cb8", text="💻 Вернуться к коду")
+         self.refresh_git_fork_view()
+     def toggle_git_fork_view(self):
+         if self.active_view_mode == "git":
+             self.show_code_view()
+         else:
+             self.show_git_fork_view()
+     def _build_git_fork_view(self):
+         self.git_fork_frame = tk.Frame(self.workspace_container, bg="#191a1e")
+         # Верхняя панель Git-режима (как шапка Fork)
+         top_g = tk.Frame(self.git_fork_frame, bg="#22242a", padx=10, pady=6)
+         top_g.pack(side=tk.TOP, fill=tk.X)
+         tk.Frame(self.git_fork_frame, bg="#32353f", height=1).pack(side=tk.TOP, fill=tk.X)
+         self.git_view_title_var = tk.StringVar(value="🌿 Git Репозиторий")
+         tk.Label(top_g, textvariable=self.git_view_title_var, bg="#22242a", fg="#ffffff", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(0, 12))
+         self.git_filter_badge = tk.Label(top_g, text="Все ветки", bg="#2f333d", fg="#9cdcfe", font=("Consolas", 8, "bold"), padx=8, pady=3)
+         self.git_filter_badge.pack(side=tk.LEFT, padx=(0, 10))
+         gbs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 9, "pady": 4, "cursor": "hand2"}
+         tk.Button(top_g, text="🔄 Fetch & Обновить", bg="#2b5b84", fg="white", activebackground="#3773a6", command=lambda: self.refresh_git_fork_view(do_fetch=True), **gbs).pack(side=tk.LEFT, padx=3)
+         tk.Button(top_g, text="➕ Новая ветка", bg="#238636", fg="white", activebackground="#2ea043", command=lambda: self._git_create_branch_dialog(), **gbs).pack(side=tk.LEFT, padx=3)
+         tk.Button(top_g, text="🔀 Merge ветку", bg="#68217a", fg="white", activebackground="#823099", command=self._git_merge_selected_sidebar_branch, **gbs).pack(side=tk.LEFT, padx=3)
+         tk.Button(top_g, text="💻 К коду", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self.show_code_view, **gbs).pack(side=tk.RIGHT, padx=(6, 0))
+         # Поиск по коммитам справа в шапке
+         s_wrap = tk.Frame(top_g, bg="#22242a")
+         s_wrap.pack(side=tk.RIGHT, padx=6)
+         tk.Label(s_wrap, text="🔍", bg="#22242a", fg="#8b949e", font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(0, 3))
+         tk.Entry(
+             s_wrap, textvariable=self._git_search_var, bg="#2f323b", fg="#ffffff",
+             insertbackground="white", relief=tk.FLAT, font=("Segoe UI", 9), width=24
+         ).pack(side=tk.LEFT, ipady=3)
+         tk.Button(
+             s_wrap, text="✕", bg="#3a3e49", fg="#cccccc", relief=tk.FLAT,
+             font=("Segoe UI", 8), padx=6, pady=2, command=lambda: self._git_search_var.set(""), cursor="hand2"
+         ).pack(side=tk.LEFT, padx=(2, 0))
+         self._git_search_var.trace_add("write", lambda *_: self._schedule_git_graph_filter())
+         # 3-колоночный PanedWindow как в Fork: [Branches/Remotes] | [Commit Graph] | [Commit Details + Files + Diff]
+         git_paned = tk.PanedWindow(self.git_fork_frame, orient=tk.HORIZONTAL, bg="#191a1e", sashwidth=5, bd=0)
+         git_paned.pack(fill=tk.BOTH, expand=True)
+         # --- КОЛОНКА 1 (СЛЕВА): LOCAL CHANGES / ALL COMMITS / BRANCHES / REMOTES / TAGS ---
+         sb_frame = tk.Frame(git_paned, bg="#1d1e22")
+         git_paned.add(sb_frame, minsize=180, width=230, stretch="never")
+         sb_scroll = ttk.Scrollbar(sb_frame)
+         sb_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         self.git_sidebar_tree = ttk.Treeview(sb_frame, yscrollcommand=sb_scroll.set, show="tree")
+         self.git_sidebar_tree.pack(fill=tk.BOTH, expand=True)
+         sb_scroll.config(command=self.git_sidebar_tree.yview)
+         self.git_sidebar_tree.tag_configure("sec_hdr", foreground="#8b949e", font=("Segoe UI", 9, "bold"))
+         self.git_sidebar_tree.tag_configure("nav_item", foreground="#e6edf3", font=("Segoe UI", 9, "bold"))
+         self.git_sidebar_tree.tag_configure("dirty_nav", foreground="#ffb86c", font=("Segoe UI", 9, "bold"))
+         self.git_sidebar_tree.tag_configure("branch_head", foreground="#7ee787", font=("Consolas", 9, "bold"))
+         self.git_sidebar_tree.tag_configure("branch_local", foreground="#dcdcdc", font=("Consolas", 9))
+         self.git_sidebar_tree.tag_configure("branch_remote", foreground="#9cdcfe", font=("Consolas", 9))
+         self.git_sidebar_tree.tag_configure("tag_item", foreground="#e5c07b", font=("Consolas", 9))
+         self.git_sidebar_tree.bind("<<TreeviewSelect>>", self._on_git_sidebar_select)
+         self.git_sidebar_tree.bind("<Double-1>", self._on_git_sidebar_double_click)
+         self.git_sidebar_tree.bind("<Button-3>", self._on_git_sidebar_right_click)
+         # --- КОЛОНКА 2 (ЦЕНТР): ЦВЕТНОЙ ГРАФ КОММИТОВ НА CANVAS (КАК В FORK) ---
+         graph_frame = tk.Frame(git_paned, bg="#1b1c20")
+         git_paned.add(graph_frame, minsize=360, width=540, stretch="always")
+         g_sy = ttk.Scrollbar(graph_frame, orient=tk.VERTICAL)
+         g_sy.pack(side=tk.RIGHT, fill=tk.Y)
+         g_sx = ttk.Scrollbar(graph_frame, orient=tk.HORIZONTAL)
+         g_sx.pack(side=tk.BOTTOM, fill=tk.X)
+         self.git_graph_canvas = tk.Canvas(
+             graph_frame, bg="#1b1c20", highlightthickness=0, bd=0,
+             yscrollcommand=g_sy.set, xscrollcommand=g_sx.set
+         )
+         self.git_graph_canvas.pack(fill=tk.BOTH, expand=True)
+         g_sy.config(command=self.git_graph_canvas.yview)
+         g_sx.config(command=self.git_graph_canvas.xview)
+         self.git_graph_canvas.bind("<Button-1>", self._on_git_graph_click)
+         self.git_graph_canvas.bind("<Button-3>", self._on_git_graph_right_click)
+         self.git_graph_canvas.bind("<MouseWheel>", lambda e: self.git_graph_canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
+         self.git_graph_canvas.bind("<Configure>", self._on_git_graph_resize)
+         # --- КОЛОНКА 3 (СПРАВА): ДЕТАЛИ КОММИТА + СПИСОК ФАЙЛОВ + ЦВЕТНОЙ DIFF ---
+         right_paned = tk.PanedWindow(git_paned, orient=tk.VERTICAL, bg="#191a1e", sashwidth=5, bd=0)
+         git_paned.add(right_paned, minsize=340, width=560, stretch="always")
+         # Верх справа: Метаданные коммита (или панель Local Changes)
+         meta_wrap = tk.Frame(right_paned, bg="#22242a")
+         right_paned.add(meta_wrap, minsize=145, height=185, stretch="never")
+         self.git_commit_meta_frame = tk.Frame(meta_wrap, bg="#22242a", padx=12, pady=8)
+         self.git_commit_meta_frame.pack(fill=tk.BOTH, expand=True)
+         m_top = tk.Frame(self.git_commit_meta_frame, bg="#22242a")
+         m_top.pack(fill=tk.X, pady=(0, 6))
+         self.git_avatar_lbl = tk.Label(m_top, text="?", bg="#68217a", fg="white", font=("Segoe UI", 10, "bold"), width=3, pady=4)
+         self.git_avatar_lbl.pack(side=tk.LEFT, padx=(0, 8))
+         m_auth = tk.Frame(m_top, bg="#22242a")
+         m_auth.pack(side=tk.LEFT, fill=tk.X, expand=True)
+         self.git_meta_author_var = tk.StringVar(value="Выберите коммит в графе")
+         self.git_meta_date_var = tk.StringVar(value="")
+         tk.Label(m_auth, textvariable=self.git_meta_author_var, bg="#22242a", fg="#ffffff", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         tk.Label(m_auth, textvariable=self.git_meta_date_var, bg="#22242a", fg="#8b949e", font=("Segoe UI", 8), anchor="w").pack(fill=tk.X)
+         tk.Button(
+             m_top, text="📋 Diff для ИИ", bg="#30343e", fg="#e6edf3", activebackground="#3e4350",
+             relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3,
+             command=self._copy_selected_commit_diff_for_ai, cursor="hand2"
+         ).pack(side=tk.RIGHT)
+         self.git_meta_info_var = tk.StringVar(value="")
+         tk.Label(self.git_commit_meta_frame, textvariable=self.git_meta_info_var, bg="#22242a", fg="#9cdcfe", font=("Consolas", 8), anchor="w").pack(fill=tk.X, pady=(0, 4))
+         self.git_parents_row = tk.Frame(self.git_commit_meta_frame, bg="#22242a")
+         self.git_parents_row.pack(fill=tk.X, pady=(0, 4))
+         self.git_meta_msg_box = tk.Text(
+             self.git_commit_meta_frame, height=3, bg="#1b1c20", fg="#e6edf3",
+             font=("Segoe UI", 9), relief=tk.FLAT, padx=8, pady=5, wrap=tk.WORD
+         )
+         self.git_meta_msg_box.pack(fill=tk.BOTH, expand=True)
+         # Панель действий для Local Changes (показывается вместо метаданных коммита)
+         self.git_local_bar_frame = tk.Frame(meta_wrap, bg="#22242a", padx=12, pady=10)
+         self.git_local_title_var = tk.StringVar(value="📝 Локальные изменения")
+         tk.Label(self.git_local_bar_frame, textvariable=self.git_local_title_var, bg="#22242a", fg="#ffb86c", font=("Segoe UI", 10, "bold"), anchor="w").pack(fill=tk.X, pady=(0, 8))
+         lb_row = tk.Frame(self.git_local_bar_frame, bg="#22242a")
+         lb_row.pack(fill=tk.X)
+         tk.Button(lb_row, text="🚀 Commit & Push", bg="#1f6f54", fg="white", activebackground="#29916e", command=self.open_manual_commit_dialog, **gbs).pack(side=tk.LEFT, padx=(0, 6))
+         tk.Button(lb_row, text="⚠️ Решить конфликты", bg="#b02c2c", fg="white", activebackground="#d43838", command=lambda: self.open_conflict_resolver_dialog(push_after=False), **gbs).pack(side=tk.LEFT, padx=(0, 6))
+         tk.Button(lb_row, text="↩️ Откатить выбранный файл", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self._discard_selected_local_file, **gbs).pack(side=tk.LEFT)
+         # Середина справа: Список изменённых файлов
+         files_wrap = tk.Frame(right_paned, bg="#1e1f24")
+         right_paned.add(files_wrap, minsize=120, height=195, stretch="always")
+         self.git_files_hdr_var = tk.StringVar(value="📂 Изменённые файлы")
+         tk.Label(files_wrap, textvariable=self.git_files_hdr_var, bg="#282a31", fg="#dcdcdc", font=("Segoe UI", 8, "bold"), anchor="w", padx=10, pady=4).pack(fill=tk.X)
+         gf_sy = ttk.Scrollbar(files_wrap)
+         gf_sy.pack(side=tk.RIGHT, fill=tk.Y)
+         self.git_files_tree = ttk.Treeview(files_wrap, yscrollcommand=gf_sy.set, show="tree")
+         self.git_files_tree.pack(fill=tk.BOTH, expand=True)
+         gf_sy.config(command=self.git_files_tree.yview)
+         self.git_files_tree.tag_configure("st_M", foreground="#e5c07b", font=("Consolas", 9))
+         self.git_files_tree.tag_configure("st_A", foreground="#7ee787", font=("Consolas", 9))
+         self.git_files_tree.tag_configure("st_D", foreground="#f48771", font=("Consolas", 9))
+         self.git_files_tree.tag_configure("st_R", foreground="#9cdcfe", font=("Consolas", 9))
+         self.git_files_tree.tag_configure("st_U", foreground="#ff6b6b", font=("Consolas", 9, "bold"))
+         self.git_files_tree.bind("<<TreeviewSelect>>", self._on_git_file_select)
+         self.git_files_tree.bind("<Double-1>", self._on_git_file_double_click)
+         # Низ справа: Цветной Diff выбранного файла
+         diff_wrap = tk.Frame(right_paned, bg="#18191c")
+         right_paned.add(diff_wrap, minsize=160, height=280, stretch="always")
+         self.git_diff_hdr_var = tk.StringVar(value="🔍 Diff файла")
+         tk.Label(diff_wrap, textvariable=self.git_diff_hdr_var, bg="#282a31", fg="#9cdcfe", font=("Consolas", 8, "bold"), anchor="w", padx=10, pady=4).pack(fill=tk.X)
+         gd_sy = ttk.Scrollbar(diff_wrap)
+         gd_sy.pack(side=tk.RIGHT, fill=tk.Y)
+         gd_sx = ttk.Scrollbar(diff_wrap, orient=tk.HORIZONTAL)
+         gd_sx.pack(side=tk.BOTTOM, fill=tk.X)
+         self.git_diff_text = tk.Text(
+             diff_wrap, bg="#18191c", fg="#dcdcdc", font=("Consolas", 9),
+             relief=tk.FLAT, padx=8, pady=6, yscrollcommand=gd_sy.set, xscrollcommand=gd_sx.set, wrap=tk.NONE
+         )
+         self.git_diff_text.pack(fill=tk.BOTH, expand=True)
+         gd_sy.config(command=self.git_diff_text.yview)
+         gd_sx.config(command=self.git_diff_text.xview)
+         self.git_diff_text.tag_configure("d_add", background="#1e3a29", foreground="#7ee787")
+         self.git_diff_text.tag_configure("d_del", background="#442326", foreground="#ffa198")
+         self.git_diff_text.tag_configure("d_hunk", background="#1d2d44", foreground="#79c0ff", font=("Consolas", 9, "bold"))
+         self.git_diff_text.tag_configure("d_meta", foreground="#8b949e")
+     def _author_avatar_info(self, author: str) -> tuple[str, str]:
+         palette = ["#8e44ad", "#2980b9", "#16a085", "#d35400", "#c0392b", "#27ae60", "#2c6fbb", "#a86e20"]
+         clean = (author or "?").strip()
+         parts = [p for p in re.split(r'[\s._-]+', clean) if p]
+         if len(parts) >= 2:
+             init = (parts[0][0] + parts[1][0]).upper()
+         else:
+             init = clean[:2].upper() if clean else "?"
+         h = sum(ord(ch) for ch in clean) % len(palette)
+         return init, palette[h]
+     def _compute_git_graph_lanes(self, commits: list[dict]):
+         colors = ["#f0a030", "#56b6c2", "#c678dd", "#98c379", "#e06c75", "#61afef", "#d19a66", "#e5c07b"]
+         lanes: list[str | None] = []
+         lane_colors: dict[int, str] = {}
+         next_color = [0]
+         def get_col_color(col_idx: int) -> str:
+             if col_idx not in lane_colors:
+                 lane_colors[col_idx] = colors[next_color[0] % len(colors)]
+                 next_color[0] += 1
+             return lane_colors[col_idx]
+         for c in commits:
+             sha = c["sha"]
+             parents = c["parents"]
+             matching = [i for i, h in enumerate(lanes) if h == sha]
+             merge_in: list[tuple[int, str]] = []
+             if matching:
+                 col = matching[0]
+                 has_in = True
+                 for extra_i in matching[1:]:
+                     merge_in.append((extra_i, get_col_color(extra_i)))
+                     lanes[extra_i] = None
+             else:
+                 has_in = False
+                 if None in lanes:
+                     col = lanes.index(None)
+                 else:
+                     col = len(lanes)
+                     lanes.append(None)
+                 lane_colors[col] = colors[next_color[0] % len(colors)]
+                 next_color[0] += 1
+             my_color = get_col_color(col)
+             pass_cols = [(i, get_col_color(i)) for i, h in enumerate(lanes) if h is not None and i != col]
+             edges_down: list[tuple[int, int, str]] = []
+             if not parents:
+                 lanes[col] = None
+             else:
+                 p0 = parents[0]
+                 if p0 in lanes and lanes.index(p0) != col:
+                     t_col = lanes.index(p0)
+                     lanes[col] = None
+                     edges_down.append((col, t_col, my_color))
+                 else:
+                     lanes[col] = p0
+                     edges_down.append((col, col, my_color))
+                 for p_ext in parents[1:]:
+                     if p_ext in lanes:
+                         t_col = lanes.index(p_ext)
+                         edges_down.append((col, t_col, get_col_color(t_col)))
+                     else:
+                         if None in lanes:
+                             n_col = lanes.index(None)
+                             lanes[n_col] = p_ext
+                         else:
+                             n_col = len(lanes)
+                             lanes.append(p_ext)
+                         lane_colors[n_col] = colors[next_color[0] % len(colors)]
+                         next_color[0] += 1
+                         edges_down.append((col, n_col, lane_colors[n_col]))
+             while lanes and lanes[-1] is None:
+                 lanes.pop()
+             c["col"] = col
+             c["color"] = my_color
+             c["has_in"] = has_in
+             c["merge_in"] = merge_in
+             c["pass_cols"] = pass_cols
+             c["edges_down"] = edges_down
+             used_cols = [col] + [i for i, _ in pass_cols] + [i for i, _ in merge_in] + [t for _, t, _ in edges_down]
+             c["max_lane"] = (max(used_cols) + 1) if used_cols else 1
+     def refresh_git_fork_view(self, do_fetch: bool = False):
+         cwd = self.active_project
+         if not cwd or not os.path.isdir(cwd):
+             return
+         proj_name = os.path.basename(cwd.rstrip("/\\"))
+         self.git_view_title_var.set(f"⏳ Загрузка Git-истории ({proj_name})...")
+         branch_filter = self._git_branch_filter
+         def worker():
+             with self._git_lock:
+                 rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=10)
+                 if rc != 0 or out.strip().lower() != "true":
+                     self.after(0, lambda: self._render_git_not_a_repo(proj_name))
+                     return
+                 if do_fetch:
+                     self._run_git(["fetch", "--all", "--prune"], cwd=cwd, use_auth=True, silent_auth=False, timeout=45)
+                 rc_b, out_b = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                 cur_branch = out_b.strip() if (rc_b == 0 and out_b.strip()) else "HEAD"
+                 # Локальные ветки
+                 local_branches = []
+                 rc_lb, out_lb = self._run_git(
+                     ["for-each-ref", "--sort=-committerdate", "--format=%(HEAD)\x1f%(refname:short)\x1f%(objectname)\x1f%(upstream:track)", "refs/heads"],
+                     cwd=cwd, timeout=12,
+                 )
+                 if rc_lb == 0:
+                     for ln in out_lb.splitlines():
+                         parts = ln.split("\x1f")
+                         if len(parts) >= 3:
+                             local_branches.append({
+                                 "is_head": parts[0].strip() == "*",
+                                 "name": parts[1].strip(),
+                                 "sha": parts[2].strip(),
+                                 "track": parts[3].strip() if len(parts) > 3 else "",
+                             })
+                 # Удалённые ветки
+                 remote_branches = []
+                 rc_rb, out_rb = self._run_git(
+                     ["for-each-ref", "--sort=-committerdate", "--format=%(refname:short)\x1f%(objectname)", "refs/remotes"],
+                     cwd=cwd, timeout=12,
+                 )
+                 if rc_rb == 0:
+                     for ln in out_rb.splitlines():
+                         parts = ln.split("\x1f")
+                         if len(parts) >= 2 and not parts[0].endswith("/HEAD"):
+                             remote_branches.append({"name": parts[0].strip(), "sha": parts[1].strip()})
+                 # Теги
+                 tags = []
+                 rc_tg, out_tg = self._run_git(
+                     ["for-each-ref", "--sort=-creatordate", "--count=25", "--format=%(refname:short)\x1f%(objectname)", "refs/tags"],
+                     cwd=cwd, timeout=10,
+                 )
+                 if rc_tg == 0:
+                     for ln in out_tg.splitlines():
+                         parts = ln.split("\x1f")
+                         if len(parts) >= 2:
+                             tags.append({"name": parts[0].strip(), "sha": parts[1].strip()})
+                 # Локальные изменения
+                 dirty_items = []
+                 rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
+                 if rc_st == 0:
+                     for ln in out_st.splitlines():
+                         if len(ln) >= 4:
+                             code = ln[:2]
+                             p = ln[3:].strip()
+                             if " -> " in p:
+                                 p = p.split(" -> ", 1)[1].strip()
+                             if p.startswith('"') and p.endswith('"'):
+                                 p = p[1:-1]
+                             dirty_items.append((code, p.replace("\\", "/")))
+                 # Граф коммитов
+                 log_args = ["log", "--date-order", "--max-count=220"]
+                 if branch_filter:
+                     log_args.append(branch_filter)
+                 else:
+                     log_args.append("--all")
+                 log_args += ["--format=%H\x1f%h\x1f%P\x1f%an\x1f%ae\x1f%ad\x1f%D\x1f%s", "--date=format:%d.%m.%Y %H:%M"]
+                 commits = []
+                 rc_lg, out_lg = self._run_git(log_args, cwd=cwd, timeout=20)
+                 if rc_lg == 0:
+                     for ln in out_lg.splitlines():
+                         parts = ln.split("\x1f")
+                         if len(parts) < 8:
+                             continue
+                         refs_raw = [r.strip() for r in parts[6].split(",") if r.strip()]
+                         is_head = any(r.startswith("HEAD ->") or r == "HEAD" for r in refs_raw)
+                         commits.append({
+                             "sha": parts[0],
+                             "short": parts[1],
+                             "parents": [p for p in parts[2].split() if p],
+                             "author": parts[3],
+                             "email": parts[4],
+                             "date": parts[5],
+                             "refs": refs_raw,
+                             "is_head": is_head,
+                             "subject": parts[7],
+                         })
+             self.after(0, lambda: self._populate_git_fork_ui(
+                 proj_name, cur_branch, local_branches, remote_branches, tags, dirty_items, commits
+             ))
+         threading.Thread(target=worker, daemon=True).start()
+     def _render_git_not_a_repo(self, proj_name: str):
+         self.git_view_title_var.set(f"⚠️ {proj_name} — нет Git-репозитория")
+         self.git_sidebar_tree.delete(*self.git_sidebar_tree.get_children())
+         self.git_graph_canvas.delete("all")
+         self.git_graph_canvas.create_text(
+             260, 110,
+             text="В папке этого проекта ещё нет Git-репозитория.\nНажмите «🐙 GitHub» на ленте сверху, чтобы подключить Git и GitHub!",
+             fill="#dcdcaa", font=("Segoe UI", 10, "bold"), justify=tk.CENTER,
+         )
+         self.git_files_tree.delete(*self.git_files_tree.get_children())
+         self.git_diff_text.delete("1.0", tk.END)
+     def _populate_git_fork_ui(self, proj_name, cur_branch, local_branches, remote_branches, tags, dirty_items, commits):
+         self._git_current_branch = cur_branch
+         self._git_commits_data = commits
+         self._git_dirty_items = dirty_items
+         self._git_branch_tips = {b["name"]: b["sha"] for b in local_branches}
+         for rb in remote_branches:
+             self._git_branch_tips[rb["name"]] = rb["sha"]
+         for tg in tags:
+             self._git_branch_tips[tg["name"]] = tg["sha"]
+         self.git_view_title_var.set(f"📁 {proj_name}   •   🌿 {cur_branch}")
+         if self._git_branch_filter:
+             self.git_filter_badge.config(text=f"Ветка: {self._git_branch_filter}", fg="#7ee787")
+         else:
+             self.git_filter_badge.config(text=f"Все ветки ({len(commits)} комм.)", fg="#9cdcfe")
+         # Заполняем левое дерево веток (как в Fork)
+         self.git_sidebar_tree.delete(*self.git_sidebar_tree.get_children())
+         lc_lbl = f"📝 Local Changes ({len(dirty_items)})" if dirty_items else "📝 Local Changes"
+         self.git_sidebar_tree.insert("", tk.END, iid="nav:local", text=lc_lbl, tags=("dirty_nav" if dirty_items else "nav_item",))
+         self.git_sidebar_tree.insert("", tk.END, iid="nav:all", text=f"🌐 All Commits ({len(commits)})", tags=("nav_item",))
+         br_root = self.git_sidebar_tree.insert("", tk.END, iid="sec:branches", text="Branches", open=True, tags=("sec_hdr",))
+         for b in local_branches:
+             tr = f" {b['track']}" if b["track"] else ""
+             lbl = f"✓ {b['name']}{tr}" if b["is_head"] else f"🌿 {b['name']}{tr}"
+             self.git_sidebar_tree.insert(
+                 br_root, tk.END, iid=f"local:{b['name']}", text=lbl,
+                 values=("local", b["name"], b["sha"]),
+                 tags=("branch_head" if b["is_head"] else "branch_local",),
+             )
+         rem_root = self.git_sidebar_tree.insert("", tk.END, iid="sec:remotes", text="Remotes", open=True, tags=("sec_hdr",))
+         for rb in remote_branches:
+             self.git_sidebar_tree.insert(
+                 rem_root, tk.END, iid=f"remote:{rb['name']}", text=f"☁️ {rb['name']}",
+                 values=("remote", rb["name"], rb["sha"]),
+                 tags=("branch_remote",),
+             )
+         if tags:
+             tg_root = self.git_sidebar_tree.insert("", tk.END, iid="sec:tags", text="Tags", open=False, tags=("sec_hdr",))
+             for tg in tags:
+                 self.git_sidebar_tree.insert(
+                     tg_root, tk.END, iid=f"tag:{tg['name']}", text=f"🏷️ {tg['name']}",
+                     values=("tag", tg["name"], tg["sha"]),
+                     tags=("tag_item",),
+                 )
+         self._draw_git_graph_canvas()
+         if self._git_show_local_changes:
+             self._show_git_local_changes_panel()
+         elif self._git_filtered_commits:
+             target_idx = 0
+             if self._git_selected_sha:
+                 for i, c in enumerate(self._git_filtered_commits):
+                     if c["sha"] == self._git_selected_sha:
+                         target_idx = i
+                         break
+             self._select_git_commit_row(target_idx)
+     def _schedule_git_graph_filter(self):
+         if self._git_search_after_id:
+             self.after_cancel(self._git_search_after_id)
+         self._git_search_after_id = self.after(180, self._draw_git_graph_canvas)
+     def _on_git_graph_resize(self, event):
+         if self.active_view_mode != "git" or not self._git_filtered_commits:
+             return
+         if self._git_canvas_resize_id:
+             self.after_cancel(self._git_canvas_resize_id)
+         self._git_canvas_resize_id = self.after(120, self._draw_git_graph_canvas)
+     def _draw_git_graph_canvas(self):
+         q = self._git_search_var.get().strip().casefold()
+         if q:
+             commits = [
+                 dict(c) for c in self._git_commits_data
+                 if q in c["subject"].casefold()
+                 or q in c["author"].casefold()
+                 or q in c["short"].casefold()
+                 or q in c["sha"].casefold()
+                 or any(q in r.casefold() for r in c["refs"])
+             ]
+         else:
+             commits = [dict(c) for c in self._git_commits_data]
+         self._git_filtered_commits = commits
+         self._compute_git_graph_lanes(commits)
+         cv = self.git_graph_canvas
+         cv.delete("all")
+         self._git_sel_rect_id = None
+         if not commits:
+             cv.create_text(220, 80, text="Коммиты не найдены.", fill="#8b949e", font=("Segoe UI", 10))
+             cv.configure(scrollregion=(0, 0, 440, 200))
+             return
+         ROW_H = 44
+         LANE_W = 16
+         LEFT_PAD = 14
+         max_lanes = max((c["max_lane"] for c in commits), default=1)
+         graph_w = LEFT_PAD + max(max_lanes, 2) * LANE_W + 10
+         canvas_w = max(cv.winfo_width(), graph_w + 460)
+         total_h = len(commits) * ROW_H + 12
+         cv.configure(scrollregion=(0, 0, canvas_w, total_h))
+         # Зебра-фон строк
+         for idx in range(len(commits)):
+             y0 = idx * ROW_H
+             bg_c = "#1e2026" if idx % 2 == 0 else "#191b20"
+             cv.create_rectangle(0, y0, canvas_w, y0 + ROW_H, fill=bg_c, outline="")
+         # Прямоугольник выделения активного коммита (перемещается мгновенно)
+         self._git_sel_rect_id = cv.create_rectangle(-10, -10, -10, -10, fill="#243b55", outline="#3c6ea8", width=1)
+         def lane_x(col_idx: int) -> int:
+             return LEFT_PAD + col_idx * LANE_W
+         for idx, c in enumerate(commits):
+             y0 = idx * ROW_H
+             y1 = y0 + ROW_H
+             ym = y0 + ROW_H // 2
+             cx = lane_x(c["col"])
+             # 1. Проходящие мимо вертикальные ветки
+             for p_col, p_color in c["pass_cols"]:
+                 px = lane_x(p_col)
+                 cv.create_line(px, y0, px, y1, fill=p_color, width=2)
+             # 2. Входящие в этот коммит линии сверху
+             if c["has_in"]:
+                 cv.create_line(cx, y0, cx, ym, fill=c["color"], width=2)
+             for m_col, m_color in c["merge_in"]:
+                 mx = lane_x(m_col)
+                 cv.create_line(mx, y0, mx, y0 + 12, cx, ym - 10, cx, ym, fill=m_color, width=2, smooth=True)
+             # 3. Исходящие к родителям линии вниз (прямые и кривые merge)
+             for f_col, t_col, e_color in c["edges_down"]:
+                 fx, tx = lane_x(f_col), lane_x(t_col)
+                 if f_col == t_col:
+                     cv.create_line(fx, ym, tx, y1, fill=e_color, width=2)
+                 else:
+                     cv.create_line(fx, ym, fx, ym + 12, tx, y1 - 10, tx, y1, fill=e_color, width=2, smooth=True)
+             # 4. Точка коммита (для HEAD — крупнее с золотистым кольцом)
+             if c["is_head"]:
+                 cv.create_oval(cx - 6, ym - 6, cx + 6, ym + 6, fill=c["color"], outline="#ffffff", width=2)
+             else:
+                 cv.create_oval(cx - 4.5, ym - 4.5, cx + 4.5, ym + 4.5, fill=c["color"], outline="#191b20", width=1.5)
+             # 5. Верхняя строка: бейджи веток (как в Fork!) + заголовок коммита + дата справа
+             cur_x = graph_w
+             date_x = canvas_w - 10
+             cv.create_text(date_x, y0 + 13, text=c["date"], fill="#8b949e", font=("Segoe UI", 8), anchor="e")
+             for ref_txt in c["refs"][:3]:
+                 if ref_txt.startswith("HEAD -> "):
+                     disp = "✓ " + ref_txt[8:]
+                     bg_b, bd_b, fg_b = "#264628", "#6cc644", "#b7f5b0"
+                 elif ref_txt.startswith("tag: "):
+                     disp = "🏷 " + ref_txt[5:]
+                     bg_b, bd_b, fg_b = "#4a3b1c", "#d29922", "#ffe08a"
+                 elif "/" in ref_txt:
+                     disp = ref_txt
+                     bg_b, bd_b, fg_b = "#282c36", "#5c6678", "#b0c4de"
+                 else:
+                     disp = ref_txt
+                     bg_b, bd_b, fg_b = "#1e3754", "#4ea1ff", "#cce4ff"
+                 pill_w = max(36, len(disp) * 7 + 12)
+                 if cur_x + pill_w < date_x - 110:
+                     cv.create_rectangle(cur_x, y0 + 4, cur_x + pill_w, y0 + 21, fill=bg_b, outline=bd_b, width=1)
+                     cv.create_text(cur_x + 6, y0 + 13, text=disp, fill=fg_b, font=("Consolas", 8, "bold"), anchor="w")
+                     cur_x += pill_w + 5
+             avail_chars = max(14, int((date_x - 95 - cur_x) / 7.2))
+             subj = c["subject"] if len(c["subject"]) <= avail_chars else (c["subject"][:avail_chars - 1] + "…")
+             cv.create_text(cur_x, y0 + 13, text=subj, fill="#e6edf3", font=("Segoe UI", 9, "bold"), anchor="w")
+             # 6. Нижняя строка: цветной аватар автора + автор + короткий SHA
+             init, av_col = self._author_avatar_info(c["author"])
+             ax = graph_w
+             cv.create_rectangle(ax, y0 + 24, ax + 18, y0 + 39, fill=av_col, outline="")
+             cv.create_text(ax + 9, y0 + 31, text=init, fill="#ffffff", font=("Segoe UI", 7, "bold"))
+             cv.create_text(ax + 24, y0 + 31, text=c["author"], fill="#9cdcfe", font=("Segoe UI", 8), anchor="w")
+             sha_x = ax + 24 + min(len(c["author"]), 24) * 6.5 + 14
+             cv.create_text(sha_x, y0 + 31, text=c["short"], fill="#7d8590", font=("Consolas", 8), anchor="w")
+         # Восстанавливаем подсветку выбранного коммита
+         if self._git_selected_sha:
+             for idx, c in enumerate(commits):
+                 if c["sha"] == self._git_selected_sha:
+                     y0 = idx * ROW_H
+                     cv.coords(self._git_sel_rect_id, 0, y0, canvas_w, y0 + ROW_H)
+                     break
+     def _select_git_commit_row(self, row_idx: int, scroll_to: bool = False):
+         if row_idx < 0 or row_idx >= len(self._git_filtered_commits):
+             return
+         self._git_show_local_changes = False
+         c = self._git_filtered_commits[row_idx]
+         self._git_selected_sha = c["sha"]
+         ROW_H = 44
+         cv = self.git_graph_canvas
+         if self._git_sel_rect_id:
+             sr = cv.cget("scrollregion").split()
+             w = float(sr[2]) if len(sr) == 4 else max(cv.winfo_width(), 540)
+             y0 = row_idx * ROW_H
+             cv.coords(self._git_sel_rect_id, 0, y0, w, y0 + ROW_H)
+             if scroll_to and self._git_filtered_commits:
+                 cv.yview_moveto(max(0.0, (row_idx - 3) / max(len(self._git_filtered_commits), 1)))
+         self._load_commit_details_async(c)
+     def _on_git_graph_click(self, event):
+         if not self._git_filtered_commits:
+             return
+         y = self.git_graph_canvas.canvasy(event.y)
+         row_idx = int(y // 44)
+         if 0 <= row_idx < len(self._git_filtered_commits):
+             self._select_git_commit_row(row_idx)
+     def _on_git_graph_right_click(self, event):
+         if not self._git_filtered_commits:
+             return
+         y = self.git_graph_canvas.canvasy(event.y)
+         row_idx = int(y // 44)
+         if not (0 <= row_idx < len(self._git_filtered_commits)):
+             return
+         self._select_git_commit_row(row_idx)
+         c = self._git_filtered_commits[row_idx]
+         menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         menu.add_command(label=f"🌿 Создать ветку от {c['short']}", command=lambda sha=c["sha"]: self._git_create_branch_dialog(start_point=sha))
+         menu.add_command(label=f"🍒 Cherry-pick ({c['short']})", command=lambda sha=c["sha"]: self._git_cherry_pick_commit(sha))
+         menu.add_separator()
+         menu.add_command(label=f"📋 Копировать SHA ({c['short']})", command=lambda sha=c["sha"]: (self.set_clipboard(sha), self.status_var.set(f"📋 Скопирован SHA: {sha}")))
+         menu.add_command(label="📋 Копировать Diff коммита (для ИИ)", command=self._copy_selected_commit_diff_for_ai)
+         menu.post(event.x_root, event.y_root)
+     def _load_commit_details_async(self, commit: dict):
+         cwd = self.active_project
+         if not cwd:
+             return
+         sha = commit["sha"]
+         self.git_local_bar_frame.pack_forget()
+         if not self.git_commit_meta_frame.winfo_ismapped():
+             self.git_commit_meta_frame.pack(fill=tk.BOTH, expand=True)
+         init, av_col = self._author_avatar_info(commit["author"])
+         self.git_avatar_lbl.config(text=init, bg=av_col)
+         self.git_meta_author_var.set(f"{commit['author']}   <{commit['email']}>")
+         self.git_meta_date_var.set(commit["date"])
+         refs_str = f"REFS: {', '.join(commit['refs'])}   |   " if commit["refs"] else ""
+         self.git_meta_info_var.set(f"{refs_str}SHA: {sha}")
+         for w in self.git_parents_row.winfo_children():
+             w.destroy()
+         if commit["parents"]:
+             tk.Label(self.git_parents_row, text="PARENTS:", bg="#22242a", fg="#8b949e", font=("Consolas", 8, "bold")).pack(side=tk.LEFT, padx=(0, 6))
+             for p_sha in commit["parents"]:
+                 tk.Button(
+                     self.git_parents_row, text=p_sha[:7], bg="#2e3442", fg="#79c0ff",
+                     activebackground="#3b4457", relief=tk.FLAT, font=("Consolas", 8, "bold"),
+                     padx=6, pady=1, cursor="hand2",
+                     command=lambda ps=p_sha: self._jump_to_commit_sha(ps),
+                 ).pack(side=tk.LEFT, padx=(0, 4))
+         def worker():
+             rc_m, out_m = self._run_git(["show", "-s", "--format=%B", sha], cwd=cwd, timeout=10)
+             full_msg = out_m.strip() if rc_m == 0 else commit["subject"]
+             rc_f, out_f = self._run_git(["diff-tree", "--no-commit-id", "--name-status", "-r", "--root", sha], cwd=cwd, timeout=15)
+             files = []
+             if rc_f == 0:
+                 for ln in out_f.splitlines():
+                     parts = ln.split("\t")
+                     if len(parts) >= 2:
+                         st_code = parts[0].strip()
+                         fpath = parts[-1].strip().replace("\\", "/")
+                         files.append((st_code, fpath))
+             self.after(0, lambda: self._populate_commit_details_ui(sha, full_msg, files))
+         threading.Thread(target=worker, daemon=True).start()
+     def _populate_commit_details_ui(self, sha: str, full_msg: str, files: list[tuple[str, str]]):
+         if self._git_selected_sha != sha or self._git_show_local_changes:
+             return
+         self.git_meta_msg_box.config(state=tk.NORMAL)
+         self.git_meta_msg_box.delete("1.0", tk.END)
+         self.git_meta_msg_box.insert("1.0", full_msg)
+         self.git_meta_msg_box.config(state=tk.DISABLED)
+         self.git_files_hdr_var.set(f"📂 Изменённые файлы в коммите ({len(files)} шт.)")
+         self.git_files_tree.delete(*self.git_files_tree.get_children())
+         badge_map = {"M": "M", "A": "+", "D": "-", "R": "R", "C": "C"}
+         for st_code, fpath in files:
+             k = st_code[0] if st_code else "M"
+             icon = badge_map.get(k, k)
+             tag = f"st_{k}" if k in ("M", "A", "D", "R") else "st_M"
+             self.git_files_tree.insert("", tk.END, text=f"[{icon}]  {fpath}", values=("commit", sha, fpath, st_code), tags=(tag,))
+         children = self.git_files_tree.get_children()
+         if children:
+             self.git_files_tree.selection_set(children[0])
+             self._load_git_file_diff_async("commit", sha, files[0][1], files[0][0])
+         else:
+             self.git_diff_hdr_var.set("🔍 Нет изменённых файлов")
+             self.git_diff_text.delete("1.0", tk.END)
+     def _show_git_local_changes_panel(self):
+         self._git_show_local_changes = True
+         self.git_commit_meta_frame.pack_forget()
+         if not self.git_local_bar_frame.winfo_ismapped():
+             self.git_local_bar_frame.pack(fill=tk.BOTH, expand=True)
+         dirty = getattr(self, "_git_dirty_items", [])
+         self.git_local_title_var.set(f"📝 Локальные изменения в ветке {self._git_current_branch} ({len(dirty)} файл.)")
+         self.git_files_hdr_var.set(f"📂 Изменённые локальные файлы ({len(dirty)} шт.)")
+         self.git_files_tree.delete(*self.git_files_tree.get_children())
+         for code, fpath in dirty:
+             c_strip = code.strip()
+             if code in ("UU", "AA", "DU", "UD", "DD", "AU", "UA"):
+                 icon, tag = "!", "st_U"
+             elif "?" in code or "A" in code:
+                 icon, tag = "+", "st_A"
+             elif "D" in code:
+                 icon, tag = "-", "st_D"
+             else:
+                 icon, tag = "M", "st_M"
+             self.git_files_tree.insert("", tk.END, text=f"[{icon} {c_strip or code}]  {fpath}", values=("local", "", fpath, code), tags=(tag,))
+         children = self.git_files_tree.get_children()
+         if children:
+             self.git_files_tree.selection_set(children[0])
+             self._load_git_file_diff_async("local", "", dirty[0][1], dirty[0][0])
+         else:
+             self.git_diff_hdr_var.set("🔍 Локальных изменений нет — рабочее дерево чистое!")
+             self.git_diff_text.delete("1.0", tk.END)
+             self.git_diff_text.insert("1.0", "✅ Все файлы совпадают с последним коммитом.")
+     def _on_git_file_select(self, event):
+         sel = self.git_files_tree.selection()
+         if not sel:
+             return
+         vals = self.git_files_tree.item(sel[0], "values")
+         if vals and len(vals) >= 4:
+             self._load_git_file_diff_async(vals[0], vals[1], vals[2], vals[3])
+     def _on_git_file_double_click(self, event):
+         sel = self.git_files_tree.selection()
+         if not sel:
+             return
+         vals = self.git_files_tree.item(sel[0], "values")
+         if vals and len(vals) >= 3:
+             self._open_file_in_editor(vals[2], target_line=1)
+     def _load_git_file_diff_async(self, mode: str, sha: str, fpath: str, st_code: str):
+         cwd = self.active_project
+         if not cwd:
+             return
+         self.git_diff_hdr_var.set(f"🔍 Diff: {fpath}")
+         def worker():
+             if mode == "commit":
+                 rc, out = self._run_git(["show", "--format=", "--patch", sha, "--", fpath], cwd=cwd, timeout=15)
+                 diff_txt = out if rc == 0 else f"Не удалось получить diff:\n{out}"
+             else:
+                 if "?" in st_code:
+                     abs_p = os.path.join(cwd, fpath)
+                     try:
+                         with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
+                             lines = f.read().replace("\r\n", "\n").split("\n")
+                         diff_txt = f"+++ Новый неотслеживаемый файл: {fpath}\n" + "\n".join(f"+{l}" for l in lines[:400])
+                     except Exception as ex:
+                         diff_txt = str(ex)
+                 else:
+                     rc, out = self._run_git(["diff", "HEAD", "--", fpath], cwd=cwd, timeout=15)
+                     if rc != 0 or not out.strip():
+                         rc, out = self._run_git(["diff", "--", fpath], cwd=cwd, timeout=15)
+                     diff_txt = out if out.strip() else "(бинарный файл или нет текстовых отличий)"
+             self.after(0, lambda t=diff_txt: self._render_git_diff_text(t))
+         threading.Thread(target=worker, daemon=True).start()
+     def _render_git_diff_text(self, diff_txt: str):
+         self.git_diff_text.delete("1.0", tk.END)
+         for ln in diff_txt.replace("\r\n", "\n").split("\n"):
+             if ln.startswith("+++") or ln.startswith("---") or ln.startswith(("diff --git", "index ", "new file", "deleted file")):
+                 self.git_diff_text.insert(tk.END, ln + "\n", "d_meta")
+             elif ln.startswith("@@"):
+                 self.git_diff_text.insert(tk.END, ln + "\n", "d_hunk")
+             elif ln.startswith("+"):
+                 self.git_diff_text.insert(tk.END, ln + "\n", "d_add")
+             elif ln.startswith("-"):
+                 self.git_diff_text.insert(tk.END, ln + "\n", "d_del")
+             else:
+                 self.git_diff_text.insert(tk.END, ln + "\n")
+     def _jump_to_commit_sha(self, target_sha: str):
+         for i, c in enumerate(self._git_filtered_commits):
+             if c["sha"] == target_sha or c["sha"].startswith(target_sha):
+                 self._select_git_commit_row(i, scroll_to=True)
+                 return
+         self.status_var.set(f"ℹ️ Коммит {target_sha[:7]} за пределами текущего фильтра.")
+     def _on_git_sidebar_select(self, event):
+         sel = self.git_sidebar_tree.selection()
+         if not sel:
+             return
+         iid = sel[0]
+         if iid == "nav:local":
+             self._show_git_local_changes_panel()
+         elif iid == "nav:all":
+             self._git_show_local_changes = False
+             if self._git_branch_filter is not None:
+                 self._git_branch_filter = None
+                 self.refresh_git_fork_view()
+             elif self._git_filtered_commits:
+                 self._select_git_commit_row(0, scroll_to=True)
+         else:
+             vals = self.git_sidebar_tree.item(iid, "values")
+             if vals and len(vals) >= 3:
+                 self._git_show_local_changes = False
+                 self._jump_to_commit_sha(vals[2])
+     def _on_git_sidebar_double_click(self, event):
+         sel = self.git_sidebar_tree.selection()
+         if not sel:
+             return
+         vals = self.git_sidebar_tree.item(sel[0], "values")
+         if not vals or len(vals) < 2:
+             return
+         kind, bname = vals[0], vals[1]
+         if kind == "local" and bname != self._git_current_branch:
+             self._git_checkout_branch(bname, is_remote=False)
+         elif kind == "remote":
+             self._git_checkout_branch(bname, is_remote=True)
+     def _on_git_sidebar_right_click(self, event):
+         row = self.git_sidebar_tree.identify_row(event.y)
+         if not row:
+             return
+         self.git_sidebar_tree.selection_set(row)
+         vals = self.git_sidebar_tree.item(row, "values")
+         if not vals or len(vals) < 2:
+             return
+         kind, bname = vals[0], vals[1]
+         menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
+         if kind == "local":
+             if bname != self._git_current_branch:
+                 menu.add_command(label=f"✓ Переключиться на «{bname}» (Checkout)", command=lambda b=bname: self._git_checkout_branch(b, is_remote=False))
+                 menu.add_command(label=f"🔀 Влить «{bname}» в «{self._git_current_branch}» (Merge)", command=lambda b=bname: self._git_merge_branch(b))
+             menu.add_command(label=f"🔍 Показать только ветку «{bname}»", command=lambda b=bname: self._set_git_branch_filter(b))
+             menu.add_command(label=f"➕ Новая ветка от «{bname}»", command=lambda b=bname: self._git_create_branch_dialog(start_point=b))
+             menu.add_command(label=f"🚀 Push «{bname}» на GitHub", command=lambda b=bname: self._git_push_branch_async(b))
+             if bname != self._git_current_branch:
+                 menu.add_separator()
+                 menu.add_command(label=f"🗑️ Удалить ветку «{bname}»", command=lambda b=bname: self._git_delete_branch(b))
+         elif kind == "remote":
+             menu.add_command(label=f"🌿 Checkout «{bname}» как локальную ветку", command=lambda b=bname: self._git_checkout_branch(b, is_remote=True))
+             menu.add_command(label=f"🔀 Влить «{bname}» в «{self._git_current_branch}» (Merge)", command=lambda b=bname: self._git_merge_branch(b))
+             menu.add_command(label=f"🔍 Показать только «{bname}»", command=lambda b=bname: self._set_git_branch_filter(b))
+         elif kind == "tag":
+             menu.add_command(label=f"🌿 Создать ветку от тега «{bname}»", command=lambda b=bname: self._git_create_branch_dialog(start_point=b))
+         menu.post(event.x_root, event.y_root)
+     def _set_git_branch_filter(self, branch_name: str | None):
+         self._git_branch_filter = branch_name
+         self._git_show_local_changes = False
+         self.refresh_git_fork_view()
+     def _git_create_branch_dialog(self, start_point: str | None = None):
+         cwd = self.active_project
+         if not cwd:
+             return
+         win = tk.Toplevel(self)
+         win.title("🌿 Новая ветка Git")
+         win.geometry("440x210")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
+         base_lbl = start_point[:12] if start_point else self._git_current_branch
+         tk.Label(win, text=f"🌿 Создать ветку от: {base_lbl}", bg="#252526", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=12, pady=8).pack(fill=tk.X)
+         body = tk.Frame(win, bg="#1e1e1e", padx=14, pady=12)
+         body.pack(fill=tk.BOTH, expand=True)
+         tk.Label(body, text="Название новой ветки (например feature/catalog):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9), anchor="w").pack(fill=tk.X)
+         name_var = tk.StringVar()
+         ent = tk.Entry(body, textvariable=name_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
+         ent.pack(fill=tk.X, ipady=5, pady=(4, 8))
+         ent.focus_set()
+         checkout_var = tk.BooleanVar(value=True)
+         tk.Checkbutton(body, text="Сразу переключиться на новую ветку (checkout)", variable=checkout_var, bg="#1e1e1e", fg="#7ee787", selectcolor="#16181d", activebackground="#1e1e1e", font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 10))
+         def create_now(event=None):
+             raw = re.sub(r'\s+', '-', name_var.get().strip())
+             if not raw:
+                 messagebox.showwarning("Пустое имя", "Введите название ветки!", parent=win)
+                 return
+             args = (["checkout", "-b", raw] if checkout_var.get() else ["branch", raw]) + ([start_point] if start_point else [])
+             rc, out = self._run_git(args, cwd=cwd, timeout=20)
+             if rc != 0:
+                 messagebox.showerror("Ошибка создания ветки", out, parent=win)
+                 return
+             win.destroy()
+             self.log_write(f"🌿 [Git] Создана ветка «{raw}»" + (" (переключено)\n" if checkout_var.get() else "\n"), "log_ok")
+             self.reload_project()
+             self.refresh_git_fork_view()
+         row_b = tk.Frame(body, bg="#1e1e1e")
+         row_b.pack(fill=tk.X)
+         tk.Button(row_b, text="✅ Создать ветку", bg="#238636", fg="white", activebackground="#2ea043", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=12, pady=5, command=create_now, cursor="hand2").pack(side=tk.LEFT)
+         tk.Button(row_b, text="Отмена", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 9), padx=12, pady=5, command=win.destroy, cursor="hand2").pack(side=tk.RIGHT)
+         ent.bind("<Return>", create_now)
+     def _git_checkout_branch(self, branch_name: str, is_remote: bool = False):
+         cwd = self.active_project
+         if not cwd:
+             return
+         if is_remote and "/" in branch_name:
+             local_n = branch_name.split("/", 1)[1]
+             rc_ex, _ = self._run_git(["show-ref", "--verify", f"refs/heads/{local_n}"], cwd=cwd, timeout=8)
+             args = ["checkout", local_n] if rc_ex == 0 else ["checkout", "-b", local_n, "--track", branch_name]
+         else:
+             args = ["checkout", branch_name]
+         rc, out = self._run_git(args, cwd=cwd, timeout=25)
+         if rc != 0:
+             messagebox.showerror("Не удалось переключить ветку", out)
+             self.log_write(f"❌ [Git Checkout] {out.strip()}\n", "log_err")
+             return
+         self.log_write(f"✓ [Git] Переключено на ветку «{branch_name}»\n", "log_ok")
+         self.reload_project()
+         self.refresh_git_fork_view()
+     def _git_merge_selected_sidebar_branch(self):
+         sel = self.git_sidebar_tree.selection()
+         if sel:
+             vals = self.git_sidebar_tree.item(sel[0], "values")
+             if vals and vals[0] in ("local", "remote") and vals[1] != self._git_current_branch:
+                 self._git_merge_branch(vals[1])
+                 return
+         messagebox.showinfo("Выбор ветки", "Сначала выберите в списке слева ветку (не текущую), которую хотите влить в текущую ветку.")
+     def _git_merge_branch(self, branch_name: str):
+         cwd = self.active_project
+         if not cwd:
+             return
+         if not messagebox.askyesno("Слияние веток (Merge)", f"Влить ветку «{branch_name}» в текущую ветку «{self._git_current_branch}»?"):
+             return
+         id_args = self._build_git_identity_args(cwd)
+         rc, out = self._run_git(id_args + ["merge", "--no-edit", branch_name], cwd=cwd, timeout=30, extra_env={"GIT_EDITOR": "true"})
+         conflicts = self._get_conflicted_files(cwd)
+         if conflicts:
+             self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
+             self.log_write(f"⚠️ [Git Merge] Конфликты при слиянии «{branch_name}» ({len(conflicts)} файл.)!\n", "log_err")
+             self.open_conflict_resolver_dialog(push_after=False)
+             return
+         if rc != 0:
+             messagebox.showerror("Ошибка Merge", out)
+             return
+         self.log_write(f"🔀 [Git Merge] Ветка «{branch_name}» успешно влита в «{self._git_current_branch}»!\n", "log_ok")
+         self.reload_project()
+         self.refresh_git_fork_view()
+     def _git_delete_branch(self, branch_name: str):
+         cwd = self.active_project
+         if not cwd or branch_name == self._git_current_branch:
+             return
+         if not messagebox.askyesno("Удаление ветки", f"Удалить локальную ветку «{branch_name}»?"):
+             return
+         rc, out = self._run_git(["branch", "-d", branch_name], cwd=cwd, timeout=15)
+         if rc != 0:
+             if messagebox.askyesno("Ветка не влита", f"Ветка «{branch_name}» содержит невлитые коммиты.\nУдалить принудительно (git branch -D)?"):
+                 rc, out = self._run_git(["branch", "-D", branch_name], cwd=cwd, timeout=15)
+             else:
+                 return
+         if rc == 0:
+             self.log_write(f"🗑️ [Git] Ветка «{branch_name}» удалена.\n", "log_info")
+             if self._git_branch_filter == branch_name:
+                 self._git_branch_filter = None
+             self.refresh_git_fork_view()
+         else:
+             messagebox.showerror("Ошибка удаления", out)
+     def _git_push_branch_async(self, branch_name: str):
+         cwd = self.active_project
+         if not cwd:
+             return
+         self.log_write(f"\n🚀 [GitHub] Отправляю ветку «{branch_name}» на origin...\n", "log_info")
+         def worker():
+             with self._git_lock:
+                 rc, out = self._run_git(["push", "-u", "origin", branch_name], cwd=cwd, use_auth=True, timeout=90)
+             self.after(0, lambda: (
+                 self.log_write(f"{'✅' if rc == 0 else '❌'} [GitHub Push {branch_name}] {out.strip()}\n", "log_ok" if rc == 0 else "log_err"),
+                 self.refresh_git_fork_view(),
+             ))
+         threading.Thread(target=worker, daemon=True).start()
+     def _git_cherry_pick_commit(self, sha: str):
+         cwd = self.active_project
+         if not cwd:
+             return
+         if not messagebox.askyesno("Cherry-pick", f"Применить изменения коммита {sha[:7]} в текущую ветку «{self._git_current_branch}»?"):
+             return
+         id_args = self._build_git_identity_args(cwd)
+         rc, out = self._run_git(id_args + ["cherry-pick", sha], cwd=cwd, timeout=25)
+         conflicts = self._get_conflicted_files(cwd)
+         if conflicts:
+             self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
+             self.open_conflict_resolver_dialog(push_after=False)
+             return
+         if rc != 0:
+             messagebox.showerror("Ошибка Cherry-pick", out)
+             return
+         self.log_write(f"🍒 [Git] Коммит {sha[:7]} применён (cherry-pick).\n", "log_ok")
+         self.reload_project()
+         self.refresh_git_fork_view()
+     def _copy_selected_commit_diff_for_ai(self):
+         cwd = self.active_project
+         sha = self._git_selected_sha
+         if not cwd or not sha:
+             return
+         rc, out = self._run_git(["show", "--stat", "--patch", sha], cwd=cwd, timeout=20)
+         if rc == 0 and out.strip():
+             self.set_clipboard(f"Коммит {sha[:7]}:\n```diff\n{out[:120_000]}\n```")
+             self.status_var.set(f"📋 Diff коммита {sha[:7]} скопирован в буфер обмена!")
+     def _discard_selected_local_file(self):
+         cwd = self.active_project
+         sel = self.git_files_tree.selection()
+         if not cwd or not sel:
+             messagebox.showinfo("Выбор файла", "Выберите изменённый файл в списке.")
+             return
+         vals = self.git_files_tree.item(sel[0], "values")
+         if not vals or vals[0] != "local":
+             return
+         fpath, st_code = vals[2], vals[3]
+         if not messagebox.askyesno("Откатить файл?", f"Отменить ВСЕ локальные изменения в файле:\n{fpath}?"):
+             return
+         if "?" in st_code:
+             try:
+                 os.remove(os.path.join(cwd, fpath))
+             except Exception as ex:
+                 messagebox.showerror("Ошибка", str(ex))
+                 return
+         else:
+             rc, out = self._run_git(["checkout", "--", fpath], cwd=cwd, timeout=15)
+             if rc != 0:
+                 messagebox.showerror("Ошибка отката", out)
+                 return
+         self.log_write(f"↩️ [Git] Откачены локальные изменения в {fpath}\n", "log_info")
+         self.reload_project()
+         self.refresh_git_fork_view()
+     def open_changes_log_here(self):
+         if self.active_view_mode != "code":
+             self.show_code_view()
+         log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
```

---

## ⚡ Изменения от 2026-12-14 14:43:56
**Коммит:** Авто-Pull и визуальный помощник решения конфликтов Git (как в Fork)
> Добавлен автоматический фоновый и пред-пуш git pull с подтягиванием изменений с GitHub и индикатором статуса. Реализовано окно поблочного решения конфликтов в стиле Fork с сравнением Наш/Их, кнопками выбора, ручным редактированием, отменой и авто-пушем.
**Файлы (1):** main.py | **Применено:** 16 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.auto_git_push_var = tk.BooleanVar(value=False)
-         self.search_var = tk.StringVar()
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.auto_git_push_var = tk.BooleanVar(value=False)
+         self.auto_git_pull_var = tk.BooleanVar(value=True)
+         self.search_var = tk.StringVar()
```

```diff
@@ Изменение #2 @@
- self.last_ai_commit_title = ""
-         self.last_ai_commit_desc = ""
-         self._git_lock = threading.Lock()
-         self._setup_styles()
-         self._build_ui()
-         self._load_config()
-         # Автосохранение галочек и выбранного DbContext при любом переключении
-         for var in (
-             self.auto_apply_var,
-             self.auto_git_push_var,
-             self.search_case_var,
-             self.search_whole_var,
-             self.smart_search_var,
-         ):
-             var.trace_add("write", lambda *_: self._save_config())
-         self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())
-         self._resize_after_id = None
-         self.bind("<Configure>", self._on_window_configure)
-         self.protocol("WM_DELETE_WINDOW", self._on_close)
-         self._last_seen_clipboard = self.get_clipboard()
-         self._start_browser_bridge_server()
-         self.after(500, self._watch_clipboard)
-         self.after(700, self._refresh_github_status_async)
+ self.last_ai_commit_title = ""
+         self.last_ai_commit_desc = ""
+         self._git_lock = threading.Lock()
+         self._conflict_win = None
+         self._pending_stash_pop = False
+         self._auto_pull_busy = False
+         self._setup_styles()
+         self._build_ui()
+         self._load_config()
+         # Автосохранение галочек и выбранного DbContext при любом переключении
+         for var in (
+             self.auto_apply_var,
+             self.auto_git_push_var,
+             self.auto_git_pull_var,
+             self.search_case_var,
+             self.search_whole_var,
+             self.smart_search_var,
+         ):
+             var.trace_add("write", lambda *_: self._save_config())
+         self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())
+         self._resize_after_id = None
+         self.bind("<Configure>", self._on_window_configure)
+         self.protocol("WM_DELETE_WINDOW", self._on_close)
+         self._last_seen_clipboard = self.get_clipboard()
+         self._start_browser_bridge_server()
+         self.after(500, self._watch_clipboard)
+         self.after(700, self._refresh_github_status_async)
+         self.after(2200, self._periodic_auto_pull_tick)
```

```diff
@@ Изменение #3 @@
- tk.Checkbutton(tb_row2, text="🐙 Авто-коммит + Push", variable=self.auto_git_push_var, bg="#252526", fg="#7ee787", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(12, 4))
-         tk.Button(tb_row2, text="🚀 Commit & Push", bg="#1f6f54", fg="#ffffff", activebackground="#29916e", command=self.open_manual_commit_dialog, **bs).pack(side=tk.LEFT, padx=4)
-         self.github_btn = tk.Button(tb_row2, text="🐙 GitHub", bg="#3a3d41", fg="#ffffff", activebackground="#4b4e52", command=self.open_github_settings_dialog, **bs)
-         self.github_btn.pack(side=tk.LEFT, padx=4)
+ tk.Checkbutton(tb_row2, text="🐙 Авто-коммит + Push", variable=self.auto_git_push_var, bg="#252526", fg="#7ee787", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(10, 2))
+         tk.Checkbutton(tb_row2, text="⬇️ Авто-Pull", variable=self.auto_git_pull_var, bg="#252526", fg="#9cdcfe", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(2, 4))
+         self.git_pull_btn = tk.Button(tb_row2, text="⬇️ Pull", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self._on_git_pull_button_click, **bs)
+         self.git_pull_btn.pack(side=tk.LEFT, padx=3)
+         tk.Button(tb_row2, text="🚀 Commit & Push", bg="#1f6f54", fg="#ffffff", activebackground="#29916e", command=self.open_manual_commit_dialog, **bs).pack(side=tk.LEFT, padx=3)
+         self.github_btn = tk.Button(tb_row2, text="🐙 GitHub", bg="#3a3d41", fg="#ffffff", activebackground="#4b4e52", command=self.open_github_settings_dialog, **bs)
+         self.github_btn.pack(side=tk.LEFT, padx=3)
```

```diff
@@ Изменение #4 @@
- self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+ self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
```

```diff
@@ Изменение #5 @@
- self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+ self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
```

```diff
@@ Изменение #6 @@
- self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+ self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
```

```diff
@@ Изменение #7 @@
- self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+ self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+                     self.auto_git_pull_var.set(d.get("auto_git_pull", True))
```

```diff
@@ Изменение #8 @@
- "auto_apply": self.auto_apply_var.get(),
-                 "auto_git_push": self.auto_git_push_var.get(),
+ "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
```

```diff
@@ Изменение #9 @@
- "auto_apply": self.auto_apply_var.get(),
-                 "auto_git_push": self.auto_git_push_var.get(),
+ "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
```

```diff
@@ Изменение #10 @@
- "auto_apply": self.auto_apply_var.get(),
-                 "auto_git_push": self.auto_git_push_var.get(),
+ "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
```

```diff
@@ Изменение #11 @@
- "auto_apply": self.auto_apply_var.get(),
-                 "auto_git_push": self.auto_git_push_var.get(),
+ "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "auto_git_pull": self.auto_git_pull_var.get(),
```

```diff
@@ Изменение #12 @@
- def switch_project(self, proj_path):
-         self.active_project = proj_path
-         self.modified_methods.clear()
-         self.modified_files.clear()
-         self.file_diffs.clear()
-         self.search_var.set("")
-         self._save_config()
-         self._render_project_tabs()
-         self.reload_project()
-         self.status_var.set(f"Активный проект: {proj_path}")
+ def switch_project(self, proj_path):
+         self.active_project = proj_path
+         self.modified_methods.clear()
+         self.modified_files.clear()
+         self.file_diffs.clear()
+         self.last_ai_commit_title = ""
+         self.last_ai_commit_desc = ""
+         self.search_var.set("")
+         self._update_git_pull_button_ui(conflicts=0, behind=0)
+         self._save_config()
+         self._render_project_tabs()
+         self.reload_project()
+         self.status_var.set(f"Активный проект: {proj_path}")
+         self.after(400, lambda: self._git_sync_pull_async(is_auto=True, silent_auth=True))
```

```diff
@@ Изменение #13 @@
- def _run_git(
-         self,
-         args: list[str],
-         cwd: str | None = None,
-         use_auth: bool = False,
-         interactive: bool = False,
-         timeout: int = 60,
-     ) -> tuple[int, str]:
-         work_dir = cwd or self.active_project or os.path.abspath(".")
-         cmd = ["git"]
-         env = os.environ.copy()
-         env["LC_ALL"] = "C"
-         flags = 0 if interactive else getattr(subprocess, "CREATE_NO_WINDOW", 0)
-         if use_auth:
-             tok = self.github_token.strip()
-             if self.github_auth_mode == "token" and tok:
-                 auth_b64 = base64.b64encode(f"x-access-token:{tok}".encode("utf-8")).decode("ascii")
-                 cmd += [
-                     "-c", "credential.helper=",
-                     "-c", f"http.https://github.com/.extraheader=AUTHORIZATION: basic {auth_b64}",
-                 ]
-                 env["GIT_TERMINAL_PROMPT"] = "0"
-                 env["GCM_INTERACTIVE"] = "never"
-             else:
-                 env["GCM_INTERACTIVE"] = "auto"
-                 env["GCM_GUI_PROMPT"] = "true"
-         elif interactive:
-             env["GCM_INTERACTIVE"] = "always"
-             env["GCM_GUI_PROMPT"] = "true"
-         else:
-             env["GIT_TERMINAL_PROMPT"] = "0"
-             env["GCM_INTERACTIVE"] = "never"
-         cmd += args
+ def _run_git(
+         self,
+         args: list[str],
+         cwd: str | None = None,
+         use_auth: bool = False,
+         interactive: bool = False,
+         timeout: int = 60,
+         silent_auth: bool = False,
+         extra_env: dict | None = None,
+     ) -> tuple[int, str]:
+         work_dir = cwd or self.active_project or os.path.abspath(".")
+         cmd = ["git", "-c", "core.quotepath=false"]
+         env = os.environ.copy()
+         env["LC_ALL"] = "C"
+         if extra_env:
+             env.update(extra_env)
+         flags = 0 if interactive else getattr(subprocess, "CREATE_NO_WINDOW", 0)
+         if use_auth:
+             tok = self.github_token.strip()
+             if self.github_auth_mode == "token" and tok:
+                 auth_b64 = base64.b64encode(f"x-access-token:{tok}".encode("utf-8")).decode("ascii")
+                 cmd += [
+                     "-c", "credential.helper=",
+                     "-c", f"http.https://github.com/.extraheader=AUTHORIZATION: basic {auth_b64}",
+                 ]
+                 env["GIT_TERMINAL_PROMPT"] = "0"
+                 env["GCM_INTERACTIVE"] = "never"
+             elif silent_auth:
+                 env["GIT_TERMINAL_PROMPT"] = "0"
+                 env["GCM_INTERACTIVE"] = "never"
+             else:
+                 env["GCM_INTERACTIVE"] = "auto"
+                 env["GCM_GUI_PROMPT"] = "true"
+         elif interactive:
+             env["GCM_INTERACTIVE"] = "always"
+             env["GCM_GUI_PROMPT"] = "true"
+         else:
+             env["GIT_TERMINAL_PROMPT"] = "0"
+             env["GCM_INTERACTIVE"] = "never"
+         cmd += args
```

```diff
@@ Изменение #14 @@
- def worker():
-             with self._git_lock:
-                 rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=15)
-                 if rc != 0 or out.strip().lower() != "true":
-                     self.after(0, lambda: (
-                         self.log_write(
-                             "⚠️ [Git] Папка проекта не является Git-репозиторием! Нажмите «🐙 GitHub» для инициализации и привязки.\n",
-                             "log_err",
-                         ),
-                         self.status_var.set("⚠️ [Git] Нет Git-репозитория — откройте «🐙 GitHub» для настройки."),
-                     ))
-                     return
-                 rc_add, out_add = self._run_git(["add", "-A"], cwd=cwd, timeout=30)
-                 if rc_add != 0:
-                     self.after(0, lambda o=out_add: (
-                         self.log_write(f"❌ [Git] Ошибка git add: {o.strip()}\n", "log_err"),
-                         self.status_var.set("🔴 [Git] Ошибка git add (подробности в логе)."),
-                     ))
-                     return
-                 rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=15)
-                 has_changes = bool(rc_st == 0 and out_st.strip())
-                 if has_changes:
-                     commit_args = []
-                     rc_un, out_un = self._run_git(["config", "user.name"], cwd=cwd, timeout=8)
-                     rc_ue, out_ue = self._run_git(["config", "user.email"], cwd=cwd, timeout=8)
-                     if rc_un != 0 or not out_un.strip():
-                         commit_args += ["-c", f"user.name={self.github_user or 'AI Studio Bridge'}"]
-                     if rc_ue != 0 or not out_ue.strip():
-                         fallback_mail = self.github_email or (
-                             f"{self.github_user}@users.noreply.github.com" if self.github_user else "ai-bridge@users.noreply.github.com"
-                         )
-                         commit_args += ["-c", f"user.email={fallback_mail}"]
-                     commit_args += ["commit", "-m", clean_title]
-                     if clean_desc:
-                         commit_args += ["-m", clean_desc]
-                     rc_cm, out_cm = self._run_git(commit_args, cwd=cwd, timeout=30)
-                     if rc_cm != 0:
-                         self.after(0, lambda o=out_cm: (
-                             self.log_write(f"❌ [Git] Ошибка коммита:\n{o.strip()}\n", "log_err"),
-                             self.status_var.set("🔴 [Git] Ошибка создания коммита (см. лог)."),
-                         ))
-                         return
-                     first_ln = next((l.strip() for l in out_cm.splitlines() if l.strip()), "Коммит создан")
-                     self.after(0, lambda m=first_ln: self.log_write(f"✅ [Git] {m}\n", "log_ok"))
-                 else:
-                     self.after(0, lambda: self.log_write("ℹ️ [Git] Новых локальных изменений нет — проверяю отправку на GitHub...\n", "log_info"))
-                 rc_rem, out_rem = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=10)
-                 if rc_rem != 0 or not out_rem.strip():
-                     self.after(0, lambda: (
-                         self.log_write("⚠️ [GitHub] Коммит сохранён локально, но remote 'origin' не задан. Откройте «🐙 GitHub» и укажите URL репозитория.\n", "log_reason"),
-                         self.status_var.set("⚠️ [Git] Коммит создан локально (укажите URL GitHub в «🐙 GitHub»)."),
-                     ))
-                     return
-                 rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
-                 branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
-                 rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
-                 if rc_p == 0:
-                     self.after(0, lambda br=branch, t=clean_title: (
-                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok"),
-                         self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}"),
-                     ))
-                 else:
-                     low_err = out_p.lower()
-                     hint = ""
-                     if any(k in low_err for k in ("authentication failed", "could not read username", "permission", "403", "401", "logon failed")):
-                         hint = "💡 Нажмите «🐙 GitHub» и войдите через браузер (Email/Google) или по токену (PAT).\n"
-                     elif "rejected" in low_err or "non-fast-forward" in low_err or "fetch first" in low_err:
-                         hint = "💡 На GitHub есть более новые коммиты — откройте «🐙 GitHub» и нажмите «⬇️ Pull (Rebase)».\n"
-                     self.after(0, lambda o=out_p, h=hint: (
-                         self.log_write(f"❌ [GitHub] Ошибка push:\n{o.strip()}\n{h}", "log_err"),
-                         self.status_var.set("🔴 [GitHub] Ошибка Push! Подробности в логе."),
-                     ))
-         threading.Thread(target=worker, daemon=True).start()
+ def worker():
+             with self._git_lock:
+                 rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=15)
+                 if rc != 0 or out.strip().lower() != "true":
+                     self.after(0, lambda: (
+                         self.log_write(
+                             "⚠️ [Git] Папка проекта не является Git-репозиторием! Нажмите «🐙 GitHub» для инициализации и привязки.\n",
+                             "log_err",
+                         ),
+                         self.status_var.set("⚠️ [Git] Нет Git-репозитория — откройте «🐙 GitHub» для настройки."),
+                     ))
+                     return
+                 existing_conflicts = self._get_conflicted_files(cwd)
+                 if existing_conflicts:
+                     self.after(0, lambda n=len(existing_conflicts): (
+                         self._update_git_pull_button_ui(conflicts=n, behind=0),
+                         self.log_write(f"⚠️ [Git] Обнаружены неразрешённые конфликты ({n} файл.) — открываю помощник решения конфликтов!\n", "log_err"),
+                         self.open_conflict_resolver_dialog(push_after=True),
+                     ))
+                     return
+                 rc_add, out_add = self._run_git(["add", "-A"], cwd=cwd, timeout=30)
+                 if rc_add != 0:
+                     self.after(0, lambda o=out_add: (
+                         self.log_write(f"❌ [Git] Ошибка git add: {o.strip()}\n", "log_err"),
+                         self.status_var.set("🔴 [Git] Ошибка git add (подробности в логе)."),
+                     ))
+                     return
+                 rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=15)
+                 has_changes = bool(rc_st == 0 and out_st.strip())
+                 if has_changes:
+                     commit_args = self._build_git_identity_args(cwd) + ["commit", "-m", clean_title]
+                     if clean_desc:
+                         commit_args += ["-m", clean_desc]
+                     rc_cm, out_cm = self._run_git(commit_args, cwd=cwd, timeout=30)
+                     if rc_cm != 0:
+                         self.after(0, lambda o=out_cm: (
+                             self.log_write(f"❌ [Git] Ошибка коммита:\n{o.strip()}\n", "log_err"),
+                             self.status_var.set("🔴 [Git] Ошибка создания коммита (см. лог)."),
+                         ))
+                         return
+                     first_ln = next((l.strip() for l in out_cm.splitlines() if l.strip()), "Коммит создан")
+                     self.after(0, lambda m=first_ln: self.log_write(f"✅ [Git] {m}\n", "log_ok"))
+                 else:
+                     self.after(0, lambda: self.log_write("ℹ️ [Git] Новых локальных изменений нет — проверяю отправку на GitHub...\n", "log_info"))
+                 rc_rem, out_rem = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=10)
+                 if rc_rem != 0 or not out_rem.strip():
+                     self.after(0, lambda: (
+                         self.log_write("⚠️ [GitHub] Коммит сохранён локально, но remote 'origin' не задан. Откройте «🐙 GitHub» и укажите URL репозитория.\n", "log_reason"),
+                         self.status_var.set("⚠️ [Git] Коммит создан локально (укажите URL GitHub в «🐙 GitHub»)."),
+                     ))
+                     return
+                 rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                 branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
+                 # Авто-Pull перед Push (как в Fork): если на GitHub появились коммиты, подтягиваем и объединяем!
+                 if self.auto_git_pull_var.get():
+                     outcome, pull_conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=False, is_auto=False)
+                     if outcome == "pulled":
+                         self.after(0, lambda d=details: (
+                             self.log_write(f"⬇️ [Авто-Pull] {d} — продолжаю отправку на GitHub...\n", "log_ok"),
+                             self._update_git_pull_button_ui(conflicts=0, behind=0),
+                             self.reload_project(),
+                         ))
+                     elif outcome == "conflicts":
+                         self.after(0, lambda n=len(pull_conflicts), d=details: (
+                             self._update_git_pull_button_ui(conflicts=n, behind=0),
+                             self.log_write(f"⚠️ [Авто-Pull] {d} ({n} файл.) — открываю помощник решения конфликтов!\n", "log_err"),
+                             self.status_var.set(f"⚠️ Конфликты слияния ({n} файл.) — решите их в открытом окне."),
+                             self.open_conflict_resolver_dialog(push_after=True),
+                         ))
+                         return
+                 rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
+                 if rc_p != 0 and any(k in out_p.lower() for k in ("rejected", "non-fast-forward", "fetch first")):
+                     # Повторная попытка через авто-pull, если удалённая ветка обновилась в последний момент
+                     self.after(0, lambda: self.log_write("⬇️ [GitHub] Удалённая ветка обновилась — автоматически выполняю Pull и повторяю Push...\n", "log_info"))
+                     outcome, pull_conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=False, is_auto=False)
+                     if outcome == "pulled":
+                         self.after(0, lambda d=details: (
+                             self.log_write(f"✅ [Авто-Pull] {d}\n", "log_ok"),
+                             self.reload_project(),
+                         ))
+                         rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
+                     elif outcome == "conflicts":
+                         self.after(0, lambda n=len(pull_conflicts), d=details: (
+                             self._update_git_pull_button_ui(conflicts=n, behind=0),
+                             self.log_write(f"⚠️ [Авто-Pull] {d} ({n} файл.) — открываю помощник решения конфликтов!\n", "log_err"),
+                             self.status_var.set(f"⚠️ Конфликты слияния ({n} файл.) — решите их в открытом окне."),
+                             self.open_conflict_resolver_dialog(push_after=True),
+                         ))
+                         return
+                 if rc_p == 0:
+                     self.after(0, lambda br=branch, t=clean_title: (
+                         self._update_git_pull_button_ui(conflicts=0, behind=0),
+                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok"),
+                         self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}"),
+                     ))
+                 else:
+                     low_err = out_p.lower()
+                     hint = ""
+                     if any(k in low_err for k in ("authentication failed", "could not read username", "permission", "403", "401", "logon failed")):
+                         hint = "💡 Нажмите «🐙 GitHub» и войдите через браузер (Email/Google) или по токену (PAT).\n"
+                     elif "rejected" in low_err or "non-fast-forward" in low_err or "fetch first" in low_err:
+                         hint = "💡 На GitHub есть более новые коммиты — нажмите «⬇️ Pull».\n"
+                     self.after(0, lambda o=out_p, h=hint: (
+                         self.log_write(f"❌ [GitHub] Ошибка push:\n{o.strip()}\n{h}", "log_err"),
+                         self.status_var.set("🔴 [GitHub] Ошибка Push! Подробности в логе."),
+                     ))
+         threading.Thread(target=worker, daemon=True).start()
+     # ================= АВТО-PULL И ВИЗУАЛЬНЫЙ ПОМОЩНИК КОНФЛИКТОВ (КАК В FORK) =================
+     def _build_git_identity_args(self, cwd: str) -> list[str]:
+         args = []
+         rc_un, out_un = self._run_git(["config", "user.name"], cwd=cwd, timeout=8)
+         rc_ue, out_ue = self._run_git(["config", "user.email"], cwd=cwd, timeout=8)
+         if rc_un != 0 or not out_un.strip():
+             args += ["-c", f"user.name={self.github_user or 'AI Studio Bridge'}"]
+         if rc_ue != 0 or not out_ue.strip():
+             fallback_mail = self.github_email or (
+                 f"{self.github_user}@users.noreply.github.com" if self.github_user else "ai-bridge@users.noreply.github.com"
+             )
+             args += ["-c", f"user.email={fallback_mail}"]
+         return args
+     def _get_git_dir(self, cwd: str) -> str:
+         rc, out = self._run_git(["rev-parse", "--git-dir"], cwd=cwd, timeout=8)
+         if rc != 0 or not out.strip():
+             return os.path.join(cwd, ".git")
+         gd = out.strip()
+         return gd if os.path.isabs(gd) else os.path.normpath(os.path.join(cwd, gd))
+     def _get_git_operation_state(self, cwd: str) -> str:
+         gd = self._get_git_dir(cwd)
+         if os.path.exists(os.path.join(gd, "MERGE_HEAD")):
+             return "merge"
+         if os.path.isdir(os.path.join(gd, "rebase-merge")) or os.path.isdir(os.path.join(gd, "rebase-apply")):
+             return "rebase"
+         if os.path.exists(os.path.join(gd, "CHERRY_PICK_HEAD")):
+             return "cherry-pick"
+         return "normal"
+     def _get_conflicted_files(self, cwd: str) -> list[tuple[str, str]]:
+         unmerged_codes = {"UU", "AA", "DU", "UD", "DD", "AU", "UA"}
+         found: list[tuple[str, str]] = []
+         seen = set()
+         rc, out = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
+         if rc == 0:
+             for ln in out.splitlines():
+                 if len(ln) < 4:
+                     continue
+                 code = ln[:2]
+                 raw_path = ln[3:].strip()
+                 if " -> " in raw_path:
+                     raw_path = raw_path.split(" -> ", 1)[1].strip()
+                 if raw_path.startswith('"') and raw_path.endswith('"'):
+                     raw_path = raw_path[1:-1]
+                 rel_p = raw_path.replace("\\", "/")
+                 if code in unmerged_codes:
+                     if rel_p not in seen:
+                         seen.add(rel_p)
+                         found.append((rel_p, code))
+                 elif code.strip() in ("M", "MM", "AM", "A"):
+                     abs_p = os.path.join(cwd, rel_p)
+                     try:
+                         if os.path.isfile(abs_p) and os.path.getsize(abs_p) <= MAX_FILE_SIZE:
+                             with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
+                                 txt = f.read()
+                             if "<<<<<<< " in txt and "\n=======\n" in txt.replace("\r\n", "\n") and ">>>>>>> " in txt:
+                                 if rel_p not in seen:
+                                     seen.add(rel_p)
+                                     found.append((rel_p, "UU"))
+                     except Exception:
+                         pass
+         return found
+     def _update_git_pull_button_ui(self, conflicts: int = 0, behind: int = 0):
+         if not hasattr(self, "git_pull_btn") or not self.git_pull_btn.winfo_exists():
+             return
+         if conflicts > 0:
+             self.git_pull_btn.config(
+                 text=f"⚠️ Конфликты ({conflicts})",
+                 bg="#b02c2c",
+                 fg="#ffffff",
+                 activebackground="#d43838",
+             )
+         elif behind > 0:
+             self.git_pull_btn.config(
+                 text=f"⬇️ Pull (↓{behind})",
+                 bg="#b36b00",
+                 fg="#ffffff",
+                 activebackground="#d17f00",
+             )
+         else:
+             self.git_pull_btn.config(
+                 text="⬇️ Pull",
+                 bg="#2b5b84",
+                 fg="#ffffff",
+                 activebackground="#3773a6",
+             )
+     def _on_git_pull_button_click(self):
+         if not self.active_project or not os.path.isdir(self.active_project):
+             return
+         conflicts = self._get_conflicted_files(self.active_project)
+         if conflicts:
+             self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
+             self.open_conflict_resolver_dialog(push_after=False)
+         else:
+             self._git_sync_pull_async(is_auto=False, silent_auth=False)
+     def _periodic_auto_pull_tick(self):
+         if self.active_project and os.path.isdir(self.active_project):
+             win_open = bool(self._conflict_win and self._conflict_win.winfo_exists())
+             if not win_open and not self._auto_pull_busy:
+                 self._git_sync_pull_async(is_auto=True, silent_auth=True)
+         self.after(45_000, self._periodic_auto_pull_tick)
+     def _pull_inside_lock(
+         self,
+         cwd: str,
+         branch: str,
+         silent_auth: bool = False,
+         is_auto: bool = False,
+     ) -> tuple[str, list[tuple[str, str]], str]:
+         conflicts = self._get_conflicted_files(cwd)
+         if conflicts:
+             return "conflicts", conflicts, "В проекте есть неразрешённые конфликты."
+         rc_rem, out_rem = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=10)
+         if rc_rem != 0 or not out_rem.strip():
+             return "no_remote", [], ""
+         rc_f, out_f = self._run_git(["fetch", "origin", branch], cwd=cwd, use_auth=True, silent_auth=silent_auth, timeout=45)
+         if rc_f != 0:
+             low_f = out_f.lower()
+             if "couldn't find remote ref" in low_f or "no such ref" in low_f:
+                 return "up_to_date", [], ""
+             return "error", [], out_f.strip()
+         rc_head, _ = self._run_git(["rev-parse", "--verify", "HEAD"], cwd=cwd, timeout=8)
+         if rc_head != 0:
+             return "up_to_date", [], ""
+         rc_cnt, out_cnt = self._run_git(["rev-list", "--left-right", "--count", f"HEAD...origin/{branch}"], cwd=cwd, timeout=10)
+         ahead, behind = 0, 0
+         if rc_cnt == 0 and len(out_cnt.strip().split()) == 2:
+             parts = out_cnt.strip().split()
+             ahead, behind = int(parts[0]), int(parts[1])
+         else:
+             return "up_to_date", [], ""
+         if behind == 0:
+             return "up_to_date", [], ""
+         if is_auto and not self.auto_git_pull_var.get():
+             return "behind_only", [], str(behind)
+         rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
+         is_dirty = bool(rc_st == 0 and out_st.strip())
+         stashed = False
+         if is_dirty:
+             rc_sh, out_sh = self._run_git(["stash", "push", "-u", "-m", "AI Bridge auto-pull"], cwd=cwd, timeout=30)
+             if rc_sh == 0 and "no local changes" not in out_sh.lower():
+                 stashed = True
+         id_args = self._build_git_identity_args(cwd)
+         if ahead == 0:
+             rc_pl, out_pl = self._run_git(
+                 id_args + ["pull", "--ff-only", "origin", branch],
+                 cwd=cwd,
+                 use_auth=True,
+                 silent_auth=silent_auth,
+                 timeout=60,
+             )
+             if rc_pl != 0:
+                 rc_pl, out_pl = self._run_git(
+                     id_args + ["pull", "--no-rebase", "--no-edit", "origin", branch],
+                     cwd=cwd,
+                     use_auth=True,
+                     silent_auth=silent_auth,
+                     timeout=60,
+                     extra_env={"GIT_EDITOR": "true"},
+                 )
+         else:
+             rc_pl, out_pl = self._run_git(
+                 id_args + ["pull", "--no-rebase", "--no-edit", "origin", branch],
+                 cwd=cwd,
+                 use_auth=True,
+                 silent_auth=silent_auth,
+                 timeout=60,
+                 extra_env={"GIT_EDITOR": "true"},
+             )
+         conflicts = self._get_conflicted_files(cwd)
+         if conflicts:
+             if stashed:
+                 self._pending_stash_pop = True
+             return "conflicts", conflicts, f"При Pull ({behind} комм.) возникли конфликты слияния."
+         if rc_pl != 0:
+             if stashed:
+                 self._run_git(["stash", "pop"], cwd=cwd, timeout=20)
+             return "error", [], out_pl.strip()
+         if stashed:
+             rc_pop, out_pop = self._run_git(["stash", "pop"], cwd=cwd, timeout=30)
+             conflicts = self._get_conflicted_files(cwd)
+             if conflicts:
+                 return "conflicts", conflicts, "Конфликт между локальными правками и коммитами с GitHub (stash pop)."
+             if rc_pop != 0:
+                 return "error", [], f"Pull выполнен, но ошибка при восстановлении stash: {out_pop.strip()}"
+         return "pulled", [], f"Подтянуто коммитов с GitHub: {behind} шт. (origin/{branch})"
+     def _git_sync_pull_async(self, is_auto: bool = False, silent_auth: bool = False):
+         cwd = self.active_project
+         if not cwd or not os.path.isdir(cwd):
+             return
+         if is_auto and self._auto_pull_busy:
+             return
+         self._auto_pull_busy = True
+         if not is_auto:
+             self.log_write("\n⬇️ [GitHub Pull] Проверяю обновления на GitHub...\n", "log_info")
+             self.status_var.set("⏳ Проверяю и подтягиваю изменения с GitHub (Pull)...")
+         def worker():
+             try:
+                 with self._git_lock:
+                     rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=10)
+                     if rc != 0 or out.strip().lower() != "true":
+                         if not is_auto:
+                             self.after(0, lambda: (
+                                 self.log_write("⚠️ [Git] Папка не является Git-репозиторием. Откройте «🐙 GitHub».\n", "log_reason"),
+                                 self.status_var.set("⚠️ Нет Git-репозитория в активном проекте."),
+                             ))
+                         return
+                     rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                     branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
+                     outcome, conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=silent_auth, is_auto=is_auto)
+                 def on_ui():
+                     if cwd != self.active_project:
+                         return
+                     if outcome == "pulled":
+                         self._update_git_pull_button_ui(conflicts=0, behind=0)
+                         tag_p = "⬇️ [АВТО-PULL]" if is_auto else "⬇️ [PULL]"
+                         self.log_write(f"✅ {tag_p} {details}\n", "log_ok")
+                         self.reload_project()
+                         self.status_var.set(f"✅ {tag_p} {details}")
+                         if is_auto:
+                             self.bell()
+                     elif outcome == "conflicts":
+                         self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
+                         self.log_write(f"⚠️ [Git Pull] {details} (файлов: {len(conflicts)})\n", "log_err")
+                         self.status_var.set(f"⚠️ Конфликты Git ({len(conflicts)} файл.) — нажмите «⚠️ Конфликты» или решите в окне!")
+                         if not (self._conflict_win and self._conflict_win.winfo_exists()):
+                             self.open_conflict_resolver_dialog(push_after=False)
+                     elif outcome == "behind_only":
+                         b_cnt = int(details) if details.isdigit() else 1
+                         self._update_git_pull_button_ui(conflicts=0, behind=b_cnt)
+                     elif outcome == "up_to_date":
+                         self._update_git_pull_button_ui(conflicts=0, behind=0)
+                         if not is_auto:
+                             self.log_write("✅ [GitHub Pull] Всё актуально — новых коммитов нет.\n", "log_ok")
+                             self.status_var.set("✅ Git: ветка актуальна, новых коммитов на GitHub нет.")
+                     elif outcome == "no_remote":
+                         self._update_git_pull_button_ui(conflicts=0, behind=0)
+                         if not is_auto:
+                             self.log_write("⚠️ [GitHub Pull] Не задан remote 'origin'. Настройте его в «🐙 GitHub».\n", "log_reason")
+                             self.status_var.set("⚠️ Не задан URL репозитория GitHub.")
+                     elif outcome == "error":
+                         if not is_auto:
+                             self.log_write(f"❌ [GitHub Pull] Ошибка:\n{details}\n", "log_err")
+                             self.status_var.set("🔴 Ошибка Git Pull! Подробности в логе.")
+                 self.after(0, on_ui)
+             finally:
+                 self._auto_pull_busy = False
+         threading.Thread(target=worker, daemon=True).start()
+     def _parse_conflict_hunks(self, text: str) -> list[dict]:
+         lines = text.replace("\r\n", "\n").split("\n")
+         segments: list[dict] = []
+         common_buf: list[str] = []
+         i = 0
+         hunk_idx = 0
+         while i < len(lines):
+             if lines[i].startswith("<<<<<<<"):
+                 if common_buf:
+                     segments.append({"type": "common", "lines": common_buf})
+                     common_buf = []
+                 start_ln = i + 1
+                 ours_label = lines[i][7:].strip() or "HEAD (Наш код)"
+                 ours_lines, base_lines, theirs_lines = [], [], []
+                 theirs_label = "Remote (GitHub)"
+                 mode = "ours"
+                 i += 1
+                 closed = False
+                 while i < len(lines):
+                     ln = lines[i]
+                     if ln.startswith("|||||||"):
+                         mode = "base"
+                     elif ln.startswith("======="):
+                         mode = "theirs"
+                     elif ln.startswith(">>>>>>>"):
+                         theirs_label = ln[7:].strip() or "Remote (GitHub)"
+                         closed = True
+                         i += 1
+                         break
+                     else:
+                         if mode == "ours":
+                             ours_lines.append(ln)
+                         elif mode == "base":
+                             base_lines.append(ln)
+                         else:
+                             theirs_lines.append(ln)
+                     i += 1
+                 if closed:
+                     hunk_idx += 1
+                     segments.append({
+                         "type": "conflict",
+                         "id": hunk_idx,
+                         "start_line": start_ln,
+                         "ours_label": ours_label,
+                         "theirs_label": theirs_label,
+                         "ours": ours_lines,
+                         "base": base_lines,
+                         "theirs": theirs_lines,
+                         "choice": None,
+                         "resolved_lines": None,
+                     })
+                 else:
+                     common_buf.append("<<<<<<< " + ours_label)
+                     common_buf.extend(ours_lines)
+             else:
+                 common_buf.append(lines[i])
+                 i += 1
+         if common_buf:
+             segments.append({"type": "common", "lines": common_buf})
+         return segments
+     def open_conflict_resolver_dialog(self, push_after: bool = False):
+         cwd = self.active_project
+         if not cwd or not os.path.isdir(cwd):
+             return
+         if self._conflict_win and self._conflict_win.winfo_exists():
+             self._conflict_win.lift()
+             self._conflict_win.focus_force()
+             return
+         conflicts_list = self._get_conflicted_files(cwd)
+         if not conflicts_list:
+             self._update_git_pull_button_ui(conflicts=0, behind=0)
+             messagebox.showinfo("Нет конфликтов", "В проекте нет конфликтных файлов!")
+             return
+         win = tk.Toplevel(self)
+         self._conflict_win = win
+         op_state = self._get_git_operation_state(cwd)
+         state_badge = {"merge": "MERGE", "rebase": "REBASE", "cherry-pick": "CHERRY-PICK"}.get(op_state, "CONFLICT")
+         win.title(f"⚠️ Решение конфликтов Git (как в Fork) — {os.path.basename(cwd)}")
+         win.geometry("1260x780")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         def on_close_win():
+             self._conflict_win = None
+             win.destroy()
+         win.protocol("WM_DELETE_WINDOW", on_close_win)
+         # Состояние всех конфликтных файлов
+         files_state: dict[str, dict] = {}
+         file_order: list[str] = []
+         def load_file_state(rel_p: str, code: str):
+             abs_p = os.path.join(cwd, rel_p)
+             exists = os.path.isfile(abs_p)
+             raw_txt = ""
+             if exists:
+                 try:
+                     with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
+                         raw_txt = f.read().replace("\r\n", "\n")
+                 except Exception:
+                     raw_txt = ""
+             segs = self._parse_conflict_hunks(raw_txt) if exists else []
+             hunks = [s for s in segs if s["type"] == "conflict"]
+             is_del_mod = (code in ("DU", "UD", "DD") and not hunks)
+             files_state[rel_p] = {
+                 "path": rel_p,
+                 "code": code,
+                 "exists": exists,
+                 "raw": raw_txt,
+                 "segments": segs,
+                 "hunks": hunks,
+                 "is_del_mod": is_del_mod,
+                 "resolved": False,
+                 "cur_hunk_idx": 0,
+             }
+         for rel_p, code in conflicts_list:
+             file_order.append(rel_p)
+             load_file_state(rel_p, code)
+         cur_file_ref = [file_order[0]]
+         bs_c = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
+         # --- ШАПКА ---
+         top_bar = tk.Frame(win, bg="#3a1d1d", padx=12, pady=8)
+         top_bar.pack(side=tk.TOP, fill=tk.X)
+         header_var = tk.StringVar()
+         tk.Label(top_bar, textvariable=header_var, bg="#3a1d1d", fg="#ffcccc", font=("Segoe UI", 10, "bold"), anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)
+         tk.Label(top_bar, text=f"Режим: {state_badge}", bg="#5c2828", fg="#ffd6d6", font=("Consolas", 9, "bold"), padx=8, pady=2).pack(side=tk.RIGHT)
+         # --- ОСНОВНАЯ ОБЛАСТЬ (СЛЕВА СПИСОК ФАЙЛОВ | СПРАВА FORK-РЕЗОЛВЕР) ---
+         body_paned = tk.PanedWindow(win, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         body_paned.pack(fill=tk.BOTH, expand=True)
+         # Слева: список конфликтных файлов
+         left_p = tk.Frame(body_paned, bg="#1f1f22")
+         body_paned.add(left_p, minsize=220, width=290, stretch="never")
+         tk.Label(left_p, text="📂 Конфликтные файлы", bg="#2d2d30", fg="#ffffff", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(fill=tk.X)
+         f_scroll = ttk.Scrollbar(left_p)
+         f_scroll.pack(side=tk.RIGHT, fill=tk.Y)
+         file_tree = ttk.Treeview(left_p, yscrollcommand=f_scroll.set, show="tree")
+         file_tree.pack(fill=tk.BOTH, expand=True)
+         f_scroll.config(command=file_tree.yview)
+         file_tree.tag_configure("unres", foreground="#ffb86c", font=("Consolas", 9, "bold"))
+         file_tree.tag_configure("res", foreground="#7ee787", font=("Consolas", 9))
+         # Справа: панель решения выбранного файла
+         right_p = tk.Frame(body_paned, bg="#1e1e1e")
+         body_paned.add(right_p, minsize=620, stretch="always")
+         # Панель действий на весь файл
+         file_bar = tk.Frame(right_p, bg="#252526", padx=10, pady=6)
+         file_bar.pack(side=tk.TOP, fill=tk.X)
+         cur_file_lbl = tk.Label(file_bar, text="", bg="#252526", fg="#4ec9b0", font=("Consolas", 9, "bold"), anchor="w")
+         cur_file_lbl.pack(side=tk.TOP, fill=tk.X, pady=(0, 5))
+         file_act_row = tk.Frame(file_bar, bg="#252526")
+         file_act_row.pack(side=tk.TOP, fill=tk.X)
+         # Панель навигации по блокам конфликта
+         hunk_nav = tk.Frame(right_p, bg="#2d2d30", padx=10, pady=5)
+         hunk_nav.pack(side=tk.TOP, fill=tk.X)
+         hunk_info_var = tk.StringVar(value="")
+         hunk_state_var = tk.StringVar(value="")
+         # Контейнер содержимого (либо Side-by-Side Hunks, либо Delete/Modify)
+         content_holder = tk.Frame(right_p, bg="#1e1e1e")
+         content_holder.pack(fill=tk.BOTH, expand=True)
+         # --- РЕЖИМ 1: SIDE-BY-SIDE HUNKS (как в Fork) ---
+         hunk_pane_wrap = tk.Frame(content_holder, bg="#1e1e1e")
+         vpane = tk.PanedWindow(hunk_pane_wrap, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         vpane.pack(fill=tk.BOTH, expand=True)
+         # Верх: НАШ (слева) vs ИХ (справа)
+         compare_paned = tk.PanedWindow(vpane, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
+         vpane.add(compare_paned, minsize=180, height=300, stretch="always")
+         ours_frame = tk.Frame(compare_paned, bg="#1a241e")
+         compare_paned.add(ours_frame, minsize=240, stretch="always")
+         ours_hdr = tk.Label(ours_frame, text="💻 НАШ КОД (Local / HEAD)", bg="#1e3a29", fg="#7ee787", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=5)
+         ours_hdr.pack(fill=tk.X)
+         ours_sy = ttk.Scrollbar(ours_frame)
+         ours_sy.pack(side=tk.RIGHT, fill=tk.Y)
+         ours_txt = tk.Text(ours_frame, bg="#171f1a", fg="#e6f4ea", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6, yscrollcommand=ours_sy.set, wrap=tk.NONE)
+         ours_txt.pack(fill=tk.BOTH, expand=True)
+         ours_sy.config(command=ours_txt.yview)
+         ours_txt.tag_configure("ctx", foreground="#7a8c80")
+         ours_txt.tag_configure("blk", background="#1e3a29", foreground="#e6f4ea")
+         theirs_frame = tk.Frame(compare_paned, bg="#1b1f2e")
+         compare_paned.add(theirs_frame, minsize=240, stretch="always")
+         theirs_hdr = tk.Label(theirs_frame, text="☁️ КОД С GITHUB (Remote / Incoming)", bg="#243152", fg="#9cdcfe", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=5)
+         theirs_hdr.pack(fill=tk.X)
+         theirs_sy = ttk.Scrollbar(theirs_frame)
+         theirs_sy.pack(side=tk.RIGHT, fill=tk.Y)
+         theirs_txt = tk.Text(theirs_frame, bg="#171a24", fg="#e4ecff", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6, yscrollcommand=theirs_sy.set, wrap=tk.NONE)
+         theirs_txt.pack(fill=tk.BOTH, expand=True)
+         theirs_sy.config(command=theirs_txt.yview)
+         theirs_txt.tag_configure("ctx", foreground="#7e879c")
+         theirs_txt.tag_configure("blk", background="#243152", foreground="#e4ecff")
+         # Низ: Кнопки выбора для текущего блока + редактируемый результат
+         out_frame = tk.Frame(vpane, bg="#1e1e1e")
+         vpane.add(out_frame, minsize=160, height=230, stretch="always")
+         pick_bar = tk.Frame(out_frame, bg="#252526", padx=8, pady=5)
+         pick_bar.pack(side=tk.TOP, fill=tk.X)
+         tk.Label(pick_bar, text="📝 РЕЗУЛЬТАТ БЛОКА:", bg="#252526", fg="#dcdcaa", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=(0, 8))
+         res_sy = ttk.Scrollbar(out_frame)
+         res_sy.pack(side=tk.RIGHT, fill=tk.Y)
+         result_txt = tk.Text(out_frame, bg="#181818", fg="#ffffff", insertbackground="white", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6, yscrollcommand=res_sy.set, wrap=tk.NONE)
+         result_txt.pack(fill=tk.BOTH, expand=True)
+         res_sy.config(command=result_txt.yview)
+         # --- РЕЖИМ 2: DELETE/MODIFY КОНФЛИКТ (DU / UD / DD) ---
+         delmod_wrap = tk.Frame(content_holder, bg="#1e1e1e", padx=16, pady=14)
+         delmod_msg_var = tk.StringVar()
+         tk.Label(delmod_wrap, textvariable=delmod_msg_var, bg="#2d261e", fg="#ffb86c", font=("Segoe UI", 10, "bold"), anchor="w", padx=12, pady=10, justify=tk.LEFT).pack(fill=tk.X, pady=(0, 10))
+         dm_btn_row = tk.Frame(delmod_wrap, bg="#1e1e1e")
+         dm_btn_row.pack(fill=tk.X, pady=(0, 10))
+         dm_preview = tk.Text(delmod_wrap, bg="#181818", fg="#cccccc", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6)
+         dm_preview.pack(fill=tk.BOTH, expand=True)
+         # --- НИЖНЯЯ ПАНЕЛЬ ЗАВЕРШЕНИЯ ---
+         bottom_bar = tk.Frame(win, bg="#252526", padx=12, pady=8)
+         bottom_bar.pack(side=tk.BOTTOM, fill=tk.X)
+         loading_result = [False]
+         def refresh_header_and_tree():
+             total_f = len(file_order)
+             unres_f = sum(1 for p in file_order if not files_state[p]["resolved"])
+             header_var.set(
+                 f"⚠️ Конфликты Git: осталось {unres_f} из {total_f} файл."
+                 if unres_f > 0
+                 else f"✅ Все {total_f} конфликтных файлов решены! Нажмите «🚀 Завершить слияние и Push»."
+             )
+             top_bar.config(bg="#1e3a29" if unres_f == 0 else "#3a1d1d")
+             self._update_git_pull_button_ui(conflicts=unres_f, behind=0)
+             sel_path = cur_file_ref[0]
+             file_tree.delete(*file_tree.get_children())
+             for p in file_order:
+                 st = files_state[p]
+                 short_n = os.path.basename(p)
+                 if st["resolved"]:
+                     lbl = f"✅ {short_n}"
+                     tag = "res"
+                 elif st["is_del_mod"]:
+                     lbl = f"⚠️ [{st['code']}] {short_n}"
+                     tag = "unres"
+                 else:
+                     rem_h = sum(1 for h in st["hunks"] if h["choice"] is None)
+                     lbl = f"⚠️ {short_n} ({rem_h}/{len(st['hunks'])})"
+                     tag = "unres"
+                 iid = file_tree.insert("", tk.END, iid=p, text=lbl, tags=(tag,))
+                 if p == sel_path:
+                     file_tree.selection_set(iid)
+         def save_manual_edit_if_dirty():
+             st = files_state.get(cur_file_ref[0])
+             if not st or st["is_del_mod"] or not st["hunks"] or loading_result[0]:
+                 return
+             if result_txt.edit_modified():
+                 h = st["hunks"][st["cur_hunk_idx"]]
+                 txt = result_txt.get("1.0", "end-1c")
+                 h["choice"] = "manual"
+                 h["resolved_lines"] = [] if txt == "" else txt.split("\n")
+                 result_txt.edit_modified(False)
+                 hunk_state_var.set("✏️ Отредактировано вручную")
+                 refresh_header_and_tree()
+         result_txt.bind("<KeyRelease>", lambda e: save_manual_edit_if_dirty())
+         def get_context_around_hunk(segs: list[dict], target_hunk: dict) -> tuple[list[str], list[str]]:
+             idx_s = segs.index(target_hunk)
+             before = segs[idx_s - 1]["lines"][-4:] if idx_s > 0 and segs[idx_s - 1]["type"] == "common" else []
+             after = segs[idx_s + 1]["lines"][:4] if idx_s + 1 < len(segs) and segs[idx_s + 1]["type"] == "common" else []
+             return before, after
+         def render_current_hunk():
+             st = files_state[cur_file_ref[0]]
+             hunks = st["hunks"]
+             if not hunks:
+                 hunk_info_var.set("Маркеров конфликта (<<<<<<<) в файле не осталось — можно сохранить (git add)!")
+                 hunk_state_var.set("✅ Чисто")
+                 ours_txt.config(state=tk.NORMAL)
+                 ours_txt.delete("1.0", tk.END)
+                 ours_txt.insert("1.0", st["raw"][:8000])
+                 ours_txt.config(state=tk.DISABLED)
+                 theirs_txt.config(state=tk.NORMAL)
+                 theirs_txt.delete("1.0", tk.END)
+                 theirs_txt.insert("1.0", "(нет маркеров конфликта)")
+                 theirs_txt.config(state=tk.DISABLED)
+                 loading_result[0] = True
+                 result_txt.delete("1.0", tk.END)
+                 result_txt.insert("1.0", st["raw"])
+                 result_txt.edit_modified(False)
+                 loading_result[0] = False
+                 return
+             idx = max(0, min(st["cur_hunk_idx"], len(hunks) - 1))
+             st["cur_hunk_idx"] = idx
+             h = hunks[idx]
+             hunk_info_var.set(f"Конфликт {idx + 1} из {len(hunks)}  (стр. ~{h['start_line']})")
+             choice_labels = {
+                 None: "⏳ Не выбран — нажмите кнопку ниже",
+                 "ours": "✅ Выбран: НАШ (Local)",
+                 "theirs": "✅ Выбран: ИХ (Remote)",
+                 "both_ot": "✅ Выбран: ОБА (Наш → Их)",
+                 "both_to": "✅ Выбран: ОБА (Их → Наш)",
+                 "manual": "✏️ Отредактировано вручную",
+             }
+             hunk_state_var.set(choice_labels.get(h["choice"], "✅ Выбран"))
+             ours_hdr.config(text=f"💻 НАШ КОД ({h['ours_label']})")
+             theirs_hdr.config(text=f"☁️ КОД С GITHUB ({h['theirs_label']})")
+             ctx_b, ctx_a = get_context_around_hunk(st["segments"], h)
+             ours_txt.config(state=tk.NORMAL)
+             ours_txt.delete("1.0", tk.END)
+             for l in ctx_b:
+                 ours_txt.insert(tk.END, f"  {l}\n", "ctx")
+             if h["ours"]:
+                 for l in h["ours"]:
+                     ours_txt.insert(tk.END, f"+ {l}\n", "blk")
+             else:
+                 ours_txt.insert(tk.END, "(пусто — строки удалены локально)\n", "ctx")
+             for l in ctx_a:
+                 ours_txt.insert(tk.END, f"  {l}\n", "ctx")
+             ours_txt.config(state=tk.DISABLED)
+             theirs_txt.config(state=tk.NORMAL)
+             theirs_txt.delete("1.0", tk.END)
+             for l in ctx_b:
+                 theirs_txt.insert(tk.END, f"  {l}\n", "ctx")
+             if h["theirs"]:
+                 for l in h["theirs"]:
+                     theirs_txt.insert(tk.END, f"+ {l}\n", "blk")
+             else:
+                 theirs_txt.insert(tk.END, "(пусто — строки удалены на GitHub)\n", "ctx")
+             for l in ctx_a:
+                 theirs_txt.insert(tk.END, f"  {l}\n", "ctx")
+             theirs_txt.config(state=tk.DISABLED)
+             loading_result[0] = True
+             result_txt.delete("1.0", tk.END)
+             if h["resolved_lines"] is not None:
+                 result_txt.insert("1.0", "\n".join(h["resolved_lines"]))
+             result_txt.edit_modified(False)
+             loading_result[0] = False
+         def render_current_file():
+             st = files_state[cur_file_ref[0]]
+             cur_file_lbl.config(text=f"📄 {st['path']}   [{st['code']}]")
+             hunk_pane_wrap.pack_forget()
+             delmod_wrap.pack_forget()
+             if st["is_del_mod"]:
+                 hunk_nav.pack_forget()
+                 delmod_wrap.pack(fill=tk.BOTH, expand=True)
+                 desc_map = {
+                     "DU": "⚠️ Конфликт удаления (DU): файл удалён у вас локально, но изменён на GitHub.",
+                     "UD": "⚠️ Конфликт удаления (UD): файл изменён у вас локально, но удалён на GitHub.",
+                     "DD": "⚠️ Конфликт удаления (DD): файл удалён с обеих сторон.",
+                 }
+                 delmod_msg_var.set(desc_map.get(st["code"], f"⚠️ Конфликт файла ({st['code']}).") + "\nВыберите: оставить файл или удалить его.")
+                 dm_preview.config(state=tk.NORMAL)
+                 dm_preview.delete("1.0", tk.END)
+                 dm_preview.insert("1.0", st["raw"][:12000] if st["exists"] else "(файла сейчас нет на диске)")
+                 dm_preview.config(state=tk.DISABLED)
+             else:
+                 if not hunk_nav.winfo_ismapped():
+                     hunk_nav.pack(side=tk.TOP, fill=tk.X, before=content_holder)
+                 hunk_pane_wrap.pack(fill=tk.BOTH, expand=True)
+                 render_current_hunk()
+             refresh_header_and_tree()
+         def choose_hunk(kind: str):
+             st = files_state[cur_file_ref[0]]
+             if not st["hunks"]:
+                 return
+             h = st["hunks"][st["cur_hunk_idx"]]
+             if kind == "ours":
+                 h["choice"], h["resolved_lines"] = "ours", list(h["ours"])
+             elif kind == "theirs":
+                 h["choice"], h["resolved_lines"] = "theirs", list(h["theirs"])
+             elif kind == "both_ot":
+                 h["choice"], h["resolved_lines"] = "both_ot", list(h["ours"]) + list(h["theirs"])
+             elif kind == "both_to":
+                 h["choice"], h["resolved_lines"] = "both_to", list(h["theirs"]) + list(h["ours"])
+             elif kind == "reset":
+                 h["choice"], h["resolved_lines"] = None, None
+             render_current_hunk()
+             refresh_header_and_tree()
+         def choose_whole_file(kind: str):
+             st = files_state[cur_file_ref[0]]
+             if st["is_del_mod"]:
+                 return
+             for h in st["hunks"]:
+                 if kind == "ours":
+                     h["choice"], h["resolved_lines"] = "ours", list(h["ours"])
+                 elif kind == "theirs":
+                     h["choice"], h["resolved_lines"] = "theirs", list(h["theirs"])
+                 elif kind == "both":
+                     h["choice"], h["resolved_lines"] = "both_ot", list(h["ours"]) + list(h["theirs"])
+             render_current_hunk()
+             refresh_header_and_tree()
+         def step_hunk(delta: int):
+             save_manual_edit_if_dirty()
+             st = files_state[cur_file_ref[0]]
+             if not st["hunks"]:
+                 return
+             st["cur_hunk_idx"] = (st["cur_hunk_idx"] + delta) % len(st["hunks"])
+             render_current_hunk()
+         def advance_to_next_unresolved():
+             for p in file_order:
+                 if not files_state[p]["resolved"]:
+                     cur_file_ref[0] = p
+                     render_current_file()
+                     return
+             refresh_header_and_tree()
+         def save_and_stage_current_file():
+             save_manual_edit_if_dirty()
+             st = files_state[cur_file_ref[0]]
+             rel_p = st["path"]
+             abs_p = os.path.join(cwd, rel_p)
+             if st["is_del_mod"]:
+                 messagebox.showinfo("Выберите действие", "Для конфликта удаления нажмите «💾 Оставить файл» или «🗑️ Удалить файл».", parent=win)
+                 return
+             if st["hunks"]:
+                 unres = [i for i, h in enumerate(st["hunks"]) if h["choice"] is None]
+                 if unres:
+                     st["cur_hunk_idx"] = unres[0]
+                     render_current_hunk()
+                     messagebox.showwarning(
+                         "Есть нерешённые блоки",
+                         f"Остались нерешённые блоки конфликта ({len(unres)} шт.).\nВыберите вариант для каждого блока (Наш / Их / Оба) или нажмите «Весь файл: ...»!",
+                         parent=win,
+                     )
+                     return
+                 out_lines = []
+                 for seg in st["segments"]:
+                     if seg["type"] == "common":
+                         out_lines.extend(seg["lines"])
+                     else:
+                         out_lines.extend(seg["resolved_lines"] or [])
+                 final_txt = "\n".join(out_lines)
+             else:
+                 final_txt = result_txt.get("1.0", "end-1c")
+             if re.search(r'^(?:<{7}|>{7})', final_txt, re.MULTILINE):
+                 messagebox.showwarning("Остались маркеры", "В тексте всё ещё остались маркеры <<<<<<< или >>>>>>>. Удалите их перед сохранением.", parent=win)
+                 return
+             try:
+                 os.makedirs(os.path.dirname(abs_p) or ".", exist_ok=True)
+                 with open(abs_p, "w", encoding="utf-8") as f:
+                     f.write(final_txt)
+             except Exception as ex:
+                 messagebox.showerror("Ошибка записи", str(ex), parent=win)
+                 return
+             rc_a, out_a = self._run_git(["add", "--", rel_p], cwd=cwd, timeout=20)
+             if rc_a != 0:
+                 messagebox.showerror("Ошибка git add", out_a, parent=win)
+                 return
+             st["raw"] = final_txt
+             st["resolved"] = True
+             self.log_write(f"✅ [Конфликт решён] {rel_p} (сохранён и добавлен в git)\n", "log_ok")
+             advance_to_next_unresolved()
+         def resolve_delmod(keep_file: bool):
+             st = files_state[cur_file_ref[0]]
+             rel_p = st["path"]
+             if keep_file:
+                 if not os.path.isfile(os.path.join(cwd, rel_p)):
+                     self._run_git(["checkout", "--theirs", "--", rel_p], cwd=cwd, timeout=15)
+                 rc, out = self._run_git(["add", "--", rel_p], cwd=cwd, timeout=20)
+             else:
+                 rc, out = self._run_git(["rm", "-f", "--", rel_p], cwd=cwd, timeout=20)
+             if rc != 0:
+                 messagebox.showerror("Ошибка Git", out, parent=win)
+                 return
+             st["resolved"] = True
+             self.log_write(f"✅ [Конфликт решён] {rel_p} ({'оставлен' if keep_file else 'удалён'})\n", "log_ok")
+             advance_to_next_unresolved()
+         def copy_conflict_for_ai():
+             st = files_state[cur_file_ref[0]]
+             rel_p = st["path"]
+             lang = self._guess_code_lang(rel_p)
+             prompt = (
+                 f"В файле `{rel_p}` возник Git merge-конфликт (маркеры `<<<<<<<` / `=======` / `>>>>>>>`).\n"
+                 "Аккуратно объедини обе версии (сохранив нужную логику без потери функционала) и верни исправление через SEARCH/REPLACE (или полностью перезапиши файл с пустым SEARCH):\n\n"
+                 f"FILE: {rel_p}\n```{lang}\n{st['raw']}\n```\n"
+             )
+             self.set_clipboard(prompt)
+             self.status_var.set(f"🤖 Конфликт из [{rel_p}] скопирован для ИИ! После применения ответа нажмите «🔄 Перечитать».")
+         def reload_current_file_from_disk():
+             rel_p = cur_file_ref[0]
+             old_code = files_state[rel_p]["code"]
+             load_file_state(rel_p, old_code)
+             render_current_file()
+         def on_file_select(event):
+             sel = file_tree.selection()
+             if not sel:
+                 return
+             save_manual_edit_if_dirty()
+             if sel[0] in files_state:
+                 cur_file_ref[0] = sel[0]
+                 render_current_file()
+         file_tree.bind("<<TreeviewSelect>>", on_file_select)
+         def finish_merge(and_push: bool):
+             save_manual_edit_if_dirty()
+             unres_files = [p for p in file_order if not files_state[p]["resolved"]]
+             if unres_files:
+                 messagebox.showwarning(
+                     "Не все файлы решены",
+                     f"Остались нерешённые файлы ({len(unres_files)} шт.):\n"
+                     + "\n".join(f"• {p}" for p in unres_files[:8])
+                     + "\n\nНажмите «💾 Сохранить файл (git add)» для каждого файла.",
+                     parent=win,
+                 )
+                 cur_file_ref[0] = unres_files[0]
+                 render_current_file()
+                 return
+             on_close_win()
+             def worker():
+                 with self._git_lock:
+                     cur_state = self._get_git_operation_state(cwd)
+                     id_args = self._build_git_identity_args(cwd)
+                     if cur_state == "merge":
+                         rc_f, out_f = self._run_git(
+                             id_args + ["commit", "--no-edit"],
+                             cwd=cwd,
+                             timeout=30,
+                             extra_env={"GIT_EDITOR": "true"},
+                         )
+                     elif cur_state == "rebase":
+                         rc_f, out_f = self._run_git(
+                             id_args + ["rebase", "--continue"],
+                             cwd=cwd,
+                             timeout=30,
+                             extra_env={"GIT_EDITOR": "true"},
+                         )
+                     elif cur_state == "cherry-pick":
+                         rc_f, out_f = self._run_git(
+                             id_args + ["cherry-pick", "--continue"],
+                             cwd=cwd,
+                             timeout=30,
+                             extra_env={"GIT_EDITOR": "true"},
+                         )
+                     else:
+                         rc_f, out_f = 0, "Конфликтные файлы сохранены и проиндексированы."
+                     if rc_f != 0:
+                         rem_c = self._get_conflicted_files(cwd)
+                         self.after(0, lambda o=out_f, n=len(rem_c): (
+                             self.log_write(f"⚠️ [Git] Завершение слияния: {o.strip()}\n", "log_err"),
+                             self._update_git_pull_button_ui(conflicts=n, behind=0),
+                             (n > 0) and self.open_conflict_resolver_dialog(push_after=and_push),
+                         ))
+                         return
+                     if self._pending_stash_pop:
+                         self._pending_stash_pop = False
+                         self._run_git(["stash", "pop"], cwd=cwd, timeout=25)
+                         rem_c = self._get_conflicted_files(cwd)
+                         if rem_c:
+                             self.after(0, lambda n=len(rem_c): (
+                                 self._update_git_pull_button_ui(conflicts=n, behind=0),
+                                 self.log_write("⚠️ [Git] При восстановлении локальных правок (stash pop) возникли конфликты.\n", "log_err"),
+                                 self.open_conflict_resolver_dialog(push_after=and_push),
+                             ))
+                             return
+                     self.after(0, lambda: (
+                         self._update_git_pull_button_ui(conflicts=0, behind=0),
+                         self.log_write("✅ [Git] Слияние успешно завершено!\n", "log_ok"),
+                         self.reload_project(),
+                     ))
+                     if and_push:
+                         rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                         branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
+                         rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
+                         if rc_p == 0:
+                             self.after(0, lambda br=branch: (
+                                 self.log_write(f"🚀 [GitHub] Изменения после решения конфликтов отправлены в origin/{br}!\n", "log_ok"),
+                                 self.status_var.set(f"🚀 [GitHub] Конфликты решены и отправлены в origin/{branch}!"),
+                             ))
+                         else:
+                             self.after(0, lambda o=out_p: (
+                                 self.log_write(f"❌ [GitHub] Ошибка Push после слияния:\n{o.strip()}\n", "log_err"),
+                                 self.status_var.set("🔴 Слияние завершено, но Push не прошёл (см. лог)."),
+                             ))
+                     else:
+                         self.after(0, lambda: self.status_var.set("✅ Все конфликты решены и слияние завершено!"))
+             threading.Thread(target=worker, daemon=True).start()
+         def abort_merge():
+             cur_state = self._get_git_operation_state(cwd)
+             if cur_state == "normal":
+                 if not messagebox.askyesno("Закрыть окно?", "Активного merge/rebase нет. Просто закрыть окно конфликтов?", parent=win):
+                     return
+                 on_close_win()
+                 return
+             if not messagebox.askyesno("Отменить слияние?", f"Отменить текущую операцию ({cur_state.upper()}) и вернуть файлы в состояние до Pull?", parent=win):
+                 return
+             cmd_abort = [cur_state, "--abort"]
+             rc_a, out_a = self._run_git(cmd_abort, cwd=cwd, timeout=25)
+             if self._pending_stash_pop:
+                 self._pending_stash_pop = False
+                 self._run_git(["stash", "pop"], cwd=cwd, timeout=20)
+             on_close_win()
+             self._update_git_pull_button_ui(conflicts=0, behind=0)
+             self.reload_project()
+             if rc_a == 0:
+                 self.log_write(f"↩️ [Git] Операция {cur_state} отменена.\n", "log_info")
+                 self.status_var.set(f"↩️ Слияние ({cur_state}) отменено.")
+             else:
+                 self.log_write(f"⚠️ [Git] Abort: {out_a.strip()}\n", "log_err")
+         # Кнопки верхней панели файла
+         tk.Button(file_act_row, text="◀ Весь файл: НАШ (Local)", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=lambda: choose_whole_file("ours"), **bs_c).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(file_act_row, text="▶ Весь файл: ИХ (Remote)", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: choose_whole_file("theirs"), **bs_c).pack(side=tk.LEFT, padx=4)
+         tk.Button(file_act_row, text="🔀 Весь файл: ОБА", bg="#68217a", fg="white", activebackground="#823099", command=lambda: choose_whole_file("both"), **bs_c).pack(side=tk.LEFT, padx=4)
+         tk.Button(file_act_row, text="🤖 Копировать для ИИ", bg="#8a5a19", fg="white", activebackground="#a86e20", command=copy_conflict_for_ai, **bs_c).pack(side=tk.LEFT, padx=(10, 4))
+         tk.Button(file_act_row, text="🔄 Перечитать", bg="#3a3d41", fg="white", activebackground="#4b4e52", command=reload_current_file_from_disk, **bs_c).pack(side=tk.RIGHT)
+         # Кнопки навигации по конфликтам
+         tk.Button(hunk_nav, text="◀ Пред.", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=lambda: step_hunk(-1), cursor="hand2").pack(side=tk.LEFT)
+         tk.Label(hunk_nav, textvariable=hunk_info_var, bg="#2d2d30", fg="#ffffff", font=("Consolas", 9, "bold"), padx=12).pack(side=tk.LEFT)
+         tk.Button(hunk_nav, text="След. ▶", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=lambda: step_hunk(1), cursor="hand2").pack(side=tk.LEFT)
+         tk.Label(hunk_nav, textvariable=hunk_state_var, bg="#2d2d30", fg="#dcdcaa", font=("Segoe UI", 9, "bold")).pack(side=tk.RIGHT, padx=8)
+         # Кнопки выбора для текущего блока
+         bs_h = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 9, "pady": 4, "cursor": "hand2"}
+         tk.Button(pick_bar, text="✅ Взять НАШ", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=lambda: choose_hunk("ours"), **bs_h).pack(side=tk.LEFT, padx=3)
+         tk.Button(pick_bar, text="✅ Взять ИХ", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: choose_hunk("theirs"), **bs_h).pack(side=tk.LEFT, padx=3)
+         tk.Button(pick_bar, text="🔀 ОБА (Наш → Их)", bg="#68217a", fg="white", activebackground="#823099", command=lambda: choose_hunk("both_ot"), **bs_h).pack(side=tk.LEFT, padx=3)
+         tk.Button(pick_bar, text="🔀 ОБА (Их → Наш)", bg="#4b3f72", fg="white", activebackground="#605191", command=lambda: choose_hunk("both_to"), **bs_h).pack(side=tk.LEFT, padx=3)
+         tk.Button(pick_bar, text="✕ Сбросить", bg="#3a3d41", fg="#cccccc", activebackground="#4b4e52", command=lambda: choose_hunk("reset"), **bs_h).pack(side=tk.RIGHT, padx=3)
+         # Кнопки для Delete/Modify конфликтов
+         tk.Button(dm_btn_row, text="💾 Оставить файл (git add)", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=lambda: resolve_delmod(True), **bs_c).pack(side=tk.LEFT, padx=(0, 8))
+         tk.Button(dm_btn_row, text="🗑️ Удалить файл (git rm)", bg="#8c2323", fg="white", activebackground="#b02c2c", command=lambda: resolve_delmod(False), **bs_c).pack(side=tk.LEFT)
+         # Нижние кнопки всего окна
+         tk.Button(bottom_bar, text="💾 Сохранить файл и пометить решённым (git add)", bg="#0e639c", fg="white", activebackground="#1177bb", command=save_and_stage_current_file, **bs_c).pack(side=tk.LEFT)
+         tk.Button(bottom_bar, text="✅ Завершить слияние", bg="#2ea043", fg="white", activebackground="#3fb950", command=lambda: finish_merge(False), **bs_c).pack(side=tk.LEFT, padx=(12, 4))
+         tk.Button(
+             bottom_bar,
+             text="🚀 Завершить слияние и Push" if not push_after else "🚀 Завершить слияние и Push ★",
+             bg="#1f6f54",
+             fg="white",
+             activebackground="#29916e",
+             command=lambda: finish_merge(True),
+             **bs_c,
+         ).pack(side=tk.LEFT, padx=4)
+         tk.Button(bottom_bar, text="↩️ Отменить слияние (Abort)", bg="#8c2323", fg="white", activebackground="#b02c2c", command=abort_merge, **bs_c).pack(side=tk.RIGHT, padx=(8, 0))
+         tk.Button(bottom_bar, text="Закрыть", bg="#333337", fg="#cccccc", activebackground="#44444a", command=on_close_win, **bs_c).pack(side=tk.RIGHT)
+         render_current_file()
```

```diff
@@ Изменение #15 @@
- tk.Checkbutton(
-             repo_box,
-             text="🐙 Автоматически делать Commit + Push после каждого применённого ответа ИИ (и просить у ИИ название коммита)",
-             variable=self.auto_git_push_var,
-             bg="#252526",
-             fg="#7ee787",
-             selectcolor="#1e1e1e",
-             activebackground="#252526",
-             font=("Segoe UI", 8, "bold"),
-             cursor="hand2",
-         ).pack(anchor="w", pady=(6, 0))
+ tk.Checkbutton(
+             repo_box,
+             text="🐙 Автоматически делать Commit + Push после каждого применённого ответа ИИ (и просить у ИИ название коммита)",
+             variable=self.auto_git_push_var,
+             bg="#252526",
+             fg="#7ee787",
+             selectcolor="#1e1e1e",
+             activebackground="#252526",
+             font=("Segoe UI", 8, "bold"),
+             cursor="hand2",
+         ).pack(anchor="w", pady=(6, 0))
+         tk.Checkbutton(
+             repo_box,
+             text="⬇️ Автоматически делать Pull при новых коммитах на GitHub и открывать помощник конфликтов (как в Fork)",
+             variable=self.auto_git_pull_var,
+             bg="#252526",
+             fg="#9cdcfe",
+             selectcolor="#1e1e1e",
+             activebackground="#252526",
+             font=("Segoe UI", 8, "bold"),
+             cursor="hand2",
+         ).pack(anchor="w", pady=(3, 0))
```

```diff
@@ Изменение #16 @@
- def pull_rebase():
-             save_all_git_settings(close_after=False)
-             cwd = self.active_project
-             br = branch_var.get().strip() or "main"
-             self.log_write(f"\n⬇️ [GitHub] Выполняю git pull --rebase origin {br}...\n", "log_info")
-             def worker():
-                 with self._git_lock:
-                     rc_p, out_p = self._run_git(["pull", "--rebase", "origin", br], cwd=cwd, use_auth=True, timeout=60)
-                 self.after(0, lambda: (
-                     self.log_write(f"{'✅' if rc_p == 0 else '❌'} [GitHub Pull] {out_p.strip()}\n", "log_ok" if rc_p == 0 else "log_err"),
-                     self.reload_project(),
-                 ))
-             threading.Thread(target=worker, daemon=True).start()
-         tk.Button(foot, text="💾 Сохранить и привязать Git", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: save_all_git_settings(False), **bs_d).pack(side=tk.LEFT)
-         tk.Button(foot, text="🚀 Commit & Push сейчас", bg="#1f6f54", fg="white", activebackground="#29916e", command=lambda: (save_all_git_settings(True), self.open_manual_commit_dialog()), **bs_d).pack(side=tk.LEFT, padx=6)
-         tk.Button(foot, text="⬇️ Pull (Rebase)", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=pull_rebase, **bs_d).pack(side=tk.LEFT, padx=4)
+ def pull_now():
+             save_all_git_settings(close_after=True)
+             self._git_sync_pull_async(is_auto=False, silent_auth=False)
+         tk.Button(foot, text="💾 Сохранить и привязать Git", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: save_all_git_settings(False), **bs_d).pack(side=tk.LEFT)
+         tk.Button(foot, text="🚀 Commit & Push сейчас", bg="#1f6f54", fg="white", activebackground="#29916e", command=lambda: (save_all_git_settings(True), self.open_manual_commit_dialog()), **bs_d).pack(side=tk.LEFT, padx=6)
+         tk.Button(foot, text="⬇️ Pull сейчас", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=pull_now, **bs_d).pack(side=tk.LEFT, padx=4)
```

---

## ⚡ Изменения от 2026-12-14 14:37:42
**Коммит:** AI Bridge: update main.py
> Применено изменений: 1. Файлы: main.py
**Файлы (1):** main.py | **Применено:** 1 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
- -------------------------------------------------------------------
- Мое задание: """
- def find_indent_block_end(lines: list[str], start_idx: int) -> int:
+ • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
+ -------------------------------------------------------------------
+ Мое задание: """
+ AI_CHEATSHEET_COMMIT = f"""-------------------------------------------------------------------
+ 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (КОММИТ + КОД — БЕЗ ЛИШНЕГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
+ -------------------------------------------------------------------
+ 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать приветствия, вступления, длинные объяснения и выводы!
+ 2. В самом начале ответа напиши ТОЛЬКО один короткий блок с названием коммита и описанием изменений (1–2 предложения) строго в таком формате:
+ {_BT}text
+ COMMIT_TITLE: Краткое название коммита (до 70 символов)
+ COMMIT_DESC: Краткое описание сделанных изменений в 1–2 предложениях.
+ {_BT}
+ 3. Сразу после блока коммита — ТОЛЬКО блоки кода {_BT}...{_BT} (ноль лишних слов между и после блоков).
+ 4. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок кода в тройные кавычки ({_BT}код{_BT}) и первой
+    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
+ {_BT}csharp
+ FILE: путь/к/файлу.cs
+ {_S_TAG}
+ (точные старые строчки кода из файла)
+ {_D_TAG}
+ (новые строчки кода)
+ {_R_TAG}
+ {_BT}
+ 5. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
+ • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
+   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
+ • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
+   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
+ • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
+ -------------------------------------------------------------------
+ Мое задание: """
+ def find_indent_block_end(lines: list[str], start_idx: int) -> int:
```

---

## ⚡ Изменения от 2026-12-14 14:35:23
**Файлы (1):** main.py | **Применено:** 16 | **Ошибок:** 0

### 📂 `main.py`
```diff
@@ Изменение #1 @@
- import threading
- import subprocess
- import webbrowser
- from http.server import BaseHTTPRequestHandler, HTTPServer
+ import base64
+ import threading
+ import subprocess
+ import webbrowser
+ import urllib.request
+ import urllib.error
+ from http.server import BaseHTTPRequestHandler, HTTPServer
```

```diff
@@ Изменение #2 @@
- // @version      3.3
- // @description  Авто-мост из Google AI Studio в AI Studio Bridge (без ложных кликов по меню!)
+ // @version      3.4
+ // @description  Авто-мост из Google AI Studio в AI Studio Bridge (с поддержкой COMMIT_TITLE/COMMIT_DESC!)
```

```diff
@@ Изменение #3 @@
- } else if (/^(P|H1|H2|H3|H4|DIV|SPAN)$/.test(node.tagName) && node.children.length <= 2) {
-                 const t = (node.innerText || node.textContent || "").trim();
-                 if (/^FILE\s*:/i.test(t) && t.length < 250) chunks.push(t);
-             }
+ } else if (/^(P|H1|H2|H3|H4|DIV|SPAN)$/.test(node.tagName) && node.children.length <= 3) {
+                 const t = (node.innerText || node.textContent || "").trim();
+                 if (/^(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT)\s*:/i.test(t) && t.length < 500) chunks.push(t);
+             }
```

```diff
@@ Изменение #4 @@
- showToast("🟢 Авто-мост AI Bridge v3.3 активен!");
+ showToast("🟢 Авто-мост AI Bridge v3.4 активен!");
```

```diff
@@ Изменение #5 @@
- • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
- -------------------------------------------------------------------
- Мое задание: """
- def find_indent_block_end(lines: list[str], start_idx: int) -> int:
+ • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
+ -------------------------------------------------------------------
+ Мое задание: """
+ AI_CHEATSHEET_COMMIT = f"""-------------------------------------------------------------------
+ 🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (КОММИТ + КОД — БЕЗ ЛИШНЕГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
+ -------------------------------------------------------------------
+ 1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать приветствия, вступления, длинные объяснения и выводы!
+ 2. В самом начале ответа напиши ТОЛЬКО один короткий блок с названием коммита и описанием изменений (1–2 предложения) строго в таком формате:
+ {_BT}text
+ COMMIT_TITLE: Краткое название коммита (до 70 символов)
+ COMMIT_DESC: Краткое описание сделанных изменений в 1–2 предложениях.
+ {_BT}
+ 3. Сразу после блока коммита — ТОЛЬКО блоки кода {_BT}...{_BT} (ноль лишних слов между и после блоков).
+ 4. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок кода в тройные кавычки ({_BT}код{_BT}) и первой
+    строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):
+ {_BT}csharp
+ FILE: путь/к/файлу.cs
+ {_S_TAG}
+ (точные старые строчки кода из файла)
+ {_D_TAG}
+ (новые строчки кода)
+ {_R_TAG}
+ {_BT}
+ 5. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
+ • Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
+   (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
+ • Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
+   оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
+ • Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.
+ -------------------------------------------------------------------
+ Мое задание: """
+ def find_indent_block_end(lines: list[str], start_idx: int) -> int:
```

```diff
@@ Изменение #6 @@
- self.auto_apply_var = tk.BooleanVar(value=True)
-         self.search_var = tk.StringVar()
+ self.auto_apply_var = tk.BooleanVar(value=True)
+         self.auto_git_push_var = tk.BooleanVar(value=False)
+         self.search_var = tk.StringVar()
```

```diff
@@ Изменение #7 @@
- self.selected_context_var = tk.StringVar(value="")
-         self.mig_name_var = tk.StringVar(value="")
-         self._saved_contexts = {}
-         self._setup_styles()
-         self._build_ui()
-         self._load_config()
-         # Автосохранение галочек и выбранного DbContext при любом переключении
-         for var in (self.auto_apply_var, self.search_case_var, self.search_whole_var, self.smart_search_var):
-             var.trace_add("write", lambda *_: self._save_config())
-         self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())
-         self._resize_after_id = None
-         self.bind("<Configure>", self._on_window_configure)
-         self.protocol("WM_DELETE_WINDOW", self._on_close)
-         self._last_seen_clipboard = self.get_clipboard()
-         self._start_browser_bridge_server()
-         self.after(500, self._watch_clipboard)
+ self.selected_context_var = tk.StringVar(value="")
+         self.mig_name_var = tk.StringVar(value="")
+         self._saved_contexts = {}
+         self.github_auth_mode = "browser"
+         self.github_token = ""
+         self.github_user = ""
+         self.github_email = ""
+         self.last_ai_commit_title = ""
+         self.last_ai_commit_desc = ""
+         self._git_lock = threading.Lock()
+         self._setup_styles()
+         self._build_ui()
+         self._load_config()
+         # Автосохранение галочек и выбранного DbContext при любом переключении
+         for var in (
+             self.auto_apply_var,
+             self.auto_git_push_var,
+             self.search_case_var,
+             self.search_whole_var,
+             self.smart_search_var,
+         ):
+             var.trace_add("write", lambda *_: self._save_config())
+         self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())
+         self._resize_after_id = None
+         self.bind("<Configure>", self._on_window_configure)
+         self.protocol("WM_DELETE_WINDOW", self._on_close)
+         self._last_seen_clipboard = self.get_clipboard()
+         self._start_browser_bridge_server()
+         self.after(500, self._watch_clipboard)
+         self.after(700, self._refresh_github_status_async)
```

```diff
@@ Изменение #8 @@
- tk.Button(tb_row1, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row1, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
-         tk.Button(tb_row2, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=(10, 4))
-         tk.Button(tb_row2, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
-         tk.Button(tb_row2, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
+ tk.Button(tb_row1, text="📖 Шпаргалка", bg="#3a3d41", fg="#e0e0e0", activebackground="#4b4e52", command=self.copy_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row1, text="📝 Шпаргалка (Коммит)", bg="#4b3f72", fg="#ffffff", activebackground="#605191", command=self.copy_commit_cheatsheet_only, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row1, text="🌐 Скрипт для браузера", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self.show_and_copy_browser_script, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(tb_row2, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="↩️ Undo", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self.undo_last_apply, **bs).pack(side=tk.LEFT, padx=(10, 4))
+         tk.Button(tb_row2, text="📜 Файл изменений", bg="#8a5a19", fg="white", activebackground="#a86e20", command=self.open_changes_log_here, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="↗️ Открыть лог в Windows", bg="#4e4e52", fg="white", activebackground="#636368", command=self.open_changes_log_external, **bs).pack(side=tk.LEFT, padx=4)
+         tk.Checkbutton(tb_row2, text="🐙 Авто-коммит + Push", variable=self.auto_git_push_var, bg="#252526", fg="#7ee787", selectcolor="#1e1e1e", activebackground="#252526", font=("Segoe UI", 9, "bold"), cursor="hand2").pack(side=tk.LEFT, padx=(12, 4))
+         tk.Button(tb_row2, text="🚀 Commit & Push", bg="#1f6f54", fg="#ffffff", activebackground="#29916e", command=self.open_manual_commit_dialog, **bs).pack(side=tk.LEFT, padx=4)
+         self.github_btn = tk.Button(tb_row2, text="🐙 GitHub", bg="#3a3d41", fg="#ffffff", activebackground="#4b4e52", command=self.open_github_settings_dialog, **bs)
+         self.github_btn.pack(side=tk.LEFT, padx=4)
+         tk.Button(tb_row2, text="🔄 Обновить", bg="#333337", fg="#cccccc", activebackground="#44444a", command=self.reload_project, **bs).pack(side=tk.RIGHT, padx=4)
```

```diff
@@ Изменение #9 @@
- tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=8, pady=4)
+ tk.Button(ed_top, text="Шпаргалка", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=(2, 8), pady=4)
+         tk.Button(ed_top, text="Шпаргалка (Коммит)", bg="#4b3f72", fg="#ffffff", relief=tk.FLAT, font=("Segoe UI", 8), padx=8, pady=3, command=self.show_commit_cheatsheet_in_editor, cursor="hand2").pack(side=tk.RIGHT, padx=2, pady=4)
```

```diff
@@ Изменение #10 @@
- self.auto_apply_var.set(d.get("auto_apply", True))
-                     self.search_case_var.set(d.get("search_case", False))
-                     self.search_whole_var.set(d.get("search_whole", False))
-                     self.smart_search_var.set(d.get("smart_search", True))
-                     self._saved_contexts = d.get("selected_contexts", {})
+ self.auto_apply_var.set(d.get("auto_apply", True))
+                     self.auto_git_push_var.set(d.get("auto_git_push", False))
+                     self.search_case_var.set(d.get("search_case", False))
+                     self.search_whole_var.set(d.get("search_whole", False))
+                     self.smart_search_var.set(d.get("smart_search", True))
+                     self._saved_contexts = d.get("selected_contexts", {})
+                     self.github_auth_mode = d.get("github_auth_mode", "browser")
+                     self.github_token = d.get("github_token", "")
+                     self.github_user = d.get("github_user", "")
+                     self.github_email = d.get("github_email", "")
```

```diff
@@ Изменение #11 @@
- "auto_apply": self.auto_apply_var.get(),
-                 "search_case": self.search_case_var.get(),
-                 "search_whole": self.search_whole_var.get(),
-                 "smart_search": self.smart_search_var.get(),
-                 "selected_contexts": self._saved_contexts,
+ "auto_apply": self.auto_apply_var.get(),
+                 "auto_git_push": self.auto_git_push_var.get(),
+                 "search_case": self.search_case_var.get(),
+                 "search_whole": self.search_whole_var.get(),
+                 "smart_search": self.smart_search_var.get(),
+                 "selected_contexts": self._saved_contexts,
+                 "github_auth_mode": self.github_auth_mode,
+                 "github_token": self.github_token,
+                 "github_user": self.github_user,
+                 "github_email": self.github_email,
```

```diff
@@ Изменение #12 @@
- def copy_selected_file_with_cheatsheet(self):
-         sel = self.tree.selection()
-         if not sel:
-             return
-         vals = self.tree.item(sel[0], "values")
-         if vals:
-             code = self.files_cache.get(vals[0], "")
-             self.set_clipboard(f"Вот актуальный код файла:\n\nFILE: {vals[0]}\n```\n{code}\n```\n\n{AI_CHEATSHEET}")
-             self.status_var.set(f"📋 Файл [{vals[0]}] + Шпаргалка скопированы!")
-     def show_cheatsheet_in_editor(self):
-         self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, AI_CHEATSHEET)
-     def copy_cheatsheet_only(self):
-         self.set_clipboard(AI_CHEATSHEET)
-         self.status_var.set("📖 Шпаргалка скопирована в буфер!")
+ def _get_active_cheatsheet(self) -> str:
+         return AI_CHEATSHEET_COMMIT if self.auto_git_push_var.get() else AI_CHEATSHEET
+     def copy_selected_file_with_cheatsheet(self):
+         sel = self.tree.selection()
+         if not sel:
+             return
+         vals = self.tree.item(sel[0], "values")
+         if vals:
+             code = self.files_cache.get(vals[0], "")
+             sheet = self._get_active_cheatsheet()
+             self.set_clipboard(f"Вот актуальный код файла:\n\nFILE: {vals[0]}\n```\n{code}\n```\n\n{sheet}")
+             mode_lbl = "Шпаргалка (Коммит)" if self.auto_git_push_var.get() else "Шпаргалка"
+             self.status_var.set(f"📋 Файл [{vals[0]}] + {mode_lbl} скопированы!")
+     def show_cheatsheet_in_editor(self):
+         self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов (только код)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, AI_CHEATSHEET)
+     def copy_cheatsheet_only(self):
+         self.set_clipboard(AI_CHEATSHEET)
+         self.status_var.set("📖 Шпаргалка (только код) скопирована в буфер!")
+     def show_commit_cheatsheet_in_editor(self):
+         self.view_mode_lbl.config(text="📝 Шпаргалка для ИИ (Название коммита + 1–2 предложения + код)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, AI_CHEATSHEET_COMMIT)
+     def copy_commit_cheatsheet_only(self):
+         self.show_commit_cheatsheet_in_editor()
+         self.set_clipboard(AI_CHEATSHEET_COMMIT)
+         self.status_var.set("📝 Шпаргалка с коммитом (COMMIT_TITLE + COMMIT_DESC) скопирована в буфер!")
```

```diff
@@ Изменение #13 @@
- def copy_project_with_prompt(self):
-         if not self.files_cache:
-             return
-         skeletons = [self._extract_file_skeleton(rp, cd) for rp, cd in self.files_cache.items()]
-         project_map = (
-                 "Вот полная архитектурная структура проекта (все файлы, классы, поля, свойства и сигнатуры методов).\n"
-                 "Используй эти точные названия классов, свойств, полей и путей к файлам:\n\n"
-                 + "\n\n".join(skeletons)
-                 + "\n\n"
-                 + AI_CHEATSHEET
-         )
-         self.set_clipboard(project_map)
-         self.view_mode_lbl.config(text="🗺️ Архитектурная карта проекта (скопирована в буфер обмена!)")
-         self.editor.delete("1.0", tk.END)
-         self.editor.insert(tk.END, project_map)
-         self.status_var.set(
-             f"📋 Скопирована структура проекта ({len(self.files_cache)} файлов: классы, поля, свойства, методы) + Шпаргалка!")
+ def copy_project_with_prompt(self):
+         if not self.files_cache:
+             return
+         skeletons = [self._extract_file_skeleton(rp, cd) for rp, cd in self.files_cache.items()]
+         sheet = self._get_active_cheatsheet()
+         project_map = (
+                 "Вот полная архитектурная структура проекта (все файлы, классы, поля, свойства и сигнатуры методов).\n"
+                 "Используй эти точные названия классов, свойств, полей и путей к файлам:\n\n"
+                 + "\n\n".join(skeletons)
+                 + "\n\n"
+                 + sheet
+         )
+         self.set_clipboard(project_map)
+         self.view_mode_lbl.config(text="🗺️ Архитектурная карта проекта (скопирована в буфер обмена!)")
+         self.editor.delete("1.0", tk.END)
+         self.editor.insert(tk.END, project_map)
+         mode_lbl = "Шпаргалка (Коммит)" if self.auto_git_push_var.get() else "Шпаргалка"
+         self.status_var.set(
+             f"📋 Скопирована структура проекта ({len(self.files_cache)} файлов: классы, поля, свойства, методы) + {mode_lbl}!")
```

```diff
@@ Изменение #14 @@
- bundle = (
-             f"Вот запрошенные файлы ({len(collected)} шт.):\n\n"
-             + "\n\n".join(parts)
-             + "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
-         )
+ if self.auto_git_push_var.get():
+             reply_rule = (
+                 "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
+                 "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
+             )
+         else:
+             reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."
+         bundle = (
+             f"Вот запрошенные файлы ({len(collected)} шт.):\n\n"
+             + "\n\n".join(parts)
+             + reply_rule
+         )
```

```diff
@@ Изменение #15 @@
- # ================= ОТДЕЛЬНЫЙ ФАЙЛ ИСТОРИИ ИЗМЕНЕНИЙ (AI_CHANGES_LOG.md) =================
-     def _append_to_changes_file(self, applied: int, failed: int):
-         if not self.active_project or not self.file_diffs:
-             return
-         log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
-         now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
-         entry = [f"## ⚡ Изменения от {now}", f"**Файлы ({len(self.modified_files)}):** {', '.join(sorted(self.modified_files))} | **Применено:** {applied} | **Ошибок:** {failed}\n"]
+ # ================= GIT И GITHUB: ВХОД (БРАУЗЕР / КЛЮЧ), АВТО-КОММИТ И PUSH =================
+     def _sanitize_git_output(self, text: str) -> str:
+         out = text or ""
+         tok = self.github_token.strip()
+         if tok:
+             out = out.replace(tok, "***")
+         return out
+     def _run_git(
+         self,
+         args: list[str],
+         cwd: str | None = None,
+         use_auth: bool = False,
+         interactive: bool = False,
+         timeout: int = 60,
+     ) -> tuple[int, str]:
+         work_dir = cwd or self.active_project or os.path.abspath(".")
+         cmd = ["git"]
+         env = os.environ.copy()
+         env["LC_ALL"] = "C"
+         flags = 0 if interactive else getattr(subprocess, "CREATE_NO_WINDOW", 0)
+         if use_auth:
+             tok = self.github_token.strip()
+             if self.github_auth_mode == "token" and tok:
+                 auth_b64 = base64.b64encode(f"x-access-token:{tok}".encode("utf-8")).decode("ascii")
+                 cmd += [
+                     "-c", "credential.helper=",
+                     "-c", f"http.https://github.com/.extraheader=AUTHORIZATION: basic {auth_b64}",
+                 ]
+                 env["GIT_TERMINAL_PROMPT"] = "0"
+                 env["GCM_INTERACTIVE"] = "never"
+             else:
+                 env["GCM_INTERACTIVE"] = "auto"
+                 env["GCM_GUI_PROMPT"] = "true"
+         elif interactive:
+             env["GCM_INTERACTIVE"] = "always"
+             env["GCM_GUI_PROMPT"] = "true"
+         else:
+             env["GIT_TERMINAL_PROMPT"] = "0"
+             env["GCM_INTERACTIVE"] = "never"
+         cmd += args
+         try:
+             proc = subprocess.run(
+                 cmd,
+                 cwd=work_dir,
+                 stdout=subprocess.PIPE,
+                 stderr=subprocess.STDOUT,
+                 stdin=subprocess.DEVNULL,
+                 text=True,
+                 encoding="utf-8",
+                 errors="replace",
+                 creationflags=flags,
+                 env=env,
+                 timeout=timeout,
+             )
+             return proc.returncode, self._sanitize_git_output(proc.stdout or "")
+         except FileNotFoundError:
+             return -1, "Git не найден! Установите Git for Windows (https://git-scm.com)."
+         except subprocess.TimeoutExpired:
+             return -2, f"Таймаут выполнения команды: git {' '.join(args[:3])}"
+         except Exception as ex:
+             return -3, str(ex)
+     def _detect_browser_github_accounts(self) -> list[str]:
+         accounts = []
+         rc, out = self._run_git(["credential-manager", "github", "list"], timeout=10)
+         if rc == 0:
+             for ln in out.splitlines():
+                 s = ln.strip()
+                 if s and not s.lower().startswith(("no ", "warning", "error", "usage")):
+                     accounts.append(s)
+         if accounts:
+             return accounts
+         flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
+         try:
+             proc = subprocess.run(
+                 ["gh", "api", "user", "--jq", ".login"],
+                 stdout=subprocess.PIPE,
+                 stderr=subprocess.DEVNULL,
+                 stdin=subprocess.DEVNULL,
+                 text=True,
+                 encoding="utf-8",
+                 errors="replace",
+                 creationflags=flags,
+                 timeout=10,
+             )
+             if proc.returncode == 0 and proc.stdout.strip():
+                 accounts.append(proc.stdout.strip())
+         except Exception:
+             pass
+         return accounts
+     def _verify_github_token(self, token: str) -> tuple[bool, dict | str]:
+         tok = token.strip()
+         if not tok:
+             return False, "Токен пустой."
+         req = urllib.request.Request(
+             "https://api.github.com/user",
+             headers={
+                 "Authorization": f"Bearer {tok}",
+                 "Accept": "application/vnd.github+json",
+                 "User-Agent": "AI-Studio-Bridge",
+             },
+         )
+         try:
+             with urllib.request.urlopen(req, timeout=12) as resp:
+                 data = json.loads(resp.read().decode("utf-8", errors="replace"))
+             login = data.get("login", "")
+             name = data.get("name") or login
+             email = data.get("email") or ""
+             uid = data.get("id", "")
+             if not email and login:
+                 try:
+                     req_e = urllib.request.Request(
+                         "https://api.github.com/user/emails",
+                         headers={
+                             "Authorization": f"Bearer {tok}",
+                             "Accept": "application/vnd.github+json",
+                             "User-Agent": "AI-Studio-Bridge",
+                         },
+                     )
+                     with urllib.request.urlopen(req_e, timeout=8) as resp_e:
+                         emails = json.loads(resp_e.read().decode("utf-8", errors="replace"))
+                         prim = next((e["email"] for e in emails if e.get("primary") and e.get("email")), "")
+                         email = prim or (emails[0].get("email", "") if emails else "")
+                 except Exception:
+                     pass
+             if not email and login:
+                 email = f"{uid}+{login}@users.noreply.github.com" if uid else f"{login}@users.noreply.github.com"
+             return True, {"login": login, "name": name, "email": email}
+         except urllib.error.HTTPError as e:
+             if e.code == 401:
+                 return False, "Неверный или истёкший токен (401 Unauthorized)."
+             return False, f"Ошибка GitHub API: HTTP {e.code}"
+         except Exception as ex:
+             return False, f"Не удалось подключиться к GitHub: {ex}"
+     def _create_github_repo_api(self, token: str, repo_name: str, private: bool = True) -> tuple[bool, str]:
+         payload = json.dumps({"name": repo_name, "private": private}).encode("utf-8")
+         req = urllib.request.Request(
+             "https://api.github.com/user/repos",
+             data=payload,
+             method="POST",
+             headers={
+                 "Authorization": f"Bearer {token.strip()}",
+                 "Accept": "application/vnd.github+json",
+                 "Content-Type": "application/json",
+                 "User-Agent": "AI-Studio-Bridge",
+             },
+         )
+         try:
+             with urllib.request.urlopen(req, timeout=15) as resp:
+                 data = json.loads(resp.read().decode("utf-8", errors="replace"))
+             return True, data.get("clone_url", "")
+         except urllib.error.HTTPError as e:
+             try:
+                 err_body = json.loads(e.read().decode("utf-8", errors="replace"))
+                 msg = err_body.get("message", f"HTTP {e.code}")
+                 errs = err_body.get("errors") or []
+                 if errs and isinstance(errs, list) and isinstance(errs[0], dict) and errs[0].get("message"):
+                     msg += f" ({errs[0]['message']})"
+             except Exception:
+                 msg = f"HTTP {e.code}"
+             return False, msg
+         except Exception as ex:
+             return False, str(ex)
+     def _get_git_repo_info(self, cwd: str | None = None) -> dict:
+         info = {
+             "is_repo": False,
+             "branch": "main",
+             "remote_url": "",
+             "user_name": "",
+             "user_email": "",
+             "dirty_files": [],
+         }
+         work_dir = cwd or self.active_project
+         if not work_dir or not os.path.isdir(work_dir):
+             return info
+         rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=work_dir, timeout=10)
+         if rc == 0 and out.strip().lower() == "true":
+             info["is_repo"] = True
+             rc_b, out_b = self._run_git(["branch", "--show-current"], cwd=work_dir, timeout=10)
+             if rc_b == 0 and out_b.strip():
+                 info["branch"] = out_b.strip()
+             rc_r, out_r = self._run_git(["remote", "get-url", "origin"], cwd=work_dir, timeout=10)
+             if rc_r == 0 and out_r.strip():
+                 info["remote_url"] = out_r.strip()
+             rc_s, out_s = self._run_git(["status", "--porcelain"], cwd=work_dir, timeout=10)
+             if rc_s == 0:
+                 info["dirty_files"] = [ln for ln in out_s.splitlines() if ln.strip()]
+         rc_n, out_n = self._run_git(["config", "user.name"], cwd=work_dir, timeout=8)
+         if rc_n == 0 and out_n.strip():
+             info["user_name"] = out_n.strip()
+         rc_e, out_e = self._run_git(["config", "user.email"], cwd=work_dir, timeout=8)
+         if rc_e == 0 and out_e.strip():
+             info["user_email"] = out_e.strip()
+         return info
+     def _update_github_button_ui(self, label: str, connected: bool):
+         if hasattr(self, "github_btn") and self.github_btn.winfo_exists():
+             self.github_btn.config(
+                 text=label,
+                 bg="#1d5c46" if connected else "#3a3d41",
+                 activebackground="#26785c" if connected else "#4b4e52",
+             )
+     def _refresh_github_status_async(self):
+         def worker():
+             connected = False
+             user_lbl = ""
+             if self.github_auth_mode == "token" and self.github_token.strip():
+                 if self.github_user:
+                     connected = True
+                     user_lbl = self.github_user
+                 else:
+                     ok, res = self._verify_github_token(self.github_token)
+                     if ok and isinstance(res, dict):
+                         self.github_user = res.get("login", "")
+                         if not self.github_email:
+                             self.github_email = res.get("email", "")
+                         connected = True
+                         user_lbl = self.github_user
+                         self.after(0, self._save_config)
+             else:
+                 accs = self._detect_browser_github_accounts()
+                 if accs:
+                     connected = True
+                     user_lbl = accs[0]
+                     if self.github_user != user_lbl:
+                         self.github_user = user_lbl
+                         self.after(0, self._save_config)
+             btn_text = f"🐙 GitHub (@{user_lbl})" if (connected and user_lbl) else "🐙 GitHub (Войти)"
+             self.after(0, lambda t=btn_text, c=connected: self._update_github_button_ui(t, c))
+         threading.Thread(target=worker, daemon=True).start()
+     def _extract_commit_message(self, raw_text: str, modified_files: set[str], applied: int) -> tuple[str, str, bool]:
+         title, desc = "", ""
+         m_title = re.search(
+             r'^\s*(?:[*#>-]+\s*)?(?:COMMIT_TITLE|COMMIT|ЗАГОЛОВОК\s*КОММИТА)\s*:\s*(.+)$',
+             raw_text,
+             re.IGNORECASE | re.MULTILINE,
+         )
+         if m_title:
+             cand_t = re.sub(r'[`*]+', '', m_title.group(1)).strip()
+             low_t = cand_t.casefold()
+             if cand_t and "краткое название коммита" not in low_t and "(до 70 символов)" not in low_t:
+                 title = cand_t[:120]
+         m_desc = re.search(
+             r'^\s*(?:[*#>-]+\s*)?(?:COMMIT_DESC|DESCRIPTION|ОПИСАНИЕ\s*КОММИТА)\s*:\s*(.+?)(?=\n\s*\n|\n\s*```|\n\s*FILE\s*:|\n\s*<{5,12}\s*SEARCH|\Z)',
+             raw_text,
+             re.IGNORECASE | re.MULTILINE | re.DOTALL,
+         )
+         if m_desc:
+             cand_d = " ".join(
+                 re.sub(r'[`*]+', '', ln).strip()
+                 for ln in m_desc.group(1).splitlines()
+                 if ln.strip() and not ln.strip().startswith("```")
+             ).strip()
+             low_d = cand_d.casefold()
+             if cand_d and "краткое описание сделанных изменений" not in low_d:
+                 desc = cand_d[:500]
+         if title:
+             return title, desc, True
+         if modified_files:
+             short_names = [os.path.basename(f) for f in sorted(modified_files)]
+             head_names = ", ".join(short_names[:3])
+             extra = f" (+{len(short_names) - 3})" if len(short_names) > 3 else ""
+             fallback_title = f"AI Bridge: update {head_names}{extra}"
+             fallback_desc = f"Применено изменений: {applied}. Файлы: {', '.join(sorted(modified_files))}"
+             return fallback_title, fallback_desc, False
+         return f"AI Bridge: update ({datetime.now().strftime('%H:%M:%S')})", "", False
+     def _git_commit_and_push_async(self, title: str, desc: str = "", is_auto: bool = False):
+         cwd = self.active_project
+         if not cwd or not os.path.isdir(cwd):
+             return
+         clean_title = (title or "").strip() or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
+         clean_desc = (desc or "").strip()
+         prefix = "🐙 [АВТО-PUSH]" if is_auto else "🚀 [GIT PUSH]"
+         self.log_write(f"\n{prefix} Коммит: {clean_title}\n", "log_head")
+         if clean_desc:
+             self.log_write(f"   Описание: {clean_desc}\n", "log_reason")
+         self.status_var.set(f"⏳ {prefix} Выполняю git commit & push...")
+         def worker():
+             with self._git_lock:
+                 rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=15)
+                 if rc != 0 or out.strip().lower() != "true":
+                     self.after(0, lambda: (
+                         self.log_write(
+                             "⚠️ [Git] Папка проекта не является Git-репозиторием! Нажмите «🐙 GitHub» для инициализации и привязки.\n",
+                             "log_err",
+                         ),
+                         self.status_var.set("⚠️ [Git] Нет Git-репозитория — откройте «🐙 GitHub» для настройки."),
+                     ))
+                     return
+                 rc_add, out_add = self._run_git(["add", "-A"], cwd=cwd, timeout=30)
+                 if rc_add != 0:
+                     self.after(0, lambda o=out_add: (
+                         self.log_write(f"❌ [Git] Ошибка git add: {o.strip()}\n", "log_err"),
+                         self.status_var.set("🔴 [Git] Ошибка git add (подробности в логе)."),
+                     ))
+                     return
+                 rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=15)
+                 has_changes = bool(rc_st == 0 and out_st.strip())
+                 if has_changes:
+                     commit_args = []
+                     rc_un, out_un = self._run_git(["config", "user.name"], cwd=cwd, timeout=8)
+                     rc_ue, out_ue = self._run_git(["config", "user.email"], cwd=cwd, timeout=8)
+                     if rc_un != 0 or not out_un.strip():
+                         commit_args += ["-c", f"user.name={self.github_user or 'AI Studio Bridge'}"]
+                     if rc_ue != 0 or not out_ue.strip():
+                         fallback_mail = self.github_email or (
+                             f"{self.github_user}@users.noreply.github.com" if self.github_user else "ai-bridge@users.noreply.github.com"
+                         )
+                         commit_args += ["-c", f"user.email={fallback_mail}"]
+                     commit_args += ["commit", "-m", clean_title]
+                     if clean_desc:
+                         commit_args += ["-m", clean_desc]
+                     rc_cm, out_cm = self._run_git(commit_args, cwd=cwd, timeout=30)
+                     if rc_cm != 0:
+                         self.after(0, lambda o=out_cm: (
+                             self.log_write(f"❌ [Git] Ошибка коммита:\n{o.strip()}\n", "log_err"),
+                             self.status_var.set("🔴 [Git] Ошибка создания коммита (см. лог)."),
+                         ))
+                         return
+                     first_ln = next((l.strip() for l in out_cm.splitlines() if l.strip()), "Коммит создан")
+                     self.after(0, lambda m=first_ln: self.log_write(f"✅ [Git] {m}\n", "log_ok"))
+                 else:
+                     self.after(0, lambda: self.log_write("ℹ️ [Git] Новых локальных изменений нет — проверяю отправку на GitHub...\n", "log_info"))
+                 rc_rem, out_rem = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=10)
+                 if rc_rem != 0 or not out_rem.strip():
+                     self.after(0, lambda: (
+                         self.log_write("⚠️ [GitHub] Коммит сохранён локально, но remote 'origin' не задан. Откройте «🐙 GitHub» и укажите URL репозитория.\n", "log_reason"),
+                         self.status_var.set("⚠️ [Git] Коммит создан локально (укажите URL GitHub в «🐙 GitHub»)."),
+                     ))
+                     return
+                 rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
+                 branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
+                 rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
+                 if rc_p == 0:
+                     self.after(0, lambda br=branch, t=clean_title: (
+                         self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok"),
+                         self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}"),
+                     ))
+                 else:
+                     low_err = out_p.lower()
+                     hint = ""
+                     if any(k in low_err for k in ("authentication failed", "could not read username", "permission", "403", "401", "logon failed")):
+                         hint = "💡 Нажмите «🐙 GitHub» и войдите через браузер (Email/Google) или по токену (PAT).\n"
+                     elif "rejected" in low_err or "non-fast-forward" in low_err or "fetch first" in low_err:
+                         hint = "💡 На GitHub есть более новые коммиты — откройте «🐙 GitHub» и нажмите «⬇️ Pull (Rebase)».\n"
+                     self.after(0, lambda o=out_p, h=hint: (
+                         self.log_write(f"❌ [GitHub] Ошибка push:\n{o.strip()}\n{h}", "log_err"),
+                         self.status_var.set("🔴 [GitHub] Ошибка Push! Подробности в логе."),
+                     ))
+         threading.Thread(target=worker, daemon=True).start()
+     def open_manual_commit_dialog(self):
+         if not self.active_project or not os.path.isdir(self.active_project):
+             return
+         info = self._get_git_repo_info(self.active_project)
+         if not info["is_repo"]:
+             if messagebox.askyesno("Git не настроен", "Эта папка ещё не является Git-репозиторием.\nОткрыть настройки GitHub / Git для подключения?"):
+                 self.open_github_settings_dialog()
+             return
+         win = tk.Toplevel(self)
+         win.title("🚀 Commit & Push на GitHub")
+         win.geometry("620x430")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
+         head_txt = f"📁 {os.path.basename(self.active_project)}  |  🌿 Ветка: {info['branch']}  |  Изменено файлов: {len(info['dirty_files'])}"
+         tk.Label(win, text=head_txt, bg="#252526", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=12, pady=8).pack(fill=tk.X)
+         body = tk.Frame(win, bg="#1e1e1e", padx=14, pady=10)
+         body.pack(fill=tk.BOTH, expand=True)
+         tk.Label(body, text="Название коммита (COMMIT_TITLE):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         title_var = tk.StringVar(value=self.last_ai_commit_title or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})")
+         title_ent = tk.Entry(body, textvariable=title_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
+         title_ent.pack(fill=tk.X, ipady=5, pady=(4, 10))
+         title_ent.select_range(0, tk.END)
+         title_ent.focus_set()
+         tk.Label(body, text="Описание коммита (1–2 предложения, опционально):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
+         desc_txt = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
+         desc_txt.pack(fill=tk.X, pady=(4, 10))
+         if self.last_ai_commit_desc:
+             desc_txt.insert("1.0", self.last_ai_commit_desc)
+         tk.Label(body, text="Изменённые файлы (git status):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
+         st_box = tk.Text(body, height=6, bg="#181818", fg="#cccccc", relief=tk.FLAT, font=("Consolas", 8), padx=6, pady=4)
+         st_box.pack(fill=tk.BOTH, expand=True, pady=(4, 10))
+         if info["dirty_files"]:
+             st_box.insert("1.0", "\n".join(info["dirty_files"]))
+         else:
+             st_box.insert("1.0", "Нет новых локальных изменений (если есть неотправленные коммиты, они будут отправлены через Push).")
+         st_box.config(state=tk.DISABLED)
+         btn_row = tk.Frame(body, bg="#1e1e1e")
+         btn_row.pack(fill=tk.X)
+         def do_push(event=None):
+             t = title_var.get().strip()
+             d = desc_txt.get("1.0", tk.END).strip()
+             if not t:
+                 messagebox.showwarning("Пустой заголовок", "Введите название коммита!", parent=win)
+                 return
+             self.last_ai_commit_title = t
+             self.last_ai_commit_desc = d
+             win.destroy()
+             self._git_commit_and_push_async(t, d, is_auto=False)
+         bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}
+         tk.Button(btn_row, text="🚀 Commit & Push", bg="#1f6f54", fg="white", activebackground="#29916e", command=do_push, **bs_d).pack(side=tk.LEFT)
+         tk.Button(btn_row, text="🐙 Настройки GitHub", bg="#3a3d41", fg="white", activebackground="#4b4e52", command=lambda: (win.destroy(), self.open_github_settings_dialog()), **bs_d).pack(side=tk.LEFT, padx=8)
+         tk.Button(btn_row, text="Отмена", bg="#333337", fg="#cccccc", activebackground="#44444a", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
+         title_ent.bind("<Return>", do_push)
+     def open_github_settings_dialog(self):
+         win = tk.Toplevel(self)
+         win.title("🐙 GitHub & Git — Вход и авто-пуш")
+         win.geometry("700x660")
+         win.configure(bg="#1e1e1e")
+         win.transient(self)
+         win.grab_set()
+         repo_info = self._get_git_repo_info(self.active_project)
+         proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else "Проект"
+         tk.Label(
+             win,
+             text=f"🐙 Подключение GitHub и Git — {proj_name}",
+             bg="#252526",
+             fg="#ffffff",
+             font=("Segoe UI", 10, "bold"),
+             anchor="w",
+             padx=14,
+             pady=10,
+         ).pack(fill=tk.X)
+         wrap = tk.Frame(win, bg="#1e1e1e", padx=16, pady=12)
+         wrap.pack(fill=tk.BOTH, expand=True)
+         # --- БЛОК 1: АВТОРИЗАЦИЯ НА GITHUB ---
+         auth_box = tk.LabelFrame(
+             wrap,
+             text=" 1. Вход в аккаунт GitHub ",
+             bg="#252526",
+             fg="#4ec9b0",
+             font=("Segoe UI", 9, "bold"),
+             padx=12,
+             pady=10,
+             bd=1,
+             relief=tk.GROOVE,
+         )
+         auth_box.pack(fill=tk.X, pady=(0, 12))
+         auth_status_var = tk.StringVar(value="⏳ Проверяю статус подключения к GitHub...")
+         auth_status_lbl = tk.Label(auth_box, textvariable=auth_status_var, bg="#252526", fg="#dcdcaa", font=("Segoe UI", 9, "bold"), anchor="w")
+         auth_status_lbl.pack(fill=tk.X, pady=(0, 8))
+         mode_var = tk.StringVar(value=self.github_auth_mode or "browser")
+         mode_row = tk.Frame(auth_box, bg="#252526")
+         mode_row.pack(fill=tk.X, pady=(0, 8))
+         rb_st = {"bg": "#252526", "fg": "#e0e0e0", "selectcolor": "#0e639c", "activebackground": "#252526", "activeforeground": "#ffffff", "font": ("Segoe UI", 9), "cursor": "hand2"}
+         tk.Radiobutton(mode_row, text="🌐 Вход через браузер (Email / Google / GitHub — GCM)", variable=mode_var, value="browser", **rb_st).pack(anchor="w")
+         tk.Radiobutton(mode_row, text="🔑 Вход по ключу доступа (Personal Access Token)", variable=mode_var, value="token", **rb_st).pack(anchor="w", pady=(2, 0))
+         bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
+         browser_row = tk.Frame(auth_box, bg="#252526")
+         browser_row.pack(fill=tk.X, pady=(4, 8))
+         token_var = tk.StringVar(value=self.github_token)
+         uname_var = tk.StringVar(value=repo_info["user_name"] or self.github_user)
+         uemail_var = tk.StringVar(value=repo_info["user_email"] or self.github_email)
+         def refresh_auth_status():
+             auth_status_var.set("⏳ Проверяю подключение к GitHub...")
+             auth_status_lbl.config(fg="#dcdcaa")
+             def worker():
+                 if mode_var.get() == "token":
+                     tok = token_var.get().strip()
+                     if not tok:
+                         msg, col = "⚪ Режим ключа: вставьте Personal Access Token ниже.", "#bbbbbb"
+                         ok_c, login = False, ""
+                     else:
+                         ok_c, res = self._verify_github_token(tok)
+                         if ok_c and isinstance(res, dict):
+                             login = res.get("login", "")
+                             em = res.get("email", "")
+                             msg = f"🟢 Вход выполнен по ключу: @{login}" + (f" ({em})" if em else "")
+                             col = "#7ee787"
+                         else:
+                             login = ""
+                             msg, col = f"🔴 {res}", "#f48771"
+                 else:
+                     accs = self._detect_browser_github_accounts()
+                     if accs:
+                         ok_c, login = True, accs[0]
+                         msg, col = f"🟢 Вход через браузер (Git Credential Manager): @{login}", "#7ee787"
+                     else:
+                         ok_c, login = False, ""
+                         msg, col = "⚪ Вход через браузер ещё не выполнен — нажмите «🌐 Войти через браузер».", "#bbbbbb"
+                 def done():
+                     if not win.winfo_exists():
+                         return
+                     auth_status_var.set(msg)
+                     auth_status_lbl.config(fg=col)
+                     if ok_c and login:
+                         self.github_user = login
+                         if not uname_var.get().strip():
+                             uname_var.set(login)
+                         self._update_github_button_ui(f"🐙 GitHub (@{login})", True)
+                     else:
+                         self._update_github_button_ui("🐙 GitHub (Войти)", False)
+                 self.after(0, done)
+             threading.Thread(target=worker, daemon=True).start()
+         def login_via_browser():
+             mode_var.set("browser")
+             self.github_auth_mode = "browser"
+             self._save_config()
+             auth_status_var.set("🌐 Открываю окно входа GitHub (войдите через Email / Google / GitHub)...")
+             auth_status_lbl.config(fg="#9cdcfe")
+             def worker():
+                 rc_v, _ = self._run_git(["credential-manager", "--version"], timeout=10)
+                 if rc_v == 0:
+                     self._run_git(["config", "--global", "credential.helper", "manager"], timeout=10)
+                     rc_l, out_l = self._run_git(["credential-manager", "github", "login"], interactive=True, timeout=180)
+                     accs = self._detect_browser_github_accounts()
+                     if accs:
+                         self.github_user = accs[0]
+                         self.github_auth_mode = "browser"
+                         self.after(0, self._save_config)
+                         self.after(0, lambda: (
+                             win.winfo_exists() and auth_status_var.set(f"🟢 Успешный вход через браузер: @{accs[0]}"),
+                             win.winfo_exists() and auth_status_lbl.config(fg="#7ee787"),
+                             win.winfo_exists() and (not uname_var.get().strip()) and uname_var.set(accs[0]),
+                             self._update_github_button_ui(f"🐙 GitHub (@{accs[0]})", True),
+                             self.log_write(f"🟢 [GitHub] Успешный вход через браузер: @{accs[0]}\n", "log_ok"),
+                         ))
+                         return
+                     self.after(0, lambda o=out_l, r=rc_l: (
+                         win.winfo_exists() and auth_status_var.set(
+                             f"⚠️ Вход не завершён (код {r}). Попробуйте снова или используйте ключ доступа."
+                         ),
+                         win.winfo_exists() and auth_status_lbl.config(fg="#f48771"),
+                         self.log_write(f"⚠️ [GitHub] Browser login ({r}): {o.strip()}\n", "log_reason"),
+                     ))
+                     return
+                 # Запасной вариант: GitHub CLI (gh), если установлен
+                 try:
+                     proc = subprocess.run(["gh", "auth", "login", "--web", "-h", "github.com"], timeout=180)
+                     if proc.returncode == 0:
+                         subprocess.run(["gh", "auth", "setup-git"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
+                         self.after(0, refresh_auth_status)
+                         return
+                 except FileNotFoundError:
+                     pass
+                 except Exception:
+                     pass
+                 # Если ни GCM, ни gh не найдены — открываем страницу создания токена в браузере
+                 webbrowser.open("https://github.com/settings/tokens/new?scopes=repo&description=AI+Studio+Bridge")
+                 self.after(0, lambda: (
+                     win.winfo_exists() and mode_var.set("token"),
+                     win.winfo_exists() and auth_status_var.set("ℹ️ Git Credential Manager не найден — открыл браузер для создания токена (вставьте его ниже)."),
+                     win.winfo_exists() and auth_status_lbl.config(fg="#dcdcaa"),
+                 ))
+             threading.Thread(target=worker, daemon=True).start()
+         def verify_and_save_token():
+             tok = token_var.get().strip()
+             if not tok:
+                 messagebox.showwarning("Нет ключа", "Вставьте Personal Access Token (ghp_... или github_pat_...).", parent=win)
+                 return
+             mode_var.set("token")
+             auth_status_var.set("⏳ Проверяю токен через GitHub API...")
+             auth_status_lbl.config(fg="#9cdcfe")
+             def worker():
+                 ok, res = self._verify_github_token(tok)
+                 def done():
+                     if ok and isinstance(res, dict):
+                         self.github_auth_mode = "token"
+                         self.github_token = tok
+                         self.github_user = res.get("login", "")
+                         if res.get("email"):
+                             self.github_email = res["email"]
+                         self._save_config()
+                         if win.winfo_exists():
+                             if not uname_var.get().strip():
+                                 uname_var.set(res.get("name") or res.get("login", ""))
+                             if not uemail_var.get().strip() and res.get("email"):
+                                 uemail_var.set(res["email"])
+                             auth_status_var.set(f"🟢 Вход выполнен по ключу: @{self.github_user} ({self.github_email})")
+                             auth_status_lbl.config(fg="#7ee787")
+                         self._update_github_button_ui(f"🐙 GitHub (@{self.github_user})", True)
+                         self.log_write(f"🟢 [GitHub] Токен подтверждён: @{self.github_user}\n", "log_ok")
+                     else:
+                         if win.winfo_exists():
+                             auth_status_var.set(f"🔴 {res}")
+                             auth_status_lbl.config(fg="#f48771")
+                 self.after(0, done)
+             threading.Thread(target=worker, daemon=True).start()
+         def logout_github():
+             old_user = self.github_user
+             self.github_token = ""
+             self.github_user = ""
+             token_var.set("")
+             self._save_config()
+             if old_user:
+                 threading.Thread(
+                     target=lambda: self._run_git(["credential-manager", "github", "logout", old_user], timeout=15),
+                     daemon=True,
+                 ).start()
+             auth_status_var.set("⚪ Вы вышли из аккаунта GitHub.")
+             auth_status_lbl.config(fg="#bbbbbb")
+             self._update_github_button_ui("🐙 GitHub (Войти)", False)
+         tk.Button(browser_row, text="🌐 Войти через браузер (Email / Google)", bg="#0e639c", fg="white", activebackground="#1177bb", command=login_via_browser, **bs_d).pack(side=tk.LEFT, padx=(0, 6))
+         tk.Button(browser_row, text="🔄 Проверить", bg="#3a3d41", fg="white", activebackground="#4b4e52", command=refresh_auth_status, **bs_d).pack(side=tk.LEFT, padx=4)
+         tk.Button(browser_row, text="🚪 Выйти", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=logout_github, **bs_d).pack(side=tk.RIGHT)
+         tok_lbl_row = tk.Frame(auth_box, bg="#252526")
+         tok_lbl_row.pack(fill=tk.X, pady=(4, 2))
+         tk.Label(tok_lbl_row, text="Ключ доступа GitHub (Personal Access Token — scope: repo):", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).pack(side=tk.LEFT)
+         tok_row = tk.Frame(auth_box, bg="#252526")
+         tok_row.pack(fill=tk.X, pady=(0, 6))
+         tok_entry = tk.Entry(tok_row, textvariable=token_var, show="*", bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9))
+         tok_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 4))
+         show_tok = [False]
+         def toggle_tok_vis():
+             show_tok[0] = not show_tok[0]
+             tok_entry.config(show="" if show_tok[0] else "*")
+         tk.Button(tok_row, text="👁", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=toggle_tok_vis, cursor="hand2").pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(tok_row, text="✅ Войти по ключу", bg="#1f6f54", fg="white", activebackground="#29916e", command=verify_and_save_token, **bs_d).pack(side=tk.LEFT, padx=(0, 4))
+         tk.Button(
+             tok_row,
+             text="🔗 Получить ключ",
+             bg="#2b5b84",
+             fg="white",
+             activebackground="#3773a6",
+             command=lambda: webbrowser.open("https://github.com/settings/tokens/new?scopes=repo&description=AI+Studio+Bridge"),
+             **bs_d,
+         ).pack(side=tk.LEFT)
+         # --- БЛОК 2: НАСТРОЙКИ РЕПОЗИТОРИЯ ПРОЕКТА ---
+         repo_box = tk.LabelFrame(
+             wrap,
+             text=f" 2. Репозиторий проекта ({proj_name}) ",
+             bg="#252526",
+             fg="#4ec9b0",
+             font=("Segoe UI", 9, "bold"),
+             padx=12,
+             pady=10,
+             bd=1,
+             relief=tk.GROOVE,
+         )
+         repo_box.pack(fill=tk.X, pady=(0, 12))
+         repo_state_txt = (
+             f"🟢 Git-репозиторий активен (ветка: {repo_info['branch']}, изменено файлов: {len(repo_info['dirty_files'])})"
+             if repo_info["is_repo"]
+             else "⚠️ В папке проекта ещё нет .git — при сохранении будет выполнен git init"
+         )
+         repo_state_lbl = tk.Label(repo_box, text=repo_state_txt, bg="#252526", fg="#7ee787" if repo_info["is_repo"] else "#dcdcaa", font=("Segoe UI", 8, "bold"), anchor="w")
+         repo_state_lbl.pack(fill=tk.X, pady=(0, 8))
+         tk.Label(repo_box, text="GitHub URL репозитория (origin), например https://github.com/user/repo.git:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8), anchor="w").pack(fill=tk.X)
+         remote_var = tk.StringVar(value=repo_info["remote_url"])
+         rem_row = tk.Frame(repo_box, bg="#252526")
+         rem_row.pack(fill=tk.X, pady=(2, 8))
+         tk.Entry(rem_row, textvariable=remote_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 6))
+         def create_new_repo():
+             tok = token_var.get().strip() or self.github_token.strip()
+             if not tok:
+                 webbrowser.open("https://github.com/new")
+                 messagebox.showinfo(
+                     "Создание репозитория",
+                     "Открыта страница github.com/new.\nСоздайте репозиторий, скопируйте его HTTPS URL (https://github.com/.../....git) и вставьте в поле URL.",
+                     parent=win,
+                 )
+                 return
+             r_name = re.sub(r'[^A-Za-z0-9_.-]', '-', proj_name).strip('-') or "ai-bridge-project"
+             is_priv = messagebox.askyesno("Приватность репозитория", f"Создать ПРИВАТНЫЙ репозиторий «{r_name}» на GitHub?\n(Нет = публичный)", parent=win)
+             def worker():
+                 ok, res = self._create_github_repo_api(tok, r_name, private=is_priv)
+                 self.after(0, lambda: (
+                     win.winfo_exists() and ok and remote_var.set(res),
+                     win.winfo_exists() and (
+                         messagebox.showinfo("Репозиторий создан", f"Создан репозиторий:\n{res}\n\nНажмите «💾 Сохранить и привязать Git».", parent=win)
+                         if ok else messagebox.showerror("Ошибка создания", f"Не удалось создать репозиторий:\n{res}", parent=win)
+                     ),
+                 ))
+             threading.Thread(target=worker, daemon=True).start()
+         tk.Button(rem_row, text="✨ Создать репо", bg="#68217a", fg="white", activebackground="#823099", command=create_new_repo, **bs_d).pack(side=tk.RIGHT)
+         grid_f = tk.Frame(repo_box, bg="#252526")
+         grid_f.pack(fill=tk.X, pady=(0, 6))
+         grid_f.columnconfigure(1, weight=1)
+         grid_f.columnconfigure(3, weight=1)
+         branch_var = tk.StringVar(value=repo_info["branch"] or "main")
+         tk.Label(grid_f, text="Ветка:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).grid(row=0, column=0, sticky="w", padx=(0, 6), pady=3)
+         tk.Entry(grid_f, textvariable=branch_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), width=16).grid(row=0, column=1, sticky="ew", ipady=3, padx=(0, 12), pady=3)
+         tk.Label(grid_f, text="Git user.name:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).grid(row=1, column=0, sticky="w", padx=(0, 6), pady=3)
+         tk.Entry(grid_f, textvariable=uname_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).grid(row=1, column=1, sticky="ew", ipady=3, padx=(0, 12), pady=3)
+         tk.Label(grid_f, text="Git user.email:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).grid(row=1, column=2, sticky="w", padx=(0, 6), pady=3)
+         tk.Entry(grid_f, textvariable=uemail_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).grid(row=1, column=3, sticky="ew", ipady=3, pady=3)
+         tk.Checkbutton(
+             repo_box,
+             text="🐙 Автоматически делать Commit + Push после каждого применённого ответа ИИ (и просить у ИИ название коммита)",
+             variable=self.auto_git_push_var,
+             bg="#252526",
+             fg="#7ee787",
+             selectcolor="#1e1e1e",
+             activebackground="#252526",
+             font=("Segoe UI", 8, "bold"),
+             cursor="hand2",
+         ).pack(anchor="w", pady=(6, 0))
+         # --- КНОПКИ ВНИЗУ ---
+         foot = tk.Frame(wrap, bg="#1e1e1e")
+         foot.pack(fill=tk.X, pady=(4, 0))
+         def save_all_git_settings(close_after: bool = False):
+             self.github_auth_mode = mode_var.get()
+             self.github_token = token_var.get().strip()
+             if uname_var.get().strip():
+                 self.github_user = uname_var.get().strip()
+             if uemail_var.get().strip():
+                 self.github_email = uemail_var.get().strip()
+             self._save_config()
+             cwd = self.active_project
+             if cwd and os.path.isdir(cwd):
+                 info_now = self._get_git_repo_info(cwd)
+                 br = branch_var.get().strip() or "main"
+                 if not info_now["is_repo"]:
+                     rc_i, out_i = self._run_git(["init"], cwd=cwd, timeout=15)
+                     if rc_i != 0:
+                         messagebox.showerror("Ошибка git init", out_i, parent=win)
+                         return
+                     self._run_git(["checkout", "-B", br], cwd=cwd, timeout=10)
+                     self.log_write(f"🟢 [Git] Инициализирован новый репозиторий в {cwd} (ветка {br})\n", "log_ok")
+                 rem_url = remote_var.get().strip()
+                 if rem_url:
+                     rc_g, _ = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=8)
+                     if rc_g == 0:
+                         self._run_git(["remote", "set-url", "origin", rem_url], cwd=cwd, timeout=8)
+                     else:
+                         self._run_git(["remote", "add", "origin", rem_url], cwd=cwd, timeout=8)
+                 if uname_var.get().strip():
+                     self._run_git(["config", "user.name", uname_var.get().strip()], cwd=cwd, timeout=8)
+                 if uemail_var.get().strip():
+                     self._run_git(["config", "user.email", uemail_var.get().strip()], cwd=cwd, timeout=8)
+                 repo_state_lbl.config(text=f"🟢 Настройки Git сохранены (ветка: {br})", fg="#7ee787")
+                 self.status_var.set("🐙 Настройки GitHub / Git сохранены!")
+             self._refresh_github_status_async()
+             if close_after and win.winfo_exists():
+                 win.destroy()
+         def pull_rebase():
+             save_all_git_settings(close_after=False)
+             cwd = self.active_project
+             br = branch_var.get().strip() or "main"
+             self.log_write(f"\n⬇️ [GitHub] Выполняю git pull --rebase origin {br}...\n", "log_info")
+             def worker():
+                 with self._git_lock:
+                     rc_p, out_p = self._run_git(["pull", "--rebase", "origin", br], cwd=cwd, use_auth=True, timeout=60)
+                 self.after(0, lambda: (
+                     self.log_write(f"{'✅' if rc_p == 0 else '❌'} [GitHub Pull] {out_p.strip()}\n", "log_ok" if rc_p == 0 else "log_err"),
+                     self.reload_project(),
+                 ))
+             threading.Thread(target=worker, daemon=True).start()
+         tk.Button(foot, text="💾 Сохранить и привязать Git", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: save_all_git_settings(False), **bs_d).pack(side=tk.LEFT)
+         tk.Button(foot, text="🚀 Commit & Push сейчас", bg="#1f6f54", fg="white", activebackground="#29916e", command=lambda: (save_all_git_settings(True), self.open_manual_commit_dialog()), **bs_d).pack(side=tk.LEFT, padx=6)
+         tk.Button(foot, text="⬇️ Pull (Rebase)", bg="#5c5218", fg="#fff3b0", activebackground="#786b20", command=pull_rebase, **bs_d).pack(side=tk.LEFT, padx=4)
+         tk.Button(foot, text="Закрыть", bg="#333337", fg="#cccccc", activebackground="#44444a", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
+         refresh_auth_status()
+     # ================= ОТДЕЛЬНЫЙ ФАЙЛ ИСТОРИИ ИЗМЕНЕНИЙ (AI_CHANGES_LOG.md) =================
+     def _append_to_changes_file(self, applied: int, failed: int, commit_title: str = "", commit_desc: str = ""):
+         if not self.active_project or not self.file_diffs:
+             return
+         log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
+         now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
+         entry = [f"## ⚡ Изменения от {now}"]
+         if commit_title:
+             entry.append(f"**Коммит:** {commit_title}")
+         if commit_desc:
+             entry.append(f"> {commit_desc}")
+         entry.append(f"**Файлы ({len(self.modified_files)}):** {', '.join(sorted(self.modified_files))} | **Применено:** {applied} | **Ошибок:** {failed}\n")
```

```diff
@@ Изменение #16 @@
- if self.modified_files:
-             # Обновляем метку времени .csproj, чтобы Visual Studio мгновенно увидела все новые папки и .cs файлы!
-             for k in files_content:
-                 if k.endswith(".csproj"):
-                     try:
-                         os.utime(os.path.join(self.active_project, k), None)
-                     except Exception:
-                         pass
-             self._append_to_changes_file(applied, failed)
-         now_t = datetime.now().strftime("%H:%M:%S")
-         if self.log_box.get("1.0", tk.END).strip():
-             self.log_write("\n" + "═" * 70 + "\n", "log_head")
-         self.log_write(f"🕒 [{now_t}] 📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
-         self.log_write(f"🟢 Измененные файлы: {', '.join(sorted(self.modified_files)) or 'нет'}\n", "log_ok")
-         if failed_files:
-             self.log_write(f"🔴 Файлы с ошибками: {', '.join(sorted(failed_files))}\n", "log_err")
-         self.log_write("-" * 70 + "\n", "log_head")
-         for msg, tag in log_entries:
-             self.log_write(msg, tag)
-         self.reload_project()
-         if self.file_diffs:
-             self.open_changes_log_here()
-         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
+ commit_title, commit_desc, has_ai_commit = self._extract_commit_message(raw_clip, self.modified_files, applied)
+         if self.modified_files:
+             self.last_ai_commit_title = commit_title
+             self.last_ai_commit_desc = commit_desc
+             # Обновляем метку времени .csproj, чтобы Visual Studio мгновенно увидела все новые папки и .cs файлы!
+             for k in files_content:
+                 if k.endswith(".csproj"):
+                     try:
+                         os.utime(os.path.join(self.active_project, k), None)
+                     except Exception:
+                         pass
+             self._append_to_changes_file(applied, failed, commit_title=commit_title, commit_desc=commit_desc)
+         now_t = datetime.now().strftime("%H:%M:%S")
+         if self.log_box.get("1.0", tk.END).strip():
+             self.log_write("\n" + "═" * 70 + "\n", "log_head")
+         self.log_write(f"🕒 [{now_t}] 📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
+         if has_ai_commit:
+             self.log_write(f"📝 Коммит от ИИ: {commit_title}\n", "log_info")
+             if commit_desc:
+                 self.log_write(f"   ↳ {commit_desc}\n", "log_reason")
+         self.log_write(f"🟢 Измененные файлы: {', '.join(sorted(self.modified_files)) or 'нет'}\n", "log_ok")
+         if failed_files:
+             self.log_write(f"🔴 Файлы с ошибками: {', '.join(sorted(failed_files))}\n", "log_err")
+         self.log_write("-" * 70 + "\n", "log_head")
+         for msg, tag in log_entries:
+             self.log_write(msg, tag)
+         self.reload_project()
+         if self.file_diffs:
+             self.open_changes_log_here()
+         self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")
+         if self.modified_files and self.auto_git_push_var.get():
+             self._git_commit_and_push_async(commit_title, commit_desc, is_auto=True)
```

---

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

