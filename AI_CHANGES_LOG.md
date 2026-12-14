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

