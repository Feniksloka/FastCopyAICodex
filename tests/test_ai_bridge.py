import inspect
import io
import json
import os
import sys
import tempfile
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import main


class DummyVar:
    def __init__(self, value=""):
        self._value = value

    def get(self):
        return self._value

    def set(self, value):
        self._value = value


class DummyLabel:
    def __init__(self, text=""):
        self.text = text
        self.opts = {"text": text}
        self._mapped = False

    def config(self, **kwargs):
        self.opts.update(kwargs)
        if "text" in kwargs:
            self.text = kwargs["text"]

    configure = config

    def cget(self, key):
        if key == "text":
            return self.text
        return self.opts.get(key, "")

    def pack(self, **kwargs):
        self._mapped = True

    def pack_forget(self):
        self._mapped = False

    def winfo_ismapped(self):
        return self._mapped


class DummyText:
    def __init__(self, content=""):
        self.content = content
        self.tags = []
        self._modified = False
        self.opts = {}

    def get(self, start="1.0", end="end"):
        if start == "1.0" and end in ("end-1c", main.tk.END, "end"):
            return self.content
        return self.content

    def insert(self, index, text, *tags):
        self.content += str(text)
        if tags:
            self.tags.append((str(text), tags))
        self._modified = True

    def delete(self, start, end=None):
        self.content = ""
        self.tags.clear()
        self._modified = True

    def see(self, index):
        pass

    def config(self, **kwargs):
        self.opts.update(kwargs)

    configure = config

    def cget(self, key):
        return self.opts.get(key, "normal")

    def tag_add(self, *args):
        pass

    def tag_remove(self, *args):
        pass

    def tag_configure(self, *args, **kwargs):
        pass

    def mark_set(self, *args):
        pass

    def index(self, idx):
        line_cnt = self.content.count("\n") + 1
        return f"{line_cnt}.0"

    def edit_modified(self, flag=None):
        if flag is None:
            return self._modified
        self._modified = bool(flag)
        return self._modified


def make_test_app(active_project="C:/proj/TestApp", files_cache=None, struct_cache=None):
    app = main.AIBridgeApp.__new__(main.AIBridgeApp)
    app.projects = [active_project] if active_project else []
    app.active_project = active_project
    app.files_cache = dict(files_cache or {})
    app.struct_cache = dict(struct_cache or {})
    app.modified_methods = {}
    app.modified_files = set()
    app.last_backups = {}
    app.file_diffs = {}

    app.auto_apply_var = DummyVar(True)
    app.auto_git_push_var = DummyVar(False)
    app.auto_git_pull_var = DummyVar(True)
    app.auto_git_tags_var = DummyVar(False)
    app.apply_ctx_filter_to_all_var = DummyVar(True)
    app.plan_only_heavy_var = DummyVar(True)
    app.plan_heavy_thresh_var = DummyVar("600")
    app.step_verify_mode_var = DummyVar("Сборка + запуск")
    app.ui_font_size_var = DummyVar(11)
    app.selected_browser_var = DummyVar("Авто (по умолчанию)")
    app.auto_launch_browser_var = DummyVar(True)
    app.status_var = DummyVar("")
    app.sticky_var = DummyVar("")
    app.search_var = DummyVar("")
    app.search_case_var = DummyVar(False)
    app.search_whole_var = DummyVar(False)
    app.smart_search_var = DummyVar(True)
    app.selected_context_var = DummyVar("")
    app.mig_name_var = DummyVar("")

    app._project_git_prefs = {}
    app._suppress_pref_save = True
    app._project_steps = {}
    app._project_pending_pushes = {}
    app._project_plan_excluded = {}
    app._project_chat_urls = {}
    app._project_chat_pinned = {}
    app._project_chat_counters = {}
    app._project_chat_titles = {}
    app._skeleton_cache = {}
    app._saved_contexts = {}

    app._autopilot_running = False
    app._autopilot_step_idx = None
    app._autopilot_phase = "idle"
    app._autopilot_phase_note = ""
    app._autopilot_need_rounds = 0
    app._autopilot_pending_commit = None
    app._autopilot_prompt_lock = threading.Lock()
    app._autopilot_pending_prompt = None
    app._autopilot_verify_timer_id = None
    app._autopilot_stop_by_verify = False
    app._autopilot_run_ok_scheduled = False
    app._autopilot_retry_count = 0
    app._autopilot_verify_fix_attempts = 0
    app._autopilot_retry_timer_id = None
    app._autopilot_timer_id = None
    app._autopilot_step_started_at = None

    app._browser_last_ping = 0.0
    app._browser_preferred_tab_id = ""
    app._browser_preferred_tab_seen = 0.0
    app._browser_cmd_lock = threading.Lock()
    app._browser_cmd_queue = []
    app._browser_cmd_seq = 0
    app._browser_pending_cmd = None
    app._browser_renamed_cache = {}
    app._browser_new_chat_pending_title = ""
    app._browser_new_chat_pending_proj_key = ""
    app._browser_current_url = ""
    app._browser_current_tokens = -1
    app._browser_tab_urls = {}
    app._browser_new_chat_pending = False
    app._browser_token_warn_url = ""
    app._browser_auto_launched = False

    app._processed_need_sigs = set()
    app._standalone_need_streak = 0
    app._standalone_need_last_ts = 0.0
    app._processed_signatures = set()
    app._last_seen_clipboard = ""
    app._last_collected_bundle = ""
    app._clipboard_text = ""

    app.current_file = None
    app.current_line = 1
    app.nav_history = []
    app.sticky_target_line = None
    app._code_start_ed_line = 1
    app._saved_layout = {}
    app._layout_restored = False

    app.run_proc = None
    app.build_errors = []
    app._seen_err_keys = set()
    app._opened_run_url = False

    app.log_box = DummyText()
    app.build_log_box = DummyText()
    app.run_log_box = DummyText()
    app._log_boxes = {
        "log": app.log_box,
        "build": app.build_log_box,
        "run": app.run_log_box,
    }
    app._log_panes = {}
    app._log_tab_btns = {}
    app._active_log_tab = "log"

    app.err_box = DummyText()
    app.editor = DummyText()
    app.view_mode_lbl = DummyLabel()
    app.err_title_lbl = DummyLabel()
    app.bridge_status_lbl = DummyLabel()
    app.ai_tokens_lbl = DummyLabel()
    app.ai_token_warn_lbl = DummyLabel()
    app.open_chat_btn = DummyLabel()
    app.pin_chat_btn = DummyLabel()
    app.in_project_chat_lbl = DummyLabel()
    app._pin_chat_ui_mode = None
    app.steps_title_lbl = DummyLabel()
    app.project_time_lbl = DummyLabel()
    app.code_push_counter_lbl = DummyLabel()

    app.bell = MagicMock()
    app._save_config = MagicMock()
    app._refresh_steps_tree = MagicMock()
    app._render_autopilot_board_in_editor = MagicMock()
    app.reload_project = MagicMock()
    app.after = MagicMock(return_value="after_id")
    app.after_cancel = MagicMock()
    app.get_clipboard = lambda: app._clipboard_text
    app.set_clipboard = lambda txt: setattr(app, "_clipboard_text", txt)
    app.get_git_active_branch = "main"
    app.github_auth_mode = "browser"
    app.github_token = ""
    app.github_user = ""
    app.github_email = ""
    app.last_ai_commit_title = ""
    app.last_ai_commit_desc = ""
    app._git_lock = threading.Lock()
    return app


REAL_4_STEP_PLAN = (
    "PLAN_STEPS:\n"
    "STEP 1: Расширить JSON-модели и парсинг документов Artix в ParalelSendTODB и SendToDB для поддержки всех типов документов "
    "(docType 1, 2, 3, 4, 7, 8, 13, 16, 18, 25, 29, 30), полей cashCode, closed, sourceidentifier, cardPositions, "
    "stornoPositions, failedMoneyPositions и безопасной десериализации строковых/числовых полей | "
    "FILES: GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs, GuiCLSynch/Modules/SentTODataBaseJson/SendToDB.cs, "
    "GuiCLSynch/Models/Receipt.cs, GuiCLSynch/Models/MoneyPosition.cs, GuiCLSynch/Models/InventPosition.cs\n"
    "STEP 2: Реализовать в ParalelSendTODB и SendToDB полную фиксацию всех операций Artix (возвраты, аннулирования, внесения, "
    "выемы, остатки, оплаты и товарные позиции) с корректными знаками по официальным opCode, переносом cashCode и восстановлением "
    "данных карты из cardPositions/sourceoperationid/sourceidentifier | "
    "METHODS: GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs::ParalelSendTODB.ProcessReceipts, "
    "GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs::ParalelSendTODB.ProcessSingleReceipt, "
    "GuiCLSynch/Modules/SentTODataBaseJson/SendToDB.cs::SendToDB.ProcessReceipts | "
    "FILES: GuiCLSynch/Models/Receipt.cs, GuiCLSynch/Models/MoneyPosition.cs, GuiCLSynch/Models/InventPosition.cs\n"
    "STEP 3: Обновить расчёт сумм, перелимитов и отчётов по картам в EDCMUploader, ReportService и Create813Eclass в соответствии "
    "с официальными кодами docType и opCode Artix (продажи, возвраты, аннулирования 100-103, исключение служебных операций "
    "3/4/13 и 44/80/82) | "
    "METHODS: GuiCLSynch/Modules/EDCMCardScaner/EDCMUploader.cs::EDCMUploader.GetSignedAmount, "
    "GuiCLSynch/Modules/EDCMCardScaner/EDCMUploader.cs::EDCMUploader.checkOverLimit, "
    "GuiCLSynch/Modules/EDCMCardScaner/EDCMUploader.cs::EDCMUploader.FixBalance500delta, "
    "GuiCLSynch/Modules/EDCMCardScaner/EDCMUploader.cs::EDCMUploader.CalculateMonthSpent, "
    "GuiCLSynch/Data/ReportService.cs::ReportService.GetSignedAmount, "
    "GuiCLSynch/Data/ReportService.cs::ReportService.GenerateReportByCardAsync, "
    "GuiCLSynch/Modules/CreateExcel/Create813Eclass.cs::Create813Eclass.GenerateReportAsync\n"
    "STEP 4: Проверить и синхронизировать расчёты в CreateExcelMain и обработку закрытия смен в ParalelSendTODB.ProcessFile "
    "с полной фиксацией всех операций Artix для корректного отображения на сайте | "
    "METHODS: GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs::ParalelSendTODB.ProcessFile, "
    "GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs::ParalelSendTODB.LoadReceipts | "
    "FILES: GuiCLSynch/Modules/CreateExcel/CreateExcelMain.cs, GuiCLSynch/Models/ClosingShift.cs"
)


class TestPlanStepsItem1(unittest.TestCase):
    def setUp(self):
        self.app = make_test_app()

    def test_parse_all_four_long_plan_steps(self):
        steps = self.app._parse_plan_steps_from_text(REAL_4_STEP_PLAN)
        self.assertEqual(len(steps), 4)
        self.assertEqual([s["num"] for s in steps], ["1", "2", "3", "4"])
        self.assertEqual(len(steps[0]["files"]), 5)
        self.assertEqual(len(steps[1]["methods"]), 3)
        self.assertEqual(len(steps[1]["files"]), 3)
        self.assertEqual(len(steps[2]["methods"]), 7)
        self.assertEqual(
            steps[3]["methods"],
            [
                "GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs::ParalelSendTODB.ProcessFile",
                "GuiCLSynch/Modules/SentTODataBaseJson/ParalelSendTODB.cs::ParalelSendTODB.LoadReceipts",
            ],
        )
        self.assertEqual(
            steps[3]["files"],
            [
                "GuiCLSynch/Modules/CreateExcel/CreateExcelMain.cs",
                "GuiCLSynch/Models/ClosingShift.cs",
            ],
        )

    def test_parse_plan_steps_multiline_wrap_and_markdown(self):
        bt = "`" * 3
        raw = (
            f"{bt}text\n"
            "**PLAN_STEPS:**\n"
            "STEP 1: Первая строка\n"
            "| FILES: a.py, b.py\n"
            "STEP 2: Вторая строка\n"
            "продолжение описания\n"
            "METHODS: a.py::Foo.Bar, b.py::Baz\n"
            "STEP 3: Третья строка | FILES: c.py\n"
            "STEP 4: Четвёртая строка | METHODS: c.py::Main\n"
            f"{bt}\n"
        )
        steps = self.app._parse_plan_steps_from_text(raw)
        self.assertEqual(len(steps), 4)
        self.assertEqual([s["num"] for s in steps], ["1", "2", "3", "4"])
        self.assertEqual(steps[0]["files"], ["a.py", "b.py"])
        self.assertIn("продолжение описания", steps[1]["title"])
        self.assertEqual(steps[1]["methods"], ["a.py::Foo.Bar", "b.py::Baz"])
        self.assertEqual(steps[3]["methods"], ["c.py::Main"])

    def test_parse_plan_steps_stops_before_other_headers(self):
        s_tag = "<" * 7 + " SEARCH"
        raw = (
            "PLAN_STEPS:\n"
            "STEP 1: Первый шаг | FILES: a.py\n"
            "STEP 2: Второй шаг | FILES: b.py\n"
            "COMMIT_TITLE: Не должно попасть в шаг 2\n"
            f"{s_tag}\n"
            "STEP 3: Ложный шаг внутри блока кода\n"
        )
        steps = self.app._parse_plan_steps_from_text(raw)
        self.assertEqual(len(steps), 2)
        self.assertNotIn("COMMIT_TITLE", steps[1]["title"])

    def test_handle_browser_ai_event_loads_all_4_steps(self):
        self.app._handle_browser_ai_event({"kind": "plan", "text": REAL_4_STEP_PLAN, "manual": False})
        active = self.app._get_active_steps()
        self.assertEqual(len(active), 4)
        self.assertEqual([s["num"] for s in active], ["1", "2", "3", "4"])
        self.assertIn("CreateExcelMain.cs", active[3]["files"])

    def test_handle_browser_ai_event_updates_partial_3_steps_to_4(self):
        initial = self.app._parse_plan_steps_from_text(REAL_4_STEP_PLAN)[:3]
        initial[0]["status"] = "done"
        self.app._set_active_steps(initial)

        self.app._handle_browser_ai_event({"kind": "plan", "text": REAL_4_STEP_PLAN, "manual": False})
        active = self.app._get_active_steps()
        self.assertEqual(len(active), 4)
        self.assertEqual(active[0]["status"], "done")
        self.assertEqual(active[3]["num"], "4")
        self.assertEqual(active[3]["status"], "pending")

    def test_handle_browser_ai_event_ignores_duplicate_auto_plan(self):
        self.app._handle_browser_ai_event({"kind": "plan", "text": REAL_4_STEP_PLAN, "manual": False})
        log_len_after_first = len(self.app.log_box.content)

        self.app._handle_browser_ai_event({"kind": "plan", "text": REAL_4_STEP_PLAN, "manual": False})
        self.assertEqual(len(self.app._get_active_steps()), 4)
        self.assertEqual(len(self.app.log_box.content), log_len_after_first)

    def test_handle_browser_ai_event_autopilot_splits_current_step_into_substeps(self):
        base_steps = [
            {"id": "s1", "num": "1", "title": "Большой шаг", "methods": [], "files": [], "status": "running", "error": ""},
            {"id": "s2", "num": "2", "title": "Следующий шаг", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        self.app._set_active_steps(base_steps)
        self.app._autopilot_running = True
        self.app._autopilot_phase = "waiting_ai"
        self.app._autopilot_step_idx = 0
        self.app._autopilot_complete_current_step = MagicMock()

        sub_plan = (
            "PLAN_STEPS:\n"
            "STEP 1: Подшаг А | FILES: a.py\n"
            "STEP 2: Подшаг Б | FILES: b.py\n"
        )
        self.app._handle_browser_ai_event({"kind": "plan", "text": sub_plan, "manual": False})
        active = self.app._get_active_steps()
        self.assertEqual([s["num"] for s in active], ["1", "1.1", "1.2", "2"])
        self.assertEqual(active[1]["title"], "Подшаг А")
        self.assertEqual(active[2]["title"], "Подшаг Б")
        self.app._autopilot_complete_current_step.assert_called_once()

    def test_browser_js_script_plan_extraction_fixes_present(self):
        js = main.BROWSER_JS_SCRIPT
        self.assertIn("const observer = new MutationObserver", js)
        self.assertIn("t.length < 8000", js)
        self.assertIn("fastTextHash", js)
        self.assertNotIn("САМ JS-СКРИПТ", js)


SAMPLE_CS_CONTROLLER = (
    "namespace WebAppStolov.Controllers\n"
    "{\n"
    "    public class SalesProdController\n"
    "    {\n"
    "        public SalesProdController(int x)\n"
    "        {\n"
    "            var a = x;\n"
    "        }\n"
    "\n"
    "        public string Index()\n"
    "        {\n"
    "            return \"ok\";\n"
    "        }\n"
    "    }\n"
    "}\n"
)


class TestMissingItemsItem2(unittest.TestCase):
    def setUp(self):
        self.rel_ctrl = "WebAppStolov/Controllers/SalesProdController.cs"
        self.rel_empty = "WebAppStolov/README.md"
        files = {
            self.rel_ctrl: SAMPLE_CS_CONTROLLER,
            self.rel_empty: "# docs\n",
        }
        struct = {
            self.rel_ctrl: main.parse_code_structure(SAMPLE_CS_CONTROLLER, ".cs"),
        }
        self.app = make_test_app(files_cache=files, struct_cache=struct)
        self.app._autopilot_fail_step = MagicMock()
        self.app._autopilot_enqueue_prompt = MagicMock()
        self.app._start_autopilot_timer_tick = MagicMock()
        self.app._wants_commit_block = lambda: False

    def test_format_missing_items_note_with_hints_and_dedup(self):
        self.assertEqual(self.app._format_missing_items_note([]), "")
        note = self.app._format_missing_items_note([
            f"{self.rel_ctrl}::SalesProdController.DownloadReport1",
            f"{self.rel_ctrl}::SalesProdController.DownloadReport1",
            f"{self.rel_empty}::MissingFn",
        ])
        self.assertIn("НЕ НАЙДЕНЫ в проекте", note)
        self.assertEqual(note.count("DownloadReport1"), 1)
        self.assertIn(f"файл `{self.rel_ctrl}` существует", note)
        self.assertIn("SalesProdController.Index", note)
        self.assertIn("можно запросить его целиком через NEED_FILES", note)

    def test_autopilot_run_step_partial_missing_sends_found_and_warning(self):
        self.app._set_active_steps([
            {
                "id": "st1",
                "num": "1",
                "title": "Аудит контроллера",
                "methods": [
                    f"{self.rel_ctrl}::SalesProdController.Index",
                    f"{self.rel_ctrl}::SalesProdController.DownloadReport1",
                ],
                "files": ["WebAppStolov/NoSuchFile.cs"],
                "status": "pending",
                "error": "",
            }
        ])
        self.app._autopilot_running = True
        self.app._autopilot_run_step(0)

        self.app._autopilot_fail_step.assert_not_called()
        self.assertEqual(self.app._autopilot_phase, "waiting_ai")
        self.app._autopilot_enqueue_prompt.assert_called_once()
        prompt = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn('return "ok";', prompt)
        self.assertIn("НЕ НАЙДЕНЫ в проекте", prompt)
        self.assertIn("DownloadReport1", prompt)
        self.assertIn("WebAppStolov/NoSuchFile.cs", prompt)

    def test_autopilot_run_step_all_missing_falls_back_to_map_and_warning(self):
        self.app._set_active_steps([
            {
                "id": "st1",
                "num": "1",
                "title": "Проверить отсутствующий файл",
                "methods": [],
                "files": ["WebAppStolov/Ghost.cs"],
                "status": "pending",
                "error": "",
            }
        ])
        self.app._autopilot_running = True
        self.app._autopilot_run_step(0)

        self.app._autopilot_fail_step.assert_not_called()
        self.app._autopilot_enqueue_prompt.assert_called_once()
        prompt = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn("архитектурная карта проекта", prompt)
        self.assertIn("WebAppStolov/Ghost.cs", prompt)

    def test_autopilot_handle_ai_need_request_partial_and_all_missing(self):
        self.app._autopilot_running = True
        self.app._autopilot_step_idx = 0
        self.app._autopilot_need_rounds = 0

        self.app._autopilot_handle_ai_need_request(
            f"NEED_METHODS:\n{self.rel_ctrl}::SalesProdController.Index\n{self.rel_ctrl}::SalesProdController.DownloadReport1\n"
        )
        self.app._autopilot_fail_step.assert_not_called()
        self.app._autopilot_enqueue_prompt.assert_called_once()
        bundle = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn('return "ok";', bundle)
        self.assertIn("DownloadReport1", bundle)

        self.app._autopilot_enqueue_prompt.reset_mock()
        self.app._autopilot_handle_ai_need_request("NEED_FILES:\nWebAppStolov/DoesNotExist.cs\n")
        self.app._autopilot_fail_step.assert_not_called()
        self.app._autopilot_enqueue_prompt.assert_called_once()
        bundle2 = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn("WebAppStolov/DoesNotExist.cs", bundle2)
        self.assertIn("НЕ НАЙДЕНЫ в проекте", bundle2)

    def test_auto_reply_need_request_sends_missing_and_partial(self):
        self.app._auto_reply_need_request_to_browser("NEED_FILES:\nWebAppStolov/DoesNotExist.cs\n", sig="s1", is_manual=True)
        self.app._autopilot_enqueue_prompt.assert_called_once()
        bundle = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn("WebAppStolov/DoesNotExist.cs", bundle)
        self.assertIn("НЕ НАЙДЕНЫ в проекте", bundle)

        self.app._autopilot_enqueue_prompt.reset_mock()
        self.app._auto_reply_need_request_to_browser(
            f"NEED_METHODS:\n{self.rel_ctrl}::SalesProdController.Index\n{self.rel_ctrl}::SalesProdController.DownloadReport1\n",
            sig="s2",
            is_manual=True,
        )
        self.app._autopilot_enqueue_prompt.assert_called_once()
        bundle2 = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn('return "ok";', bundle2)
        self.assertIn("DownloadReport1", bundle2)


FULL_CS_SALES_CTRL = (
    "namespace WebAppStolov.Controllers\n"
    "{\n"
    "    public class SalesProdController\n"
    "    {\n"
    "        public SalesProdController(int x)\n"
    "        {\n"
    "            var a = x;\n"
    "        }\n"
    "\n"
    "        public string Index()\n"
    "        {\n"
    "            return \"index\";\n"
    "        }\n"
    "\n"
    "        public T GetItem<T>(string key)\n"
    "        {\n"
    "            return default;\n"
    "        }\n"
    "\n"
    "        public string Export(int id)\n"
    "        {\n"
    "            return id.ToString();\n"
    "        }\n"
    "\n"
    "        public string Export(int id, string fmt)\n"
    "        {\n"
    "            return fmt;\n"
    "        }\n"
    "    }\n"
    "}\n"
)

FULL_CS_SALES_DB = (
    "namespace WebAppStolov.Data\n"
    "{\n"
    "    public class SalesDbContext\n"
    "    {\n"
    "        public SalesDbContext()\n"
    "        {\n"
    "        }\n"
    "\n"
    "        public SalesDbContext(object opts)\n"
    "        {\n"
    "            var o = opts;\n"
    "        }\n"
    "    }\n"
    "}\n"
)

FULL_CS_CARD_DB = (
    "namespace WebAppStolov.ModelsCardDataBase\n"
    "{\n"
    "    public class CardDataServerContext\n"
    "    {\n"
    "        public CardDataServerContext()\n"
    "        {\n"
    "        }\n"
    "\n"
    "        public CardDataServerContext(object opts)\n"
    "        {\n"
    "            var o = opts;\n"
    "        }\n"
    "    }\n"
    "}\n"
)


class TestMethodAndFileResolvingItem3(unittest.TestCase):
    def setUp(self):
        self.rel_ctrl = "WebAppStolov/Controllers/SalesProdController.cs"
        self.rel_sales_db = "WebAppStolov/Data/SalesDbContext.cs"
        self.rel_card_db = "WebAppStolov/ModelsCardDataBase/CardDataServerContext.cs"
        self.rel_helper_ctrl = "WebAppStolov/Controllers/Helper.cs"
        self.rel_helper_data = "WebAppStolov/Data/Helper.cs"
        files = {
            self.rel_ctrl: FULL_CS_SALES_CTRL,
            self.rel_sales_db: FULL_CS_SALES_DB,
            self.rel_card_db: FULL_CS_CARD_DB,
            self.rel_helper_ctrl: "public class CtrlHelper {}\n",
            self.rel_helper_data: "public class DataHelper {}\n",
        }
        struct = {
            p: main.parse_code_structure(c, ".cs")
            for p, c in files.items()
        }
        self.app = make_test_app(active_project="C:/proj/WebAppStolov", files_cache=files, struct_cache=struct)

    def test_parse_code_structure_finds_ctors_overloads_and_generics(self):
        ctrl_cls = self.app.struct_cache[self.rel_ctrl][0]
        ctrl_names = [ch["raw_name"] for ch in ctrl_cls["children"]]
        self.assertIn("SalesProdController", ctrl_names)
        self.assertIn("GetItem", ctrl_names)
        self.assertEqual(ctrl_names.count("Export"), 2)
        self.assertIn("Index", ctrl_names)

        sales_cls = self.app.struct_cache[self.rel_sales_db][0]
        self.assertEqual([ch["raw_name"] for ch in sales_cls["children"]], ["SalesDbContext", "SalesDbContext"])

        card_cls = self.app.struct_cache[self.rel_card_db][0]
        self.assertEqual([ch["raw_name"] for ch in card_cls["children"]], ["CardDataServerContext", "CardDataServerContext"])

    def test_autopilot_and_manual_resolve_same_five_constructors(self):
        req_text = (
            "NEED_METHODS:\n"
            f"{self.rel_ctrl}::SalesProdController.SalesProdController\n"
            f"{self.rel_sales_db}::SalesDbContext.SalesDbContext\n"
            f"{self.rel_card_db}::CardDataServerContext.CardDataServerContext\n"
        )
        found_m, miss_m = self.app._extract_and_resolve_requested_methods(
            req_text, self.app.active_project, self.app.files_cache, self.app.struct_cache
        )
        self.assertEqual(miss_m, [])
        self.assertEqual(len(found_m), 5)

        bt = "`" * 3
        md_req = (
            f"{bt}text\n"
            "**NEED_METHODS:**\n"
            f"- `{self.rel_ctrl}::SalesProdController.SalesProdController`\n"
            f"- `{self.rel_sales_db}::SalesDbContext.SalesDbContext`\n"
            f"- `{self.rel_card_db}::CardDataServerContext.CardDataServerContext`\n"
            f"{bt}\n"
        )
        found_md, miss_md = self.app._extract_and_resolve_requested_methods(
            md_req, self.app.active_project, self.app.files_cache, self.app.struct_cache
        )
        self.assertEqual(miss_md, [])
        self.assertEqual(
            [(it["rel_path"], it["start"], it["end"]) for it in found_md],
            [(it["rel_path"], it["start"], it["end"]) for it in found_m],
        )

        self.app._clipboard_text = req_text
        self.app.collect_requested_methods_from_clipboard()
        self.assertIn("СОБРАНО МЕТОДОВ ИЗ ОТВЕТА ИИ: 5 шт. | Не найдено: 0", self.app.log_box.content)

    def test_resolve_ctor_alias_generic_and_overloads(self):
        req_text = (
            "**NEED_METHODS:**\n"
            f"- `{self.rel_ctrl}::SalesProdController.ctor()`\n"
            f"- `{self.rel_ctrl}::SalesProdController.GetItem<T>(string)`\n"
            f"- `{self.rel_ctrl}::SalesProdController.Export`\n"
        )
        found_m, miss_m = self.app._extract_and_resolve_requested_methods(
            req_text, self.app.active_project, self.app.files_cache, self.app.struct_cache
        )
        self.assertEqual(miss_m, [])
        self.assertEqual(len(found_m), 4)
        raw_names = [it["raw_name"] for it in found_m]
        self.assertIn("SalesProdController", raw_names)
        self.assertIn("GetItem", raw_names)
        self.assertEqual(raw_names.count("Export"), 2)

    def test_resolve_explicit_pair_arrow_and_single_colon(self):
        req_text = (
            "NEED_METHODS:\n"
            f"{self.rel_ctrl} -> SalesProdController.Index\n"
            f"{self.rel_sales_db}: SalesDbContext.SalesDbContext\n"
        )
        found_m, miss_m = self.app._extract_and_resolve_requested_methods(
            req_text, self.app.active_project, self.app.files_cache, self.app.struct_cache
        )
        self.assertEqual(miss_m, [])
        self.assertEqual(len(found_m), 3)

    def test_resolve_requested_file_in_keys_and_disambiguation(self):
        keys = list(self.app.files_cache.keys())
        self.assertEqual(
            self.app._resolve_requested_file_in_keys(
                r".\WebAppStolov\Data\SalesDbContext.cs", keys, "webappstolov", None, None, set()
            ),
            self.rel_sales_db,
        )
        self.assertEqual(
            self.app._resolve_requested_file_in_keys(
                "webappstolov/data/salesdbcontext.cs", keys, "webappstolov", None, None, set()
            ),
            self.rel_sales_db,
        )
        self.assertEqual(
            self.app._resolve_requested_file_in_keys(
                "Helper.cs", keys, "webappstolov", "WebAppStolov/Data", None, set()
            ),
            self.rel_helper_data,
        )
        self.assertEqual(
            self.app._resolve_requested_file_in_keys(
                "Helper.cs", keys, "webappstolov", None, None, {"controllers"}
            ),
            self.rel_helper_ctrl,
        )

    def test_extract_and_resolve_requested_files_markdown_and_stem(self):
        bt = "`" * 3
        raw = (
            f"{bt}text\n"
            "**NEED_FILES:**\n"
            "- `WebAppStolov\\Controllers\\SalesProdController.cs`\n"
            "- SalesDbContext\n"
            "- MissingFile.cs\n"
            f"{bt}\n"
        )
        found_f, miss_f = self.app._extract_and_resolve_requested_files(
            raw, self.app.active_project, self.app.files_cache, self.app.struct_cache
        )
        self.assertEqual(found_f, [self.rel_ctrl, self.rel_sales_db])
        self.assertEqual(miss_f, ["MissingFile.cs"])

    def test_fallback_scan_finds_method_with_empty_struct_cache(self):
        found_m, miss_m = self.app._extract_and_resolve_requested_methods(
            f"NEED_METHODS:\n{self.rel_ctrl}::SalesProdController.Index\n",
            self.app.active_project,
            self.app.files_cache,
            {self.rel_ctrl: []},
        )
        self.assertEqual(miss_m, [])
        self.assertEqual(len(found_m), 1)
        self.assertEqual(found_m[0]["raw_name"], "Index")


SAMPLE_PY_WITH_DEC = (
    "@my_decorator\n"
    "def broken(x):\n"
    "    y = x + 1\n"
    "    return unknown_var + y\n"
    "\n"
    "top_val = 42\n"
)

SAMPLE_CS_WITH_ATTR = (
    "namespace Demo\n"
    "{\n"
    "    public class Svc\n"
    "    {\n"
    "        [HttpGet]\n"
    "        public string Run()\n"
    "        {\n"
    "            return missingVar;\n"
    "        }\n"
    "    }\n"
    "}\n"
)


class TestVerifyErrorsAutoSendItem4(unittest.TestCase):
    def setUp(self):
        self.rel_py = "app.py"
        self.rel_cs = "Demo/Svc.cs"
        files = {
            self.rel_py: SAMPLE_PY_WITH_DEC,
            self.rel_cs: SAMPLE_CS_WITH_ATTR,
        }
        struct = {
            self.rel_py: main.parse_code_structure(SAMPLE_PY_WITH_DEC, ".py"),
            self.rel_cs: main.parse_code_structure(SAMPLE_CS_WITH_ATTR, ".cs"),
        }
        self.app = make_test_app(files_cache=files, struct_cache=struct)
        self.app._autopilot_fail_step = MagicMock()
        self.app._autopilot_enqueue_prompt = MagicMock()
        self.app._autopilot_complete_current_step = MagicMock()
        self.app.stop_project = MagicMock()
        self.app._wants_commit_block = lambda: False
        self.app._set_active_steps([
            {
                "id": "st1",
                "num": "1",
                "title": "Исправить сборку",
                "methods": [],
                "files": [],
                "status": "running",
                "error": "",
            }
        ])
        self.app._autopilot_running = True
        self.app._autopilot_step_idx = 0

    def test_format_short_errors_summary_uses_message_and_fallback_rc(self):
        self.app.build_errors = [
            {"code": "CS0103", "file": self.rel_cs, "line": 8, "col": 20, "message": "Name missingVar does not exist"},
            {"code": "EXCEPTION", "file": "", "line": 0, "col": 0, "msg": "Boom"},
            {"code": "CS0029", "file": self.rel_cs, "line": 9, "col": 1, "message": "Cannot convert"},
            {"code": "CS9999", "file": self.rel_cs, "line": 10, "col": 1, "message": "Should be capped"},
        ]
        summary = self.app._format_short_errors_summary(1)
        self.assertIn(f"CS0103 {self.rel_cs}:8 Name missingVar does not exist", summary)
        self.assertIn("EXCEPTION Boom", summary)
        self.assertNotIn("EXCEPTION :0", summary)
        self.assertNotIn("CS9999", summary)

        self.app.build_errors = []
        self.assertEqual(self.app._format_short_errors_summary(2), "код выхода 2")
        self.assertEqual(self.app._format_short_errors_summary(), "неизвестная ошибка")

    def test_get_enclosing_method_includes_decorators_attributes_and_fallback(self):
        py_lbl, py_code = self.app._get_enclosing_method_for_error(self.rel_py, 4)
        self.assertIn("Функция broken() (стр. 1-4)", py_lbl)
        self.assertTrue(py_code.startswith("@my_decorator"))
        self.assertIn("return unknown_var + y", py_code)

        cs_lbl, cs_code = self.app._get_enclosing_method_for_error(self.rel_cs, 8)
        self.assertIn("Метод Svc.Run()", cs_lbl)
        self.assertIn("[HttpGet]", cs_code)
        self.assertIn("return missingVar;", cs_code)

        fb_lbl, fb_code = self.app._get_enclosing_method_for_error(self.rel_py, 6)
        self.assertIn("Фрагмент файла", fb_lbl)
        self.assertIn("top_val = 42", fb_code)

    def test_build_errors_prompt_deduplicates_snippets_and_uses_console_tail(self):
        self.app.build_errors = [
            {"code": "CS0103", "file": self.rel_cs, "line": 8, "col": 20, "message": "err one"},
            {"code": "CS0104", "file": self.rel_cs, "line": 8, "col": 20, "message": "err two"},
        ]
        prompt = self.app._build_errors_prompt_for_ai(
            stage_label="сборке проекта",
            step_info="Шаг 1: Тест",
            attempt_num=1,
            max_attempts=3,
            include_reply_rules=True,
        )
        self.assertIn("авто-попытка исправления 1/3", prompt)
        self.assertIn("Ошибочная строка #8: return missingVar;", prompt)
        self.assertEqual(prompt.count(f"FILE: {self.rel_cs}"), 1)
        self.assertIn("```csharp", prompt)
        self.assertIn("SEARCH/REPLACE", prompt)

        self.app.build_errors = []
        self.app.log_box.content = "line 1\nfatal linker failure\nexit 1\n"
        tail_prompt = self.app._build_errors_prompt_for_ai(
            stage_label="сборке проекта",
            fallback_summary="код выхода 1",
            include_reply_rules=False,
        )
        self.assertIn("Детали сбоя: код выхода 1", tail_prompt)
        self.assertIn("Последние строки консоли:", tail_prompt)
        self.assertIn("fatal linker failure", tail_prompt)

    def test_autopilot_send_verify_errors_limit_three_attempts(self):
        self.app.build_errors = [
            {"code": "CS0103", "file": self.rel_cs, "line": 8, "col": 20, "message": "missingVar"},
        ]
        for expected in (1, 2, 3):
            ok = self.app._autopilot_send_verify_errors_to_ai("сборке проекта", "CS0103 missingVar")
            self.assertTrue(ok)
            self.assertEqual(self.app._autopilot_verify_fix_attempts, expected)
            self.assertEqual(self.app._autopilot_phase, "waiting_ai")

        self.app._autopilot_fail_step.assert_not_called()
        self.assertEqual(self.app._autopilot_enqueue_prompt.call_count, 3)

        ok_fourth = self.app._autopilot_send_verify_errors_to_ai("сборке проекта", "CS0103 missingVar")
        self.assertFalse(ok_fourth)
        self.assertEqual(self.app._autopilot_verify_fix_attempts, 0)
        self.app._autopilot_fail_step.assert_called_once()
        self.assertIn("после 3 авто-попыток", self.app._autopilot_fail_step.call_args[0][0])

    def test_autopilot_start_verification_sends_build_errors_to_ai(self):
        captured = {}

        def fake_run(cmd, cwd, title, is_run=False, open_browser=True, on_finished=None, on_run_ready=None):
            captured["on_finished"] = on_finished

        self.app._find_run_target = lambda: ("dotnet", "C:/proj/Demo.csproj", "C:/proj")
        self.app._run_background_cmd = fake_run

        self.app._autopilot_start_verification()
        self.assertEqual(self.app._autopilot_phase, "verifying_build")

        self.app.build_errors = [
            {"code": "CS0103", "file": self.rel_cs, "line": 8, "col": 20, "message": "Missing var"},
        ]
        captured["on_finished"](1, 1)

        self.app._autopilot_fail_step.assert_not_called()
        self.assertEqual(self.app._autopilot_phase, "waiting_ai")
        self.app._autopilot_enqueue_prompt.assert_called_once()
        sent = self.app._autopilot_enqueue_prompt.call_args[0][0]
        self.assertIn("Missing var", sent)
        self.assertIn("return missingVar;", sent)

    def test_autopilot_start_run_smoke_test_sends_runtime_errors_to_ai(self):
        captured = {}

        def fake_run(cmd, cwd, title, is_run=False, open_browser=True, on_finished=None, on_run_ready=None):
            captured["on_finished"] = on_finished

        self.app._run_background_cmd = fake_run
        self.app._autopilot_start_run_smoke_test("python", "C:/proj/app.py", "C:/proj")
        self.assertEqual(self.app._autopilot_phase, "verifying_run")

        self.app.build_errors = [
            {"code": "PYTHON", "file": self.rel_py, "line": 4, "col": 0, "message": "NameError: unknown_var"},
        ]
        captured["on_finished"](1, 1)

        self.app._autopilot_fail_step.assert_not_called()
        self.assertEqual(self.app._autopilot_phase, "waiting_ai")
        self.app._autopilot_enqueue_prompt.assert_called_once()
        self.assertIn("запуске проекта", self.app._autopilot_enqueue_prompt.call_args[0][0])
        self.assertIn("NameError: unknown_var", self.app._autopilot_enqueue_prompt.call_args[0][0])

        # Проверяем путь завершения по таймеру при наличии накопленных build_errors
        self.app._autopilot_enqueue_prompt.reset_mock()
        self.app._autopilot_phase = "verifying_run"
        self.app.after.reset_mock()
        self.app._autopilot_start_run_smoke_test("python", "C:/proj/app.py", "C:/proj")
        timer_cb = self.app.after.call_args[0][1]
        self.app.build_errors = [
            {"code": "EXCEPTION", "file": "", "line": 0, "col": 0, "message": "Runtime crash"},
        ]
        timer_cb()

        self.app.stop_project.assert_called_with(silent=True)
        self.app._autopilot_complete_current_step.assert_not_called()
        self.app._autopilot_enqueue_prompt.assert_called_once()
        self.assertIn("Runtime crash", self.app._autopilot_enqueue_prompt.call_args[0][0])


class _SyncThread:
    def __init__(self, target=None, daemon=None, args=(), kwargs=None):
        self._target = target
        self._args = args
        self._kwargs = kwargs or {}

    def start(self):
        if self._target:
            self._target(*self._args, **self._kwargs)


class TestLogTabsItem5(unittest.TestCase):
    def setUp(self):
        self.app = make_test_app()
        self.app._log_panes = {
            "log": DummyLabel(),
            "build": DummyLabel(),
            "run": DummyLabel(),
        }
        self.app._log_tab_btns = {
            "log": DummyLabel("Лог"),
            "build": DummyLabel("Сборка"),
            "run": DummyLabel("Запуск"),
        }
        self.app.stop_project = MagicMock()
        self.app.after = lambda ms, fn=None: fn() if callable(fn) else None
        self.app._switch_log_tab("log")

    def test_switch_tab_and_clear_only_active(self):
        self.app.log_write("main msg\n", target="log")
        self.app.log_write("build msg\n", target="build")
        self.app.log_write("run msg\n", target="run")

        self.app._switch_log_tab("build")
        self.assertEqual(self.app._active_log_tab, "build")
        self.assertTrue(self.app._log_panes["build"].winfo_ismapped())
        self.assertFalse(self.app._log_panes["log"].winfo_ismapped())
        self.assertFalse(self.app._log_panes["run"].winfo_ismapped())
        self.assertEqual(self.app._log_tab_btns["build"].opts["bg"], "#5c5218")
        self.assertEqual(self.app._log_tab_btns["log"].opts["bg"], "#23252a")

        self.app.clear_log()
        self.assertEqual(self.app.build_log_box.content, "")
        self.assertIn("main msg", self.app.log_box.content)
        self.assertIn("run msg", self.app.run_log_box.content)

        self.app.clear_log("run")
        self.assertEqual(self.app.run_log_box.content, "")
        self.assertIn("main msg", self.app.log_box.content)

        self.app._switch_log_tab("unknown_tab")
        self.assertEqual(self.app._active_log_tab, "log")

    def test_parse_process_line_routes_build_and_run_separately(self):
        self.app._resolve_abs_to_rel = lambda p, b: "App/Foo.cs"
        self.app._parse_process_line("App/Foo.cs(10,5): error CS0103: Missing\n", "C:/proj", is_run=False)
        self.assertIn("CS0103", self.app.build_log_box.content)
        self.assertEqual(self.app.run_log_box.content, "")
        self.assertEqual(self.app.log_box.content, "")
        self.assertEqual(len(self.app.build_errors), 1)

        self.app._parse_process_line("Build succeeded.\n", "C:/proj", is_run=False)
        self.assertIn("Build succeeded.", self.app.build_log_box.content)
        self.assertEqual(self.app.build_log_box.tags[-1][1], ("log_ok",))

        ready = MagicMock()
        self.app._parse_process_line(
            "Now listening on: http://localhost:5000\n",
            "C:/proj",
            is_run=True,
            open_browser=False,
            on_run_ready=ready,
        )
        self.assertIn("http://localhost:5000", self.app.run_log_box.content)
        self.assertNotIn("http://localhost:5000", self.app.build_log_box.content)
        self.assertEqual(self.app.log_box.content, "")
        ready.assert_called_once_with("http://localhost:5000")

    def test_run_background_cmd_switches_tab_and_isolates_output(self):
        def make_proc(lines, rc=0):
            proc = MagicMock()
            proc.stdout = io.StringIO("".join(lines))
            proc.wait.return_value = rc
            return proc

        with patch.object(main.threading, "Thread", _SyncThread), \
             patch.object(main.subprocess, "Popen", return_value=make_proc(["Build succeeded.\n"], 0)):
            self.app._run_background_cmd(["dotnet", "build"], "C:/proj", "BuildApp", is_run=False)

        self.assertEqual(self.app._active_log_tab, "build")
        self.assertIn("BuildApp", self.app.build_log_box.content)
        self.assertIn("Build succeeded.", self.app.build_log_box.content)
        self.assertIn("Готово (код выхода: 0)", self.app.build_log_box.content)
        self.assertEqual(self.app.run_log_box.content, "")
        self.assertEqual(self.app.log_box.content, "")

        with patch.object(main.threading, "Thread", _SyncThread), \
             patch.object(main.subprocess, "Popen", return_value=make_proc(["Now listening on: http://localhost:5001\n"], 0)):
            self.app._run_background_cmd(["python", "app.py"], "C:/proj", "RunApp", is_run=True, open_browser=False)

        self.assertEqual(self.app._active_log_tab, "run")
        self.assertIn("RunApp", self.app.run_log_box.content)
        self.assertIn("http://localhost:5001", self.app.run_log_box.content)
        self.assertNotIn("http://localhost:5001", self.app.build_log_box.content)
        self.assertEqual(self.app.log_box.content, "")

    def test_run_background_cmd_file_not_found_logs_to_target_tab(self):
        with patch.object(main.threading, "Thread", _SyncThread), \
             patch.object(main.subprocess, "Popen", side_effect=FileNotFoundError()):
            self.app._run_background_cmd(["no_such_bin"], "C:/proj", "RunMissing", is_run=True)

        self.assertEqual(self.app._active_log_tab, "run")
        self.assertIn("no_such_bin", self.app.run_log_box.content)
        self.assertEqual(self.app.build_log_box.content, "")
        self.assertEqual(self.app.build_errors[0]["code"], "ENV")

    def test_run_ef_sequence_routes_to_build_tab(self):
        proc = MagicMock()
        proc.stdout = io.StringIO("Done.\n")
        proc.wait.return_value = 0

        with patch.object(main.threading, "Thread", _SyncThread), \
             patch.object(main.subprocess, "Popen", return_value=proc):
            self.app._run_ef_sequence([("Apply Mig", ["dotnet", "ef", "database", "update"])], "C:/proj")

        self.assertEqual(self.app._active_log_tab, "build")
        self.assertIn("ЗАПУСК EF CORE МИГРАЦИИ", self.app.build_log_box.content)
        self.assertIn("Apply Mig", self.app.build_log_box.content)
        self.assertIn("EF Core: все шаги завершены успешно!", self.app.build_log_box.content)
        self.assertEqual(self.app.run_log_box.content, "")
        self.assertEqual(self.app.log_box.content, "")


class TestBrowserUrlTokensAndLaunchItem6(unittest.TestCase):
    def setUp(self):
        self.app = make_test_app(active_project="C:/proj/AppA")
        self.app.after = lambda ms, fn=None: fn() if callable(fn) else None

    def test_is_permanent_aistudio_chat_url(self):
        self.assertTrue(self.app._is_permanent_aistudio_chat_url("https://aistudio.google.com/prompts/1AbCdEfGhIjKl"))
        self.assertTrue(self.app._is_permanent_aistudio_chat_url("https://aistudio.google.com/app/prompts/123456_abc-XYZ"))
        self.assertFalse(self.app._is_permanent_aistudio_chat_url("https://aistudio.google.com/prompts/new_chat"))
        self.assertFalse(self.app._is_permanent_aistudio_chat_url("https://aistudio.google.com/prompts/new_chat?model=x"))
        self.assertFalse(self.app._is_permanent_aistudio_chat_url("https://aistudio.google.com/prompts/ab"))

    def test_record_project_chat_url_isolation_and_force(self):
        u1 = "https://aistudio.google.com/prompts/chatProjectA1"
        u2 = "https://aistudio.google.com/prompts/chatProjectA2"
        ub = "https://aistudio.google.com/prompts/chatProjectB1"

        self.assertFalse(self.app._record_project_chat_url("https://example.com/prompts/123456"))
        self.assertTrue(self.app._record_project_chat_url(u1, force=False))
        self.assertEqual(self.app._get_active_project_chat_url(), u1)
        self.app._save_config.assert_called_once()

        self.assertFalse(self.app._record_project_chat_url(u2, force=False))
        self.assertEqual(self.app._get_active_project_chat_url(), u1)

        self.assertTrue(self.app._record_project_chat_url(u2, force=True))
        self.assertEqual(self.app._get_active_project_chat_url(), u2)

        self.app.active_project = "C:/proj/AppB"
        self.assertTrue(self.app._record_project_chat_url(ub, force=False))
        self.assertEqual(self.app._get_active_project_chat_url(), ub)

        self.app.active_project = "C:/proj/AppA"
        self.assertEqual(self.app._get_active_project_chat_url(), u2)

    def test_on_browser_telemetry_warns_once_above_700k_and_resets(self):
        url = "https://aistudio.google.com/prompts/chatWarnTest1"
        self.app._on_browser_telemetry("t1", url, 400_000)
        self.assertEqual(self.app._browser_current_tokens, 400_000)
        self.assertEqual(self.app._get_active_project_chat_url(), url)
        self.assertNotIn("700 000", self.app.log_box.content)

        self.app._on_browser_telemetry("t1", url, 705_000)
        self.assertEqual(self.app.log_box.content.count("ТОКЕНЫ AI STUDIO"), 1)
        self.assertIn("705 000", self.app.log_box.content)
        self.assertIn("705 000", self.app.status_var.get())

        # Повторное обновление >= 700k на том же URL не спамит предупреждением
        self.app._on_browser_telemetry("t1", url, 720_000)
        self.assertEqual(self.app.log_box.content.count("ТОКЕНЫ AI STUDIO"), 1)

        # Снижение ниже 700k сбрасывает флаг предупреждения
        self.app._on_browser_telemetry("t1", url, 200_000)
        self.assertEqual(self.app._browser_token_warn_url, "")
        self.app._on_browser_telemetry("t1", url, -1)
        self.assertEqual(self.app._browser_current_tokens, 200_000)

        # Смена URL с токенами -1 сбрасывает старое значение
        self.app._on_browser_telemetry("t1", "https://aistudio.google.com/prompts/otherChat99", -1)
        self.assertEqual(self.app._browser_current_tokens, -1)

    def test_new_chat_command_and_url_recording_lifecycle(self):
        old_url = "https://aistudio.google.com/prompts/oldChat12345"
        self.app._browser_current_url = old_url
        self.app._record_project_chat_url(old_url, force=True)

        cmd_id = self.app.request_browser_new_chat()
        self.assertTrue(self.app._browser_new_chat_pending)
        self.assertEqual(self.app._browser_pending_cmd["id"], cmd_id)
        self.assertEqual(self.app._browser_pending_cmd["type"], "new_chat")

        self.app._on_browser_new_chat_url("https://aistudio.google.com/prompts/new_chat", is_final=False, cmd_id=cmd_id, tokens=-1)
        self.assertEqual(self.app._get_active_project_chat_url(), "https://aistudio.google.com/prompts/new_chat")
        self.assertEqual(self.app._browser_current_tokens, 0)
        self.assertTrue(self.app._browser_new_chat_pending)

        perm_url = "https://aistudio.google.com/prompts/newSavedChat77"
        self.app._on_browser_telemetry("t1", perm_url, 1500)
        self.assertFalse(self.app._browser_new_chat_pending)
        self.assertEqual(self.app._get_active_project_chat_url(), perm_url)
        self.assertIn("Новый диалог создан", self.app.log_box.content)
        self.assertIn("URL сохранён", self.app.log_box.content)
        self.assertIn("AppA #2", self.app.log_box.content)

    def test_find_browser_exe_and_is_process_running(self):
        with patch.object(main.os.path, "isfile", side_effect=lambda p: p.lower().endswith("chrome.exe")):
            exe_path, procs = self.app._find_browser_exe("Google Chrome")
            self.assertIsNotNone(exe_path)
            self.assertTrue(exe_path.lower().endswith("chrome.exe"))
            self.assertEqual(procs, ["chrome.exe"])

        with patch.object(main.os.path, "isfile", return_value=False):
            exe_path, procs = self.app._find_browser_exe("Google Chrome")
            self.assertIsNone(exe_path)
            self.assertEqual(procs, ["chrome.exe"])

        fake_proc = MagicMock()
        fake_proc.returncode = 0
        fake_proc.stdout = '"chrome.exe","1234","Console","1","50,000 K"\n'
        with patch.object(main.os, "name", "nt"), patch.object(main.subprocess, "run", return_value=fake_proc):
            self.assertTrue(self.app._is_process_running(["chrome.exe"]))
            self.assertFalse(self.app._is_process_running(["firefox.exe"]))

    def test_open_url_and_auto_launch_skip_when_running(self):
        saved_url = "https://aistudio.google.com/prompts/projectSaved1"
        self.app._record_project_chat_url(saved_url, force=True)
        self.app.selected_browser_var.set("Google Chrome")

        # 1. Если мост уже отвечает — не запускаем
        self.app._browser_last_ping = main.time.time()
        with patch.object(main.subprocess, "Popen") as popen_mock:
            self.assertFalse(self.app._open_url_in_selected_browser(saved_url, check_running=True))
            popen_mock.assert_not_called()

        # 2. Если процесс браузера уже запущен — не запускаем
        self.app._browser_last_ping = 0.0
        with patch.object(self.app, "_is_process_running", return_value=True), \
             patch.object(main.subprocess, "Popen") as popen_mock:
            self.assertFalse(self.app._open_url_in_selected_browser(saved_url, check_running=True))
            popen_mock.assert_not_called()

        # 3. Если браузер не запущен — запускаем выбранный exe с сохранённым URL
        with patch.object(self.app, "_is_process_running", return_value=False), \
             patch.object(self.app, "_find_browser_exe", return_value=(r"C:\Chrome\chrome.exe", ["chrome.exe"])), \
             patch.object(main.subprocess, "Popen") as popen_mock, \
             patch.object(main.threading, "Thread", _SyncThread):
            self.app._maybe_auto_launch_browser_on_start()
            popen_mock.assert_called_once_with([r"C:\Chrome\chrome.exe", saved_url], close_fds=True)

        # 4. Повторный вызов _maybe_auto_launch_browser_on_start не запускает браузер снова
        with patch.object(self.app, "_open_url_in_selected_browser") as open_mock:
            self.app._maybe_auto_launch_browser_on_start()
            open_mock.assert_not_called()

    def test_start_new_ai_dialog_online_and_offline(self):
        self.app._browser_last_ping = main.time.time()
        with patch.object(self.app, "_open_url_in_selected_browser") as open_mock:
            self.app.start_new_ai_dialog()
            self.assertIsNotNone(self.app._browser_pending_cmd)
            self.assertEqual(self.app._browser_pending_cmd["type"], "new_chat")
            open_mock.assert_not_called()

        self.app._browser_last_ping = 0.0
        self.app._browser_new_chat_pending = False
        with patch.object(self.app, "_open_url_in_selected_browser", return_value=True) as open_mock:
            self.app.start_new_ai_dialog()
            self.assertTrue(self.app._browser_new_chat_pending)
            open_mock.assert_called_once_with("https://aistudio.google.com/prompts/new_chat", check_running=False)


class TestHierarchicalStepsItem7(unittest.TestCase):
    def setUp(self):
        self.app = make_test_app()

    def test_num_parsing_stripping_and_depth(self):
        self.assertEqual(self.app._parse_step_num_tuple("1.1.3"), (1, 1, 3))
        self.assertEqual(self.app._parse_step_num_tuple("10"), (10,))
        self.assertEqual(self.app._parse_step_num_tuple("bad"), ())
        self.assertEqual(self.app._parse_step_num_tuple(""), ())

        self.assertEqual(self.app._strip_step_num_prefix("[1.2.3] Заголовок"), "Заголовок")
        self.assertEqual(self.app._strip_step_num_prefix("Без префикса"), "Без префикса")

        self.assertEqual(self.app._get_step_num(0, {"num": "1.2", "title": "[9.9] X"}), "1.2")
        self.assertEqual(self.app._get_step_num(0, {"title": "[2.1] X"}), "2.1")
        self.assertEqual(self.app._get_step_num(2, {"title": "Без номера"}), "3")

        self.assertEqual(self.app._step_depth("1"), 0)
        self.assertEqual(self.app._step_depth("1.1"), 1)
        self.assertEqual(self.app._step_depth("1.1.3"), 2)
        self.assertEqual(self.app._step_depth(""), 0)

    def test_normalize_steps_nums_handles_mixed_legacy_steps(self):
        steps = [
            {"title": "Первый"},
            {"num": "1.1", "title": "[1.1] Подшаг"},
            {"title": "Второй"},
        ]
        norm = self.app._normalize_steps_nums(steps)
        self.assertEqual([s["num"] for s in norm], ["1", "1.1", "2"])
        self.assertEqual(norm[1]["title"], "Подшаг")

    def test_insert_step_into_hierarchy_substeps_and_collision_shift(self):
        base = [
            {"id": "a", "num": "1", "title": "Root 1"},
            {"id": "b", "num": "1.1", "title": "Sub 1.1"},
            {"id": "c", "num": "1.1.1", "title": "Sub 1.1.1"},
            {"id": "d", "num": "1.2", "title": "Sub 1.2"},
            {"id": "e", "num": "2", "title": "Root 2"},
        ]
        res = self.app._insert_step_into_hierarchy(base, {"id": "n1", "title": "Deep 1.1.3"}, "1.1.3")
        self.assertEqual([s["num"] for s in res], ["1", "1.1", "1.1.1", "1.1.3", "1.2", "2"])
        self.assertEqual(res[3]["title"], "Deep 1.1.3")

        base_col = [
            {"id": "1", "num": "1", "title": "R1"},
            {"id": "11", "num": "1.1", "title": "S11"},
            {"id": "12", "num": "1.2", "title": "Old12"},
            {"id": "121", "num": "1.2.1", "title": "Old121"},
            {"id": "13", "num": "1.3", "title": "Old13"},
            {"id": "2", "num": "2", "title": "R2"},
            {"id": "21", "num": "2.1", "title": "S21"},
        ]
        shifted = self.app._insert_step_into_hierarchy(base_col, {"id": "new12", "title": "New12"}, "1.2")
        self.assertEqual(
            [(s["num"], s["title"]) for s in shifted],
            [
                ("1", "R1"),
                ("1.1", "S11"),
                ("1.2", "New12"),
                ("1.3", "Old12"),
                ("1.3.1", "Old121"),
                ("1.4", "Old13"),
                ("2", "R2"),
                ("2.1", "S21"),
            ],
        )

        appended = self.app._insert_step_into_hierarchy(shifted, {"id": "tail", "title": "Tail"}, "")
        self.assertEqual(appended[-1]["num"], "3")
        self.assertEqual(appended[-1]["title"], "Tail")

    def test_renumber_steps_after_move_preserves_depth_and_clamps_orphan(self):
        swapped = [
            {"num": "1", "title": "A"},
            {"num": "1.2", "title": "C"},
            {"num": "1.1", "title": "B"},
            {"num": "2", "title": "D"},
        ]
        renum = self.app._renumber_steps_after_move(swapped)
        self.assertEqual([(s["num"], s["title"]) for s in renum], [("1", "A"), ("1.1", "C"), ("1.2", "B"), ("2", "D")])

        orphan = [
            {"num": "1.1.3", "title": "Orphan"},
            {"num": "1", "title": "Root"},
        ]
        renum_orphan = self.app._renumber_steps_after_move(orphan)
        self.assertEqual([(s["num"], s["title"]) for s in renum_orphan], [("1", "Orphan"), ("2", "Root")])

    def test_merge_steps_without_deleting_shifts_new_plan(self):
        existing = [
            {"id": "o1", "num": "1", "title": "Old1", "methods": [], "files": [], "status": "done", "error": ""},
            {"id": "o2", "num": "2", "title": "Old2", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        incoming = [
            {"id": "n1", "num": "1", "title": "New1", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "n11", "num": "1.1", "title": "NewSub", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "n2", "num": "2", "title": "New2", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        merged, added = self.app._merge_steps_without_deleting(existing, incoming)
        self.assertEqual([s["num"] for s in merged], ["1", "2", "3", "3.1", "4"])
        self.assertEqual(merged[0]["status"], "done")
        self.assertEqual(merged[0]["title"], "Old1")
        self.assertEqual([s["num"] for s in added], ["3", "3.1", "4"])

    def test_merge_steps_inserts_substeps_under_existing_parents_and_dedups(self):
        existing = [
            {"id": "1", "num": "1", "title": "P1", "methods": [], "files": [], "status": "done", "error": ""},
            {"id": "11", "num": "1.1", "title": "P11", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "12", "num": "1.2", "title": "P12", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "2", "num": "2", "title": "P2", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        sub_only = [
            {"id": "s113", "num": "1.1.3", "title": "DeepSub", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        merged, added = self.app._merge_steps_without_deleting(existing, sub_only)
        self.assertEqual([s["num"] for s in merged], ["1", "1.1", "1.1.3", "1.2", "2"])
        self.assertEqual(len(added), 1)

        base_top = [
            {"id": "1", "num": "1", "title": "P1", "methods": [], "files": [], "status": "done", "error": ""},
            {"id": "2", "num": "2", "title": "P2", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        mixed = [
            {"id": "m1", "num": "1", "title": "P1", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "m11", "num": "1.1", "title": "New11", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "m12", "num": "1.2", "title": "New12", "methods": [], "files": [], "status": "pending", "error": ""},
            {"id": "m2", "num": "2", "title": "P2", "methods": [], "files": [], "status": "pending", "error": ""},
        ]
        merged_mix, added_mix = self.app._merge_steps_without_deleting(base_top, mixed)
        self.assertEqual([s["num"] for s in merged_mix], ["1", "1.1", "1.2", "2"])
        self.assertEqual(merged_mix[0]["status"], "done")
        self.assertEqual([s["num"] for s in added_mix], ["1.1", "1.2"])

        dup_merged, dup_added = self.app._merge_steps_without_deleting(base_top, base_top)
        self.assertEqual(len(dup_merged), 2)
        self.assertEqual(dup_added, [])

    def test_format_step_tree_label_indentation_and_clean_title(self):
        lbl0, tag0 = self.app._format_step_tree_label(
            0,
            {"num": "1", "title": "[1] Root", "status": "done", "methods": ["a.py::F"], "files": ["a.py"], "elapsed_sec": 65},
        )
        self.assertEqual(tag0, "step_done")
        self.assertEqual(lbl0, "🟢 1. [⏱ 1м 05с] Root [🔧1 📄1]")

        lbl1, tag1 = self.app._format_step_tree_label(1, {"num": "1.2", "title": "[1.2] Child", "status": "pending"})
        self.assertEqual(tag1, "step_pending")
        self.assertEqual(lbl1, "  ↳ ⬜ 1.2. Child")

        lbl2, tag2 = self.app._format_step_tree_label(2, {"num": "1.1.3", "title": "[1.1.3] GrandChild", "status": "error"})
        self.assertEqual(tag2, "step_error")
        self.assertTrue(lbl2.startswith("    ↳ 🔴 1.1.3. "))
        self.assertIn("GrandChild", lbl2)
        self.assertNotIn("[1.1.3]", lbl2)


class TestRegressionsItem8(unittest.TestCase):
    def setUp(self):
        self.app = make_test_app()

    def test_get_conflicted_files_ignores_string_literals_and_finds_real_hunk(self):
        lt7 = "<" * 7
        eq7 = "=" * 7
        gt7 = ">" * 7
        with tempfile.TemporaryDirectory() as tmp_dir:
            fake_path = os.path.join(tmp_dir, "fake_main.py")
            with open(fake_path, "w", encoding="utf-8") as f:
                f.write(
                    f'if "{lt7} " in txt and "\\n{eq7}\\n" in txt and "{gt7} " in txt:\n'
                    "    pass\n"
                    f"{eq7}\n"
                )
            real_path = os.path.join(tmp_dir, "real_conflict.py")
            with open(real_path, "w", encoding="utf-8") as f:
                f.write(f"{lt7} HEAD\nold\n{eq7}\nnew\n{gt7} origin/main\n")

            self.app._run_git = lambda args, cwd=None, timeout=12: (
                0,
                " M fake_main.py\n M real_conflict.py\nUU unmerged.cs\n",
            )
            found = self.app._get_conflicted_files(tmp_dir)

        self.assertNotIn(("fake_main.py", "UU"), found)
        self.assertIn(("real_conflict.py", "UU"), found)
        self.assertIn(("unmerged.cs", "UU"), found)

    def test_apply_from_clipboard_ignores_long_equals_banner(self):
        eq75 = "=" * 75
        s_tag = "<" * 7 + " SEARCH"
        d_tag = "=" * 7
        r_tag = ">" * 7 + " REPLACE"
        orig_text = f'GUIDE = f"""{eq75}\nTITLE v4.7\n{eq75}\nOLD BODY\n"""\n'

        with tempfile.TemporaryDirectory() as tmp_dir:
            g_path = os.path.join(tmp_dir, "guide.py")
            with open(g_path, "w", encoding="utf-8") as f:
                f.write(orig_text)

            self.app.projects = [tmp_dir]
            self.app.active_project = tmp_dir
            self.app.files_cache = {"guide.py": orig_text}
            self.app._append_to_changes_file = MagicMock()
            self.app._add_pending_push_item = MagicMock()
            self.app.open_changes_log_here = MagicMock()
            self.app._wants_commit_block = lambda: False

            clip = (
                "FILE: guide.py\n"
                f"{s_tag}\n"
                f'GUIDE = f"""{eq75}\nTITLE v4.7\n{eq75}\nOLD BODY\n"""\n'
                f"{d_tag}\n"
                f'GUIDE = f"""{eq75}\nTITLE v4.8\n{eq75}\nNEW BODY\n"""\n'
                f"{r_tag}\n"
            )
            res = self.app.apply_from_clipboard(is_auto=False, direct_text=clip)
            self.assertEqual(res["applied"], 1)
            self.assertEqual(res["failed"], 0)
            with open(g_path, "r", encoding="utf-8") as f:
                updated = f.read()
            self.assertIn("TITLE v4.8", updated)
            self.assertIn("NEW BODY", updated)
            self.assertIn(eq75, updated)
            self.assertNotIn("TITLE v4.7", updated)

            trunc_clip = f"FILE: guide.py\n{s_tag}\n{eq75}\nBODY\n"
            res_trunc = self.app.apply_from_clipboard(is_auto=False, direct_text=trunc_clip)
            self.assertEqual(res_trunc["applied"], 0)
            self.assertEqual(res_trunc["failed"], 1)
            self.assertIn("оборвался", res_trunc["errors"][0])

    def test_detect_ctrl_action_russian_and_english_layouts(self):
        with patch.object(main.os, "name", "nt"):
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=67, keysym="cyrillic_es")), "copy")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=86, keysym="cyrillic_em")), "paste")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=88, keysym="cyrillic_che")), "cut")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=65, keysym="cyrillic_ef")), "select_all")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=90, keysym="cyrillic_ya")), "undo")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=89, keysym="cyrillic_en")), "redo")

        with patch.object(main.os, "name", "posix"):
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="cyrillic_es")), "copy")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="cyrillic_em")), "paste")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="cyrillic_che")), "cut")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="cyrillic_ef")), "select_all")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="с")), "copy")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="м")), "paste")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="ч")), "cut")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="ф")), "select_all")
            self.assertEqual(self.app._detect_ctrl_action(SimpleNamespace(keycode=0, keysym="q")), "")

    def test_on_global_ctrl_key_handles_ru_and_avoids_en_double_action(self):
        fake_text = MagicMock(spec=main.tk.Text)
        self.app._apply_widget_ctrl_action = MagicMock(return_value="break")

        with patch.object(main.os, "name", "nt"):
            for kc, ks, expected in (
                (67, "cyrillic_es", "copy"),
                (86, "cyrillic_em", "paste"),
                (88, "cyrillic_che", "cut"),
                (65, "cyrillic_ef", "select_all"),
            ):
                self.app._apply_widget_ctrl_action.reset_mock()
                ev = SimpleNamespace(widget=fake_text, keycode=kc, keysym=ks, state=0x4)
                res = self.app._on_global_ctrl_key(ev)
                self.assertEqual(res, "break")
                self.app._apply_widget_ctrl_action.assert_called_once_with(fake_text, expected)

            for kc, ks in ((67, "c"), (86, "v"), (88, "x"), (90, "z"), (89, "y")):
                self.app._apply_widget_ctrl_action.reset_mock()
                ev = SimpleNamespace(widget=fake_text, keycode=kc, keysym=ks, state=0x4)
                self.assertIsNone(self.app._on_global_ctrl_key(ev))
                self.app._apply_widget_ctrl_action.assert_not_called()

            # Ctrl+A на английской раскладке тоже перехватывается для выделения всего текста
            self.app._apply_widget_ctrl_action.reset_mock()
            ev_a = SimpleNamespace(widget=fake_text, keycode=65, keysym="a", state=0x4)
            self.assertEqual(self.app._on_global_ctrl_key(ev_a), "break")
            self.app._apply_widget_ctrl_action.assert_called_once_with(fake_text, "select_all")

            # Ctrl+Shift, Ctrl+Alt и self.editor игнорируются в глобальном обработчике
            self.assertIsNone(self.app._on_global_ctrl_key(SimpleNamespace(widget=fake_text, keycode=67, keysym="cyrillic_es", state=0x5)))
            self.assertIsNone(self.app._on_global_ctrl_key(SimpleNamespace(widget=fake_text, keycode=67, keysym="cyrillic_es", state=0x20004)))
            self.assertIsNone(self.app._on_global_ctrl_key(SimpleNamespace(widget=self.app.editor, keycode=67, keysym="cyrillic_es", state=0x4)))


class TestProjectChatPinSwitchRenameItem9(unittest.TestCase):
    def setUp(self):
        self.app = make_test_app(active_project="C:/proj/AppA")
        self.app.after = MagicMock(return_value="after_id")

    def test_ensure_browser_cmd_queue_no_recursion_and_fifo_ack(self):
        del self.app._browser_cmd_queue
        del self.app._browser_cmd_seq
        del self.app._browser_pending_cmd
        self.app._ensure_browser_cmd_queue()
        self.assertEqual(self.app._browser_cmd_queue, [])
        self.assertIsNone(self.app._browser_pending_cmd)
        self.assertEqual(self.app._browser_cmd_seq, 0)

        id1 = self.app._enqueue_browser_command("switch_chat", url="https://aistudio.google.com/prompts/chatOne123")
        id2 = self.app._enqueue_browser_command(
            "rename_chat",
            url="https://aistudio.google.com/prompts/chatOne123",
            title="AppA #1",
        )
        self.assertEqual(len(self.app._browser_cmd_queue), 2)
        self.assertEqual(self.app._browser_pending_cmd["id"], id1)

        # Повторный switch_chat на тот же URL (даже с query) не дублируется
        id1_dup = self.app._enqueue_browser_command(
            "switch_chat",
            url="https://aistudio.google.com/prompts/chatOne123?foo=bar",
            target_tab="tab_x",
        )
        self.assertEqual(id1_dup, id1)
        self.assertEqual(len(self.app._browser_cmd_queue), 2)
        self.assertEqual(self.app._browser_cmd_queue[0]["target_tab"], "tab_x")

        # Подтверждение первой команды продвигает вторую в _browser_pending_cmd
        with self.app._browser_cmd_lock:
            cleared = self.app._ack_browser_cmd_locked(id1)
        self.assertEqual(cleared["id"], id1)
        self.assertEqual(self.app._browser_pending_cmd["id"], id2)
        self.assertEqual(self.app._browser_pending_cmd["type"], "rename_chat")

        # Команда new_chat очищает устаревшие switch_chat
        self.app._enqueue_browser_command("switch_chat", url="https://aistudio.google.com/prompts/chatTwo456")
        self.app._enqueue_browser_command("new_chat", url="https://aistudio.google.com/prompts/new_chat", title="AppA #2")
        self.assertFalse(any(c["type"] == "switch_chat" for c in self.app._browser_cmd_queue))

    def test_pin_chat_button_switches_to_label_and_updates_on_telemetry_and_reset(self):
        pinned_url = "https://aistudio.google.com/prompts/pinnedChat11"
        other_url = "https://aistudio.google.com/prompts/otherChat222"
        self.app._reflow_ribbon = MagicMock()
        self.app._ribbon_placed = True

        # 1. Нет открытого постоянного чата -> кнопка отключена, надпись скрыта
        self.app._refresh_project_chat_ui()
        self.assertTrue(self.app.pin_chat_btn.winfo_ismapped())
        self.assertFalse(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertEqual(self.app.pin_chat_btn.cget("state"), main.tk.DISABLED)
        self.assertEqual(self.app.open_chat_btn.cget("text"), "🔗 Чат")

        # 2. Открыт временный new_chat -> закрепить нельзя
        self.app._browser_current_url = "https://aistudio.google.com/prompts/new_chat"
        self.assertFalse(self.app.pin_current_project_chat())
        self.assertFalse(self.app._is_project_chat_pinned())

        # 3. Открыт постоянный незакреплённый чат -> кнопка активна
        self.app._browser_current_url = pinned_url
        self.app._record_project_chat_url(pinned_url, force=False)
        self.app._refresh_project_chat_ui()
        self.assertTrue(self.app.pin_chat_btn.winfo_ismapped())
        self.assertFalse(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertEqual(self.app.pin_chat_btn.cget("state"), main.tk.NORMAL)
        self.assertIn("Зафиксировать чат", self.app.pin_chat_btn.cget("text"))
        self.assertEqual(self.app.open_chat_btn.cget("text"), "🔗 Чат ✓")

        # 4. Закрепляем чат -> кнопка сменяется обычной надписью «Вы находитесь в чате проекта»
        self.assertTrue(self.app.pin_current_project_chat())
        self.assertTrue(self.app._is_project_chat_pinned())
        self.assertFalse(self.app.pin_chat_btn.winfo_ismapped())
        self.assertTrue(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertEqual(self.app.in_project_chat_lbl.cget("text"), "Вы находитесь в чате проекта")
        self.assertEqual(self.app.open_chat_btn.cget("text"), "🔗 Чат 📌")
        self.app._reflow_ribbon.assert_called()
        self.assertEqual(self.app._get_chat_title_for_url(pinned_url), "AppA #1")
        self.assertTrue(any(c["type"] == "rename_chat" and c["title"] == "AppA #1" for c in self.app._browser_cmd_queue))

        # 5. Тот же URL с query/fragment/trailing slash всё равно считается чатом проекта
        self.app._browser_current_url = pinned_url + "/?project=1#top"
        self.app._refresh_project_chat_ui()
        self.assertTrue(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertFalse(self.app.pin_chat_btn.winfo_ismapped())

        # 6. Телеметрия с другим чатом -> возвращается активная кнопка закрепления
        self.app._on_browser_telemetry("t1", other_url, 500)
        self.assertFalse(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertTrue(self.app.pin_chat_btn.winfo_ismapped())
        self.assertEqual(self.app.pin_chat_btn.cget("state"), main.tk.NORMAL)

        # 7. Возврат телеметрии на закреплённый URL -> снова надпись
        self.app._on_browser_telemetry("t1", pinned_url, 600)
        self.assertTrue(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertFalse(self.app.pin_chat_btn.winfo_ismapped())

        # 8. Открепление оставляет URL, но возвращает кнопку
        self.app.unpin_project_chat()
        self.assertFalse(self.app._is_project_chat_pinned())
        self.assertEqual(self.app._get_active_project_chat_url(), pinned_url)
        self.assertTrue(self.app.pin_chat_btn.winfo_ismapped())
        self.assertFalse(self.app.in_project_chat_lbl.winfo_ismapped())

        # 9. Сброс удаляет закрепление и URL, сохраняя счётчик нумерации
        self.app.pin_current_project_chat()
        self.app._clear_project_chat_url()
        self.assertFalse(self.app._is_project_chat_pinned())
        self.assertEqual(self.app._get_active_project_chat_url(), "")
        self.assertEqual(self.app._get_project_chat_counter(), 1)
        self.assertTrue(self.app.pin_chat_btn.winfo_ismapped())
        self.assertFalse(self.app.in_project_chat_lbl.winfo_ismapped())

    def test_pinned_chat_protection_and_no_cross_project_rename(self):
        pinned_url = "https://aistudio.google.com/prompts/pinnedMain01"
        other_url = "https://aistudio.google.com/prompts/foreignChat2"
        new_url = "https://aistudio.google.com/prompts/brandNewCh03"

        self.app._browser_current_url = pinned_url
        self.assertTrue(self.app.pin_current_project_chat())
        self.app._browser_cmd_queue.clear()
        self.app._browser_pending_cmd = None

        # Защита от перезаписи даже при force=True
        self.assertFalse(self.app._record_project_chat_url(other_url, force=False))
        self.assertFalse(self.app._record_project_chat_url(other_url, force=True))
        self.assertEqual(self.app._get_active_project_chat_url(), pinned_url)

        # Телеметрия с чужим чатом не перезаписывает URL и не ставит rename_chat
        self.app._on_browser_telemetry("t2", other_url, 1200)
        self.assertEqual(self.app._get_active_project_chat_url(), pinned_url)
        self.assertEqual(self.app._browser_cmd_queue, [])

        # Создание нового диалога не перезаписывает закреплённый чат, но нумерует и переименовывает новый чат
        self.app.request_browser_new_chat()
        self.app._on_browser_new_chat_url(new_url, is_final=True, tokens=100)
        self.assertEqual(self.app._get_active_project_chat_url(), pinned_url)
        self.assertTrue(self.app._is_project_chat_pinned())
        self.assertEqual(self.app._get_chat_title_for_url(new_url), "AppA #2")
        self.assertTrue(
            any(c["type"] == "rename_chat" and c["url"] == new_url and c["title"] == "AppA #2" for c in self.app._browser_cmd_queue)
        )

        # Явный override_pinned=True позволяет заменить закреплённый чат с сохранением флага pin
        self.assertTrue(self.app._record_project_chat_url(other_url, force=True, override_pinned=True))
        self.assertEqual(self.app._get_active_project_chat_url(), other_url)
        self.assertTrue(self.app._is_project_chat_pinned())

    def test_switch_project_updates_pin_ui_and_chat_isolation(self):
        pinned_a = "https://aistudio.google.com/prompts/projAPinned1"
        self.app.projects = ["C:/proj/AppA", "C:/proj/AppB"]
        self.app._browser_current_url = pinned_a
        self.app.pin_current_project_chat()
        self.app._load_project_git_prefs = MagicMock()
        self.app._update_git_pull_button_ui = MagicMock()
        self.app._render_project_tabs = MagicMock()
        self.app._refresh_pending_pushes_tree = MagicMock()
        self.app.active_view_mode = "code"

        self.app.switch_project("C:/proj/AppB")
        self.assertFalse(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertTrue(self.app.pin_chat_btn.winfo_ismapped())
        self.assertEqual(self.app.open_chat_btn.cget("text"), "🔗 Чат")

        self.app.switch_project("C:/proj/AppA")
        self.assertTrue(self.app.in_project_chat_lbl.winfo_ismapped())
        self.assertFalse(self.app.pin_chat_btn.winfo_ismapped())
        self.assertIn("Чат закреплён", self.app.status_var.get())

    def test_chat_title_numbering_dedup_and_no_double_increment(self):
        # Временный URL new_chat не сохраняется в карту названий
        n1, t1 = self.app._allocate_next_project_chat_title("https://aistudio.google.com/prompts/new_chat")
        self.assertEqual((n1, t1), (1, "AppA #1"))
        self.assertEqual(self.app._get_chat_title_for_url("https://aistudio.google.com/prompts/new_chat"), "")

        u1 = "https://aistudio.google.com/prompts/chatAlpha111"
        self.assertEqual(self.app._assign_project_chat_title(u1, title="AppA #1"), "AppA #1")
        self.assertEqual(self.app._get_chat_title_for_url(u1 + "?x=1"), "AppA #1")
        # Повторное выделение для уже названного URL не увеличивает счётчик
        self.assertEqual(self.app._allocate_next_project_chat_title(u1), (1, "AppA #1"))
        self.assertEqual(self.app._get_project_chat_counter(), 1)

        # Явное присвоение большего номера сдвигает счётчик
        u5 = "https://aistudio.google.com/prompts/chatFifth555"
        self.assertEqual(self.app._assign_project_chat_title(u5, title="AppA #5"), "AppA #5")
        self.assertEqual(self.app._get_project_chat_counter(), 5)
        self.assertEqual(self.app._allocate_next_project_chat_title(""), (6, "AppA #6"))

        # Изоляция счётчика между проектами
        self.app.active_project = "C:/proj/AppB"
        self.assertEqual(self.app._allocate_next_project_chat_title(""), (1, "AppB #1"))

        # Двойной вызов request_browser_new_chat на одном проекте переиспользует pending title
        self.app._browser_current_url = "https://aistudio.google.com/prompts/new_chat"
        self.app.request_browser_new_chat()
        first_pending = self.app._browser_new_chat_pending_title
        cnt_after_first = self.app._get_project_chat_counter()
        self.app.request_browser_new_chat()
        self.assertEqual(self.app._browser_new_chat_pending_title, first_pending)
        self.assertEqual(self.app._get_project_chat_counter(), cnt_after_first)

        # Дедупликация request_browser_rename_chat и _enqueue_browser_command для rename_chat
        self.app.active_project = "C:/proj/AppA"
        cid1 = self.app.request_browser_rename_chat(u1, title="AppA #1")
        self.assertTrue(cid1)
        self.assertEqual(self.app.request_browser_rename_chat(u1, title="AppA #1", force=False), "")
        cid2 = self.app.request_browser_rename_chat(u1, title="AppA #1", force=True)
        self.assertEqual(cid2, cid1)

    def test_pick_browser_cmd_locked_routing_and_expiration(self):
        u_a = "https://aistudio.google.com/prompts/chatForRen11"
        u_b = "https://aistudio.google.com/prompts/chatTarget22"
        now = main.time.time()

        id_ren = self.app._enqueue_browser_command("rename_chat", url=u_a, title="AppA #1")
        id_sw = self.app._enqueue_browser_command("switch_chat", url=u_b, target_tab="tab_b")

        with self.app._browser_cmd_lock:
            picked, has_nav = self.app._pick_browser_cmd_locked("tab_other", "https://aistudio.google.com/prompts/other99999", True, True, now)
        self.assertTrue(has_nav)
        # rename_chat для другого URL не блокирует switch_chat
        self.assertEqual(picked["id"], id_sw)

        # Устаревший rename_chat (> 120с) удаляется
        self.app._cancel_pending_switch_commands()
        self.app._browser_cmd_queue[0]["created_at"] = now - 200.0
        with self.app._browser_cmd_lock:
            picked_exp, has_nav_exp = self.app._pick_browser_cmd_locked("tab_a", u_a, True, True, now)
        self.assertIsNone(picked_exp)
        self.assertFalse(has_nav_exp)
        self.assertEqual(self.app._browser_cmd_queue, [])

        # Актуальный rename_chat выдаётся только вкладке с совпадающим URL
        id_ren2 = self.app._enqueue_browser_command("rename_chat", url=u_a, title="AppA #2")
        with self.app._browser_cmd_lock:
            self.assertIsNone(self.app._pick_browser_cmd_locked("tab_other", u_b, True, True, now)[0])
            picked_ok = self.app._pick_browser_cmd_locked("tab_a", u_a + "?q=1", True, True, now)[0]
        self.assertEqual(picked_ok["id"], id_ren2)
        self.assertNotEqual(id_ren, id_ren2)

    def test_save_and_load_config_round_trip_for_chat_pin_and_titles(self):
        with tempfile.TemporaryDirectory() as proj_a, tempfile.TemporaryDirectory() as proj_b, tempfile.TemporaryDirectory() as cfg_dir:
            cfg_path = os.path.join(cfg_dir, "cfg.json")
            url_a = "https://aistudio.google.com/prompts/persistChatA"
            self.app.projects = [proj_a, proj_b]
            self.app.active_project = proj_a
            self.app._project_chat_urls = {self.app._norm_proj_key(proj_a): url_a}
            self.app._project_chat_pinned = {
                self.app._norm_proj_key(proj_a): True,
                self.app._norm_proj_key(proj_b): True,  # orphan без URL должен отсеяться при загрузке
            }
            self.app._project_chat_counters = {self.app._norm_proj_key(proj_a): 4}
            self.app._project_chat_titles = {
                self.app._norm_proj_key(proj_a): {url_a + "?foo=1": "ProjA #4"},
            }
            self.app._suppress_pref_save = False

            with patch.object(main, "CONFIG_FILE", cfg_path):
                main.AIBridgeApp._save_config(self.app)
                with open(cfg_path, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                self.assertIn("project_chat_pinned", saved)
                self.assertIn("project_chat_counters", saved)
                self.assertIn("project_chat_titles", saved)

                app2 = make_test_app(active_project=proj_a)
                app2._apply_font_scale = MagicMock()
                app2._render_project_tabs = MagicMock()
                app2._refresh_pending_pushes_tree = MagicMock()
                app2._load_project_git_prefs = MagicMock()
                app2.geometry = MagicMock()
                app2.state = MagicMock()
                main.AIBridgeApp._load_config(app2)

            key_a = app2._norm_proj_key(proj_a)
            key_b = app2._norm_proj_key(proj_b)
            self.assertEqual(app2._project_chat_urls[key_a], url_a)
            self.assertTrue(app2._project_chat_pinned.get(key_a))
            self.assertNotIn(key_b, app2._project_chat_pinned)
            self.assertEqual(app2._project_chat_counters[key_a], 4)
            self.assertEqual(app2._get_chat_title_for_url(url_a, proj_a), "ProjA #4")

    def test_switch_to_project_chat_online_offline_and_fallback(self):
        saved_url = "https://aistudio.google.com/prompts/projectChatX"
        self.app._record_project_chat_url(saved_url, force=True)

        # Уже на нужном URL -> команда не ставится
        self.app._browser_last_ping = main.time.time()
        self.app._browser_current_url = saved_url + "?a=1"
        self.assertTrue(self.app.switch_to_project_chat(saved_url))
        self.assertEqual(self.app._browser_cmd_queue, [])

        # Онлайн на другом URL -> ставится switch_chat с target_tab и fallback-таймером
        self.app._browser_current_url = "https://aistudio.google.com/prompts/otherChat999"
        self.app._browser_tab_urls = {"tab_target": saved_url}
        self.assertTrue(self.app.switch_to_project_chat(saved_url, reason="тест", open_fallback=True))
        self.assertEqual(self.app._browser_pending_cmd["type"], "switch_chat")
        self.assertEqual(self.app._browser_pending_cmd["target_tab"], "tab_target")
        self.assertEqual(self.app._browser_preferred_tab_id, "tab_target")
        self.app.after.assert_called()

        # Fallback не срабатывает, если прошло < 2.0с
        cmd_id = self.app._browser_pending_cmd["id"]
        with patch.object(self.app, "_open_url_in_selected_browser", return_value=True) as open_mock:
            self.app._fallback_open_chat_if_switch_unacked(cmd_id, saved_url)
            open_mock.assert_not_called()

        # Fallback срабатывает, если команда зависла > 2.0с
        self.app._browser_cmd_queue[0]["created_at"] = main.time.time() - 5.0
        with patch.object(self.app, "_open_url_in_selected_browser", return_value=True) as open_mock:
            self.app._fallback_open_chat_if_switch_unacked(cmd_id, saved_url)
            open_mock.assert_called_once_with(saved_url, check_running=False)
        self.assertEqual(self.app._browser_cmd_queue, [])

        # Офлайн: open_fallback=False не открывает браузер, open_fallback=True открывает
        self.app._browser_last_ping = 0.0
        with patch.object(self.app, "_open_url_in_selected_browser", return_value=True) as open_mock:
            self.assertFalse(self.app.switch_to_project_chat(saved_url, open_fallback=False))
            open_mock.assert_not_called()
            self.assertTrue(self.app.switch_to_project_chat(saved_url, open_fallback=True))
            open_mock.assert_called_once_with(saved_url, check_running=False)

    def test_autopilot_enqueue_prompt_and_open_project_chat_url_auto_switch(self):
        saved_url = "https://aistudio.google.com/prompts/projectPlan1"
        self.app._record_project_chat_url(saved_url, force=True)
        self.app._browser_last_ping = main.time.time()
        self.app._browser_current_url = "https://aistudio.google.com/prompts/wrongChat000"

        # Обычная постановка промпта автопилота ставит switch_chat и target_url
        self.app._autopilot_enqueue_prompt("step prompt", expect_reply=True)
        self.assertEqual(self.app._autopilot_pending_prompt["target_url"], saved_url)
        self.assertEqual(self.app._browser_pending_cmd["type"], "switch_chat")
        self.assertEqual(self.app._browser_pending_cmd["url"], saved_url)

        # Когда ожидается новый диалог (_browser_new_chat_pending), автопереключение не возвращает на старый чат
        self.app._browser_cmd_queue.clear()
        self.app._browser_pending_cmd = None
        self.app._browser_new_chat_pending = True
        self.app._autopilot_enqueue_prompt("new chat prompt", expect_reply=True)
        self.assertEqual(self.app._autopilot_pending_prompt["target_url"], "")
        self.assertEqual(self.app._browser_cmd_queue, [])

        # Явный target_url="" не переключает чат
        self.app._browser_new_chat_pending = False
        self.app._autopilot_enqueue_prompt("plain prompt", expect_reply=False, target_url="")
        self.assertEqual(self.app._autopilot_pending_prompt["target_url"], "")
        self.assertEqual(self.app._browser_cmd_queue, [])

        # Кнопка «Чат» онлайн переключает через мост и сбрасывает ожидание нового диалога
        self.app._browser_new_chat_pending = True
        with patch.object(self.app, "_open_url_in_selected_browser") as open_mock:
            self.app.open_project_chat_url()
            self.assertFalse(self.app._browser_new_chat_pending)
            self.assertEqual(self.app._browser_pending_cmd["type"], "switch_chat")
            open_mock.assert_not_called()

        # В copy_plan_prompt подключено автопереключение при открытии и отправке
        plan_src = inspect.getsource(main.AIBridgeApp.copy_plan_prompt)
        self.assertIn("switch_to_project_chat(saved_plan_chat", plan_src)
        self.assertIn("open_fallback=False", plan_src)
        self.assertIn("target_url=(saved_chat_url if allow_auto_switch else \"\")", plan_src)
        self.assertIn("self.switch_to_project_chat(saved_chat_url, reason=\"для отправки плана\", open_fallback=True)", plan_src)

    def test_browser_js_script_switch_and_rename_commands_v49(self):
        js = main.BROWSER_JS_SCRIPT
        self.assertIn("@version      4.9", js)
        self.assertIn("Bridge v4.9", js)
        self.assertIn("function normalizeChatUrl(url)", js)
        self.assertIn("function isSameChatUrl(a, b)", js)
        self.assertIn("const renamedTitlesByUrl = {};", js)
        self.assertIn("function findTitleInput()", js)
        self.assertIn("function findTitleEditTrigger()", js)
        self.assertIn("function commitTitleInput(inputEl, desiredTitle)", js)
        self.assertIn("function renameChatWithRetry(desiredTitle, targetUrl, attempt = 1)", js)
        self.assertIn("function navigateAfterAck(targetUrl)", js)
        self.assertIn('cmdType === "switch_chat" || cmdType === "open_url"', js)
        self.assertIn('cmdType === "rename_chat"', js)
        self.assertIn("title: String(cmd.title || \"\").trim()", js)
        self.assertIn("renameChatWithRetry(rec.title, curUrl, 1)", js)
        self.assertIn("if (targetUrl && !isSameChatUrl(prevUrl, targetUrl))", js)
        self.assertIn("v4.9", main.BROWSER_JS_GUIDE)


if __name__ == "__main__":
    unittest.main()
