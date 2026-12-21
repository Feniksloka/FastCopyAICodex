import os
import re
import ast
import json
import sys
import time
from datetime import datetime
import base64
import threading
import subprocess
import webbrowser
import urllib.request
import urllib.error
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
try:
    from http.server import ThreadingHTTPServer
except ImportError:
    ThreadingHTTPServer = HTTPServer
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

CONFIG_FILE = os.path.expanduser("~/.ai_bridge_projects.json")
CHANGES_LOG_FILE = "AI_CHANGES_LOG.md"
IGNORE_FILES = {'apply.py', 'copy_code.py', 'ai_bridge_app.py', CHANGES_LOG_FILE}
IGNORE_DIRS = {'.git', '.venv', 'venv', '__pycache__', '.idea', '.vscode', '.vs', 'bin', 'obj', 'node_modules', 'dist', 'build', 'lib'}
CODE_EXTS = ('.py', '.cs', '.cshtml', '.razor', '.xaml', '.csproj', '.xml', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx', '.html', '.css', '.scss', '.json', '.sql', '.md')
MAX_FILE_SIZE = 2_000_000  # Не читаем огромные минифицированные бандлы (> 2 МБ)

BROWSER_JS_SCRIPT = r"""// ==UserScript==
// @name         AI Studio -> AutoReplacer Bridge
// @namespace    http://tampermonkey.net/
// @version      4.9
// @description  Двусторонний авто-мост + Автопилот + URL/токены/переключение/автоимена чатов + детекция ошибок Google AI Studio
// @match        https://aistudio.google.com/*
// @noframes
// @grant        GM_xmlhttpRequest
// @grant        GM_setClipboard
// @connect      127.0.0.1
// @connect      localhost
// ==/UserScript==

(function() {
    'use strict';
    if (window.top !== window.self) return;

    const BASE_URL = "http://127.0.0.1:17321";
    const TAB_ID = "tab_" + Math.random().toString(36).slice(2, 10);
    const ERR_PATTERNS = [
        /model\s+isn['’]?t\s+available/i,
        /model\s+is\s+not\s+available/i,
        /please\s+wait\s+a\s+minute\s+and\s+try\s+again/i,
        /an\s+internal\s+error\s+has\s+occurred/i,
        /internal\s+error/i,
        /resource\s+exhausted/i,
        /quota\s+exceeded/i,
        /rate\s+limit/i,
        /too\s+many\s+requests/i,
        /service\s+unavailable/i,
        /failed\s+to\s+generate/i,
        /something\s+went\s+wrong/i,
        /overloaded/i,
        /content\s+blocked/i,
        /превышен\s+лимит/i,
        /внутренняя\s+ошибка/i,
        /подождите.*попробуйте\s+снова/i
    ];
    const NEW_CHAT_KEY = "ai_bridge_new_chat_track";
    const TOKEN_WARN_LIMIT = 700000;
    let lastSentSig = "";
    let lastHandledPromptId = "";
    let lastHandledCmdId = "";
    let lastKnownUrl = "";
    let lastTokenCount = -1;
    const renamedTitlesByUrl = {};
    let idleTimer = null;
    let injectBusy = false;
    let awaitingAutopilotReply = false;
    let promptSentAt = 0;
    let turnBeforeSend = null;
    let turnCountBeforeSend = 0;
    let turnTextBeforeSend = "";
    let bridgeOnline = false;
    let wasGenerating = false;
    let lastObsTurn = null;
    let lastObsLen = -1;
    let lastObsStableAt = 0;
    const expandedTurns = new WeakSet();

    function showToast(msg, color = "#0e639c") {
        let t = document.createElement("div");
        t.className = "ai-bridge-toast";
        t.textContent = msg;
        t.style = `position:fixed;bottom:70px;right:20px;background:${color};color:#fff;padding:10px 18px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;z-index:999999;box-shadow:0 4px 12px rgba(0,0,0,0.4);max-width:440px;`;
        document.body.appendChild(t);
        setTimeout(() => t.remove(), 3500);
    }

    function updateBadge(online, extraText = "") {
        bridgeOnline = online;
        const badge = document.getElementById("ai-bridge-status-badge");
        if (!badge) return;
        let nextTxt, nextBg;
        if (extraText) {
            nextTxt = extraText;
            nextBg = "#1f6f54";
        } else if (online) {
            if (lastTokenCount >= TOKEN_WARN_LIMIT) {
                nextTxt = `🟠 Bridge v4.9 • ${Math.round(lastTokenCount / 1000)}k!`;
                nextBg = "#8a4b0e";
            } else if (lastTokenCount > 0) {
                const tokShort = lastTokenCount >= 1000 ? (Math.round(lastTokenCount / 1000) + "k") : String(lastTokenCount);
                nextTxt = `🟢 Bridge v4.9 • ${tokShort}`;
                nextBg = "#184d2c";
            } else {
                nextTxt = "🟢 Bridge v4.9";
                nextBg = "#184d2c";
            }
        } else {
            nextTxt = "🔴 Bridge offline";
            nextBg = "#6e2222";
        }
        if (badge.textContent !== nextTxt) badge.textContent = nextTxt;
        if (badge.dataset.bg !== nextBg) {
            badge.style.background = nextBg;
            badge.dataset.bg = nextBg;
        }
    }

    function getChatUrl() {
        try {
            return String(window.location.href || "");
        } catch (e) {
            return "";
        }
    }

    function normalizeChatUrl(url) {
        return String(url || "").trim().split("#")[0].split("?")[0].replace(/\/+$/, "");
    }

    function isSameChatUrl(a, b) {
        const na = normalizeChatUrl(a);
        const nb = normalizeChatUrl(b);
        return Boolean(na && nb && na === nb);
    }

    function isPermanentChatUrl(url) {
        return /\/prompts\/(?!new_chat(?:[/?#]|$))[A-Za-z0-9_-]{6,}/i.test(String(url || ""));
    }

    function isForbiddenTitleInput(el) {
        if (!el || !el.isConnected || el.disabled || el.readOnly) return true;
        if (el.closest('#ai-bridge-wrap, .ai-bridge-toast, ms-chat-turn, ms-prompt-input-wrapper, ms-system-instructions, ms-autosize-textarea, nav')) return true;
        const meta = (
            (el.getAttribute("aria-label") || "") + " " +
            (el.getAttribute("placeholder") || "") + " " +
            (el.getAttribute("name") || "")
        ).toLowerCase();
        if (
            meta.includes("search") || meta.includes("поиск") || meta.includes("filter") ||
            meta.includes("system") || meta.includes("temperature") || meta.includes("top_") ||
            meta.includes("top p") || meta.includes("max output") || meta.includes("api key") ||
            meta.includes("type something") || meta.includes("enter a prompt")
        ) {
            return true;
        }
        return false;
    }

    function findTitleInput() {
        const sels = [
            'ms-prompt-title input',
            'ms-editable-title input',
            '[data-test-id*="title" i] input',
            'ms-chunk-editor header input[type="text"]',
            'ms-chunk-editor header input:not([type])',
            'ms-toolbar input[type="text"]',
            'header input[type="text"]',
            'input[aria-label*="prompt title" i]',
            'input[aria-label*="title" i]',
            'input[aria-label*="rename" i]',
            'input[aria-label*="назван" i]',
            'input[aria-label*="переименов" i]',
            'input[placeholder*="untitled" i]',
            'input[placeholder*="title" i]',
            'input[placeholder*="назван" i]'
        ];
        for (const sel of sels) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const el of els) {
                if (isForbiddenTitleInput(el)) continue;
                const cs = window.getComputedStyle(el);
                if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
                const r = el.getBoundingClientRect();
                if (r.width > 30 && r.height > 10 && r.top >= 0 && r.top <= 200) return el;
            }
        }
        return null;
    }

    function findTitleEditTrigger() {
        const btnSels = [
            'button[aria-label*="Edit title" i]',
            'button[aria-label*="Edit prompt title" i]',
            'button[aria-label*="Rename prompt" i]',
            'button[aria-label*="Rename" i]',
            'button[aria-label*="Редактировать назван" i]',
            'button[aria-label*="Переименов" i]',
            'ms-prompt-title button',
            'ms-editable-title button',
            '[data-test-id*="prompt-title" i] button',
            '[data-test-id*="title" i] button'
        ];
        for (const sel of btnSels) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const b of els) {
                if (!b.isConnected || b.disabled || b.closest('#ai-bridge-wrap, .ai-bridge-toast, ms-chat-turn, ms-system-instructions, ms-prompt-input-wrapper')) continue;
                const cs = window.getComputedStyle(b);
                if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
                const r = b.getBoundingClientRect();
                if (r.width > 0 && r.height > 0 && r.top >= 0 && r.top <= 180) return b;
            }
        }
        const headingSels = [
            'ms-prompt-title',
            'ms-editable-title',
            '[data-test-id*="prompt-title" i]',
            'ms-chunk-editor header [class*="title" i]',
            'ms-toolbar [class*="title" i]',
            'ms-chunk-editor header h1',
            'ms-chunk-editor header h2',
            'header h1',
            'header h2'
        ];
        for (const sel of headingSels) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const el of els) {
                if (!el.isConnected || el.closest('#ai-bridge-wrap, .ai-bridge-toast, ms-chat-turn, ms-system-instructions, ms-prompt-input-wrapper, nav')) continue;
                const cs = window.getComputedStyle(el);
                if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
                const r = el.getBoundingClientRect();
                const txt = (el.innerText || el.textContent || "").trim();
                if (txt && txt.length <= 120 && r.width > 20 && r.height > 10 && r.top >= 0 && r.top <= 160) return el;
            }
        }
        return null;
    }

    function commitTitleInput(inputEl, desiredTitle) {
        if (!inputEl) return false;
        const curVal = String(inputEl.value || "").trim();
        if (curVal !== desiredTitle) {
            inputEl.focus();
            const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value")?.set;
            if (setter) setter.call(inputEl, desiredTitle);
            else inputEl.value = desiredTitle;
            try {
                inputEl.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: desiredTitle }));
            } catch (e) {
                inputEl.dispatchEvent(new Event("input", { bubbles: true }));
            }
            inputEl.dispatchEvent(new Event("change", { bubbles: true }));
        }
        const host = inputEl.closest('ms-prompt-title, ms-editable-title, form, header, ms-toolbar') || inputEl.parentElement;
        if (host) {
            const saveBtn = Array.from(host.querySelectorAll('button')).find(b => {
                if (!b.isConnected || b.disabled) return false;
                const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
                return lbl.includes("save") || lbl.includes("confirm") || lbl.includes("сохран") || lbl.includes("done") || lbl.includes("check");
            });
            if (saveBtn) saveBtn.click();
        }
        inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true }));
        inputEl.dispatchEvent(new KeyboardEvent("keypress", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true }));
        inputEl.dispatchEvent(new KeyboardEvent("keyup", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true }));
        try { inputEl.blur(); } catch (e) {}
        return true;
    }

    function renameChatWithRetry(desiredTitle, targetUrl, attempt = 1) {
        const cleanTitle = String(desiredTitle || "").trim();
        const normTarget = normalizeChatUrl(targetUrl || getChatUrl());
        if (!cleanTitle || !normTarget) return;
        if (renamedTitlesByUrl[normTarget] === cleanTitle) return;

        const curUrl = getChatUrl();
        if (!isSameChatUrl(curUrl, normTarget) || !isPermanentChatUrl(curUrl)) return;

        function finishRenamed() {
            renamedTitlesByUrl[normTarget] = cleanTitle;
            try {
                if (!document.title || !document.title.includes(cleanTitle)) {
                    document.title = `${cleanTitle} | Google AI Studio`;
                }
            } catch (e) {}
            showToast(`🏷️ Чат назван: ${cleanTitle}`, "#1f6f54");
        }

        const directInput = findTitleInput();
        if (directInput) {
            if (commitTitleInput(directInput, cleanTitle)) {
                finishRenamed();
                return;
            }
        }

        const trigger = findTitleEditTrigger();
        if (trigger) {
            trigger.click();
            setTimeout(() => {
                const revealed = findTitleInput();
                if (revealed && commitTitleInput(revealed, cleanTitle)) {
                    finishRenamed();
                } else if (attempt < 6) {
                    setTimeout(() => renameChatWithRetry(cleanTitle, normTarget, attempt + 1), 850);
                }
            }, 220);
            return;
        }

        if (attempt < 6) {
            setTimeout(() => renameChatWithRetry(cleanTitle, normTarget, attempt + 1), 900);
        }
    }

    function parseTokenNumber(raw) {
        if (!raw) return -1;
        const s = String(raw).trim().replace(/\u00A0/g, " ");
        const m = s.match(/(\d+(?:[.,\s]\d+)*)\s*([kKmMкКмМ])?/);
        if (!m) return -1;
        const numPart = m[1].trim();
        const suffix = (m[2] || "").toLowerCase();
        if (suffix === "k" || suffix === "к" || suffix === "m" || suffix === "м") {
            const norm = parseFloat(numPart.replace(/\s+/g, "").replace(",", "."));
            if (!isFinite(norm)) return -1;
            return Math.round(norm * (suffix === "m" || suffix === "м" ? 1000000 : 1000));
        }
        const digits = numPart.replace(/[.,\s]/g, "");
        const val = parseInt(digits, 10);
        return isFinite(val) ? val : -1;
    }

    function readHeaderTokenCount() {
        const sels = [
            'ms-token-count',
            '[class*="token-count" i]',
            '[class*="tokens-count" i]',
            '[data-test-id*="token" i]',
            'ms-chunk-editor header',
            'ms-toolbar',
            'header',
            '.toolbar',
            'mat-toolbar'
        ];
        const rx = /(\d+(?:[.,\s\u00A0]\d+)*(?:\s*[kKmMкКмМ])?)\s*(?:\/\s*\d+(?:[.,\s\u00A0]\d+)*(?:\s*[kKmMкКмМ])?\s*)?(?:tokens?|токен(?:ов|а)?)\b/i;

        for (const sel of sels) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const el of els) {
                if (!el.isConnected || el.closest('#ai-bridge-wrap, .ai-bridge-toast, ms-chat-turn, pre, code')) continue;
                const txt = (el.innerText || el.textContent || "").replace(/\s+/g, " ").trim();
                if (!txt || txt.length > 400) continue;
                const m = txt.match(rx);
                if (m) {
                    const n = parseTokenNumber(m[1]);
                    if (n >= 0 && n <= 20000000) return n;
                }
            }
        }

        const topEls = Array.from(document.querySelectorAll('span, div, button, p'));
        for (const el of topEls) {
            if (!el.isConnected || el.children.length > 2) continue;
            if (el.closest('#ai-bridge-wrap, .ai-bridge-toast, ms-chat-turn, pre, code')) continue;
            const r = el.getBoundingClientRect();
            if (r.width === 0 || r.height === 0 || r.top < 0 || r.top > 140) continue;
            const txt = (el.innerText || el.textContent || "").replace(/\s+/g, " ").trim();
            if (!txt || txt.length > 80) continue;
            const m = txt.match(rx);
            if (m) {
                const n = parseTokenNumber(m[1]);
                if (n >= 0 && n <= 20000000) return n;
            }
        }
        return -1;
    }

    function findNewChatButton() {
        const linkSels = [
            'a[href="/prompts/new_chat"]',
            'a[href$="/prompts/new_chat"]',
            'a[href*="/prompts/new_chat"]'
        ];
        for (const sel of linkSels) {
            const el = document.querySelector(sel);
            if (el && el.isConnected) {
                const cs = window.getComputedStyle(el);
                if (cs && cs.display !== "none" && cs.visibility !== "hidden") return el;
            }
        }
        const btnSels = [
            'button[aria-label*="Create new prompt" i]',
            'button[aria-label*="New chat" i]',
            'button[aria-label*="New prompt" i]',
            'button[aria-label*="Новый чат" i]',
            'button[aria-label*="Новый промпт" i]',
            'button[aria-label*="Создать новый" i]'
        ];
        for (const sel of btnSels) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const b of els) {
                if (!b.isConnected || b.disabled || b.closest("ms-chat-turn, #ai-bridge-wrap")) continue;
                const cs = window.getComputedStyle(b);
                if (cs && cs.display !== "none" && cs.visibility !== "hidden") return b;
            }
        }
        return null;
    }

    function syncNewChatUrlIfNeeded(curUrl, curTokens) {
        let raw = null;
        try { raw = sessionStorage.getItem(NEW_CHAT_KEY); } catch (e) { return; }
        if (!raw) return;
        let rec;
        try { rec = JSON.parse(raw); } catch (e) {
            try { sessionStorage.removeItem(NEW_CHAT_KEY); } catch (err) {}
            return;
        }
        if (!rec || (Date.now() - (rec.ts || 0) > 600000)) {
            try { sessionStorage.removeItem(NEW_CHAT_KEY); } catch (err) {}
            return;
        }
        if (!curUrl || !curUrl.includes("aistudio.google.com")) return;

        if (isPermanentChatUrl(curUrl) && curUrl !== rec.prev_url) {
            try { sessionStorage.removeItem(NEW_CHAT_KEY); } catch (err) {}
            postJson("/new_chat_url", {
                cmd_id: rec.cmd_id || "",
                tab: TAB_ID,
                url: curUrl,
                tokens: curTokens,
                is_final: true
            });
            if (rec.title) {
                setTimeout(() => renameChatWithRetry(rec.title, curUrl, 1), 1100);
            }
            showToast("🆕 URL нового диалога записан в AI Bridge!", "#1f6f54");
            return;
        }
        if (curUrl !== rec.last_sent && /\/prompts\/new_chat/i.test(curUrl)) {
            rec.last_sent = curUrl;
            try { sessionStorage.setItem(NEW_CHAT_KEY, JSON.stringify(rec)); } catch (err) {}
            postJson("/new_chat_url", {
                cmd_id: rec.cmd_id || "",
                tab: TAB_ID,
                url: curUrl,
                tokens: curTokens,
                is_final: false
            });
        }
    }

    function handleBrowserCommand(cmd) {
        const cmdType = String(cmd.type || "").toLowerCase();
        const prevUrl = getChatUrl();

        function navigateAfterAck(targetUrl) {
            let navigated = false;
            const go = () => {
                if (navigated) return;
                navigated = true;
                window.location.href = targetUrl;
            };
            postJson("/ack_cmd", { id: cmd.id, tab: TAB_ID, url: prevUrl }, go, go);
            setTimeout(go, 300);
        }

        if (cmdType === "rename_chat") {
            const desiredTitle = String(cmd.title || "").trim();
            const targetUrl = String(cmd.url || "").trim();
            if (targetUrl && !isSameChatUrl(prevUrl, targetUrl)) {
                return;
            }
            postJson("/ack_cmd", { id: cmd.id, tab: TAB_ID, url: prevUrl });
            if (!desiredTitle || !isPermanentChatUrl(prevUrl)) return;
            renameChatWithRetry(desiredTitle, targetUrl || prevUrl, 1);
            return;
        }

        if (cmdType === "new_chat") {
            const targetUrl = cmd.url || "https://aistudio.google.com/prompts/new_chat";
            try {
                sessionStorage.setItem(NEW_CHAT_KEY, JSON.stringify({
                    cmd_id: cmd.id,
                    prev_url: prevUrl,
                    title: String(cmd.title || "").trim(),
                    ts: Date.now(),
                    last_sent: ""
                }));
            } catch (e) {}
            lastSentSig = "";
            awaitingAutopilotReply = false;
            showToast("🆕 Создаю новый диалог в AI Studio...", "#0e639c");
            const newBtn = findNewChatButton();
            if (newBtn) {
                postJson("/ack_cmd", { id: cmd.id, tab: TAB_ID, url: prevUrl });
                newBtn.click();
                setTimeout(() => {
                    syncNewChatUrlIfNeeded(getChatUrl(), readHeaderTokenCount());
                }, 600);
            } else {
                navigateAfterAck(targetUrl);
            }
            return;
        }

        if ((cmdType === "switch_chat" || cmdType === "open_url") && cmd.url) {
            const targetUrl = String(cmd.url || "").trim();
            if (isSameChatUrl(prevUrl, targetUrl)) {
                postJson("/ack_cmd", { id: cmd.id, tab: TAB_ID, url: prevUrl });
                try { window.focus(); } catch (e) {}
                postJson("/tab_state", {
                    tab: TAB_ID,
                    url: prevUrl,
                    tokens: readHeaderTokenCount(),
                    vis: document.visibilityState === "visible" ? 1 : 0,
                    has_input: findPromptInput() ? 1 : 0
                });
                showToast("🔀 Активен чат проекта!", "#1f6f54");
                return;
            }
            lastSentSig = "";
            awaitingAutopilotReply = false;
            showToast("🔀 Переключаюсь на чат проекта...", "#0e639c");
            navigateAfterAck(targetUrl);
            return;
        }

        postJson("/ack_cmd", { id: cmd.id, tab: TAB_ID, url: prevUrl });
    }

    function isElementUsable(el) {
        if (!el || !el.isConnected || el.disabled || el.readOnly) return false;
        const cs = window.getComputedStyle(el);
        if (!cs || cs.display === "none" || cs.visibility === "hidden") return false;
        if (document.visibilityState === "hidden") return true;
        const r = el.getBoundingClientRect();
        return r.width > 40 && r.height > 10;
    }

    function isModelStillGenerating() {
        const runBtns = Array.from(document.querySelectorAll('ms-run-button button, run-button button, button.run-button'));
        for (const b of runBtns) {
            if (!b.isConnected || b.closest("ms-chat-turn")) continue;
            const cs = window.getComputedStyle(b);
            if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
            const txt = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).trim().toLowerCase();
            if (
                txt.includes("stop") || txt.includes("cancel") || txt.includes("останов") || txt.includes("отмен") ||
                b.classList.contains("stop") || b.classList.contains("stop-button") ||
                b.getAttribute("aria-busy") === "true"
            ) {
                return true;
            }
        }
        const stopBtns = Array.from(document.querySelectorAll(
            'button[aria-label*="Stop" i], button[aria-label*="Остановить" i], button[aria-label*="Cancel" i], [data-test-id="stop-button"]'
        ));
        for (const b of stopBtns) {
            if (!b.isConnected || b.closest("ms-chat-turn")) continue;
            const cs = window.getComputedStyle(b);
            if (cs && cs.display !== "none" && cs.visibility !== "hidden" && b.offsetParent !== null) return true;
        }
        return false;
    }

    function isUserTurn(el) {
        if (!el) return false;
        const role = (el.getAttribute("data-turn-role") || "").toLowerCase();
        if (role === "user") return true;
        if (el.querySelector('[data-turn-role="User"], [data-turn-role="user"], .chat-turn-container.user')) return true;
        return false;
    }

    function getModelTurns() {
        const strictSelectors = [
            'ms-chat-turn:has([data-turn-role="Model"])',
            'ms-chat-turn:has([data-turn-role="model"])',
            'ms-chat-turn:has(.chat-turn-container.model)',
            '[data-turn-role="Model"]',
            '[data-turn-role="model"]',
            '.chat-turn-container.model'
        ];
        for (const sel of strictSelectors) {
            try {
                const els = Array.from(document.querySelectorAll(sel)).filter(el => {
                    if (isUserTurn(el) || el.querySelector("textarea")) return false;
                    return (el.textContent || "").trim().length > 5;
                });
                if (els.length > 0) return els;
            } catch (e) {}
        }
        return Array.from(document.querySelectorAll("ms-chat-turn")).filter(el => {
            if (isUserTurn(el) || el.querySelector("textarea")) return false;
            return (el.textContent || "").trim().length > 5;
        });
    }

    function getLatestModelTurn() {
        const els = getModelTurns();
        return els.length ? els[els.length - 1] : null;
    }

    function isInsideThought(node) {
        return Boolean(node && node.closest && node.closest("ms-thought-chunk, .thought-container, [class*='thought-panel']"));
    }

    function matchesErrorText(txt) {
        if (!txt) return false;
        return ERR_PATTERNS.some(rx => rx.test(txt));
    }

    function detectGlobalErrorBanner() {
        const sels = [
            'mat-snack-bar-container',
            'simple-snack-bar',
            '.mdc-snackbar__label',
            '[role="alert"]',
            'ms-error',
            '.error-banner'
        ];
        for (const sel of sels) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const el of els) {
                if (!el.isConnected || el.closest('#ai-bridge-wrap, .ai-bridge-toast, pre, code')) continue;
                const cs = window.getComputedStyle(el);
                if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
                const t = (el.innerText || el.textContent || "").trim();
                if (t.length > 3 && t.length < 500 && matchesErrorText(t)) return t;
            }
        }
        return "";
    }

    function detectTurnError(turnEl) {
        if (!turnEl) return "";
        const errSels = [
            'ms-error',
            '.error-container',
            '.error-message',
            '.turn-error',
            '[class*="error" i]',
            '[role="alert"]'
        ];
        for (const sel of errSels) {
            const els = Array.from(turnEl.querySelectorAll(sel));
            for (const el of els) {
                if (el.closest('pre, code') || isInsideThought(el)) continue;
                const t = (el.innerText || el.textContent || "").trim();
                if (t.length > 4 && t.length < 500 && matchesErrorText(t)) return t;
            }
        }
        // Проверяем текст вне блоков кода <pre>/<code>
        const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_TEXT);
        let tn;
        while ((tn = walker.nextNode())) {
            const parent = tn.parentElement;
            if (!parent || parent.closest('pre, code') || isInsideThought(parent)) continue;
            const txt = (tn.nodeValue || "").trim();
            if (txt.length > 8 && txt.length < 400 && matchesErrorText(txt)) return txt;
        }
        return "";
    }

    function getNonThoughtVisibleText(turnEl) {
        if (!turnEl) return "";
        const thoughts = Array.from(turnEl.querySelectorAll("ms-thought-chunk, .thought-container, [class*='thought-panel']"));
        const origDisplays = thoughts.map(el => el.style.display);
        thoughts.forEach(el => el.style.display = 'none');
        const text = (turnEl.innerText || "").replace(/\r\n/g, "\n");
        thoughts.forEach((el, i) => el.style.display = origDisplays[i]);
        return text;
    }

    function isBlockCollapsed(blk) {
        const pre = blk.querySelector("pre, code");
        if (!pre) return true;
        if (pre.offsetParent === null || pre.clientHeight < 5) return true;
        return false;
    }

    function expandCollapsedCodeBlocks(turnEl) {
        if (!turnEl) return 0;
        let clicked = 0;
        const codeBlocks = turnEl.querySelectorAll("ms-code-block");
        for (const blk of codeBlocks) {
            if (isInsideThought(blk) || !isBlockCollapsed(blk)) continue;
            const btns = Array.from(blk.querySelectorAll("button"));
            for (const b of btns) {
                if (b.hasAttribute("aria-haspopup") || b.classList.contains("mat-mdc-menu-trigger")) continue;
                const label = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
                if (
                    label.includes("more_vert") || label.includes("download") ||
                    label.includes("copy") || label.includes("run") ||
                    label.includes("play") || label.includes("скачат") || label.includes("копир")
                ) continue;
                if (
                    label.includes("expand") || label.includes("arrow_down") ||
                    label.includes("expand_more") || label.includes("chevron") || label.includes("разверн")
                ) {
                    b.click();
                    clicked++;
                    break;
                }
            }
        }
        return clicked;
    }

    function extractTurnPayload(turnEl) {
        if (!turnEl) return { kind: "", text: "", blockCount: 0 };

        // 1. В первую очередь проверяем, нет ли ошибки генерации AI Studio в этом ответе!
        const turnErr = detectTurnError(turnEl);
        if (turnErr) {
            return { kind: "gen_error", text: turnErr, blockCount: 0 };
        }

        const chunks = [];
        const walker = document.createTreeWalker(turnEl, NodeFilter.SHOW_ELEMENT);
        let node;
        while ((node = walker.nextNode())) {
            if (isInsideThought(node)) continue;
            if (node.tagName === "PRE") {
                chunks.push((node.textContent || "").replace(/\r\n/g, "\n"));
            } else if (
                /^(P|H1|H2|H3|H4|LI|DIV|SPAN)$/.test(node.tagName) &&
                !node.closest("pre") &&
                !node.querySelector("pre")
            ) {
                const t = (node.innerText || node.textContent || "").trim();
                if (
                    /^(?:[*#`\-•\s]*)?(?:FILE|COMMIT_TITLE|COMMIT_DESC|COMMIT|PLAN_STEPS|(?:STEP|ШАГ)\s+[\d.]+|NEED_METHODS|NEED_FILES)\s*[:.)\-–—]/i.test(t) &&
                    t.length < 8000
                ) {
                    if (!chunks.length || chunks[chunks.length - 1] !== t) {
                        chunks.push(t);
                    }
                }
            }
        }

        const combined = chunks.join("\n\n");
        const visText = getNonThoughtVisibleText(turnEl);
        const sLineTest = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/m;

        // Проверяем баланс SEARCH и REPLACE по ВСЕМУ видимому тексту (чтобы поймать оборванный блок вне <PRE>!)
        const fullS = [...visText.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
        const fullR = [...visText.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
        if (fullS.length > 0) {
            if (fullR.length < fullS.length || fullR.length === 0 || fullR[fullR.length - 1].index < fullS[fullS.length - 1].index) {
                return { kind: "incomplete_code", text: visText, blockCount: fullR.length, searchCount: fullS.length };
            }
        }

        const codeCandidate = sLineTest.test(combined) ? combined : (sLineTest.test(visText) ? visText : "");
        if (codeCandidate) {
            const sMatches = [...codeCandidate.matchAll(/^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*$/gm)];
            const rMatches = [...codeCandidate.matchAll(/^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm)];
            if (rMatches.length > 0 && rMatches.length === sMatches.length && rMatches[rMatches.length - 1].index > sMatches[sMatches.length - 1].index) {
                // Если в combined пропал один из блоков по сравнению с visText — берём visText
                const finalCode = (fullR.length > rMatches.length) ? visText : codeCandidate;
                return { kind: "code", text: finalCode, blockCount: Math.max(rMatches.length, fullR.length) };
            }
            return { kind: "incomplete_code", text: codeCandidate, blockCount: rMatches.length, searchCount: sMatches.length };
        }

        const stepLineRx = /^[ \t]*(?:[-*•#`]+\s*)*(?:STEP|ШАГ)\s*[\d.]+\s*[:.)\-–—]/gim;
        const planHdrRx = /^[ \t]*(?:[*#`>\s]*)?PLAN_STEPS\s*:/im;
        const combSteps = combined.match(stepLineRx) || [];
        const visSteps = visText.match(stepLineRx) || [];

        if (planHdrRx.test(combined) || planHdrRx.test(visText) || combSteps.length >= 2 || visSteps.length >= 2) {
            let planText = combined.trim();
            if (
                visSteps.length > combSteps.length ||
                (!planHdrRx.test(planText) && planHdrRx.test(visText)) ||
                (visSteps.length === combSteps.length && visText.trim().length > planText.length && combSteps.length > 0 && !combined.includes("PLAN_STEPS"))
            ) {
                planText = visText.trim();
            }
            const totalSteps = Math.max(combSteps.length, visSteps.length);
            return { kind: "plan", text: planText, blockCount: totalSteps };
        }

        const bestText = (combined.trim().length > 15 ? combined : visText).trim();
        if (!bestText) return { kind: "", text: "", blockCount: 0 };

        if (/^[ \t]*(?:[*#`>\s]*)?(?:NEED_METHODS|NEED_FILES)\s*:/im.test(bestText)) {
            return { kind: "need_code", text: bestText, blockCount: 1 };
        }

        return { kind: "text", text: bestText, blockCount: 0 };
    }

    function fastTextHash(s) {
        let h = 2166136261;
        for (let i = 0; i < s.length; i++) {
            h ^= s.charCodeAt(i);
            h = Math.imul(h, 16777619);
        }
        return (h >>> 0).toString(36);
    }

    function computePayloadSignature(kind, text) {
        if (kind === "code") {
            const rx = /^[ \t]*<{5,12}[ \t]*SEARCH[ \t]*\n([\s\S]*?)^[ \t]*={5,12}[ \t]*\n([\s\S]*?)^[ \t]*>{5,12}[ \t]*REPLACE[ \t]*$/gm;
            const parts = [];
            let m;
            while ((m = rx.exec(text)) !== null) {
                parts.push(m[1].trim() + ":::" + m[2].trim());
            }
            const joined = parts.join("|||");
            return "code:" + joined.length + ":" + fastTextHash(joined);
        }
        const norm = text.trim();
        return kind + ":" + norm.length + ":" + fastTextHash(norm);
    }

    function httpGetJson(path, onOk, onErr) {
        const url = BASE_URL + path;
        if (typeof GM_xmlhttpRequest === "function") {
            GM_xmlhttpRequest({
                method: "GET",
                url: url,
                timeout: 3000,
                onload: (resp) => {
                    if (resp.status === 200 && resp.responseText) {
                        try { onOk(JSON.parse(resp.responseText)); return; } catch (e) {}
                    }
                    if (onErr) onErr();
                },
                onerror: () => { if (onErr) onErr(); },
                ontimeout: () => { if (onErr) onErr(); }
            });
        } else {
            fetch(url).then(r => r.ok ? r.json() : Promise.reject()).then(onOk).catch(() => { if (onErr) onErr(); });
        }
    }

    function postJson(path, obj, onOk, onErr) {
        const url = BASE_URL + path;
        const body = JSON.stringify(obj);
        if (typeof GM_xmlhttpRequest === "function") {
            GM_xmlhttpRequest({
                method: "POST",
                url: url,
                headers: { "Content-Type": "application/json;charset=utf-8" },
                data: body,
                timeout: 8000,
                onload: (resp) => { if (onOk) onOk(resp); },
                onerror: () => { if (onErr) onErr(); },
                ontimeout: () => { if (onErr) onErr(); }
            });
        } else {
            fetch(url, {
                method: "POST",
                headers: { "Content-Type": "application/json;charset=utf-8" },
                body: body
            }).then(r => r.ok ? (onOk && onOk(r)) : (onErr && onErr())).catch(() => { if (onErr) onErr(); });
        }
    }

    function fallbackClipboard(payload, label) {
        if (typeof GM_setClipboard === "function") {
            try {
                GM_setClipboard(payload, "text");
                showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
                return;
            } catch (e) {}
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(payload).then(() => {
                showToast(`⚡ Скопировано в буфер (${label})!`, "#2ea043");
            }).catch(() => {});
        }
    }

    function sendGenErrorToApp(errText, force = false) {
        const sig = "gen_error:" + promptSentAt + ":" + errText.slice(0, 200);
        if (!force && sig === lastSentSig) return;
        lastSentSig = sig;
        awaitingAutopilotReply = false;
        showToast(`⚠️ Ошибка генерации AI Studio: ${errText.slice(0, 90)}`, "#b02c2c");
        postJson("/ai_event", {
            kind: "gen_error",
            text: errText,
            sig: sig,
            manual: force,
            tab: TAB_ID,
            url: getChatUrl(),
            tokens: readHeaderTokenCount()
        });
    }

    function pushToApp(force = false, alreadyExpanded = false) {
        if (!force && isModelStillGenerating()) return;

        // Проверяем глобальный баннер ошибки (например, Model isn't available right now)
        const globalErr = detectGlobalErrorBanner();
        if (globalErr && (awaitingAutopilotReply || force)) {
            sendGenErrorToApp(globalErr, force);
            return;
        }

        const latestTurn = getLatestModelTurn();
        if (!latestTurn) return;

        if (!force && awaitingAutopilotReply) {
            const curCount = getModelTurns().length;
            const curRaw = (latestTurn.textContent || "").trim();
            const isNewTurn = (latestTurn !== turnBeforeSend) || (curCount > turnCountBeforeSend) || (curRaw && curRaw !== turnTextBeforeSend);
            if (!isNewTurn && (Date.now() - promptSentAt < 60000)) return;
        }

        if (!alreadyExpanded) {
            expandedTurns.add(latestTurn);
            const openedNow = expandCollapsedCodeBlocks(latestTurn);
            if (openedNow > 0) {
                if (force) showToast(`📂 Раскрываю блоки кода (${openedNow} шт.)...`, "#0e639c");
                setTimeout(() => pushToApp(force, true), 450);
                return;
            }
        }

        const res = extractTurnPayload(latestTurn);
        if (res.kind === "gen_error") {
            sendGenErrorToApp(res.text, force);
            return;
        }
        if (res.kind === "incomplete_code") {
            // Если генерация уже завершилась и текст не меняется >= 4.5с — значит ответ оборвался!
            const stableMs = Date.now() - lastObsStableAt;
            if (!isModelStillGenerating() && (force || (awaitingAutopilotReply && stableMs >= 4500))) {
                const extraErr = detectGlobalErrorBanner();
                const msg = extraErr
                    ? `${extraErr} (незакрытый блок SEARCH/REPLACE: ${res.searchCount || "?"}/${res.blockCount})`
                    : `Ответ ИИ оборвался на середине (блоков SEARCH: ${res.searchCount || "?"}, REPLACE: ${res.blockCount})`;
                sendGenErrorToApp(msg, force);
            } else if (force) {
                showToast("⏳ ИИ ещё печатает или блок SEARCH/REPLACE оборван", "#a86e20");
            }
            return;
        }
        if (!res.kind) {
            if (force) showToast("⚠️ В последнем ответе не найдено блоков кода/шагов", "#a86e20");
            return;
        }

        if (res.kind === "text" && !awaitingAutopilotReply && !force) return;

        const sig = computePayloadSignature(res.kind, res.text);
        if (!sig) return;
        if (!force && sig === lastSentSig) return;
        lastSentSig = sig;
        awaitingAutopilotReply = false;

        const payloadText = (force && res.kind === "code") ? (res.text + `\n<!-- push_${Date.now()} -->`) : res.text;
        const labels = {
            code: `код (${res.blockCount} блок.)`,
            plan: `план шагов (${res.blockCount} шт.)`,
            need_code: "запрос методов/файлов",
            text: "текстовый ответ"
        };

        postJson(
            "/ai_event",
            {
                kind: res.kind,
                text: payloadText,
                sig: sig,
                manual: force,
                tab: TAB_ID,
                url: getChatUrl(),
                tokens: readHeaderTokenCount()
            },
            () => showToast(`⚡ Отправлено в AI Bridge: ${labels[res.kind] || res.kind}!`, "#2ea043"),
            () => fallbackClipboard(payloadText, labels[res.kind] || res.kind)
        );
    }

    function isForbiddenInput(el) {
        if (!el) return true;
        const aria = ((el.getAttribute("aria-label") || "") + " " + (el.getAttribute("placeholder") || "")).toLowerCase();
        if (aria.includes("system instruction") || aria.includes("системн") || aria.includes("search") || aria.includes("поиск") || aria.includes("filter")) return true;
        if (el.closest("ms-system-instructions, ms-chat-turn, header, nav, aside")) return true;
        return false;
    }

    function findPromptInput() {
        const selectors = [
            'ms-prompt-input-wrapper textarea',
            'ms-autosize-textarea textarea',
            'ms-chunk-editor footer textarea',
            'footer textarea',
            'textarea[aria-label*="Type something" i]',
            'textarea[aria-label*="prompt" i]',
            'textarea[aria-label*="Введите" i]',
            'textarea[placeholder]',
            'ms-prompt-input-wrapper [contenteditable="true"]',
            'div[contenteditable="true"][role="textbox"]'
        ];
        for (const sel of selectors) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const el of els) {
                if (!isElementUsable(el) || isForbiddenInput(el)) continue;
                return el;
            }
        }
        const fallback = Array.from(document.querySelectorAll('textarea, [contenteditable="true"][role="textbox"]'))
            .filter(el => isElementUsable(el) && !isForbiddenInput(el));
        if (fallback.length > 0) {
            fallback.sort((a, b) => b.getBoundingClientRect().top - a.getBoundingClientRect().top);
            return fallback[0];
        }
        return null;
    }

    function setPromptText(el, text) {
        el.focus();
        if (el.tagName === "TEXTAREA" || el.tagName === "INPUT") {
            const proto = el.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
            const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
            if (setter) setter.call(el, text);
            else el.value = text;
            try {
                el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: "" }));
            } catch (e) {
                el.dispatchEvent(new Event("input", { bubbles: true }));
            }
            el.dispatchEvent(new Event("change", { bubbles: true }));
            el.dispatchEvent(new KeyboardEvent("keyup", { key: " ", bubbles: true }));
        } else {
            el.textContent = text;
            el.dispatchEvent(new InputEvent("input", { bubbles: true, inputType: "insertText", data: text }));
        }
    }

    function findRunButton() {
        const selectors = [
            'ms-run-button button[type="submit"]',
            'ms-run-button button',
            'run-button button',
            'button.run-button',
            'button[aria-label="Run" i]',
            'button[aria-label*="Run" i]',
            'button[aria-label*="Send" i]',
            'button[aria-label*="Отправ" i]',
            'button[aria-label*="Выполн" i]'
        ];
        for (const sel of selectors) {
            const els = Array.from(document.querySelectorAll(sel));
            for (const b of els) {
                if (!b.isConnected || b.disabled || b.getAttribute("aria-disabled") === "true") continue;
                const cs = window.getComputedStyle(b);
                if (!cs || cs.display === "none" || cs.visibility === "hidden") continue;
                if (b.closest("ms-chat-turn")) continue;
                const lbl = ((b.getAttribute("aria-label") || "") + " " + (b.textContent || "")).toLowerCase();
                if (lbl.includes("stop") || lbl.includes("cancel") || lbl.includes("останов") || lbl.includes("rerun")) continue;
                return b;
            }
        }
        return null;
    }

    function injectAndSendPrompt(promptId, promptText, expectReply) {
        updateBadge(true, "🤖 Вставляю шаг...");

        function waitAndInject(attempt) {
            const inputEl = findPromptInput();
            if (!inputEl) {
                if (attempt < 12) {
                    setTimeout(() => waitAndInject(attempt + 1), 400);
                    return;
                }
                injectBusy = false;
                updateBadge(bridgeOnline);
                showToast("❌ Не найдено поле ввода промпта в AI Studio!", "#b02c2c");
                postJson("/browser_error", { error: "Не найдено поле ввода промпта в Google AI Studio (проверьте открытую вкладку чата)." });
                return;
            }

            turnBeforeSend = getLatestModelTurn();
            turnCountBeforeSend = getModelTurns().length;
            turnTextBeforeSend = turnBeforeSend ? (turnBeforeSend.textContent || "").trim() : "";

            setPromptText(inputEl, promptText);

            function markDispatched(msg) {
                lastSentSig = "";
                awaitingAutopilotReply = Boolean(expectReply);
                promptSentAt = Date.now();
                lastObsStableAt = Date.now();
                injectBusy = false;
                updateBadge(true);
                postJson("/ack_prompt", { id: promptId, tab: TAB_ID, url: getChatUrl(), tokens: readHeaderTokenCount() });
                showToast(msg, "#1f6f54");
            }

            function tryClick(clickAttempt) {
                const runBtn = findRunButton();
                if (runBtn) {
                    runBtn.click();
                    markDispatched("🤖 Автопилот: промпт вставлен и отправлен в AI Studio!");
                    return;
                }
                if (clickAttempt < 6) {
                    setTimeout(() => tryClick(clickAttempt + 1), 350);
                    return;
                }
                inputEl.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", ctrlKey: true, bubbles: true }));
                markDispatched("🤖 Автопилот: промпт отправлен (Ctrl+Enter)!");
            }

            setTimeout(() => tryClick(1), 350);
        }

        waitAndInject(1);
    }

    function checkStableTurnAndPoll() {
        const gen = isModelStillGenerating();
        const hasInput = Boolean(findPromptInput());
        const busy = (injectBusy || gen) ? 1 : 0;
        const vis = document.visibilityState === "visible" ? 1 : 0;
        const curUrl = getChatUrl();
        const curTokens = readHeaderTokenCount();
        if (curTokens >= 0) lastTokenCount = curTokens;

        syncNewChatUrlIfNeeded(curUrl, curTokens);

        if (curUrl && curUrl !== lastKnownUrl) {
            const wasNew = /\/prompts\/new_chat/i.test(curUrl);
            lastKnownUrl = curUrl;
            lastObsTurn = null;
            lastObsLen = -1;
            lastObsStableAt = Date.now();
            if (wasNew) lastSentSig = "";
            postJson("/tab_state", { tab: TAB_ID, url: curUrl, tokens: curTokens, vis: vis, has_input: hasInput ? 1 : 0 });
        }

        if (!gen && !injectBusy) {
            if (awaitingAutopilotReply && (Date.now() - promptSentAt > 3000)) {
                const gErr = detectGlobalErrorBanner();
                if (gErr) {
                    sendGenErrorToApp(gErr, false);
                }
            }
            const latestTurn = getLatestModelTurn();
            if (latestTurn) {
                const curLen = (latestTurn.textContent || "").length;
                if (latestTurn !== lastObsTurn || curLen !== lastObsLen) {
                    lastObsTurn = latestTurn;
                    lastObsLen = curLen;
                    lastObsStableAt = Date.now();
                } else if (Date.now() - lastObsStableAt >= (wasGenerating ? 1200 : 1600)) {
                    pushToApp(false, false);
                }
            }
        }
        wasGenerating = gen;

        const qs = `/next_prompt?busy=${busy}&has_input=${hasInput ? 1 : 0}&vis=${vis}&tab=${TAB_ID}&tokens=${curTokens}&url=${encodeURIComponent(curUrl)}`;
        httpGetJson(
            qs,
            (data) => {
                updateBadge(true);
                if (data && data.cmd && data.cmd.id && data.cmd.id !== lastHandledCmdId) {
                    lastHandledCmdId = data.cmd.id;
                    handleBrowserCommand(data.cmd);
                    return;
                }
                if (!busy && hasInput && data && data.id && data.text && data.id !== lastHandledPromptId) {
                    lastHandledPromptId = data.id;
                    injectBusy = true;
                    injectAndSendPrompt(data.id, data.text, data.expect_reply !== false);
                }
            },
            () => updateBadge(false)
        );
    }

    setTimeout(() => {
        lastKnownUrl = getChatUrl();
        const initTok = readHeaderTokenCount();
        if (initTok >= 0) lastTokenCount = initTok;
        syncNewChatUrlIfNeeded(lastKnownUrl, initTok);
        const t = getLatestModelTurn();
        if (t) {
            expandedTurns.add(t);
            lastObsTurn = t;
            lastObsLen = (t.textContent || "").length;
            lastObsStableAt = Date.now();
            const initRes = extractTurnPayload(t);
            if (initRes.kind && initRes.kind !== "gen_error") {
                lastSentSig = computePayloadSignature(initRes.kind, initRes.text);
            }
        }
    }, 1500);

    const oldWrap = document.getElementById("ai-bridge-wrap");
    if (oldWrap) oldWrap.remove();
    const oldBtn = document.getElementById("ai-bridge-push-btn");
    if (oldBtn) oldBtn.remove();

    const wrap = document.createElement("div");
    wrap.id = "ai-bridge-wrap";
    wrap.style = "position:fixed;bottom:16px;right:20px;display:flex;align-items:center;gap:6px;z-index:999999;";

    const badge = document.createElement("div");
    badge.id = "ai-bridge-status-badge";
    badge.textContent = "⚪ Подключаюсь...";
    badge.style = "background:#333;color:#fff;padding:8px 10px;border-radius:8px;font-family:sans-serif;font-size:12px;font-weight:bold;box-shadow:0 4px 12px rgba(0,0,0,0.4);user-select:none;";
    wrap.appendChild(badge);

    const btn = document.createElement("button");
    btn.id = "ai-bridge-push-btn";
    btn.textContent = "⚡ Отправить в AI Bridge";
    btn.style = "background:#0e639c;color:#fff;border:none;padding:9px 14px;border-radius:8px;font-family:sans-serif;font-size:13px;font-weight:bold;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,0.4);";
    btn.onclick = () => pushToApp(true, false);
    wrap.appendChild(btn);

document.body.appendChild(wrap);

    const observer = new MutationObserver((mutations) => {
        const external = mutations.some(m => {
            const tgt = m.target && m.target.nodeType === 1 ? m.target : (m.target && m.target.parentElement);
            return !(tgt && tgt.closest && tgt.closest("#ai-bridge-wrap, .ai-bridge-toast"));
        });
        if (!external) return;
        clearTimeout(idleTimer);
        idleTimer = setTimeout(() => pushToApp(false, false), 2000);
    });
    observer.observe(document.body, { childList: true, subtree: true, characterData: true });
    setInterval(checkStableTurnAndPoll, 1000);
    checkStableTurnAndPoll();
    showToast("🟢 Авто-мост + Автопилот AI Bridge v4.9 активен!");
})();"""

BROWSER_JS_GUIDE = f"""===========================================================================
🌐 ИНСТРУКЦИЯ: КАК ПОДКЛЮЧИТЬ ДВУСТОРОННИЙ АВТО-МОСТ + АВТОПИЛОТ (v4.9)
===========================================================================
✅ САМ JS-СКРИПТ v4.9 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)

Этот скрипт двусторонне соединяет Google AI Studio с программой через
локальный порт http://127.0.0.1:17321:
• Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
• Передаёт URL диалога, считывает счётчик токенов сверху AI Studio (предупреждение > 700k)
  и выполняет команды создания нового диалога, переключения на чат проекта и автопереименования чатов с номером!
• Отслеживает ошибки и обрывы генерации AI Studio (Model isn't available / незакрытые блоки),
  НЕ применяет оборванный код и автоматически ждёт и повторяет шаг (до 3 раз)!
• Показывает живой индикатор связи «🟢 Bridge v4.9» в правом нижнем углу AI Studio.
=======
        ✅ САМ JS-СКРИПТ v4.7 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)

Этот скрипт двусторонне соединяет Google AI Studio с программой через
локальный порт http://127.0.0.1:17321:
• Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
• Отслеживает ошибки и обрывы генерации AI Studio (Model isn't available / незакрытые блоки),
  НЕ применяет оборванный код и автоматически ждёт и повторяет шаг (до 3 раз)!
• Показывает живой индикатор связи «🟢 Bridge v4.7» в правом нижнем углу AI Studio.
===========================================================================
✅ САМ JS-СКРИПТ v4.6 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)

Этот скрипт двусторонне соединяет Google AI Studio с программой через
локальный порт http://127.0.0.1:17321:
• Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
• Отслеживает ошибки и обрывы генерации AI Studio (Model isn't available / незакрытые блоки),
  НЕ применяет оборванный код и автоматически ждёт и повторяет шаг (до 3 раз)!
• Показывает живой индикатор связи «🟢 Bridge v4.6» в правом нижнем углу AI Studio.
=======
===========================================================================
✅ САМ JS-СКРИПТ v4.7 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)

Этот скрипт двусторонне соединяет Google AI Studio с программой через
локальный порт http://127.0.0.1:17321:
• Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
• Отслеживает ошибки и обрывы генерации AI Studio (Model isn't available / незакрытые блоки),
  НЕ применяет оборванный код и автоматически ждёт и повторяет шаг (до 3 раз)!
• Показывает живой индикатор связи «🟢 Bridge v4.7» в правом нижнем углу AI Studio.
===========================================================================
✅ САМ JS-СКРИПТ v4.6 УЖЕ СКОПИРОВАН В ВАШ БУФЕР ОБМЕНА! (Можете сразу жать Ctrl+V)

Этот скрипт двусторонне соединяет Google AI Studio с программой через
локальный порт http://127.0.0.1:17321:
• Автоматически пересылает ответы ИИ (SEARCH/REPLACE, PLAN_STEPS, NEED_METHODS/FILES) в программу.
• Отслеживает ошибки и обрывы генерации AI Studio (Model isn't available / незакрытые блоки),
  НЕ применяет оборванный код и автоматически ждёт и повторяет шаг (до 3 раз)!
• Показывает живой индикатор связи «🟢 Bridge v4.6» в правом нижнем углу AI Studio.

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

_S_TAG = "<" * 7 + " SEARCH"
_D_TAG = "=" * 7
_R_TAG = ">" * 7 + " REPLACE"
_BT = "`" * 3

AI_CHEATSHEET = f"""-------------------------------------------------------------------
🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (ТОЛЬКО КОД — БЕЗ РУССКОГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
-------------------------------------------------------------------
1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать любой текст и объяснения на русском или английском языке вне блоков кода!
   НЕ пиши приветствий, вступлений, описаний того, что ты сделал, и выводов.
   Если мне понадобится объяснение — я сам попрошу его следующим сообщением.
2. Твой ответ должен состоять ТОЛЬКО из блоков кода {_BT}...{_BT} (ноль слов до, между и после блоков).
3. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок в тройные кавычки ({_BT}код{_BT}) и первой
   строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):

{_BT}csharp
FILE: путь/к/файлу.cs
{_S_TAG}
(точные старые строчки кода из файла)
{_D_TAG}
(новые строчки кода)
{_R_TAG}
{_BT}

4. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
• Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
  (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
• Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
  оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
• Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.

5. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
• НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
  ответь БЕЗ блоков SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (программа соберёт и отправит их автоматически):
  - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
{_BT}text
NEED_METHODS:
путь/к/файлу.cs::ИмяКласса.ИмяМетода
путь/к/файлу.py::ИмяМетода
{_BT}
  - Запрос файлов целиком:
{_BT}text
NEED_FILES:
путь/к/файлу1.cs
путь/к/файлу2.cs
{_BT}

6. РАЗБИЕНИЕ ЗАДАЧИ НА АВТО-ШАГИ (если я прошу составить план / разбить задачу на шаги):
• Ответь БЕЗ блоков SEARCH/REPLACE — ТОЛЬКО блоком PLAN_STEPS (программа загрузит шаги и сама по очереди
  отправит тебе указанные методы/классы/файлы для каждого шага):
{_BT}text
PLAN_STEPS:
STEP 1: Краткое описание шага 1 | METHODS: путь/к/файлу.cs::Класс.Метод1, путь/к/файлу.cs::Класс.Метод2 | FILES: путь/к/файлу2.cs
STEP 2: Краткое описание шага 2 | METHODS: путь/к/файлу.py::ИмяМетода
STEP 3: Краткое описание шага 3 | FILES: Program.cs
{_BT}
-------------------------------------------------------------------
Мое задание: """

AI_CHEATSHEET_COMMIT = f"""-------------------------------------------------------------------
🤖 СТРОГИЕ ПРАВИЛА ОТВЕТА (КОММИТ + КОД — БЕЗ ЛИШНЕГО ТЕКСТА И ОБЪЯСНЕНИЙ!)
-------------------------------------------------------------------
1. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО писать приветствия, вступления, длинные объяснения и выводы!
2. В самом начале ответа напиши ТОЛЬКО один короткий блок с названием коммита и описанием изменений (1–2 предложения) строго в таком формате:

{_BT}text
COMMIT_TITLE: Краткое название коммита (до 70 символов)
COMMIT_DESC: Краткое описание сделанных изменений в 1–2 предложениях.
{_BT}

3. Сразу после блока коммита — ТОЛЬКО блоки кода {_BT}...{_BT} (ноль лишних слов между и после блоков).
4. ОБЯЗАТЕЛЬНО оборачивай КАЖДЫЙ блок кода в тройные кавычки ({_BT}код{_BT}) и первой
   строкой внутри блока указывай точный путь FILE: путь/к/файлу (без HTML-комментариев вокруг FILE:):

{_BT}csharp
FILE: путь/к/файлу.cs
{_S_TAG}
(точные старые строчки кода из файла)
{_D_TAG}
(новые строчки кода)
{_R_TAG}
{_BT}

5. ВАЖНО ПРИ РАБОТЕ С КАРТОЙ ПРОЕКТА (если полный код файла тебе не был показан):
• Чтобы заменить метод из карты проекта: напиши в SEARCH только его 1 строку-сигнатуру из карты
  (например: public async Task<IActionResult> Index()), а в REPLACE — новый метод целиком с телом {{ ... }}.
• Чтобы создать новый файл ИЛИ полностью перезаписать существующий .cshtml / .cs файл (код которого не был показан):
  оставь блок между SEARCH и {_D_TAG} ПУСТЫМ!
• Чтобы удалить код: оставь блок между {_D_TAG} и REPLACE пустым.

6. ЗАПРОС КОДА ПЕРЕД ПРАВКОЙ (если из карты проекта не хватает реализации):
• НЕ выдумывай существующий код. Если перед правкой нужно увидеть реализацию конкретных методов или файлов,
  ответь БЕЗ блоков коммита и SEARCH/REPLACE — ТОЛЬКО коротким блоком запроса (программа соберёт и отправит их автоматически):
  - Запрос конкретных методов (предпочтительно для больших файлов, экономит контекст):
{_BT}text
NEED_METHODS:
путь/к/файлу.cs::ИмяКласса.ИмяМетода
путь/к/файлу.py::ИмяМетода
{_BT}
  - Запрос файлов целиком:
{_BT}text
NEED_FILES:
путь/к/файлу1.cs
путь/к/файлу2.cs
{_BT}

7. РАЗБИЕНИЕ ЗАДАЧИ НА АВТО-ШАГИ (если я прошу составить план / разбить задачу на шаги):
• Ответь БЕЗ блоков коммита и SEARCH/REPLACE — ТОЛЬКО блоком PLAN_STEPS (программа загрузит шаги и сама по очереди
  отправит тебе указанные методы/классы/файлы для каждого шага):
{_BT}text
PLAN_STEPS:
STEP 1: Краткое описание шага 1 | METHODS: путь/к/файлу.cs::Класс.Метод1, путь/к/файлу.cs::Класс.Метод2 | FILES: путь/к/файлу2.cs
STEP 2: Краткое описание шага 2 | METHODS: путь/к/файлу.py::ИмяМетода
STEP 3: Краткое описание шага 3 | FILES: Program.cs
{_BT}
-------------------------------------------------------------------
Мое задание: """

def find_indent_block_end(lines: list[str], start_idx: int) -> int:
    if start_idx >= len(lines):
        return len(lines)
    base_indent = len(lines[start_idx]) - len(lines[start_idx].lstrip())
    end_idx = start_idx + 1
    for i in range(start_idx + 1, len(lines)):
        stripped = lines[i].strip()
        if not stripped or stripped.startswith('#'):
            continue
        cur_indent = len(lines[i]) - len(lines[i].lstrip())
        if cur_indent <= base_indent:
            break
        end_idx = i + 1
    return end_idx

def read_text_file_smart(abs_path: str) -> str:
    """Читает текстовый файл: UTF-8 (со снятием BOM), затем CP1251, иначе UTF-8 replace."""
    with open(abs_path, 'rb') as f:
        raw = f.read()
    for enc in ('utf-8-sig', 'cp1251'):
        try:
            return raw.decode(enc).replace('\r\n', '\n').replace('\r', '\n')
        except UnicodeDecodeError:
            continue
    return raw.decode('utf-8', errors='replace').replace('\r\n', '\n').replace('\r', '\n')


def _strip_c_comments_and_strings_line(
    line: str,
    in_block_comment: bool = False,
    in_verbatim_str: bool = False,
    raw_quote_cnt: int = 0,
) -> tuple[str, bool, bool, int]:
    """Удаляет комментарии (//, /* */) и содержимое строковых/символьных литералов для C#/C++/Java/JS/TS."""
    out = []
    i = 0
    n = len(line)
    while i < n:
        if in_block_comment:
            end_c = line.find('*/', i)
            if end_c == -1:
                break
            in_block_comment = False
            i = end_c + 2
            out.append(' ')
            continue

        if raw_quote_cnt > 0:
            found_end = False
            while i < n:
                if line[i] == '"':
                    j = i
                    while j < n and line[j] == '"':
                        j += 1
                    if (j - i) >= raw_quote_cnt:
                        raw_quote_cnt = 0
                        i = j
                        out.append('""')
                        found_end = True
                        break
                    i = j
                else:
                    i += 1
            if not found_end:
                break
            continue

        if in_verbatim_str:
            if line[i] == '"':
                if i + 1 < n and line[i + 1] == '"':
                    i += 2
                    continue
                in_verbatim_str = False
                out.append('""')
                i += 1
                continue
            i += 1
            continue

        ch = line[i]
        nxt = line[i + 1] if i + 1 < n else ''

        if ch == '/' and nxt == '/':
            break
        if ch == '/' and nxt == '*':
            in_block_comment = True
            i += 2
            continue
        if (ch == '@' and nxt == '"') or (i + 2 < n and line[i:i + 3] in ('$@"', '@$"')):
            in_verbatim_str = True
            i += 2 if (ch == '@' and nxt == '"') else 3
            continue
        if ch == '"':
            j = i
            while j < n and line[j] == '"':
                j += 1
            q_run = j - i
            if q_run >= 3:
                k = j
                closed_same = False
                while k < n:
                    if line[k] == '"':
                        m = k
                        while m < n and line[m] == '"':
                            m += 1
                        if (m - k) >= q_run:
                            i = m
                            out.append('""')
                            closed_same = True
                            break
                        k = m
                    else:
                        k += 1
                if not closed_same:
                    raw_quote_cnt = q_run
                    break
                continue
            if q_run == 2:
                out.append('""')
                i = j
                continue
            i = j
            while i < n:
                if line[i] == '\\':
                    i += 2
                    continue
                if line[i] == '"':
                    i += 1
                    break
                i += 1
            out.append('""')
            continue
        if ch == "'":
            prev_is_digit = i > 0 and line[i - 1].isdigit()
            if not prev_is_digit:
                j = i + 1
                found_close = False
                while j < n:
                    if line[j] == '\\':
                        j += 2
                        continue
                    if line[j] == "'":
                        j += 1
                        found_close = True
                        break
                    j += 1
                if found_close:
                    out.append("''")
                    i = j
                    continue
        out.append(ch)
        i += 1

    return ''.join(out), in_block_comment, in_verbatim_str, raw_quote_cnt


def find_brace_block_end(lines: list[str], start_idx: int) -> int:
    depth = 0
    found_open = False
    in_blk = False
    in_verb = False
    raw_q = 0
    for i in range(start_idx, len(lines)):
        code_part, in_blk, in_verb, raw_q = _strip_c_comments_and_strings_line(
            lines[i], in_blk, in_verb, raw_q
        )
        for ch in code_part:
            if ch == '{':
                depth += 1
                found_open = True
            elif ch == '}':
                depth -= 1
                if found_open and depth <= 0:
                    return i + 1
            elif ch == ';' and not found_open and depth == 0:
                return i + 1
    return len(lines) if found_open else min(start_idx + 1, len(lines))


def parse_code_structure(code_str: str, ext: str):
    """Парсит классы и методы (Python, C#, C++, Java, JS/TS), включая top-level методы C# и вложенные типы."""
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
    clean_lines = []
    in_blk = False
    in_verb = False
    raw_q = 0
    for ln in lines:
        cl, in_blk, in_verb, raw_q = _strip_c_comments_and_strings_line(ln, in_blk, in_verb, raw_q)
        clean_lines.append(cl)

    cls_rx = re.compile(
        r'^\s*(?:\[[^\]]*\]\s*)*'
        r'(?:(?:public|private|protected|internal|static|sealed|abstract|partial|readonly|ref|file|unsafe|new|export|default|declare)\s+)*'
        r'(record\s+(?:class|struct)|class|struct|interface|record|enum)\s+([A-Za-z_][A-Za-z0-9_]*)'
    )
    member_fn_rx = re.compile(
        r'^\s*(?:\[[^\]]*\]\s*)*'
        r'(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new|extern|unsafe|partial|abstract|readonly|export|default)\s+)*'
        r'(?:(?:\([^)]*\)|[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\*\s]*?)\s+)?'
        r'(?:[A-Za-z_][A-Za-z0-9_]*\.)?'
        r'([A-Za-z_~][A-Za-z0-9_]*)(?:<[^>()]+>)?\s*\('
    )
    top_cs_fn_rx = re.compile(
        r'^\s*(?:\[[^\]]*\]\s*)*'
        r'(?:(?:static|async|unsafe|extern)\s+)*'
        r'(?:(?:\([^)]*\)|[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\*]*)\s+)'
        r'([A-Za-z_][A-Za-z0-9_]*)(?:<[^>()]+>)?\s*\('
    )
    top_js_fn_rx = re.compile(
        r'^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s+([A-Za-z_$][A-Za-z0-9_$]*)\s*\('
    )
    skip_kw = {
        'if', 'for', 'foreach', 'while', 'switch', 'catch', 'using', 'lock', 'fixed',
        'return', 'throw', 'new', 'typeof', 'nameof', 'sizeof', 'checked', 'unchecked',
        'await', 'yield', 'else', 'do', 'try', 'case', 'where', 'delegate', 'class',
        'struct', 'interface', 'record', 'enum', 'namespace', 'get', 'set', 'init',
        'add', 'remove', 'var', 'const', 'let', 'function',
    }

    def _is_top_func_header(start_i: int) -> bool:
        joined = ' '.join(clean_lines[start_i:min(start_i + 6, len(clean_lines))])
        p_open = joined.find('(')
        if p_open == -1:
            return False
        p_depth = 0
        p_close = -1
        for k in range(p_open, len(joined)):
            if joined[k] == '(':
                p_depth += 1
            elif joined[k] == ')':
                p_depth -= 1
                if p_depth == 0:
                    p_close = k
                    break
        if p_close == -1:
            return False
        after = joined[p_close + 1:].lstrip()
        while after.startswith('where '):
            m_w = re.match(r'^where\s+[A-Za-z_][A-Za-z0-9_]*\s*:[^{;=]+', after)
            if not m_w:
                break
            after = after[m_w.end():].lstrip()
        return after.startswith('{') or after.startswith('=>')

    def _parse_class_block(start_i: int, end_ln: int, m_cls_obj):
        type_kw = m_cls_obj.group(1)
        cls_name = m_cls_obj.group(2)
        cls_item = {
            'name': f"📦 {cls_name}",
            'raw_name': cls_name,
            'kind': 'class',
            'start': start_i + 1,
            'end': end_ln,
            'children': [],
        }
        nested_items = []
        if not type_kw.startswith('enum'):
            rel_depth = 0
            skip_until = 0
            for i in range(start_i, min(end_ln, len(lines))):
                cl = clean_lines[i]
                if i > start_i and rel_depth == 1 and (i + 1) > skip_until:
                    m_nested = cls_rx.match(cl)
                    if m_nested:
                        sub_end = find_brace_block_end(lines, i)
                        nested_items.extend(_parse_class_block(i, sub_end, m_nested))
                        skip_until = sub_end
                    elif '(' in cl:
                        before_p = cl.split('(', 1)[0]
                        if (
                            ('=' not in before_p or 'operator' in before_p)
                            and not re.search(r'\bdelegate\b', before_p)
                            and not re.search(r'\{\s*(?:get|set|init)\b', cl)
                        ):
                            m_fn = member_fn_rx.match(cl)
                            if m_fn:
                                fn_name = m_fn.group(1)
                                first_tok = before_p.strip().split()[0] if before_p.strip() else ''
                                if fn_name not in skip_kw and first_tok not in skip_kw:
                                    fn_end = find_brace_block_end(lines, i)
                                    cls_item['children'].append({
                                        'name': f"🔧 {fn_name}()",
                                        'raw_name': fn_name,
                                        'kind': 'func',
                                        'start': i + 1,
                                        'end': fn_end,
                                    })
                                    skip_until = fn_end
                rel_depth += cl.count('{') - cl.count('}')
        return [cls_item] + nested_items

    idx = 0
    file_depth = 0
    while idx < len(lines):
        cl = clean_lines[idx]
        m_cls = cls_rx.match(cl)
        if m_cls:
            end_ln = find_brace_block_end(lines, idx) if ext != '.py' else find_indent_block_end(lines, idx)
            items.extend(_parse_class_block(idx, end_ln, m_cls))
            for k in range(idx, min(end_ln, len(lines))):
                file_depth += clean_lines[k].count('{') - clean_lines[k].count('}')
            idx = max(end_ln, idx + 1)
            continue

        if ext == '.cs' and file_depth == 0 and '(' in cl:
            before_p = cl.split('(', 1)[0]
            if '=' not in before_p and not before_p.rstrip().endswith('.'):
                first_tok = before_p.strip().split()[0] if before_p.strip() else ''
                m_top = top_cs_fn_rx.match(cl)
                if m_top and m_top.group(1) not in skip_kw and first_tok not in skip_kw and _is_top_func_header(idx):
                    fn_name = m_top.group(1)
                    fn_end = find_brace_block_end(lines, idx)
                    items.append({
                        'name': f"🔧 {fn_name}()",
                        'raw_name': fn_name,
                        'kind': 'func',
                        'start': idx + 1,
                        'end': fn_end,
                        'children': [],
                    })
                    for k in range(idx, min(fn_end, len(lines))):
                        file_depth += clean_lines[k].count('{') - clean_lines[k].count('}')
                    idx = max(fn_end, idx + 1)
                    continue
        elif ext in ('.js', '.ts', '.tsx', '.jsx') and file_depth == 0:
            m_js = top_js_fn_rx.match(cl)
            if m_js:
                fn_name = m_js.group(1)
                fn_end = find_brace_block_end(lines, idx)
                items.append({
                    'name': f"🔧 {fn_name}()",
                    'raw_name': fn_name,
                    'kind': 'func',
                    'start': idx + 1,
                    'end': fn_end,
                    'children': [],
                })
                for k in range(idx, min(fn_end, len(lines))):
                    file_depth += clean_lines[k].count('{') - clean_lines[k].count('}')
                idx = max(fn_end, idx + 1)
                continue

        file_depth += cl.count('{') - cl.count('}')
        idx += 1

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
        self.auto_git_push_var = tk.BooleanVar(value=False)
        self.auto_git_pull_var = tk.BooleanVar(value=True)
        self.auto_git_tags_var = tk.BooleanVar(value=False)
        self._project_git_prefs = {}
        self._suppress_pref_save = False
        self._project_steps = {}
        self._project_pending_pushes = {}
        self._project_plan_excluded = {}
        self._skeleton_cache = {}
        self.apply_ctx_filter_to_all_var = tk.BooleanVar(value=True)
        self.plan_only_heavy_var = tk.BooleanVar(value=True)
        self.plan_heavy_thresh_var = tk.StringVar(value="600")
        self.step_verify_mode_var = tk.StringVar(value="Сборка + запуск")
        self.ui_font_size_var = tk.IntVar(value=11)
        self._autopilot_running = False
        self._autopilot_step_idx = None
        self._autopilot_phase = "idle"
        self._autopilot_phase_note = ""
        self._autopilot_need_rounds = 0
        self._autopilot_pending_commit = None
        self._autopilot_prompt_lock = threading.Lock()
        self._autopilot_pending_prompt = None
        self._autopilot_verify_timer_id = None
        self._autopilot_stop_by_verify = False
        self._autopilot_run_ok_scheduled = False
        self._browser_last_ping = 0.0
        self._browser_preferred_tab_id = ""
        self._browser_preferred_tab_seen = 0.0
        self._browser_cmd_lock = threading.Lock()
        self._browser_pending_cmd = None
        self._browser_current_url = ""
        self._browser_current_tokens = -1
        self._browser_tab_urls = {}
        self._browser_new_chat_pending = False
        self._browser_token_warn_url = ""
        self._project_chat_urls = {}
        self._project_chat_pinned = {}
        self._project_chat_counters = {}
        self._project_chat_titles = {}
        self._project_total_time_sec = {}
        self._project_chat_tokens = {}
        self._project_total_tokens = {}
        self.selected_browser_var = tk.StringVar(value="Авто (по умолчанию)")
        self.auto_launch_browser_var = tk.BooleanVar(value=True)
        self._browser_auto_launched = False
        self._processed_need_sigs = set()
        self._standalone_need_streak = 0
        self._standalone_need_last_ts = 0.0
        self.search_var = tk.StringVar()
        self.search_case_var = tk.BooleanVar(value=False)
        self.search_whole_var = tk.BooleanVar(value=False)
        self.smart_search_var = tk.BooleanVar(value=True)
        self._search_after_id = None
        self._last_seen_clipboard = ""
        self._last_collected_bundle = ""
        self.current_file = None
        self.current_line = 1
        self.nav_history = []
        self.sticky_target_line = None
        self._code_start_ed_line = 1
        self._saved_layout = {}
        self._layout_restored = False
        self._processed_signatures = set()
        self.run_proc = None
        self.build_errors = []
        self._seen_err_keys = set()
        self._opened_run_url = False
        self.selected_context_var = tk.StringVar(value="")
        self.mig_name_var = tk.StringVar(value="")
        self._saved_contexts = {}

        self.github_auth_mode = "browser"
        self.github_token = ""
        self.github_user = ""
        self.github_email = ""
        self.last_ai_commit_title = ""
        self.last_ai_commit_desc = ""
        self._git_lock = threading.Lock()
        self._conflict_win = None
        self._pending_stash_pop = False
        self._auto_pull_busy = False
        self.active_view_mode = "code"
        self._git_commits_data = []
        self._git_filtered_commits = []
        self._git_selected_sha = None
        self._git_branch_filter = None
        self._git_show_local_changes = False
        self._git_current_branch = "main"
        self._git_sel_rect_id = None
        self._git_search_var = tk.StringVar()
        self._git_search_after_id = None
        self._git_canvas_resize_id = None
        # ГОТОВО
        # Шаг 1.2 выполнен
        # Шаг 1.3 выполнен

        self._setup_styles()
        self._build_ui()
        self._load_config()

        # Автосохранение глобальных галочек и персональных Git-настроек активного проекта
        for var in (
            self.auto_apply_var,
            self.search_case_var,
            self.search_whole_var,
            self.smart_search_var,
            self.step_verify_mode_var,
            self.apply_ctx_filter_to_all_var,
            self.plan_only_heavy_var,
            self.selected_browser_var,
            self.auto_launch_browser_var,
        ):
            var.trace_add("write", lambda *_: (not self._suppress_pref_save) and self._save_config())
        for g_var in (
            self.auto_git_push_var,
            self.auto_git_pull_var,
            self.auto_git_tags_var,
        ):
            g_var.trace_add("write", lambda *_: self._on_git_pref_changed())
        self.selected_context_var.trace_add("write", lambda *_: self._on_context_changed())

        self._resize_after_id = None
        self.bind("<Configure>", self._on_window_configure)
        self.bind("<Control-plus>", lambda e: self._change_font_size(1))
        self.bind("<Control-equal>", lambda e: self._change_font_size(1))
        self.bind("<Control-KP_Add>", lambda e: self._change_font_size(1))
        self.bind("<Control-minus>", lambda e: self._change_font_size(-1))
        self.bind("<Control-KP_Subtract>", lambda e: self._change_font_size(-1))
        self.bind_all("<Control-KeyPress>", self._on_global_ctrl_key)
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self._last_seen_clipboard = self.get_clipboard()
        self._start_browser_bridge_server()
        self.after(500, self._watch_clipboard)
        self.after(700, self._refresh_github_status_async)
        self.after(1500, self._update_bridge_indicator_tick)
        self.after(2200, self._periodic_auto_pull_tick)
        self.after(2800, self._maybe_auto_launch_browser_on_start)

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

    def _is_permanent_aistudio_chat_url(self, url: str) -> bool:
        return bool(re.search(r'/prompts/(?!new_chat(?:[/?#]|$))[A-Za-z0-9_-]{6,}', str(url or ""), re.IGNORECASE))

    def _ensure_browser_cmd_queue(self):
        if not hasattr(self, "_browser_cmd_lock"):
            self._browser_cmd_lock = threading.Lock()
        if not hasattr(self, "_browser_cmd_queue") or not isinstance(self._browser_cmd_queue, list):
            self._browser_cmd_queue = []
        if not hasattr(self, "_browser_pending_cmd"):
            self._browser_pending_cmd = None
        if not hasattr(self, "_browser_cmd_seq"):
            self._browser_cmd_seq = 0

    def _get_head_browser_cmd_locked(self) -> dict | None:
        q = getattr(self, "_browser_cmd_queue", None)
        if isinstance(q, list) and q:
            self._browser_pending_cmd = q[0]
            return q[0]
        return getattr(self, "_browser_pending_cmd", None)

    def _ack_browser_cmd_locked(self, ack_id: str = "") -> dict | None:
        q = getattr(self, "_browser_cmd_queue", None)
        if isinstance(q, list) and q:
            idx = 0 if not ack_id else -1
            if ack_id:
                for i, item in enumerate(q):
                    if item.get("id") == ack_id:
                        idx = i
                        break
            if idx >= 0:
                cleared = q.pop(idx)
                self._browser_pending_cmd = q[0] if q else None
                return cleared
        c = getattr(self, "_browser_pending_cmd", None)
        if c and (not ack_id or c.get("id") == ack_id):
            self._browser_pending_cmd = None
            return c
        return None

    def _cancel_pending_switch_commands(self):
        self._ensure_browser_cmd_queue()
        with self._browser_cmd_lock:
            self._browser_cmd_queue = [
                c for c in self._browser_cmd_queue if c.get("type") != "switch_chat"
            ]
            if self._browser_cmd_queue:
                self._browser_pending_cmd = self._browser_cmd_queue[0]
            elif isinstance(self._browser_pending_cmd, dict) and self._browser_pending_cmd.get("type") == "switch_chat":
                self._browser_pending_cmd = None

    def _find_browser_tab_for_url(self, target_url: str) -> str:
        norm_target = (
            self._normalize_chat_url(target_url)
            if hasattr(self, "_normalize_chat_url")
            else str(target_url or "").strip().rstrip("/")
        )
        if not norm_target:
            return ""
        tabs = getattr(self, "_browser_tab_urls", None)
        if not isinstance(tabs, dict):
            return ""
        for tid, turl in list(tabs.items()):
            if tid and self._is_chat_url_match(turl, norm_target):
                return str(tid)
        return ""

    def _enqueue_browser_command(
        self,
        cmd_type: str,
        url: str = "",
        title: str = "",
        target_tab: str = "",
        extra: dict | None = None,
    ) -> str:
        self._ensure_browser_cmd_queue()
        with self._browser_cmd_lock:
            if cmd_type == "switch_chat":
                norm_new = (
                    self._normalize_chat_url(url)
                    if hasattr(self, "_normalize_chat_url")
                    else str(url or "").strip()
                )
                for existing in self._browser_cmd_queue:
                    if existing.get("type") == "switch_chat":
                        norm_ex = (
                            self._normalize_chat_url(existing.get("url", ""))
                            if hasattr(self, "_normalize_chat_url")
                            else str(existing.get("url", "")).strip()
                        )
                        if norm_ex == norm_new:
                            if target_tab:
                                existing["target_tab"] = str(target_tab).strip()
                            self._browser_pending_cmd = self._browser_cmd_queue[0]
                            return str(existing["id"])
            elif cmd_type == "rename_chat":
                norm_new = (
                    self._normalize_chat_url(url)
                    if hasattr(self, "_normalize_chat_url")
                    else str(url or "").strip()
                )
                clean_title = str(title or "").strip()
                for existing in self._browser_cmd_queue:
                    if existing.get("type") == "rename_chat":
                        norm_ex = (
                            self._normalize_chat_url(existing.get("url", ""))
                            if hasattr(self, "_normalize_chat_url")
                            else str(existing.get("url", "")).strip()
                        )
                        if norm_ex == norm_new:
                            if clean_title:
                                existing["title"] = clean_title
                            if target_tab:
                                existing["target_tab"] = str(target_tab).strip()
                            existing["created_at"] = time.time()
                            existing["dispatched"] = False
                            existing["dispatched_at"] = 0.0
                            self._browser_pending_cmd = self._browser_cmd_queue[0]
                            return str(existing["id"])
            elif cmd_type == "new_chat":
                self._browser_cmd_queue = [
                    c for c in self._browser_cmd_queue if c.get("type") != "switch_chat"
                ]

            self._browser_cmd_seq += 1
            cmd_id = f"cmd_{int(time.time() * 1000)}_{self._browser_cmd_seq}_{cmd_type}"
            cmd = {
                "id": cmd_id,
                "type": cmd_type,
                "url": url,
                "title": str(title or "").strip(),
                "target_tab": str(target_tab or "").strip(),
                "created_at": time.time(),
                "dispatched": False,
                "dispatched_at": 0.0,
            }
            if isinstance(extra, dict):
                for k, v in extra.items():
                    if k not in ("id", "type", "dispatched", "dispatched_at"):
                        cmd[k] = v
            self._browser_cmd_queue.append(cmd)
            self._browser_pending_cmd = self._browser_cmd_queue[0]
        return cmd_id

    def _fallback_open_chat_if_switch_unacked(self, cmd_id: str, url: str):
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        self._ensure_browser_cmd_queue()
        if cur_url and self._is_chat_url_match(cur_url, url):
            with self._browser_cmd_lock:
                self._ack_browser_cmd_locked(cmd_id)
            return
        stale_cmd = None
        now_ts = time.time()
        with self._browser_cmd_lock:
            for item in self._browser_cmd_queue:
                if item.get("id") == cmd_id and item.get("type") == "switch_chat":
                    if now_ts - float(item.get("created_at", now_ts)) < 2.0:
                        return
                    stale_cmd = item
                    break
            if stale_cmd:
                self._ack_browser_cmd_locked(cmd_id)
        if stale_cmd and self._open_url_in_selected_browser(url, check_running=False):
            self.log_write(
                f"🌐 [AI Studio] Мост не подтвердил переключение — открыл чат проекта в браузере: {url}\n",
                "log_reason",
            )

    def switch_to_project_chat(self, url: str = "", reason: str = "", open_fallback: bool = True) -> bool:
        target_url = (url or "").strip() or (
            self._get_active_project_chat_url() if hasattr(self, "_get_active_project_chat_url") else ""
        )
        if not target_url or not target_url.startswith("https://aistudio.google.com/"):
            return False
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        if cur_url and self._is_chat_url_match(cur_url, target_url):
            return True
        self._ensure_browser_cmd_queue()
        r_note = f" ({reason})" if reason else ""
        bridge_online = (time.time() - getattr(self, "_browser_last_ping", 0.0)) < 6.0
        if bridge_online:
            target_tab = self._find_browser_tab_for_url(target_url)
            cmd_id = self._enqueue_browser_command("switch_chat", url=target_url, target_tab=target_tab)
            if target_tab:
                self._browser_preferred_tab_id = target_tab
                self._browser_preferred_tab_seen = time.time()
            self.log_write(f"🔀 [AI Studio] Переключаю на чат проекта{r_note}: {target_url}\n", "log_info")
            if open_fallback and hasattr(self, "after"):
                try:
                    self.after(2500, lambda cid=cmd_id, u=target_url: self._fallback_open_chat_if_switch_unacked(cid, u))
                except Exception:
                    pass
            return True
        if open_fallback:
            opened = self._open_url_in_selected_browser(target_url, check_running=False)
            if opened:
                self.log_write(
                    f"🌐 [AI Studio] Мост не подключён — открыл чат проекта{r_note}: {target_url}\n",
                    "log_reason",
                )
            return opened
        return False

    def _pick_browser_cmd_locked(
        self,
        tab_id: str,
        cur_url: str,
        tab_allowed: bool,
        is_vis: bool,
        now_ts: float,
    ) -> tuple[dict | None, bool]:
        q = getattr(self, "_browser_cmd_queue", None)
        if not isinstance(q, list):
            c = getattr(self, "_browser_pending_cmd", None)
            if not c:
                return None, False
            candidates = [c]
        else:
            kept = [
                item
                for item in q
                if not (
                    item.get("type") == "rename_chat"
                    and (now_ts - float(item.get("created_at", now_ts))) > 120.0
                )
            ]
            if len(kept) != len(q):
                q[:] = kept
            self._browser_pending_cmd = q[0] if q else None
            candidates = q

        has_nav_inflight = any(
            item.get("type") in ("new_chat", "switch_chat") for item in candidates
        )
        for item in candidates:
            c_type = item.get("type", "new_chat")
            if c_type == "rename_chat" and has_nav_inflight:
                continue
            c_url = str(item.get("url") or "").strip()
            c_target_tab = str(item.get("target_tab") or "").strip()
            if c_type == "rename_chat" and c_url:
                cmd_tab_ok = bool(cur_url) and self._is_chat_url_match(cur_url, c_url)
            else:
                cmd_tab_ok = (
                    tab_allowed
                    or is_vis
                    or (c_type == "switch_chat" and bool(c_target_tab) and tab_id == c_target_tab)
                )
            if cmd_tab_ok and (not item.get("dispatched") or (now_ts - float(item.get("dispatched_at", 0.0)) > 8.0)):
                return item, has_nav_inflight
        return None, has_nav_inflight

    def request_browser_rename_chat(self, url: str = "", title: str = "", force: bool = False) -> str:
        target_url = (
            (url or "").strip()
            or str(getattr(self, "_browser_current_url", "") or "").strip()
            or self._get_active_project_chat_url()
        )
        if not self._is_permanent_aistudio_chat_url(target_url):
            return ""
        clean_title = self._assign_project_chat_title(target_url, title=title, save=True)
        if not clean_title:
            return ""
        if not hasattr(self, "_browser_renamed_cache") or not isinstance(self._browser_renamed_cache, dict):
            self._browser_renamed_cache = {}
        proj_key = self._norm_proj_key(self.active_project)
        norm_url = self._normalize_chat_url(target_url)
        cache_key = (proj_key, norm_url)
        if not force and self._browser_renamed_cache.get(cache_key) == clean_title:
            return ""
        self._browser_renamed_cache[cache_key] = clean_title
        target_tab = self._find_browser_tab_for_url(target_url)
        return self._enqueue_browser_command("rename_chat", url=target_url, title=clean_title, target_tab=target_tab)

    def request_browser_new_chat(self, url: str = "https://aistudio.google.com/prompts/new_chat") -> str:
        self._browser_new_chat_pending = True
        self._browser_new_chat_prev_url = getattr(self, "_browser_current_url", "")
        self._browser_last_logged_new_chat_url = ""
        proj_key = self._norm_proj_key(self.active_project)
        prev_pk = getattr(self, "_browser_new_chat_pending_proj_key", "")
        prev_title = str(getattr(self, "_browser_new_chat_pending_title", "") or "").strip()
        if prev_title and prev_pk == proj_key and not self._is_permanent_aistudio_chat_url(getattr(self, "_browser_current_url", "")):
            next_title = prev_title
        else:
            _, next_title = self._allocate_next_project_chat_title(url="", save=True)
        self._browser_new_chat_pending_proj_key = proj_key
        self._browser_new_chat_pending_title = next_title
        return self._enqueue_browser_command("new_chat", url=url, title=next_title)

    def _record_project_chat_url(
        self,
        url: str,
        force: bool = False,
        override_pinned: bool = False,
        title: str = "",
    ) -> bool:
        clean_url = (url or "").strip()
        if not clean_url.startswith("https://aistudio.google.com/"):
            return False
        key = self._norm_proj_key(self.active_project)
        if not key:
            return False
        self._ensure_project_chat_state()
        old_url = str(self._project_chat_urls.get(key) or "").strip()
        is_pinned = bool(self._project_chat_pinned.get(key, False) and old_url)
        if is_pinned and not override_pinned:
            return False
        if not force and old_url:
            return False
        if old_url == clean_url:
            return False
        self._project_chat_urls[key] = clean_url
        if is_pinned and override_pinned:
            self._project_chat_pinned[key] = True
        if self._is_permanent_aistudio_chat_url(clean_url):
            self._assign_project_chat_title(clean_url, title=title, save=False)
        self._save_config()
        return True

    def _on_browser_telemetry(self, tab_id: str, url: str, tokens: int, is_vis: bool = True, has_input: bool = True):
        if not hasattr(self, "_browser_tab_urls") or not isinstance(self._browser_tab_urls, dict):
            self._browser_tab_urls = {}
        clean_url = (url or "").strip()
        if tab_id and clean_url:
            self._browser_tab_urls[tab_id] = clean_url

        if clean_url.startswith("https://aistudio.google.com/"):
            prev_url = getattr(self, "_browser_current_url", "")
            url_changed = (clean_url != prev_url)
            self._browser_current_url = clean_url
            if tokens >= 0:
                self._browser_current_tokens = tokens
            elif url_changed:
                self._browser_current_tokens = -1

            recorded = False
            if getattr(self, "_browser_new_chat_pending", False):
                prev_nc = getattr(self, "_browser_new_chat_prev_url", "")
                if self._is_permanent_aistudio_chat_url(clean_url) and clean_url != prev_nc:
                    self._on_browser_new_chat_url(clean_url, is_final=True, tokens=tokens, tab_id=tab_id)
            elif self._is_permanent_aistudio_chat_url(clean_url):
                recorded = self._record_project_chat_url(clean_url, force=False)
                if recorded:
                    rec_title = self._get_chat_title_for_url(clean_url)
                    if rec_title:
                        self.request_browser_rename_chat(clean_url, title=rec_title)
            if tokens > 0 and self._is_permanent_aistudio_chat_url(clean_url):
                self._record_project_chat_tokens(clean_url, tokens, save=True)
            if url_changed or recorded:
                self._refresh_project_chat_ui()

        cur_tok = getattr(self, "_browser_current_tokens", -1)
        cur_u = getattr(self, "_browser_current_url", clean_url)
        if cur_tok >= 700_000:
            if getattr(self, "_browser_token_warn_url", "") != cur_u:
                self._browser_token_warn_url = cur_u
                self.log_write(
                    f"\n⚠️ [ТОКЕНЫ AI STUDIO] В текущем диалоге уже ~{self._format_tok(cur_tok)} токенов (> 700 000)! "
                    "Скоро кончатся токены — не начинайте большую задачу, лучше создайте новый диалог.\n",
                    "log_err",
                )
                self.status_var.set(
                    f"⚠️ В AI Studio уже {self._format_tok(cur_tok)} токенов (> 700k) — не начинайте большую задачу!"
                )
        elif cur_tok >= 0 and cur_tok < 700_000 and getattr(self, "_browser_token_warn_url", "") == cur_u:
            self._browser_token_warn_url = ""

    def _on_browser_new_chat_url(self, url: str, is_final: bool = False, cmd_id: str = "", tokens: int = -1, tab_id: str = ""):
        clean_url = (url or "").strip()
        if not clean_url.startswith("https://aistudio.google.com/"):
            return
        self._browser_current_url = clean_url
        if tokens >= 0:
            self._browser_current_tokens = tokens
        elif is_final or "/prompts/new_chat" in clean_url.lower():
            self._browser_current_tokens = 0
        self._browser_token_warn_url = ""

        is_perm = self._is_permanent_aistudio_chat_url(clean_url)
        assigned_title = ""
        saved_url = False
        if is_perm:
            proj_key = self._norm_proj_key(self.active_project)
            pending_pk = getattr(self, "_browser_new_chat_pending_proj_key", "")
            pending_title = str(getattr(self, "_browser_new_chat_pending_title", "") or "").strip()
            if pending_pk and pending_pk != proj_key:
                pending_title = ""
            self._browser_new_chat_pending_title = ""
            self._browser_new_chat_pending_proj_key = ""
            assigned_title = self._assign_project_chat_title(clean_url, title=pending_title, save=False)
            if tokens > 0:
                self._record_project_chat_tokens(clean_url, tokens, proj_path=self.active_project, save=False)
            saved_url = self._record_project_chat_url(clean_url, force=True, title=assigned_title)
            if not saved_url:
                self._save_config()
            if assigned_title:
                self.request_browser_rename_chat(clean_url, title=assigned_title)
        else:
            self._record_project_chat_url(clean_url, force=True)

        if is_final or is_perm:
            self._browser_new_chat_pending = False
            if getattr(self, "_browser_last_logged_new_chat_url", "") != clean_url:
                self._browser_last_logged_new_chat_url = clean_url
                t_note = f" «{assigned_title}»" if assigned_title else ""
                if is_perm and not saved_url and self._is_project_chat_pinned():
                    self.log_write(f"🆕 [AI Studio] Новый диалог создан{t_note} (закреплённый чат проекта сохранён): {clean_url}\n", "log_ok")
                    self.status_var.set(f"🆕 Новый диалог{t_note} назван (чат проекта остался закреплён).")
                else:
                    self.log_write(f"🆕 [AI Studio] Новый диалог создан{t_note}, URL сохранён: {clean_url}\n", "log_ok")
                    self.status_var.set(f"🆕 Новый диалог{t_note} записан для проекта: {clean_url}")
        else:
            self._browser_new_chat_pending = True
            if getattr(self, "_browser_last_logged_new_chat_url", "") != clean_url:
                self._browser_last_logged_new_chat_url = clean_url
                self.log_write(f"🆕 [AI Studio] Открыт новый диалог ({clean_url}) — постоянный URL запишется после первого сообщения.\n", "log_info")
                self.status_var.set("🆕 Открыт новый диалог AI Studio — жду постоянный URL...")
        self._refresh_project_chat_ui()

    def _start_browser_bridge_server(self):
        """Двусторонний локальный HTTP-мост (127.0.0.1:17321) для авто-применения и Автопилота."""
        app_ref = self
        self._ensure_browser_cmd_queue()
        if not hasattr(self, "_browser_current_url"):
            self._browser_current_url = ""
        if not hasattr(self, "_browser_current_tokens"):
            self._browser_current_tokens = -1
        if not hasattr(self, "_browser_tab_urls"):
            self._browser_tab_urls = {}
        if not hasattr(self, "_browser_new_chat_pending"):
            self._browser_new_chat_pending = False

        class ReusableThreadingHTTPServer(ThreadingHTTPServer):
            allow_reuse_address = True

        class BridgeHandler(BaseHTTPRequestHandler):
            def _send_cors(self, code=200, ctype="application/json; charset=utf-8"):
                self.send_response(code)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Access-Control-Allow-Private-Network", "true")
                self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
                self.send_header("Access-Control-Allow-Headers", "Content-Type")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Type", ctype)
                self.end_headers()

            def _parse_int_safe(self, raw_val, default=-1):
                s = str(raw_val if raw_val is not None else "").strip()
                try:
                    return int(s) if s else default
                except ValueError:
                    return default

            def do_OPTIONS(self):
                self._send_cors(200)

            def do_GET(self):
                if self.path.startswith("/next_prompt"):
                    qs = self.path.split("?", 1)[1] if "?" in self.path else ""
                    qmap = urllib.parse.parse_qs(qs, keep_blank_values=True)

                    def qget(k, default=""):
                        vs = qmap.get(k)
                        return vs[0] if vs else default

                    now_ts = time.time()
                    is_busy = qget("busy") == "1"
                    has_input = qget("has_input", "1") == "1"
                    is_vis = qget("vis") == "1"
                    tab_id = qget("tab", "")
                    cur_url = qget("url", "").strip()
                    tokens_val = self._parse_int_safe(qget("tokens", "-1"), -1)

                    if has_input:
                        app_ref._browser_last_ping = now_ts
                        if tab_id:
                            if is_vis or not app_ref._browser_preferred_tab_id or (now_ts - app_ref._browser_preferred_tab_seen > 5.0):
                                app_ref._browser_preferred_tab_id = tab_id
                                app_ref._browser_preferred_tab_seen = now_ts
                            elif tab_id == app_ref._browser_preferred_tab_id:
                                app_ref._browser_preferred_tab_seen = now_ts
                    elif cur_url.startswith("https://aistudio.google.com/"):
                        app_ref._browser_last_ping = now_ts

                    tab_allowed = (
                        not tab_id
                        or not app_ref._browser_preferred_tab_id
                        or tab_id == app_ref._browser_preferred_tab_id
                        or (now_ts - app_ref._browser_preferred_tab_seen > 5.0)
                    )
                    if cur_url.startswith("https://aistudio.google.com/") and (tab_allowed or is_vis):
                        app_ref.after(
                            0,
                            lambda t=tab_id, u=cur_url, tk_n=tokens_val, v=is_vis, hi=has_input: app_ref._on_browser_telemetry(t, u, tk_n, v, hi),
                        )

                    has_nav_cmd_inflight = False
                    payload = {"id": "", "text": "", "expect_reply": True, "cmd": None}
                    with app_ref._browser_cmd_lock:
                        c, has_nav_cmd_inflight = app_ref._pick_browser_cmd_locked(
                            tab_id, cur_url, tab_allowed, is_vis, now_ts
                        )
                        if c:
                            c_type = c.get("type", "new_chat")
                            c_target_tab = str(c.get("target_tab") or "").strip()
                            c["dispatched"] = True
                            c["dispatched_at"] = now_ts
                            if c_type == "switch_chat" and c_target_tab and tab_id == c_target_tab:
                                app_ref._browser_preferred_tab_id = tab_id
                                app_ref._browser_preferred_tab_seen = now_ts
                            payload["cmd"] = {
                                "id": c["id"],
                                "type": c_type,
                                "url": c.get("url", "https://aistudio.google.com/prompts/new_chat" if c_type == "new_chat" else ""),
                                "title": c.get("title", ""),
                                "target_tab": c_target_tab,
                            }

                    if not payload["cmd"] and not has_nav_cmd_inflight and not is_busy and has_input:
                        with app_ref._autopilot_prompt_lock:
                            p = app_ref._autopilot_pending_prompt
                            if p:
                                p_target_url = str(p.get("target_url") or "").strip()
                                prompt_url_ok = (not p_target_url) or (
                                    bool(cur_url) and app_ref._is_chat_url_match(cur_url, p_target_url)
                                )
                                prompt_tab_ok = tab_allowed or (bool(p_target_url) and prompt_url_ok)
                                if prompt_tab_ok and prompt_url_ok and (not p.get("dispatched") or (now_ts - p.get("dispatched_at", 0.0) > 10.0)):
                                    if p_target_url and tab_id:
                                        app_ref._browser_preferred_tab_id = tab_id
                                        app_ref._browser_preferred_tab_seen = now_ts
                                    p["dispatched"] = True
                                    p["dispatched_at"] = now_ts
                                    payload["id"] = p["id"]
                                    payload["text"] = p["text"]
                                    payload["expect_reply"] = p.get("expect_reply", True)

                    self._send_cors(200)
                    self.wfile.write(json.dumps(payload, ensure_ascii=False).encode("utf-8"))
                else:
                    self._send_cors(404)
                    self.wfile.write(b'{"error":"not_found"}')

            def do_POST(self):
                length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(length).decode("utf-8", errors="replace")
                app_ref._browser_last_ping = time.time()
                if self.path == "/apply":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    if body.strip():
                        app_ref.after(10, lambda t=body: app_ref._apply_from_browser_push(t))
                elif self.path == "/ack_cmd":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    try:
                        data = json.loads(body) if body.strip() else {}
                        ack_id = data.get("id", "")
                    except Exception:
                        data, ack_id = {}, ""
                    with app_ref._browser_cmd_lock:
                        cleared_cmd = app_ref._ack_browser_cmd_locked(ack_id)
                    if cleared_cmd:
                        ctype = cleared_cmd.get("type", "")
                        curl = cleared_cmd.get("url", "")
                        if ctype == "new_chat":
                            app_ref.after(10, lambda: app_ref.log_write("🆕 [AI Studio] Команда создания нового диалога отправлена в браузер...\n", "log_info"))
                        elif ctype == "switch_chat":
                            app_ref.after(10, lambda u=curl: app_ref.log_write(f"🔀 [AI Studio] Команда переключения на чат проекта подтверждена браузером: {u}\n", "log_info"))
                        elif ctype == "rename_chat":
                            ctitle = cleared_cmd.get("title", "")
                            app_ref.after(10, lambda t=ctitle: app_ref.log_write(f"🏷️ [AI Studio] Команда переименования чата подтверждена: {t}\n", "log_info"))
                elif self.path == "/tab_state":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    try:
                        data = json.loads(body) if body.strip() else {}
                    except Exception:
                        data = {}
                    t_id = str(data.get("tab") or "")
                    t_url = str(data.get("url") or "").strip()
                    t_tok = self._parse_int_safe(data.get("tokens", -1), -1)
                    t_vis = bool(data.get("vis"))
                    t_hi = bool(data.get("has_input", 1))
                    if t_url.startswith("https://aistudio.google.com/"):
                        app_ref.after(0, lambda a=t_id, b=t_url, c=t_tok, d=t_vis, e=t_hi: app_ref._on_browser_telemetry(a, b, c, d, e))
                elif self.path == "/new_chat_url":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    try:
                        data = json.loads(body) if body.strip() else {}
                    except Exception:
                        data = {}
                    n_url = str(data.get("url") or "").strip()
                    n_fin = bool(data.get("is_final"))
                    n_cid = str(data.get("cmd_id") or "")
                    n_tok = self._parse_int_safe(data.get("tokens", -1), -1)
                    n_tab = str(data.get("tab") or "")
                    if n_url.startswith("https://aistudio.google.com/"):
                        app_ref.after(
                            0,
                            lambda u=n_url, f=n_fin, cid=n_cid, tk_n=n_tok, tb=n_tab: app_ref._on_browser_new_chat_url(u, f, cid, tk_n, tb),
                        )
                elif self.path == "/ack_prompt":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    try:
                        data = json.loads(body) if body.strip() else {}
                        ack_id = data.get("id", "")
                        t_id = str(data.get("tab") or "")
                        t_url = str(data.get("url") or "").strip()
                        t_tok = self._parse_int_safe(data.get("tokens", -1), -1)
                    except Exception:
                        ack_id, t_id, t_url, t_tok = "", "", "", -1
                    if t_url.startswith("https://aistudio.google.com/"):
                        app_ref.after(0, lambda a=t_id, b=t_url, c=t_tok: app_ref._on_browser_telemetry(a, b, c, True, True))
                    cleared = False
                    with app_ref._autopilot_prompt_lock:
                        p = app_ref._autopilot_pending_prompt
                        if p and (not ack_id or p.get("id") == ack_id):
                            app_ref._autopilot_pending_prompt = None
                            cleared = True
                    if cleared:
                        def _on_prompt_acked():
                            if app_ref._autopilot_running:
                                app_ref.log_write("🚀 [АВТОПИЛОТ] Скрипт Tampermonkey вставил промпт в Google AI Studio и нажал Run!\n", "log_ok")
                                app_ref._autopilot_phase_note = "⏳ Промпт вставлен в Google AI Studio — ИИ генерирует ответ..."
                                app_ref._render_autopilot_board_in_editor()
                            else:
                                app_ref.log_write("🚀 [АВТО-ОТВЕТ] Запрошенный код вставлен в Google AI Studio и отправлен (Run)!\n", "log_ok")
                        app_ref.after(10, _on_prompt_acked)
                elif self.path == "/ai_event":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    try:
                        data = json.loads(body) if body.strip() else {}
                    except Exception:
                        data = {"kind": "code", "text": body}
                    t_id = str(data.get("tab") or "")
                    t_url = str(data.get("url") or "").strip()
                    t_tok = self._parse_int_safe(data.get("tokens", -1), -1)
                    if t_url.startswith("https://aistudio.google.com/"):
                        app_ref.after(0, lambda a=t_id, b=t_url, c=t_tok: app_ref._on_browser_telemetry(a, b, c, True, True))
                    app_ref.after(10, lambda d=data: app_ref._handle_browser_ai_event(d))
                elif self.path == "/browser_error":
                    self._send_cors(200)
                    self.wfile.write(b'{"status":"ok"}')
                    try:
                        data = json.loads(body) if body.strip() else {}
                        err_msg = data.get("error", "Неизвестная ошибка браузерного скрипта")
                    except Exception:
                        err_msg = body.strip() or "Ошибка браузерного скрипта"
                    app_ref.after(10, lambda m=err_msg: app_ref._handle_browser_bridge_error(m))
                else:
                    self._send_cors(404)
                    self.wfile.write(b'{"error":"not_found"}')

            def log_message(self, format, *args):
                pass

        def run_srv():
            try:
                srv = ReusableThreadingHTTPServer(("127.0.0.1", 17321), BridgeHandler)
                srv.serve_forever()
            except Exception as ex:
                app_ref.after(800, lambda e=str(ex): app_ref.log_write(
                    f"❌ [Браузерный мост :17321] Не удалось запустить сервер ({e}). Закройте второе окно AI Bridge и перезапустите программу!\n",
                    "log_err",
                ))

        threading.Thread(target=run_srv, daemon=True).start()

    def _apply_from_browser_push(self, text: str):
        if not self.auto_apply_var.get() and not self._autopilot_running:
            return
        norm = text.replace('\r\n', '\n')
        sig = self._get_blocks_signature(norm)
        is_manual_push = "<!-- push_" in norm
        if sig and not is_manual_push and sig in self._processed_signatures:
            return
        if sig:
            self._processed_signatures.add(sig)
        self.apply_from_clipboard(is_auto=True, direct_text=text)
        if self.modified_files:
            self.bell()
            self.status_var.set("🌐 [НАПРЯМУЮ ИЗ БРАУЗЕРА] " + self.status_var.get())

    def _handle_browser_bridge_error(self, err_msg: str):
        self.log_write(f"❌ [Браузерный мост] {err_msg}\n", "log_err")
        if self._autopilot_running:
            self._autopilot_fail_step(f"Ошибка браузера: {err_msg}")

    def _handle_browser_ai_event(self, data: dict):
        kind = (data.get("kind") or "").strip().lower()
        text = (data.get("text") or "").replace('\r\n', '\n')
        is_manual = bool(data.get("manual"))
        if not text.strip():
            return

        if kind == "plan":
            parsed = self._parse_plan_steps_from_text(text)
            if parsed:
                if self._autopilot_running and not is_manual:
                    idx = self._autopilot_step_idx
                    if idx is not None:
                        steps = self._normalize_steps_nums(self._get_active_steps())
                        cur_step = steps[idx]
                        cur_id = cur_step.get("id")
                        base_prefix = self._get_step_num(idx, cur_step)
                        base_tup = self._parse_step_num_tuple(base_prefix)

                        existing_child_max = 0
                        for i_ex, st_ex in enumerate(steps):
                            ex_tup = self._parse_step_num_tuple(self._get_step_num(i_ex, st_ex))
                            if len(ex_tup) == len(base_tup) + 1 and ex_tup[:len(base_tup)] == base_tup:
                                existing_child_max = max(existing_child_max, ex_tup[-1])

                        added_sub = []
                        all_have_sub = all("." in str(st.get("num", "")) for st in parsed)
                        for i, st in enumerate(parsed, 1):
                            raw_n = str(st.get("num", "")).strip()
                            sub_t = self._parse_step_num_tuple(raw_n)
                            if all_have_sub and sub_t:
                                target_num = f"{base_prefix}.{raw_n}"
                            elif sub_t and len(sub_t) > 1:
                                tail = ".".join(str(x) for x in sub_t[1:])
                                target_num = f"{base_prefix}.{sub_t[0] + existing_child_max}.{tail}"
                            else:
                                target_num = f"{base_prefix}.{existing_child_max + i}"
                            st_copy = dict(st)
                            st_copy["title"] = self._strip_step_num_prefix(st_copy.get("title", ""))
                            steps = self._insert_step_into_hierarchy(steps, st_copy, target_num)
                            added_sub.append(st_copy)

                        self._set_active_steps(steps)
                        if cur_id is not None:
                            new_idx = next((i_s for i_s, s_it in enumerate(steps) if s_it.get("id") == cur_id), idx)
                            self._autopilot_step_idx = new_idx

                        self.bell()
                        self.log_write(f"\n📋 [АВТО-ШАГИ] ИИ разбил шаг {base_prefix} на {len(added_sub)} подшаг(ов) (старые сохранены):\n", "log_ok")
                        for st in added_sub:
                            self.log_write(f"   {st.get('num', '')}. {st.get('title', '')}\n", "log_info")

                        if self._autopilot_phase == "waiting_ai":
                            self._autopilot_phase_note = f"✅ Шаг {base_prefix} разбит на {len(added_sub)} подшагов."
                            self._autopilot_complete_current_step()
                    return

                cur_steps = self._get_active_steps()
                merged, added_steps = self._merge_steps_without_deleting(cur_steps, parsed)
                if not is_manual and not added_steps:
                    return
                if not added_steps:
                    self.status_var.set("ℹ️ Все шаги из этого плана уже присутствуют в списке.")
                    return

                running_id = None
                if self._autopilot_running and self._autopilot_step_idx is not None and 0 <= self._autopilot_step_idx < len(cur_steps):
                    running_id = cur_steps[self._autopilot_step_idx].get("id")
                self._set_active_steps(merged)
                if running_id is not None:
                    new_run_idx = next((i_s for i_s, s_it in enumerate(merged) if s_it.get("id") == running_id), None)
                    if new_run_idx is not None:
                        self._autopilot_step_idx = new_run_idx

                self.bell()
                act_lbl = "Добавлены новые шаги со смещением (старые сохранены)" if cur_steps else "Автоматически загружен план из AI Studio"
                self.log_write(f"\n📋 [АВТО-ШАГИ] {act_lbl}: +{len(added_steps)} шаг(ов) (всего: {len(merged)})!\n", "log_ok")
                for st in added_steps:
                    self.log_write(f"   {st.get('num', '')}. {st.get('title', '')}\n", "log_info")
                self.status_var.set(f"📋 Добавлено шагов: {len(added_steps)} шт. (всего: {len(merged)}) — нажмите «▶ Старт»!")
            return

        if kind == "need_code":
            if self._autopilot_running and self._autopilot_phase == "waiting_ai":
                self._autopilot_handle_ai_need_request(text)
            elif self.auto_apply_var.get() or is_manual:
                self._auto_reply_need_request_to_browser(text, sig=data.get("sig") or "", is_manual=is_manual)
            else:
                self.log_write("ℹ️ [AI Bridge] Получен запрос NEED_METHODS/NEED_FILES (включите «Авто-применение» для авто-отправки или используйте кнопки копирования).\n", "log_info")
            return

        if kind == "gen_error":
            if self._autopilot_running and self._autopilot_phase in ("waiting_ai", "retry_wait"):
                self._autopilot_handle_gen_error(text)
            else:
                self.log_write(f"\n⚠️ [AI Studio] Ошибка или обрыв генерации: {text}\n", "log_err")
                self.status_var.set(f"⚠️ Ошибка генерации AI Studio: {text[:80]}")
                self.bell()
            return

        if kind == "code":
            self._apply_from_browser_push(text)
            return

        if kind == "text":
            if self._autopilot_running and self._autopilot_phase == "waiting_ai":
                preview = " ".join(text.strip().split())[:180]
                self._autopilot_fail_step(f"ИИ ответил текстом без блоков SEARCH/REPLACE и без NEED_METHODS/NEED_FILES: {preview}")

    def _auto_reply_need_request_to_browser(self, raw_text: str, sig: str = "", is_manual: bool = False):
        """Автоматически собирает запрошенные ИИ NEED_METHODS / NEED_FILES (без режима шагов) и отправляет их в AI Studio."""
        sig_key = (sig or f"need:{raw_text.strip()[:2000]}").strip()
        if not is_manual and sig_key in self._processed_need_sigs:
            return

        now_ts = time.time()
        if now_ts - self._standalone_need_last_ts > 60.0:
            self._standalone_need_streak = 0
        if not is_manual and self._standalone_need_streak >= 4:
            self.log_write("⚠️ [АВТО-ОТВЕТ] Достигнут лимит подряд идущих авто-ответов NEED_METHODS/NEED_FILES (4 шт.) — отправьте вручную.\n", "log_reason")
            return

        self.reload_project()

        has_nm = bool(re.search(r'^\s*NEED_METHODS\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
        has_nf = bool(re.search(r'^\s*NEED_FILES\s*:', raw_text, re.IGNORECASE | re.MULTILINE))

        def _resolve_for_proj(p_path, f_map, s_map):
            fm, mm, ff, mf = [], [], [], []
            if has_nm or not has_nf:
                fm, mm = self._extract_and_resolve_requested_methods(raw_text, p_path, f_map, s_map)
            if has_nf:
                ff, mf = self._extract_and_resolve_requested_files(raw_text, p_path, f_map, s_map)
            return fm, mm, ff, mf

        found_m, miss_m, found_f, miss_f = _resolve_for_proj(
            self.active_project, self.files_cache, self.struct_cache
        )

        # Авто-переключение вкладки проекта, если нужные методы/файлы лежат в другом открытом проекте
        switched_to = None
        if len(self.projects) > 1 and ((not found_m and not found_f) or miss_m or miss_f):
            best_proj = self.active_project
            best_cnt = len(found_m) + len(found_f)
            for proj_path in self.projects:
                if proj_path == self.active_project:
                    continue
                p_files = self._read_project_files_quick(proj_path)
                p_struct = self._build_struct_map_quick(p_files)
                cm, _, cf, _ = _resolve_for_proj(proj_path, p_files, p_struct)
                if (len(cm) + len(cf)) > best_cnt:
                    best_cnt = len(cm) + len(cf)
                    best_proj = proj_path
            if best_proj != self.active_project:
                self.switch_project(best_proj)
                switched_to = os.path.basename(best_proj.rstrip('/\\'))
                found_m, miss_m, found_f, miss_f = _resolve_for_proj(
                    self.active_project, self.files_cache, self.struct_cache
                )

        found_f_low = {rp.casefold() for rp in found_f}
        parts = []
        collected_labels = []
        total_lines = 0

        for it in found_m:
            rel_p = it["rel_path"]
            if rel_p.casefold() in found_f_low:
                continue
            content = self.files_cache.get(rel_p)
            if content is None:
                continue
            lines = content.split('\n')
            s_ln = max(1, min(int(it["start"]), len(lines)))
            e_ln = max(s_ln, min(int(it["end"]), len(lines)))
            real_s = s_ln
            while real_s > 1:
                prev = lines[real_s - 2].strip()
                if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
                    real_s -= 1
                else:
                    break
            snip = '\n'.join(lines[real_s - 1:e_ln]).rstrip('\n')
            ln_cnt = snip.count('\n') + 1 if snip else 0
            total_lines += ln_cnt
            lang = self._guess_code_lang(rel_p)
            k_ru = "класс" if it["kind"] == "class" else "метод"
            parts.append(f"FILE: {rel_p} ({k_ru} {it['label']}, стр. {real_s}-{e_ln})\n```{lang}\n{snip}\n```")
            collected_labels.append(f"{rel_p} :: {it['label']} ({ln_cnt} стр.)")

        for rel_p in found_f:
            content = self.files_cache.get(rel_p)
            if content is None and self.active_project:
                try:
                    content = read_text_file_smart(os.path.join(self.active_project, rel_p))
                except Exception:
                    content = None
            if content is None:
                miss_f.append(rel_p)
                continue
            clean_c = content.rstrip('\n')
            ln_cnt = clean_c.count('\n') + 1 if clean_c else 0
            total_lines += ln_cnt
            lang = self._guess_code_lang(rel_p)
            parts.append(f"FILE: {rel_p}\n```{lang}\n{clean_c}\n```")
            collected_labels.append(f"{rel_p} (файл, {ln_cnt} стр.)")

        missing_all = list(dict.fromkeys(miss_m + miss_f))
        now_t = datetime.now().strftime("%H:%M:%S")

        if not parts and not missing_all:
            self.log_write(
                f"\n🕒 [{now_t}] ℹ️ [АВТО-ОТВЕТ NEED] Не удалось распознать запрошенные методы/файлы.\n",
                "log_reason",
            )
            return

        self._processed_need_sigs.add(sig_key)
        self._standalone_need_streak += 1
        self._standalone_need_last_ts = now_ts

        miss_block = self._format_missing_items_note(missing_all)
        miss_note_ai = f"\n\n{miss_block}" if miss_block else ""
        if self._wants_commit_block():
            reply_rule = (
                "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
                "и блоками кода с FILE: и SEARCH/REPLACE (либо новым запросом NEED_METHODS / NEED_FILES без лишнего текста)."
            )
        else:
            reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (либо новым запросом NEED_METHODS / NEED_FILES без объяснений)."

        if parts:
            hdr_kind = "методы и файлы" if (found_m and found_f) else ("методы" if found_m else "файлы")
            bundle = f"Вот запрошенные {hdr_kind} ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + miss_note_ai + reply_rule
        else:
            bundle = miss_block + reply_rule
        total_kb = len(bundle.encode("utf-8")) / 1024.0

        self._last_collected_bundle = bundle
        self.set_clipboard(bundle)
        self._autopilot_enqueue_prompt(bundle, expect_reply=True)

        if self.log_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 70 + "\n", "log_head")
        if switched_to:
            self.log_write(f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info")
        self.log_write(
            f"🕒 [{now_t}] 🤖 [АВТО-ОТВЕТ NEED] Отправляю в AI Studio: {len(parts)} шт. ({total_lines} стр., {total_kb:.1f} КБ)\n",
            "log_head",
        )
        for idx, lbl in enumerate(collected_labels, 1):
            self.log_write(f"✅ {idx:2d}. {lbl}\n", "log_ok")
        for miss in missing_all:
            self.log_write(f"❌ Не найден: {miss}\n", "log_err")

        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(text=f"🤖 Авто-ответ в AI Studio: {len(parts)} шт. ({total_kb:.1f} КБ)")
        self.editor.delete("1.0", tk.END)
        self.editor.insert(
            tk.END,
            f"=== 🤖 АВТО-ОТПРАВКА ЗАПРОШЕННОГО КОДА В AI STUDIO ({len(parts)} шт., {total_lines} стр., {total_kb:.1f} КБ) ===\n",
            "header",
        )
        for idx, lbl in enumerate(collected_labels, 1):
            self.editor.insert(tk.END, f"+ {idx:2d}. {lbl}\n", "diff_add")
        if missing_all:
            self.editor.insert(tk.END, "\n=== ❌ НЕ НАЙДЕНО В ПРОЕКТЕ ===\n", "header")
            for miss in missing_all:
                self.editor.insert(tk.END, f"- {miss}\n", "diff_del")
        self.editor.insert(tk.END, f"\n{'=' * 70}\n\n", "header")
        self.editor.insert(tk.END, bundle)

        self.bell()
        self.status_var.set(f"🤖 Авто-ответ в AI Studio: отправлено {len(parts)} шт. ({total_kb:.1f} КБ)!")

    # ================= ПЕРСОНАЛЬНЫЕ НАСТРОЙКИ GIT ПО ПРОЕКТАМ =================
    def _norm_proj_key(self, proj_path: str | None) -> str:
        if not proj_path:
            return ""
        return os.path.normcase(os.path.abspath(proj_path))

    def _load_project_git_prefs(self, proj_path: str | None, fallback_push: bool = False, fallback_pull: bool = True, fallback_tags: bool = False):
        key = self._norm_proj_key(proj_path)
        prefs = self._project_git_prefs.get(key)
        if prefs is None:
            prefs = {
                "auto_git_push": fallback_push,
                "auto_git_pull": fallback_pull,
                "auto_git_tags": fallback_tags,
            }
            if key:
                self._project_git_prefs[key] = dict(prefs)
        self._suppress_pref_save = True
        try:
            self.auto_git_push_var.set(bool(prefs.get("auto_git_push", False)))
            self.auto_git_pull_var.set(bool(prefs.get("auto_git_pull", True)))
            self.auto_git_tags_var.set(bool(prefs.get("auto_git_tags", False)))
        finally:
            self._suppress_pref_save = False

    def _on_git_pref_changed(self):
        if self._suppress_pref_save:
            return
        key = self._norm_proj_key(self.active_project)
        if key:
            self._project_git_prefs[key] = {
                "auto_git_push": self.auto_git_push_var.get(),
                "auto_git_pull": self.auto_git_pull_var.get(),
                "auto_git_tags": self.auto_git_tags_var.get(),
            }
        self._save_config()

    # ================= АВТО-ШАГИ (AUTOPILOT) =================
    def _get_browser_specs(self) -> list[tuple[str, list[str], list[str]]]:
        pf = os.environ.get("ProgramFiles", r"C:\Program Files")
        pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        lad = os.environ.get("LOCALAPPDATA", "")
        return [
            ("Авто (по умолчанию)", [], ["chrome.exe", "msedge.exe", "browser.exe", "firefox.exe", "opera.exe", "brave.exe"]),
            ("Google Chrome", [
                os.path.join(pf, r"Google\Chrome\Application\chrome.exe"),
                os.path.join(pf86, r"Google\Chrome\Application\chrome.exe"),
                os.path.join(lad, r"Google\Chrome\Application\chrome.exe"),
            ], ["chrome.exe"]),
            ("Microsoft Edge", [
                os.path.join(pf86, r"Microsoft\Edge\Application\msedge.exe"),
                os.path.join(pf, r"Microsoft\Edge\Application\msedge.exe"),
            ], ["msedge.exe"]),
            ("Яндекс Браузер", [
                os.path.join(lad, r"Yandex\YandexBrowser\Application\browser.exe"),
                os.path.join(pf, r"Yandex\YandexBrowser\Application\browser.exe"),
                os.path.join(pf86, r"Yandex\YandexBrowser\Application\browser.exe"),
            ], ["browser.exe"]),
            ("Mozilla Firefox", [
                os.path.join(pf, r"Mozilla Firefox\firefox.exe"),
                os.path.join(pf86, r"Mozilla Firefox\firefox.exe"),
            ], ["firefox.exe"]),
            ("Opera", [
                os.path.join(lad, r"Programs\Opera\opera.exe"),
                os.path.join(lad, r"Programs\Opera\launcher.exe"),
                os.path.join(lad, r"Programs\Opera GX\opera.exe"),
                os.path.join(lad, r"Programs\Opera GX\launcher.exe"),
            ], ["opera.exe", "launcher.exe"]),
            ("Brave", [
                os.path.join(pf, r"BraveSoftware\Brave-Browser\Application\brave.exe"),
                os.path.join(pf86, r"BraveSoftware\Brave-Browser\Application\brave.exe"),
                os.path.join(lad, r"BraveSoftware\Brave-Browser\Application\brave.exe"),
            ], ["brave.exe"]),
        ]

    def _is_process_running(self, proc_names: list[str]) -> bool:
        if os.name != "nt" or not proc_names:
            return False
        wanted = {p.lower() for p in proc_names if p}
        try:
            flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            proc = subprocess.run(
                ["tasklist", "/NH", "/FO", "CSV"],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=flags,
                timeout=5,
            )
            if proc.returncode != 0 or not proc.stdout:
                return False
            for ln in proc.stdout.splitlines():
                line = ln.strip()
                if not line:
                    continue
                if line.startswith('"'):
                    parts = line.split('"', 2)
                    exe = parts[1].strip().lower() if len(parts) > 1 else ""
                else:
                    exe = line.split(",", 1)[0].strip().lower()
                if exe in wanted:
                    return True
        except Exception:
            pass
        return False

    def _find_browser_exe(self, label: str) -> tuple[str | None, list[str]]:
        specs = self._get_browser_specs()
        matched = next((row for row in specs if row[0] == label), specs[0])
        _, paths, proc_names = matched
        for p in paths:
            if p and os.path.isfile(p):
                return p, proc_names
        return None, proc_names

    def _ensure_project_chat_state(self):
        if not hasattr(self, "_project_chat_urls") or not isinstance(self._project_chat_urls, dict):
            self._project_chat_urls = {}
        if not hasattr(self, "_project_chat_pinned") or not isinstance(self._project_chat_pinned, dict):
            self._project_chat_pinned = {}
        if not hasattr(self, "_project_chat_counters") or not isinstance(self._project_chat_counters, dict):
            self._project_chat_counters = {}
        if not hasattr(self, "_project_chat_titles") or not isinstance(self._project_chat_titles, dict):
            self._project_chat_titles = {}

    def _normalize_chat_url(self, url: str) -> str:
        clean = str(url or "").strip()
        if not clean:
            return ""
        return clean.split("#", 1)[0].split("?", 1)[0].rstrip("/")

    def _is_chat_url_match(self, url_a: str, url_b: str) -> bool:
        na = self._normalize_chat_url(url_a)
        nb = self._normalize_chat_url(url_b)
        return bool(na and nb and na == nb)

    def _get_active_project_chat_url(self) -> str:
        self._ensure_project_chat_state()
        key = self._norm_proj_key(self.active_project)
        if not key:
            return ""
        return str(self._project_chat_urls.get(key) or "").strip()

    def _is_project_chat_pinned(self, proj_path: str | None = None) -> bool:
        self._ensure_project_chat_state()
        key = self._norm_proj_key(self.active_project if proj_path is None else proj_path)
        if not key:
            return False
        return bool(
            self._project_chat_pinned.get(key, False)
            and str(self._project_chat_urls.get(key) or "").strip()
        )

    def _set_project_chat_pinned(
        self,
        pinned: bool,
        url: str = "",
        proj_path: str | None = None,
        save: bool = True,
    ) -> bool:
        self._ensure_project_chat_state()
        key = self._norm_proj_key(self.active_project if proj_path is None else proj_path)
        if not key:
            return False
        if pinned:
            clean_url = (url or "").strip() or str(self._project_chat_urls.get(key) or "").strip()
            if not clean_url.startswith("https://aistudio.google.com/"):
                return False
            self._project_chat_urls[key] = clean_url
            self._project_chat_pinned[key] = True
            if save:
                self._save_config()
            return True
        if key in self._project_chat_pinned:
            self._project_chat_pinned.pop(key, None)
            if save:
                self._save_config()
        return True

    def _get_project_chat_counter(self, proj_path: str | None = None) -> int:
        self._ensure_project_chat_state()
        key = self._norm_proj_key(self.active_project if proj_path is None else proj_path)
        if not key:
            return 0
        try:
            return max(0, int(self._project_chat_counters.get(key, 0)))
        except Exception:
            return 0

    def _get_project_chat_display_name(self, proj_path: str | None = None) -> str:
        target = self.active_project if proj_path is None else proj_path
        clean = str(target or "").strip().rstrip("/\\")
        if not clean:
            return "Project"
        name = os.path.basename(clean)
        return name.strip() or "Project"

    def _format_numbered_chat_title(self, number: int, proj_path: str | None = None) -> str:
        proj_name = self._get_project_chat_display_name(proj_path)
        num = max(1, int(number))
        return f"{proj_name} #{num}"

    def _get_chat_title_for_url(self, url: str, proj_path: str | None = None) -> str:
        self._ensure_project_chat_state()
        key = self._norm_proj_key(self.active_project if proj_path is None else proj_path)
        norm_url = self._normalize_chat_url(url)
        if not key or not norm_url:
            return ""
        titles_map = self._project_chat_titles.get(key)
        if not isinstance(titles_map, dict):
            return ""
        return str(titles_map.get(norm_url) or "").strip()

    def _allocate_next_project_chat_title(
        self,
        url: str = "",
        proj_path: str | None = None,
        save: bool = True,
    ) -> tuple[int, str]:
        self._ensure_project_chat_state()
        target_proj = self.active_project if proj_path is None else proj_path
        key = self._norm_proj_key(target_proj)
        if not key:
            return (1, self._format_numbered_chat_title(1, target_proj))
        norm_url = self._normalize_chat_url(url)
        if norm_url:
            existing = self._get_chat_title_for_url(norm_url, target_proj)
            if existing:
                m = re.search(r"#(\d+)", existing)
                if m:
                    num = max(1, int(m.group(1)))
                    if num > self._get_project_chat_counter(target_proj):
                        self._project_chat_counters[key] = num
                        if save:
                            self._save_config()
                    return (num, existing)
                return (max(1, self._get_project_chat_counter(target_proj)), existing)
        next_num = self._get_project_chat_counter(target_proj) + 1
        title = self._format_numbered_chat_title(next_num, target_proj)
        self._project_chat_counters[key] = next_num
        is_perm = (
            self._is_permanent_aistudio_chat_url(norm_url)
            if hasattr(self, "_is_permanent_aistudio_chat_url")
            else (norm_url.startswith("https://aistudio.google.com/") and not norm_url.endswith("/new_chat"))
        )
        if norm_url and is_perm:
            self._project_chat_titles.setdefault(key, {})[norm_url] = title
        if save:
            self._save_config()
        return (next_num, title)

    def _assign_project_chat_title(
        self,
        url: str,
        title: str = "",
        proj_path: str | None = None,
        save: bool = True,
    ) -> str:
        self._ensure_project_chat_state()
        target_proj = self.active_project if proj_path is None else proj_path
        key = self._norm_proj_key(target_proj)
        norm_url = self._normalize_chat_url(url)
        if not key or not norm_url or not norm_url.startswith("https://aistudio.google.com/"):
            return ""
        is_perm = (
            self._is_permanent_aistudio_chat_url(norm_url)
            if hasattr(self, "_is_permanent_aistudio_chat_url")
            else (not norm_url.endswith("/new_chat"))
        )
        if not is_perm:
            return ""
        clean_title = str(title or "").strip()
        existing = self._get_chat_title_for_url(norm_url, target_proj)
        if not clean_title:
            if existing:
                return existing
            _, allocated = self._allocate_next_project_chat_title(url=norm_url, proj_path=target_proj, save=save)
            return allocated
        changed = False
        if existing != clean_title:
            self._project_chat_titles.setdefault(key, {})[norm_url] = clean_title
            changed = True
        m = re.search(r"#(\d+)", clean_title)
        if m:
            num = max(1, int(m.group(1)))
            if num > self._get_project_chat_counter(target_proj):
                self._project_chat_counters[key] = num
                changed = True
        if changed and save:
            self._save_config()
        return clean_title

    def _refresh_project_chat_ui(self):
        saved_url = self._get_active_project_chat_url()
        is_pinned = self._is_project_chat_pinned()
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        cur_is_perm = self._is_permanent_aistudio_chat_url(cur_url)
        in_pinned_chat = bool(is_pinned and saved_url and self._is_chat_url_match(cur_url, saved_url))

        if hasattr(self, "open_chat_btn"):
            if saved_url and is_pinned:
                self.open_chat_btn.config(
                    text="🔗 Чат 📌",
                    bg="#1d4436",
                    fg="#7ee787",
                    activebackground="#265b48",
                    activeforeground="#ffffff",
                )
            elif saved_url:
                self.open_chat_btn.config(
                    text="🔗 Чат ✓",
                    bg="#1d4436",
                    fg="#7ee787",
                    activebackground="#265b48",
                    activeforeground="#ffffff",
                )
            else:
                self.open_chat_btn.config(
                    text="🔗 Чат",
                    bg="#30343e",
                    fg="#e6edf3",
                    activebackground="#3e4350",
                    activeforeground="#ffffff",
                )

        if hasattr(self, "pin_chat_btn") and hasattr(self, "in_project_chat_lbl"):
            prev_mode = getattr(self, "_pin_chat_ui_mode", None)
            if in_pinned_chat:
                new_mode = "in_project_chat"
                self.in_project_chat_lbl.config(
                    text="Вы находитесь в чате проекта",
                    fg="#7ee787",
                )
                if self.pin_chat_btn.winfo_ismapped():
                    self.pin_chat_btn.pack_forget()
                if not self.in_project_chat_lbl.winfo_ismapped():
                    self.in_project_chat_lbl.pack(side=tk.LEFT)
            else:
                new_mode = "can_pin" if cur_is_perm else "pin_disabled"
                if self.in_project_chat_lbl.winfo_ismapped():
                    self.in_project_chat_lbl.pack_forget()
                if cur_is_perm:
                    self.pin_chat_btn.config(
                        text="📌 Зафиксировать чат",
                        state=tk.NORMAL,
                        bg="#2d4c7c",
                        fg="#ffffff",
                        activebackground="#3b63a0",
                        activeforeground="#ffffff",
                        cursor="hand2",
                    )
                else:
                    self.pin_chat_btn.config(
                        text="📌 Зафиксировать чат",
                        state=tk.DISABLED,
                        bg="#2a2d35",
                        fg="#7d8590",
                        disabledforeground="#7d8590",
                        activebackground="#2a2d35",
                        activeforeground="#7d8590",
                        cursor="",
                    )
                if not self.pin_chat_btn.winfo_ismapped():
                    self.pin_chat_btn.pack(side=tk.LEFT)

            self._pin_chat_ui_mode = new_mode
            if prev_mode != new_mode and getattr(self, "_ribbon_placed", False) and hasattr(self, "_reflow_ribbon"):
                self._reflow_ribbon(force=True)

    def pin_current_project_chat(self) -> bool:
        if not self.active_project:
            if hasattr(self, "status_var"):
                self.status_var.set("⚠️ Сначала выберите проект.")
            return False
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        if not self._is_permanent_aistudio_chat_url(cur_url):
            msg = "⚠️ Откройте нужный постоянный чат в AI Studio (не new_chat), чтобы зафиксировать его за проектом."
            self.log_write(f"{msg}\n", "log_err")
            if hasattr(self, "status_var"):
                self.status_var.set(msg)
            return False
        assigned_title = self._assign_project_chat_title(cur_url, save=False)
        if not self._set_project_chat_pinned(True, url=cur_url, save=True):
            return False
        if assigned_title:
            self.request_browser_rename_chat(cur_url, title=assigned_title, force=True)
        self._refresh_project_chat_ui()
        title_note = f" «{assigned_title}»" if assigned_title else ""
        self.log_write(f"📌 [AI Studio] Чат зафиксирован за проектом{title_note}: {cur_url}\n", "log_ok")
        if hasattr(self, "status_var"):
            self.status_var.set(f"📌 Чат зафиксирован как чат проекта{title_note}.")
        return True

    def unpin_project_chat(self):
        if not self.active_project or not self._is_project_chat_pinned():
            return
        self._set_project_chat_pinned(False, save=True)
        self._refresh_project_chat_ui()
        self.log_write("🔓 [AI Studio] Чат проекта откреплён (URL оставлен как текущий).\n", "log_info")
        if hasattr(self, "status_var"):
            self.status_var.set("🔓 Чат проекта откреплён.")

    def _open_url_in_selected_browser(self, url: str, check_running: bool = False) -> bool:
        target_url = (url or "").strip() or "https://aistudio.google.com/prompts/new_chat"
        b_label = self.selected_browser_var.get().strip() or "Авто (по умолчанию)"
        exe_path, proc_names = self._find_browser_exe(b_label)
        if check_running:
            if (time.time() - self._browser_last_ping) < 6.0:
                return False
            if self._is_process_running(proc_names):
                return False
        try:
            if exe_path:
                subprocess.Popen([exe_path, target_url], close_fds=True)
            else:
                webbrowser.open(target_url)
            return True
        except Exception as ex:
            self.log_write(f"⚠️ [Браузер] Не удалось запустить браузер ({b_label}): {ex}\n", "log_err")
            return False

    def _maybe_auto_launch_browser_on_start(self):
        if getattr(self, "_browser_auto_launched", False):
            return
        self._browser_auto_launched = True
        if not self.auto_launch_browser_var.get():
            return
        url = self._get_active_project_chat_url() or "https://aistudio.google.com/prompts/new_chat"
        b_label = self.selected_browser_var.get().strip() or "Авто (по умолчанию)"

        def worker():
            launched = self._open_url_in_selected_browser(url, check_running=True)
            if launched:
                self.after(0, lambda: self.log_write(f"🌐 [Браузер] Автозапуск ({b_label}): {url}\n", "log_info"))
            else:
                self.after(0, lambda: self.log_write(f"ℹ️ [Браузер] {b_label} уже запущен (или мост активен) — повторный запуск пропущен.\n", "log_info"))

        threading.Thread(target=worker, daemon=True).start()

    def open_project_chat_url(self):
        saved_url = self._get_active_project_chat_url()
        url = saved_url or "https://aistudio.google.com/prompts/new_chat"
        b_label = self.selected_browser_var.get().strip() or "Авто (по умолчанию)"
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        bridge_online = (time.time() - getattr(self, "_browser_last_ping", 0.0)) < 6.0
        if saved_url:
            self._browser_new_chat_pending = False
        if saved_url and bridge_online and not (cur_url and self._is_chat_url_match(cur_url, saved_url)):
            if self.switch_to_project_chat(saved_url, reason="по кнопке «Чат»", open_fallback=True):
                self.status_var.set(f"🔀 Переключаю на чат проекта: {saved_url}")
                return
        if self._open_url_in_selected_browser(url, check_running=False):
            self.log_write(f"🔗 [AI Studio] Открыт чат проекта ({b_label}): {url}\n", "log_info")
            self.status_var.set(f"🔗 Открыт чат проекта: {url}")

    def _on_open_chat_right_click(self, event):
        menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        saved_url = self._get_active_project_chat_url()
        is_pinned = self._is_project_chat_pinned()
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        cur_is_perm = self._is_permanent_aistudio_chat_url(cur_url)
        in_pinned_chat = bool(is_pinned and saved_url and self._is_chat_url_match(cur_url, saved_url))

        if cur_is_perm and not in_pinned_chat:
            menu.add_command(
                label="📌 Зафиксировать текущий чат за проектом",
                command=self.pin_current_project_chat,
            )
            menu.add_separator()
        if saved_url:
            menu.add_command(
                label="📋 Скопировать URL чата проекта",
                command=lambda u=saved_url: (self.set_clipboard(u), self.status_var.set(f"📋 URL скопирован: {u}")),
            )
            if is_pinned:
                menu.add_command(
                    label="🔓 Открепить чат проекта",
                    command=self.unpin_project_chat,
                )
                menu.add_command(
                    label="🗑️ Сбросить закрепление и URL проекта",
                    command=self._clear_project_chat_url,
                )
            else:
                menu.add_command(
                    label="🗑️ Сбросить сохранённый URL проекта",
                    command=self._clear_project_chat_url,
                )
            menu.add_separator()
        menu.add_command(label="🆕 Создать новый диалог", command=self.start_new_ai_dialog)
        menu.post(event.x_root, event.y_root)

    def _clear_project_chat_url(self):
        self._ensure_project_chat_state()
        key = self._norm_proj_key(self.active_project)
        if key and (key in self._project_chat_urls or key in self._project_chat_pinned):
            was_pinned = bool(self._project_chat_pinned.pop(key, False))
            self._project_chat_urls.pop(key, None)
            self._save_config()
            self._refresh_project_chat_ui()
            if was_pinned:
                self.log_write("🗑️ [AI Studio] Закрепление и сохранённый URL чата проекта сброшены.\n", "log_info")
                self.status_var.set("🗑️ Закрепление и URL чата проекта сброшены.")
            else:
                self.log_write("🗑️ [AI Studio] Сохранённый URL чата проекта сброшен.\n", "log_info")
                self.status_var.set("🗑️ URL чата проекта сброшен.")

    def start_new_ai_dialog(self):
        new_url = "https://aistudio.google.com/prompts/new_chat"
        if (time.time() - self._browser_last_ping) < 6.0:
            self.request_browser_new_chat(new_url)
            next_title = str(getattr(self, "_browser_new_chat_pending_title", "") or "").strip()
            t_note = f" «{next_title}»" if next_title else ""
            self.log_write(f"🆕 [AI Studio] Запрошено создание нового диалога{t_note} — URL и название запишутся автоматически.\n", "log_info")
            self.status_var.set(f"🆕 Создаю новый диалог{t_note} в AI Studio...")
        else:
            if hasattr(self, "_cancel_pending_switch_commands"):
                self._cancel_pending_switch_commands()
            _, next_title = self._allocate_next_project_chat_title(url="", save=True)
            self._browser_new_chat_pending_proj_key = self._norm_proj_key(self.active_project)
            self._browser_new_chat_pending_title = next_title
            self._browser_new_chat_pending = True
            self._browser_new_chat_prev_url = self._get_active_project_chat_url()
            self._browser_last_logged_new_chat_url = ""
            self._open_url_in_selected_browser(new_url, check_running=False)
            self.log_write(f"🌐 [AI Studio] Мост не подключён — открыл новый диалог «{next_title}» в браузере. URL и имя запишутся после подключения скрипта.\n", "log_reason")
            self.status_var.set(f"🌐 Открыт новый диалог «{next_title}» — жду подключения моста...")

    def _update_bridge_indicator_tick(self):
        try:
            connected = (time.time() - self._browser_last_ping) < 5.0
            cur_tok = int(getattr(self, "_browser_current_tokens", -1))
            if hasattr(self, "bridge_status_lbl"):
                if connected and cur_tok >= 700_000:
                    self.bridge_status_lbl.config(text="🟠 >700k!", fg="#ff7b72")
                elif connected:
                    self.bridge_status_lbl.config(text="🟢 AI Studio", fg="#7ee787")
                else:
                    self.bridge_status_lbl.config(text="⚪ Нет моста", fg="#8b949e")

            if hasattr(self, "ai_tokens_lbl"):
                if cur_tok >= 700_000:
                    self.ai_tokens_lbl.config(text=f"⚠️ {self._format_tok(cur_tok)} ток.!", bg="#7a1f1f", fg="#ffd6d2")
                elif cur_tok >= 400_000:
                    self.ai_tokens_lbl.config(text=f"🪙 {self._format_tok(cur_tok)} ток.", bg="#523b10", fg="#ffd166")
                elif cur_tok >= 0:
                    self.ai_tokens_lbl.config(text=f"🪙 {self._format_tok(cur_tok)} ток.", bg="#1d3326", fg="#7ee787")
                else:
                    self.ai_tokens_lbl.config(text="🪙 — ток.", bg="#24272e", fg="#8b949e")

            if hasattr(self, "ai_token_warn_lbl"):
                if cur_tok >= 700_000:
                    self.ai_token_warn_lbl.config(
                        text=f"⚠️ В диалоге уже {self._format_tok(cur_tok)} ток. (>700k)! Скоро кончатся токены — не начинайте большую задачу."
                    )
                    if not self.ai_token_warn_lbl.winfo_ismapped():
                        self.ai_token_warn_lbl.pack(side=tk.TOP, fill=tk.X, before=self.steps_tree)
                elif self.ai_token_warn_lbl.winfo_ismapped():
                    self.ai_token_warn_lbl.pack_forget()

            self._refresh_project_chat_ui()
        except Exception:
            pass
        self.after(2000, self._update_bridge_indicator_tick)

    def _get_active_steps(self) -> list[dict]:
        key = self._norm_proj_key(self.active_project)
        if not key:
            return []
        return self._project_steps.setdefault(key, [])

    def _set_active_steps(self, steps: list[dict]):
        key = self._norm_proj_key(self.active_project)
        if not key:
            return
        self._project_steps[key] = steps
        self._refresh_steps_tree()
        self._save_config()

    def _format_duration(self, seconds: float) -> str:
        total = max(0, int(round(seconds or 0.0)))
        h, rem = divmod(total, 3600)
        m, s = divmod(rem, 60)
        if h > 0:
            return f"{h}ч {m:02d}м {s:02d}с"
        if m > 0:
            return f"{m}м {s:02d}с"
        return f"{s}с"

    def _get_project_total_time_map(self) -> dict[str, float]:
        t_map = getattr(self, "_project_total_time_sec", None)
        if not isinstance(t_map, dict):
            t_map = {}
            self._project_total_time_sec = t_map
        return t_map

    def _get_project_chat_tokens_map(self) -> dict[str, dict[str, int]]:
        ct_map = getattr(self, "_project_chat_tokens", None)
        if not isinstance(ct_map, dict):
            ct_map = {}
            self._project_chat_tokens = ct_map
        return ct_map

    def _get_project_total_tokens_map(self) -> dict[str, int]:
        tt_map = getattr(self, "_project_total_tokens", None)
        if not isinstance(tt_map, dict):
            tt_map = {}
            self._project_total_tokens = tt_map
        return tt_map

    def _get_project_total_tokens(self, proj_path: str | None = None) -> int:
        target = self.active_project if proj_path is None else proj_path
        key = self._norm_proj_key(target)
        if not key:
            return 0
        tot_val = 0
        try:
            tot_val = max(0, int(self._get_project_total_tokens_map().get(key, 0) or 0))
        except Exception:
            tot_val = 0
        chat_map = self._get_project_chat_tokens_map().get(key)
        chat_sum = 0
        if isinstance(chat_map, dict):
            for v in chat_map.values():
                if not isinstance(v, bool):
                    try:
                        chat_sum += max(0, int(v))
                    except Exception:
                        pass
        return max(tot_val, chat_sum)

    def _resolve_project_key_for_chat_url(self, url: str) -> str:
        norm_url = self._normalize_chat_url(url) if hasattr(self, "_normalize_chat_url") else str(url or "").strip()
        if not norm_url:
            return ""
        self._ensure_project_chat_state()
        chat_tokens_map = self._get_project_chat_tokens_map()
        active_key = self._norm_proj_key(self.active_project)

        def _owns_url(pk: str) -> bool:
            if not pk:
                return False
            saved_u = self._project_chat_urls.get(pk, "")
            if saved_u and self._is_chat_url_match(saved_u, norm_url):
                return True
            t_map = self._project_chat_titles.get(pk)
            if isinstance(t_map, dict) and norm_url in t_map:
                return True
            ct_map = chat_tokens_map.get(pk)
            if isinstance(ct_map, dict) and norm_url in ct_map:
                return True
            return False

        if _owns_url(active_key):
            return active_key

        all_keys = set(self._project_chat_urls.keys()) | set(self._project_chat_titles.keys()) | set(chat_tokens_map.keys())
        for pk in sorted(all_keys):
            if pk != active_key and _owns_url(pk):
                return pk

        if active_key and (not self._is_project_chat_pinned(self.active_project) or getattr(self, "_browser_new_chat_pending", False)):
            return active_key
        return ""

    def _record_project_chat_tokens(
        self,
        url: str,
        tokens: int,
        proj_path: str | None = None,
        proj_key: str = "",
        save: bool = True,
    ) -> int:
        if isinstance(tokens, bool):
            return 0
        try:
            tok_val = int(tokens)
        except Exception:
            return 0
        if tok_val <= 0:
            return 0
        norm_url = self._normalize_chat_url(url) if hasattr(self, "_normalize_chat_url") else str(url or "").strip()
        if not norm_url or not self._is_permanent_aistudio_chat_url(norm_url):
            return 0
        if proj_key:
            key = proj_key
        elif proj_path is not None:
            key = self._norm_proj_key(proj_path)
        else:
            key = self._resolve_project_key_for_chat_url(norm_url)
        if not key:
            return 0
        chat_map = self._get_project_chat_tokens_map().setdefault(key, {})
        old_peak = 0
        try:
            old_peak = max(0, int(chat_map.get(norm_url, 0) or 0))
        except Exception:
            old_peak = 0
        if tok_val <= old_peak:
            return 0
        delta = tok_val - old_peak
        chat_map[norm_url] = tok_val
        tot_map = self._get_project_total_tokens_map()
        old_total = 0
        try:
            old_total = max(0, int(tot_map.get(key, 0) or 0))
        except Exception:
            old_total = 0
        chat_sum = sum(max(0, int(v)) for v in chat_map.values() if not isinstance(v, bool))
        tot_map[key] = max(old_total, chat_sum)
        if save:
            self._save_config()
        return delta

    def _get_step_elapsed_sec(self, step: dict) -> float:
        base = float(step.get("elapsed_sec") or 0.0)
        if step.get("status") == "running":
            started = getattr(self, "_autopilot_step_started_at", None)
            if started:
                return base + max(0.0, time.time() - started)
        return base

    def _get_steps_total_sec(self, steps: list[dict] | None = None) -> float:
        src = steps if steps is not None else self._get_active_steps()
        return sum(self._get_step_elapsed_sec(s) for s in src)

    def _get_project_total_sec(self, proj_path: str | None = None) -> float:
        target = proj_path if proj_path is not None else self.active_project
        key = self._norm_proj_key(target)
        base = float(self._get_project_total_time_map().get(key, 0.0)) if key else 0.0
        if (
            key
            and key == self._norm_proj_key(self.active_project)
            and self._autopilot_running
            and getattr(self, "_autopilot_step_started_at", None)
        ):
            base += max(0.0, time.time() - self._autopilot_step_started_at)
        return base

    def _flush_active_step_elapsed(self, steps: list[dict] | None, idx: int | None) -> float:
        started = getattr(self, "_autopilot_step_started_at", None)
        self._autopilot_step_started_at = None
        if not started:
            return 0.0
        delta = max(0.0, time.time() - started)
        if steps is not None and idx is not None and 0 <= idx < len(steps):
            steps[idx]["elapsed_sec"] = round(float(steps[idx].get("elapsed_sec") or 0.0) + delta, 2)
        proj_key = self._norm_proj_key(self.active_project)
        if proj_key:
            t_map = self._get_project_total_time_map()
            t_map[proj_key] = round(float(t_map.get(proj_key, 0.0)) + delta, 2)
        cur_tok = getattr(self, "_browser_current_tokens", -1)
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        if not isinstance(cur_tok, bool) and isinstance(cur_tok, int) and cur_tok > 0 and cur_url:
            if self._is_permanent_aistudio_chat_url(cur_url):
                self._record_project_chat_tokens(cur_url, cur_tok, save=False)
        return delta

    def _parse_step_num_tuple(self, num_str: str) -> tuple[int, ...]:
        s = str(num_str or "").strip()
        if not re.match(r'^\d+(?:\.\d+)*$', s):
            return ()
        return tuple(int(p) for p in s.split("."))

    def _strip_step_num_prefix(self, title: str) -> str:
        t = str(title or "").strip()
        t = re.sub(r'^\[\d+(?:\.\d+)*\]\s*', '', t)
        return t.strip()

    def _get_step_num(self, idx: int, st: dict) -> str:
        raw_num = str(st.get("num") or "").strip()
        if re.match(r'^\d+(?:\.\d+)*$', raw_num):
            return raw_num
        m = re.match(r'^\[(\d+(?:\.\d+)*)\]\s*', str(st.get("title") or "").strip())
        if m:
            return m.group(1)
        return str(idx + 1)

    def _step_depth(self, num_str: str) -> int:
        tup = self._parse_step_num_tuple(num_str)
        return max(0, len(tup) - 1) if tup else 0

    def _normalize_steps_nums(self, steps: list[dict]) -> list[dict]:
        out = []
        last_top = 0
        for i, st in enumerate(steps):
            raw_num = str(st.get("num") or "").strip()
            if not re.match(r'^\d+(?:\.\d+)*$', raw_num):
                m = re.match(r'^\[(\d+(?:\.\d+)*)\]\s*', str(st.get("title") or "").strip())
                if m:
                    raw_num = m.group(1)
            if re.match(r'^\d+(?:\.\d+)*$', raw_num):
                tup = self._parse_step_num_tuple(raw_num)
                if tup:
                    last_top = max(last_top, tup[0])
                st["num"] = raw_num
            else:
                last_top += 1
                st["num"] = str(last_top)
            clean_t = self._strip_step_num_prefix(st.get("title", ""))
            if clean_t:
                st["title"] = clean_t
            out.append(st)
        return out

    def _insert_step_into_hierarchy(self, steps: list[dict], new_step: dict, desired_num: str) -> list[dict]:
        norm_steps = self._normalize_steps_nums(list(steps))
        target_tup = self._parse_step_num_tuple(desired_num)
        if not target_tup:
            max_top = max((self._parse_step_num_tuple(s["num"])[0] for s in norm_steps if self._parse_step_num_tuple(s["num"])), default=0)
            target_tup = (max_top + 1,)

        target_len = len(target_tup)
        parent_tup = target_tup[:-1]
        insert_seg = target_tup[-1]

        has_collision = any(self._parse_step_num_tuple(s["num"]) == target_tup for s in norm_steps)
        if has_collision:
            for s in norm_steps:
                cur_tup = list(self._parse_step_num_tuple(s["num"]))
                if len(cur_tup) >= target_len and tuple(cur_tup[:target_len - 1]) == parent_tup and cur_tup[target_len - 1] >= insert_seg:
                    cur_tup[target_len - 1] += 1
                    s["num"] = ".".join(str(x) for x in cur_tup)

        new_step["num"] = ".".join(str(x) for x in target_tup)
        new_step["title"] = self._strip_step_num_prefix(new_step.get("title", ""))

        indexed = [(self._parse_step_num_tuple(s["num"]), 0, i, s) for i, s in enumerate(norm_steps)]
        indexed.append((target_tup, -1, len(norm_steps), new_step))
        indexed.sort(key=lambda row: (row[0], row[1], row[2]))
        return [row[3] for row in indexed]

    def _renumber_steps_after_move(self, steps: list[dict]) -> list[dict]:
        counters: list[int] = []
        for i, st in enumerate(steps):
            depth = self._step_depth(self._get_step_num(i, st))
            if depth > len(counters):
                depth = len(counters)
            if len(counters) <= depth:
                while len(counters) < depth:
                    counters.append(1)
                counters.append(1)
            else:
                counters = counters[:depth + 1]
                counters[depth] += 1
            st["num"] = ".".join(str(x) for x in counters)
            st["title"] = self._strip_step_num_prefix(st.get("title", ""))
        return steps

    def _step_signature(self, st: dict) -> tuple[str, tuple[str, ...], tuple[str, ...]]:
        return (
            self._strip_step_num_prefix(st.get("title", "")).casefold(),
            tuple(x.strip() for x in (st.get("methods") or []) if x),
            tuple(x.strip() for x in (st.get("files") or []) if x),
        )

    def _merge_steps_without_deleting(self, existing: list[dict], incoming: list[dict]) -> tuple[list[dict], list[dict]]:
        base_steps = self._normalize_steps_nums([dict(s) for s in existing])
        inc_steps = self._normalize_steps_nums([dict(s) for s in incoming])
        if not inc_steps:
            return base_steps, []

        if not base_steps:
            indexed = [(self._parse_step_num_tuple(s["num"]), i, s) for i, s in enumerate(inc_steps)]
            indexed.sort(key=lambda row: (row[0], row[1]))
            ordered = [row[2] for row in indexed]
            return ordered, list(ordered)

        ex_sigs = {self._step_signature(s) for s in base_steps}
        ex_top_titles = {
            self._strip_step_num_prefix(s.get("title", "")).casefold()
            for s in base_steps
            if len(self._parse_step_num_tuple(s["num"])) == 1
        }
        inc_tops = [s for s in inc_steps if len(self._parse_step_num_tuple(s["num"])) == 1]
        all_inc_are_sub = bool(inc_steps) and not inc_tops
        all_inc_tops_match_ex = bool(inc_tops) and all(
            self._strip_step_num_prefix(s.get("title", "")).casefold() in ex_top_titles
            for s in inc_tops
        )

        added: list[dict] = []
        if all_inc_are_sub or all_inc_tops_match_ex:
            for s in inc_steps:
                if self._step_signature(s) in ex_sigs:
                    continue
                s_num = str(s.get("num") or "")
                base_steps = self._insert_step_into_hierarchy(base_steps, s, s_num)
                ex_sigs.add(self._step_signature(s))
                added.append(s)
            return base_steps, added

        # Новый верхнеуровневый план — не удаляем старые шаги, а смещаем новые после максимального номера!
        new_unique = [s for s in inc_steps if self._step_signature(s) not in ex_sigs]
        if not new_unique:
            return base_steps, []

        max_top = max(
            (self._parse_step_num_tuple(s["num"])[0] for s in base_steps if self._parse_step_num_tuple(s["num"])),
            default=0,
        )
        indexed_inc = [(self._parse_step_num_tuple(s["num"]), i, s) for i, s in enumerate(inc_steps)]
        indexed_inc.sort(key=lambda row: (row[0], row[1]))

        top_remap: dict[int, int] = {}
        next_top = max_top
        for orig_tup, _, s in indexed_inc:
            if self._step_signature(s) in ex_sigs:
                continue
            orig_top = orig_tup[0] if orig_tup else 1
            if orig_top not in top_remap:
                next_top += 1
                top_remap[orig_top] = next_top
            mapped_top = top_remap[orig_top]
            if len(orig_tup) > 1:
                tail = ".".join(str(x) for x in orig_tup[1:])
                target_num = f"{mapped_top}.{tail}"
            else:
                target_num = str(mapped_top)
            base_steps = self._insert_step_into_hierarchy(base_steps, s, target_num)
            ex_sigs.add(self._step_signature(s))
            added.append(s)
        return base_steps, added

    def _format_step_tree_label(self, idx: int, st: dict) -> tuple[str, str]:
        icon_map = {
            "pending": ("⬜", "step_pending"),
            "running": ("🟡", "step_running"),
            "done": ("🟢", "step_done"),
            "error": ("🔴", "step_error"),
        }
        st_code = st.get("status", "pending")
        ico, tag = icon_map.get(st_code, ("⬜", "step_pending"))
        num_s = self._get_step_num(idx, st)
        depth = self._step_depth(num_s)
        indent = ("  " * depth + "↳ ") if depth > 0 else ""
        clean_title = self._strip_step_num_prefix(st.get("title", ""))
        el_s = self._get_step_elapsed_sec(st)
        time_prefix = f"[⏱ {self._format_duration(el_s)}] " if (el_s > 0 or st_code in ("running", "done", "error")) else ""
        extra = []
        if st.get("methods"):
            extra.append(f"🔧{len(st['methods'])}")
        if st.get("files"):
            extra.append(f"📄{len(st['files'])}")
        suf = f" [{' '.join(extra)}]" if extra else ""
        return f"{indent}{ico} {num_s}. {time_prefix}{clean_title}{suf}", tag

    def _update_step_time_headers(self, steps: list[dict] | None = None):
        if not hasattr(self, "steps_title_lbl"):
            return
        src = steps if steps is not None else self._get_active_steps()
        done_cnt = sum(1 for s in src if s.get("status") == "done")
        run_cnt = sum(1 for s in src if s.get("status") == "running")
        err_cnt = sum(1 for s in src if s.get("status") == "error")
        pend_cnt = sum(1 for s in src if s.get("status", "pending") == "pending")
        steps_t_str = self._format_duration(self._get_steps_total_sec(src))
        proj_t_str = self._format_duration(self._get_project_total_sec(self.active_project))
        run_tag = " ⚡" if self._autopilot_running else ""
        self.steps_title_lbl.config(text=f"🤖 АВТО-ШАГИ ({done_cnt}/{len(src)}) • {steps_t_str}{run_tag}")
        if hasattr(self, "steps_stats_lbl"):
            parts = [f"🟢 Выполнено: {done_cnt}", f"⬜ Ожидает: {pend_cnt}"]
            if run_cnt:
                parts.append(f"🟡 В работе: {run_cnt}")
            if err_cnt:
                parts.append(f"🔴 Ошибок: {err_cnt}")
            self.steps_stats_lbl.config(text="  |  ".join(parts))
        if hasattr(self, "project_time_lbl"):
            self.project_time_lbl.config(text=f"⏱ Проект: {proj_t_str}  |  Шаги: {steps_t_str}")

    def _start_autopilot_timer_tick(self):
        if getattr(self, "_autopilot_timer_id", None) is not None:
            return
        self._autopilot_timer_id = self.after(1000, self._autopilot_timer_tick)

    def _stop_autopilot_timer_tick(self):
        tid = getattr(self, "_autopilot_timer_id", None)
        if tid is not None:
            try:
                self.after_cancel(tid)
            except Exception:
                pass
            self._autopilot_timer_id = None

    def _autopilot_timer_tick(self):
        self._autopilot_timer_id = None
        if not self._autopilot_running:
            return
        try:
            self._update_step_time_displays_live()
        except Exception:
            pass
        if self._autopilot_running:
            self._autopilot_timer_id = self.after(1000, self._autopilot_timer_tick)

    def _update_step_time_displays_live(self):
        steps = self._get_active_steps()
        self._update_step_time_headers(steps)
        if hasattr(self, "steps_tree"):
            for iid in self.steps_tree.get_children():
                vals = self.steps_tree.item(iid, "values")
                if not vals:
                    continue
                try:
                    idx = int(vals[0])
                except Exception:
                    continue
                if 0 <= idx < len(steps):
                    new_lbl, _ = self._format_step_tree_label(idx, steps[idx])
                    if self.steps_tree.item(iid, "text") != new_lbl:
                        self.steps_tree.item(iid, text=new_lbl)
        if (
            self.active_view_mode == "code"
            and hasattr(self, "view_mode_lbl")
            and self.view_mode_lbl.cget("text").startswith("🤖 Авто-шаги")
        ):
            done_cnt = sum(1 for s in steps if s.get("status") == "done")
            pend_cnt = sum(1 for s in steps if s.get("status", "pending") == "pending")
            err_cnt = sum(1 for s in steps if s.get("status") == "error")
            run_idx = next((i for i, s in enumerate(steps) if s.get("status") == "running"), None)
            err_idx = next((i for i, s in enumerate(steps) if s.get("status") == "error"), None)
            steps_t_str = self._format_duration(self._get_steps_total_sec(steps))
            proj_t_str = self._format_duration(self._get_project_total_sec(self.active_project))

            if run_idx is not None:
                state_lbl = f"🟡 Выполняется шаг {self._get_step_num(run_idx, steps[run_idx])}"
            elif err_idx is not None:
                state_lbl = f"🔴 Остановлен на шаге {self._get_step_num(err_idx, steps[err_idx])}"
            elif steps and done_cnt == len(steps):
                state_lbl = "🟢 Все шаги выполнены!"
            else:
                state_lbl = "⏸ Ожидание запуска"

            self.view_mode_lbl.config(
                text=f"🤖 Авто-шаги (🟢{done_cnt} | ⬜{pend_cnt}/{len(steps)}) • ⏱ {steps_t_str} — {state_lbl}"
            )

            first_line = self.editor.get("1.0", "1.end")
            hdr_lines = getattr(self, "_board_step_hdr_lines", None) or {}
            if (
                first_line.startswith("=== 🤖 АВТО-ШАГИ")
                and getattr(self, "_board_rendered_steps_count", -1) == len(steps)
            ):
                err_part = f" | 🔴 ошибок: {err_cnt}" if err_cnt else ""
                new_top = f"=== 🤖 АВТО-ШАГИ (🟢 выполнено: {done_cnt} | ⬜ ожидает: {pend_cnt}{err_part} из {len(steps)}) • ⏱ Шаги: {steps_t_str} | Проект: {proj_t_str} — {state_lbl} ==="
                if first_line != new_top:
                    self.editor.delete("1.0", "1.end")
                    self.editor.insert("1.0", new_top, "header")

                if run_idx is not None and run_idx in hdr_lines:
                    ln = hdr_lines[run_idx]
                    cur_ln_txt = self.editor.get(f"{ln}.0", f"{ln}.end")
                    run_num = self._get_step_num(run_idx, steps[run_idx])
                    depth = self._step_depth(run_num)
                    ind = "   " * depth
                    sub_mark = "↳ " if depth > 0 else ""
                    prefix_chk = f"{ind}  {sub_mark}ШАГ {run_num} "
                    if cur_ln_txt.startswith(prefix_chk):
                        el_s = self._get_step_elapsed_sec(steps[run_idx])
                        new_hdr = f"{ind}  {sub_mark}ШАГ {run_num}  ({run_idx + 1} из {len(steps)})   —   🟡 В ПРОЦЕССЕ   •   ⏱ {self._format_duration(el_s)}  "
                        if cur_ln_txt != new_hdr:
                            self.editor.delete(f"{ln}.0", f"{ln}.end")
                            self.editor.insert(f"{ln}.0", new_hdr, "step_ed_run_hdr")
            else:
                self._render_autopilot_board_in_editor(preserve_scroll=True)

    def _refresh_steps_tree(self):
        if not hasattr(self, "steps_tree"):
            return
        sel_idx = self._get_selected_step_index()
        self.steps_tree.delete(*self.steps_tree.get_children())
        steps = self._get_active_steps()
        self._update_step_time_headers(steps)

        iids = []
        for idx, st in enumerate(steps):
            lbl, tag = self._format_step_tree_label(idx, st)
            iid = self.steps_tree.insert("", tk.END, text=lbl, values=(idx,), tags=(tag,))
            iids.append(iid)

        if sel_idx is not None and 0 <= sel_idx < len(iids):
            self.steps_tree.selection_set(iids[sel_idx])
        elif self._autopilot_step_idx is not None and 0 <= self._autopilot_step_idx < len(iids):
            self.steps_tree.see(iids[self._autopilot_step_idx])

    def _get_selected_step_index(self) -> int | None:
        if not hasattr(self, "steps_tree"):
            return None
        sel = self.steps_tree.selection()
        if not sel:
            return None
        vals = self.steps_tree.item(sel[0], "values")
        if not vals:
            return None
        try:
            return int(vals[0])
        except Exception:
            return None

    def _parse_plan_steps_from_text(self, raw_text: str) -> list[dict]:
        """Парсит PLAN_STEPS: (STEP 1: ... | METHODS: ... | FILES: ...) или обычный нумерованный список шагов."""
        text = (raw_text or "").replace('\r\n', '\n')
        lines = text.split('\n')

        plan_hdr_rx = re.compile(r'^(?:[*#`>\s]*)?PLAN_STEPS\s*:(.*)$', re.IGNORECASE)
        stop_hdr_rx = re.compile(r'^(?:<{5,12}\s*SEARCH|FILE\s*:|COMMIT_TITLE\s*:|COMMIT_DESC\s*:|NEED_METHODS\s*:|NEED_FILES\s*:)', re.IGNORECASE)
        step_rx = re.compile(
            r'^(?:[-*•#`>\s]*)(?:(?:STEP|ШАГ)\s*(\d+(?:\.\d+)*)\s*[*`]*\s*[:.)\-–—]\s*|(\d+(?:\.\d+)*)\s*[.)]\s+)(.+)$',
            re.IGNORECASE,
        )

        has_plan_hdr = any(plan_hdr_rx.match(ln.strip()) for ln in lines)
        scan_lines = []
        if has_plan_hdr:
            in_plan = False
            for ln in lines:
                s = ln.strip()
                if not s or s.startswith('```'):
                    continue
                mh = plan_hdr_rx.match(s)
                if mh:
                    in_plan = True
                    tail = mh.group(1).strip()
                    if tail:
                        scan_lines.append(tail)
                    continue
                if in_plan:
                    if stop_hdr_rx.match(s):
                        in_plan = False
                        continue
                    scan_lines.append(s)
                elif step_rx.match(s):
                    scan_lines.append(s)
        else:
            scan_lines = [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith('```')]

        logical_lines: list[str] = []
        for s in scan_lines:
            clean_s = re.sub(r'```+\s*$', '', s).strip()
            if not clean_s:
                continue
            if step_rx.match(clean_s):
                logical_lines.append(clean_s)
            elif logical_lines and (
                clean_s.startswith('|')
                or re.match(r'^(?:[*`]*)(?:METHODS?|FILES?)\s*:', clean_s, re.IGNORECASE)
                or has_plan_hdr
            ):
                sep = " " if clean_s.startswith('|') else (" | " if re.match(r'^(?:[*`]*)(?:METHODS?|FILES?)\s*:', clean_s, re.IGNORECASE) else " ")
                logical_lines[-1] = logical_lines[-1].rstrip() + sep + clean_s

        steps = []
        for s in logical_lines:
            m = step_rx.match(s)
            if not m:
                continue
            raw_num = (m.group(1) or m.group(2) or "").strip()
            body = m.group(3).strip()
            if not body:
                continue

            parts = [p.strip() for p in body.split('|')]
            title = parts[0].strip(' `*')
            m_bracket = re.match(r'^\[(\d+(?:\.\d+)*)\]\s*(.*)$', title)
            if m_bracket:
                if not raw_num or "." in m_bracket.group(1):
                    raw_num = m_bracket.group(1)
                title = m_bracket.group(2).strip()
            methods, files = [], []
            for seg in parts[1:]:
                clean_seg = seg.strip(' `*')
                if re.match(r'^METHODS?\s*:', clean_seg, re.IGNORECASE):
                    val = re.sub(r'^METHODS?\s*:', '', clean_seg, flags=re.IGNORECASE).strip()
                    for x in re.split(r'[,;]+', val):
                        cx = x.strip(' `*')
                        if cx and cx.lower() not in ('нет', 'none', '-'):
                            methods.append(cx)
                elif re.match(r'^FILES?\s*:', clean_seg, re.IGNORECASE):
                    val = re.sub(r'^FILES?\s*:', '', clean_seg, flags=re.IGNORECASE).strip()
                    for x in re.split(r'[,;]+', val):
                        cx = x.strip(' `*')
                        if cx and cx.lower() not in ('нет', 'none', '-'):
                            files.append(cx)

            if title:
                steps.append({
                    "id": f"st_{len(steps) + 1}_{int(time.time() * 1000)}",
                    "num": raw_num or str(len(steps) + 1),
                    "title": title,
                    "methods": methods,
                    "files": files,
                    "status": "pending",
                    "error": "",
                })
        return steps

    def import_steps_from_clipboard(self):
        raw_clip = self.get_clipboard().replace('\r\n', '\n')
        if not raw_clip.strip():
            messagebox.showinfo("Буфер пуст", "Сначала скопируйте план шагов от ИИ (PLAN_STEPS или нумерованный список).")
            return
        parsed = self._parse_plan_steps_from_text(raw_clip)
        if not parsed:
            messagebox.showwarning("Шаги не найдены", "В буфере обмена не обнаружен список шагов (формат STEP 1: ... или 1. ...).")
            return
        cur_steps = self._get_active_steps()
        running_id = None
        if self._autopilot_running and self._autopilot_step_idx is not None and 0 <= self._autopilot_step_idx < len(cur_steps):
            running_id = cur_steps[self._autopilot_step_idx].get("id")
        merged, added = self._merge_steps_without_deleting(cur_steps, parsed)
        if not added:
            self.status_var.set("ℹ️ Все шаги из буфера уже есть в списке.")
            return
        self._set_active_steps(merged)
        if running_id is not None:
            new_run_idx = next((i_s for i_s, s_it in enumerate(merged) if s_it.get("id") == running_id), None)
            if new_run_idx is not None:
                self._autopilot_step_idx = new_run_idx
        self.log_write(f"\n📋 [АВТО-ШАГИ] Добавлено из буфера (старые сохранены): +{len(added)} шаг(ов), всего {len(merged)}.\n", "log_ok")
        for st in added:
            self.log_write(f"   {st.get('num', '')}. {st.get('title', '')}\n", "log_info")
        self.status_var.set(f"📋 Добавлено авто-шагов: {len(added)} шт. (всего: {len(merged)}) — нажмите «▶ Старт»!")

    def copy_plan_prompt(self):
        if not self.files_cache:
            self.reload_project()

        sz = max(10, min(20, int(self.ui_font_size_var.get()))) if hasattr(self, "ui_font_size_var") else 11
        ui_sz = max(10, sz - 1)
        small_sz = max(9, sz - 1)

        win = tk.Toplevel(self)
        win.title("📝 Разбить задачу на авто-шаги")
        win.geometry("840x740")
        win.minsize(640, 520)
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        tk.Label(
            win,
            text="Опишите большую задачу (ИИ разобьёт её на шаги с нужными методами и классами):",
            bg="#252526", fg="#4ec9b0", font=("Segoe UI", ui_sz, "bold"),
            anchor="w", padx=12, pady=8,
        ).pack(side=tk.TOP, fill=tk.X)

        cur_chat_tok = int(getattr(self, "_browser_current_tokens", -1))
        if cur_chat_tok >= 700_000:
            warn_bar = tk.Frame(win, bg="#5c1f1f", padx=12, pady=6)
            warn_bar.pack(side=tk.TOP, fill=tk.X)
            tk.Label(
                warn_bar,
                text=f"⚠️ В текущем диалоге AI Studio уже ~{self._format_tok(cur_chat_tok)} ток. (> 700 000)! Скоро кончатся токены — не начинайте большую задачу.",
                bg="#5c1f1f", fg="#ffd6d2", font=("Segoe UI", small_sz, "bold"), anchor="w",
            ).pack(side=tk.LEFT, fill=tk.X, expand=True)
            tk.Button(
                warn_bar, text="🆕 Новый диалог", bg="#1f6f54", fg="white",
                activebackground="#29916e", relief=tk.FLAT,
                font=("Segoe UI", small_sz, "bold"), padx=8, pady=2, cursor="hand2",
                command=self.start_new_ai_dialog,
            ).pack(side=tk.RIGHT, padx=(8, 0))

        PLAN_HEADER = (
            "Вот полная архитектурная структура проекта (файлы, классы, поля, свойства и сигнатуры методов):\n\n"
        )
        PLAN_FOOTER = (
            "\n\n-------------------------------------------------------------------\n"
            "🤖 РАЗБЕЙ ЗАДАЧУ НА АВТО-ШАГИ (ТОЛЬКО ПЛАН, БЕЗ КОДА И БЕЗ ОБЪЯСНЕНИЙ!)\n"
            "-------------------------------------------------------------------\n"
            "1. НЕ пиши блоки SEARCH/REPLACE сейчас — только пошаговый план.\n"
            "2. Для КАЖДОГО шага укажи точные существующие методы/классы (METHODS) и/или файлы (FILES) из карты проекта, "
            "которые программа должна автоматически передать тебе на этом шаге.\n"
            "3. Ответь СТРОГО в таком формате:\n\n"
            "```text\n"
            "PLAN_STEPS:\n"
            "STEP 1: Краткое чёткое описание шага 1 | METHODS: путь/файла::Класс.Метод1, путь/файла::Метод2 | FILES: путь/файла2\n"
            "STEP 2: Краткое чёткое описание шага 2 | METHODS: путь/файла::ДругойМетод\n"
            "```\n"
            "-------------------------------------------------------------------\n"
            "Большое задание: "
        )
        base_tokens = self._estimate_tokens(PLAN_HEADER + PLAN_FOOTER)

        # Предрасчёт скелетов и токенов по каждому файлу
        file_list = list(self.files_cache.keys())
        file_skeletons: dict[str, str] = {}
        file_tokens: dict[str, int] = {}
        for rp in file_list:
            sk, tok = self._get_file_skeleton_cached(rp, self.files_cache[rp])
            file_skeletons[rp] = sk
            file_tokens[rp] = tok

        # Иерархия папок как в Обозревателе решений
        proj_name = (os.path.basename(self.active_project.rstrip("/\\")) or self.active_project) if self.active_project else "Проект"
        dir_tree: dict = {"__files__": []}
        dir_files: dict[str, list[str]] = {"": []}
        dir_subfolders: dict[str, set[str]] = {"": set()}
        for rp in file_list:
            dir_files[""].append(rp)
            parts = rp.split("/")
            curr = dir_tree
            for i, folder in enumerate(parts[:-1]):
                dp = "/".join(parts[:i + 1])
                parent_dp = "/".join(parts[:i])
                dir_subfolders.setdefault(parent_dp, set()).add(dp)
                dir_subfolders.setdefault(dp, set())
                dir_files.setdefault(dp, []).append(rp)
                if folder not in curr:
                    curr[folder] = {"__files__": []}
                curr = curr[folder]
            curr["__files__"].append((parts[-1], rp))

        dir_total_tokens: dict[str, int] = {
            dp: sum(file_tokens[f] for f in flist)
            for dp, flist in dir_files.items()
        }

        proj_key = self._norm_proj_key(self.active_project)
        excl_cfg = self._project_plan_excluded.get(proj_key, {})
        excl_files_cfg: set[str] = set(excl_cfg.get("files", []))
        excl_dirs_cfg: set[str] = set(excl_cfg.get("dirs", []))

        checked_files: set[str] = set()
        if "" not in excl_dirs_cfg:
            for rp in file_list:
                if rp in excl_files_cfg:
                    continue
                parts = rp.split("/")
                if not any("/".join(parts[:i]) in excl_dirs_cfg for i in range(1, len(parts))):
                    checked_files.add(rp)

        # Генерация чётких иконок чекбоксов (без внешних зависимостей)
        def _make_cb_img(border_col: str, fill_col: str, glyph_px: list[tuple[int, int]]):
            img = tk.PhotoImage(master=win, width=16, height=16)
            img.put(fill_col, to=(1, 1, 15, 15))
            img.put(border_col, to=(1, 1, 15, 2))
            img.put(border_col, to=(1, 14, 15, 15))
            img.put(border_col, to=(1, 1, 2, 15))
            img.put(border_col, to=(14, 1, 15, 15))
            for gx, gy in glyph_px:
                img.put("#ffffff", to=(gx, gy, gx + 1, gy + 1))
            return img

        tick_px = [
            (4, 8), (4, 9), (5, 9), (5, 10), (6, 10), (6, 11),
            (7, 9), (7, 10), (8, 8), (8, 9), (9, 7), (9, 8),
            (10, 6), (10, 7), (11, 5), (11, 6),
        ]
        dash_px = [(x, y) for x in range(4, 12) for y in (7, 8)]
        cb_imgs = {
            "checked": _make_cb_img("#4ec9b0", "#0e639c", tick_px),
            "unchecked": _make_cb_img("#6e7681", "#1e1e1e", []),
            "partial": _make_cb_img("#d29922", "#5c4514", dash_px),
        }
        win._cb_imgs = cb_imgs

        # --- НИЖНЯЯ ПАНЕЛЬ (итоговые токены + кнопки) ---
        bottom_wrap = tk.Frame(win, bg="#1e1e1e", padx=12, pady=8)
        bottom_wrap.pack(side=tk.BOTTOM, fill=tk.X)

        tok_bar = tk.Frame(bottom_wrap, bg="#192229", padx=10, pady=6, highlightbackground="#2d3a46", highlightthickness=1)
        tok_bar.pack(side=tk.TOP, fill=tk.X, pady=(0, 8))
        total_tok_lbl = tk.Label(tok_bar, text="📊 Примерно токенов: ~0 ток.", bg="#192229", fg="#7ee787", font=("Segoe UI", ui_sz, "bold"), anchor="w")
        total_tok_lbl.pack(side=tk.LEFT)
        tok_detail_lbl = tk.Label(tok_bar, text="", bg="#192229", fg="#9cdcfe", font=("Consolas", small_sz), anchor="e")
        tok_detail_lbl.pack(side=tk.RIGHT)

        opt_row = tk.Frame(bottom_wrap, bg="#1e1e1e")
        opt_row.pack(side=tk.TOP, fill=tk.X, pady=(0, 6))
        tk.Checkbutton(
            opt_row,
            text="Применять этот фильтр также к кнопке «📋 Весь проект» и авто-шагам без указанных файлов",
            variable=self.apply_ctx_filter_to_all_var,
            bg="#1e1e1e", fg="#9cdcfe", selectcolor="#16181d",
            activebackground="#1e1e1e", activeforeground="#ffffff",
            font=("Segoe UI", small_sz), cursor="hand2",
        ).pack(side=tk.LEFT)

        btn_row = tk.Frame(bottom_wrap, bg="#1e1e1e")
        btn_row.pack(side=tk.TOP, fill=tk.X)

        # --- ОСНОВНАЯ ОБЛАСТЬ (СВЕРХУ ЗАДАЧА | СНИЗУ ОБОЗРЕВАТЕЛЬ С ГАЛОЧКАМИ) ---
        paned = tk.PanedWindow(win, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
        paned.pack(fill=tk.BOTH, expand=True, padx=12, pady=(8, 0))

        task_pane = tk.Frame(paned, bg="#1e1e1e")
        paned.add(task_pane, minsize=100, height=165, stretch="never")
        task_txt = tk.Text(
            task_pane, height=5, bg="#2d2d30", fg="#ffffff",
            insertbackground="white", relief=tk.FLAT, font=("Consolas", sz),
            wrap=tk.WORD, padx=8, pady=8,
        )
        task_txt.pack(fill=tk.BOTH, expand=True)
        task_txt.focus_set()

        exp_pane = tk.Frame(paned, bg="#1f1f22")
        paned.add(exp_pane, minsize=220, stretch="always")

        exp_hdr = tk.Frame(exp_pane, bg="#252526", padx=8, pady=5)
        exp_hdr.pack(side=tk.TOP, fill=tk.X)
        tk.Label(
            exp_hdr,
            text="🗺️ ОБОЗРЕВАТЕЛЬ КОНТЕКСТА (галочки — что включить в карту проекта)",
            bg="#252526", fg="#dcdcdc", font=("Segoe UI", small_sz, "bold"), anchor="w",
        ).pack(side=tk.LEFT)
        exp_hint_lbl = tk.Label(
            exp_hdr,
            text="",
            bg="#252526", fg="#8b949e", font=("Segoe UI", small_sz), anchor="e",
        )
        exp_hint_lbl.pack(side=tk.RIGHT)

        exp_bar = tk.Frame(exp_pane, bg="#22242a", padx=6, pady=4)
        exp_bar.pack(side=tk.TOP, fill=tk.X)
        e_bs = {"relief": tk.FLAT, "font": ("Segoe UI", small_sz, "bold"), "padx": 8, "pady": 3, "cursor": "hand2"}

        btn_chk_all = tk.Button(exp_bar, text="☑ Выбрать все", bg="#238636", fg="white", activebackground="#2ea043", **e_bs)
        btn_chk_all.pack(side=tk.LEFT, padx=(0, 4))
        btn_unchk_all = tk.Button(exp_bar, text="⬜ Снять все", bg="#6e3630", fg="white", activebackground="#8a443c", **e_bs)
        btn_unchk_all.pack(side=tk.LEFT, padx=(0, 6))
        btn_exp = tk.Button(exp_bar, text="📂 Раскрыть", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", **e_bs)
        btn_exp.pack(side=tk.LEFT, padx=(0, 4))
        btn_col = tk.Button(exp_bar, text="📁 Свернуть", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", **e_bs)
        btn_col.pack(side=tk.LEFT, padx=(0, 8))

        only_heavy_var = self.plan_only_heavy_var
        heavy_thresh_var = self.plan_heavy_thresh_var
        exp_bar2 = tk.Frame(exp_pane, bg="#1d2026", padx=6, pady=3)
        exp_bar2.pack(side=tk.TOP, fill=tk.X)
        only_heavy_cb = tk.Checkbutton(
            exp_bar2,
            text="🔥 Только большие файлы",
            variable=only_heavy_var,
            bg="#1d2026", fg="#ffb86c", selectcolor="#16181d",
            activebackground="#1d2026", activeforeground="#ffffff",
            font=("Segoe UI", small_sz, "bold"), cursor="hand2",
        )
        only_heavy_cb.pack(side=tk.LEFT)
        tk.Label(exp_bar2, text="от", bg="#1d2026", fg="#9cdcfe", font=("Segoe UI", small_sz)).pack(side=tk.LEFT, padx=(8, 4))
        thresh_cb = ttk.Combobox(
            exp_bar2,
            textvariable=heavy_thresh_var,
            values=("300", "600", "1000", "1500", "2500", "5000"),
            width=6,
            font=("Consolas", small_sz),
        )
        thresh_cb.pack(side=tk.LEFT)
        tk.Label(
            exp_bar2,
            text="ток. (сортировка: от большего к меньшему)",
            bg="#1d2026", fg="#8b949e", font=("Segoe UI", small_sz),
        ).pack(side=tk.LEFT, padx=(6, 0))

        filter_var = tk.StringVar()
        tk.Button(
            exp_bar, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT,
            font=("Segoe UI", small_sz), padx=6, pady=2,
            command=lambda: filter_var.set(""), cursor="hand2",
        ).pack(side=tk.RIGHT)
        flt_ent = tk.Entry(
            exp_bar, textvariable=filter_var, bg="#333337", fg="#ffffff",
            insertbackground="white", relief=tk.FLAT, font=("Segoe UI", small_sz), width=20,
        )
        flt_ent.pack(side=tk.RIGHT, ipady=2, padx=(4, 2))
        tk.Label(exp_bar, text="🔍", bg="#22242a", fg="#8b949e", font=("Segoe UI", small_sz)).pack(side=tk.RIGHT)

        st = getattr(self, "_ttk_style", None) or ttk.Style(win)
        st.configure(
            "Plan.Treeview",
            background="#1f1f22",
            foreground="#dcdcdc",
            fieldbackground="#1f1f22",
            rowheight=max(24, int(ui_sz * 2.5)),
            borderwidth=0,
            font=("Segoe UI", ui_sz),
        )
        st.map(
            "Plan.Treeview",
            background=[("selected", "#264f78")],
            foreground=[("selected", "#ffffff")],
        )
        st.configure(
            "Plan.Treeview.Heading",
            background="#252526",
            foreground="#9cdcfe",
            relief="flat",
            borderwidth=1,
            font=("Segoe UI", small_sz, "bold"),
            padding=(6, 4),
        )
        st.map(
            "Plan.Treeview.Heading",
            background=[("active", "#2f333d")],
            foreground=[("active", "#ffffff")],
        )

        tree_wrap = tk.Frame(exp_pane, bg="#1f1f22")
        tree_wrap.pack(fill=tk.BOTH, expand=True)
        p_scroll = ttk.Scrollbar(tree_wrap)
        p_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        plan_tree = ttk.Treeview(
            tree_wrap,
            columns=("path", "files", "tokens"),
            yscrollcommand=p_scroll.set,
            show="tree headings",
            style="Plan.Treeview",
        )
        plan_tree.heading("#0", text="Папка / Файл", anchor="w")
        plan_tree.heading("path", text="Папка", anchor="w")
        plan_tree.heading("files", text="Файлов", anchor="e")
        plan_tree.heading("tokens", text="Токенов", anchor="e")
        plan_tree.column("#0", width=390, minwidth=200, stretch=True, anchor="w")
        plan_tree.column("path", width=230, minwidth=120, stretch=True, anchor="w")
        plan_tree.column("files", width=95, minwidth=70, stretch=False, anchor="e")
        plan_tree.column("tokens", width=110, minwidth=80, stretch=False, anchor="e")
        plan_tree.pack(fill=tk.BOTH, expand=True)
        p_scroll.config(command=plan_tree.yview)

        plan_tree.tag_configure("node_dir_heavy", foreground="#ff6b6b", font=("Segoe UI", ui_sz, "bold"))
        plan_tree.tag_configure("node_dir_med", foreground="#ffb86c", font=("Segoe UI", ui_sz, "bold"))
        plan_tree.tag_configure("node_dir_on", foreground="#dcb67a", font=("Segoe UI", ui_sz, "bold"))
        plan_tree.tag_configure("node_file_heavy", foreground="#ff6b6b", font=("Segoe UI", ui_sz, "bold"))
        plan_tree.tag_configure("node_file_med", foreground="#ffb86c", font=("Segoe UI", ui_sz))
        plan_tree.tag_configure("node_cs_on", foreground="#86c691", font=("Segoe UI", ui_sz))
        plan_tree.tag_configure("node_on", foreground="#dcdcdc", font=("Segoe UI", ui_sz))
        plan_tree.tag_configure("node_part", foreground="#ffd166", font=("Segoe UI", ui_sz, "bold"))
        plan_tree.tag_configure("node_off", foreground="#6e7681", font=("Segoe UI", ui_sz))

        expanded_dirs: set[str] = {"dir:"}
        root_sub_keys = [k for k in dir_tree.keys() if k != "__files__"]
        if len(root_sub_keys) == 1 and not dir_tree["__files__"]:
            expanded_dirs.add(f"dir:{root_sub_keys[0]}")

        existing_dir_iids: list[str] = []
        visible_file_iids: list[str] = []
        tok_after_id = [None]
        flt_after_id = [None]

        def save_exclusions():
            if not proj_key:
                return
            if excl_files_cfg or excl_dirs_cfg:
                self._project_plan_excluded[proj_key] = {
                    "files": sorted(excl_files_cfg),
                    "dirs": sorted(excl_dirs_cfg),
                }
            else:
                self._project_plan_excluded.pop(proj_key, None)
            self._save_config()

        def get_heavy_threshold() -> int:
            raw = re.sub(r'\D', '', heavy_thresh_var.get() or "")
            return max(1, int(raw)) if raw else 600

        def update_total_tokens():
            if not win.winfo_exists():
                return
            task_str = task_txt.get("1.0", "end-1c").strip()
            task_tok = self._estimate_tokens(task_str)
            sel_cnt = len(checked_files)
            map_tok = sum(file_tokens[f] for f in checked_files)
            sep_tok = max(0, sel_cnt - 1)
            total_tok = base_tokens + task_tok + map_tok + sep_tok

            if total_tok <= 80_000:
                col = "#7ee787"
            elif total_tok <= 200_000:
                col = "#ffd166"
            else:
                col = "#ff7b72"

            total_tok_lbl.config(
                text=f"📊 Примерно сожрёт: ~{self._format_tok(total_tok)} ток.",
                fg=col,
            )
            tok_detail_lbl.config(
                text=f"Файлов: {sel_cnt} / {len(file_list)}  |  Карта: ~{self._format_tok(map_tok)} + Промпт: ~{self._format_tok(base_tokens + task_tok)}"
            )
            if only_heavy_var.get():
                vis_rps = [iid[5:] for iid in visible_file_iids if iid.startswith("file:")]
                vis_sel_cnt = sum(1 for rp in vis_rps if rp in checked_files)
                vis_sel_tok = sum(file_tokens[rp] for rp in vis_rps if rp in checked_files)
                exp_hint_lbl.config(
                    text=f"Больших: {vis_sel_cnt}/{len(vis_rps)} ф. (~{self._format_tok(vis_sel_tok)} ток.) | Всего в карте: ~{self._format_tok(map_tok)} ток.",
                    fg="#ffd166",
                )
            else:
                exp_hint_lbl.config(
                    text=f"Всего в карте: ~{self._format_tok(map_tok)} ток. | клик / Пробел — галочка",
                    fg="#8b949e",
                )

        def schedule_token_update(*_):
            if tok_after_id[0] is not None:
                try:
                    win.after_cancel(tok_after_id[0])
                except Exception:
                    pass
            tok_after_id[0] = win.after(120, update_total_tokens)

        def dir_display_info(dp: str) -> tuple[str, object, tuple[str, str, str], str]:
            desc = dir_files.get(dp, [])
            tot_cnt = len(desc)
            sel_cnt = sum(1 for f in desc if f in checked_files)
            sel_tok = sum(file_tokens[f] for f in desc if f in checked_files)
            base_lbl = f"🌐 {proj_name}" if dp == "" else f"📁 {dp.rsplit('/', 1)[-1]}"
            tok_col = self._format_tok(sel_tok)
            if tot_cnt > 0 and sel_cnt == tot_cnt:
                if sel_tok >= 35_000:
                    tag = "node_dir_heavy"
                elif sel_tok >= 8_000:
                    tag = "node_dir_med"
                else:
                    tag = "node_dir_on"
                return base_lbl, cb_imgs["checked"], ("", f"{tot_cnt}", tok_col), tag
            if sel_cnt == 0:
                return base_lbl, cb_imgs["unchecked"], ("", f"0 / {tot_cnt}", "0"), "node_off"
            if sel_tok >= 35_000:
                tag = "node_dir_heavy"
            elif sel_tok >= 8_000:
                tag = "node_dir_med"
            else:
                tag = "node_part"
            return base_lbl, cb_imgs["partial"], ("", f"{sel_cnt} / {tot_cnt}", tok_col), tag

        def file_display_info(rp: str) -> tuple[str, object, tuple[str, str, str], str]:
            fname = rp.rsplit("/", 1)[-1]
            ext = os.path.splitext(fname)[1].lower()
            pref = "C#" if ext == ".cs" else ("PY" if ext == ".py" else ("<>" if ext in (".cshtml", ".html", ".razor") else "📄"))
            ftok = file_tokens.get(rp, 0)
            rel_dir = rp.rsplit("/", 1)[0] if "/" in rp else "(корень)"
            txt = f"{pref}  {fname}"
            if rp in checked_files:
                if ftok >= 1_500:
                    tag = "node_file_heavy"
                elif ftok >= 600:
                    tag = "node_file_med"
                else:
                    tag = "node_cs_on" if ext == ".cs" else "node_on"
                return txt, cb_imgs["checked"], (rel_dir, "", self._format_tok(ftok)), tag
            return txt, cb_imgs["unchecked"], (rel_dir, "", "0"), "node_off"

        def update_dir_node(dp: str):
            iid = f"dir:{dp}"
            if plan_tree.exists(iid):
                txt, img, vals, tag = dir_display_info(dp)
                plan_tree.item(iid, text=txt, image=img, values=vals, tags=(tag,))

        def update_file_node(rp: str):
            iid = f"file:{rp}"
            if plan_tree.exists(iid):
                txt, img, vals, tag = file_display_info(rp)
                plan_tree.item(iid, text=txt, image=img, values=vals, tags=(tag,))

        def set_file_checked(rp: str, state: bool):
            if state:
                checked_files.add(rp)
                excl_files_cfg.discard(rp)
                parts = rp.split("/")
                ancestors = [""] + ["/".join(parts[:i]) for i in range(1, len(parts))]
                for anc in ancestors:
                    if anc in excl_dirs_cfg:
                        excl_dirs_cfg.discard(anc)
                        for f in dir_files.get(anc, []):
                            if f != rp and f not in checked_files:
                                excl_files_cfg.add(f)
            else:
                checked_files.discard(rp)
                excl_files_cfg.add(rp)

        def set_dir_checked(dp: str, state: bool):
            desc = dir_files.get(dp, [])
            pref = (dp + "/") if dp else ""
            for ed in list(excl_dirs_cfg):
                if ed == dp or dp == "" or ed.startswith(pref):
                    excl_dirs_cfg.discard(ed)
            if state:
                for f in desc:
                    checked_files.add(f)
                    excl_files_cfg.discard(f)
                if dp:
                    parts = dp.split("/")
                    ancestors = [""] + ["/".join(parts[:i]) for i in range(1, len(parts))]
                    for anc in ancestors:
                        if anc in excl_dirs_cfg:
                            excl_dirs_cfg.discard(anc)
                            for f in dir_files.get(anc, []):
                                if f not in checked_files:
                                    excl_files_cfg.add(f)
            else:
                for f in desc:
                    checked_files.discard(f)
                    excl_files_cfg.discard(f)
                excl_dirs_cfg.add(dp)

        def update_ancestors(path_str: str):
            parts = path_str.split("/")
            for i in range(len(parts) - 1, 0, -1):
                update_dir_node("/".join(parts[:i]))
            update_dir_node("")

        def refresh_dir_and_desc_nodes(dp: str):
            update_dir_node(dp)
            for sub in dir_subfolders.get(dp, ()):
                refresh_dir_and_desc_nodes(sub)

        def toggle_iid(iid: str):
            if iid.startswith("file:"):
                rp = iid[5:]
                set_file_checked(rp, rp not in checked_files)
                update_file_node(rp)
                update_ancestors(rp)
            elif iid.startswith("dir:"):
                dp = iid[4:]
                desc = dir_files.get(dp, [])
                target_state = not (bool(desc) and all(f in checked_files for f in desc))
                set_dir_checked(dp, target_state)
                refresh_dir_and_desc_nodes(dp)
                for f in desc:
                    update_file_node(f)
                if dp:
                    update_ancestors(dp)
            save_exclusions()
            update_total_tokens()

        def populate_plan_tree():
            q = filter_var.get().strip().casefold()
            only_heavy = only_heavy_var.get()

            if not q and any(plan_tree.exists(iid) for iid in existing_dir_iids):
                for iid in existing_dir_iids:
                    if plan_tree.exists(iid):
                        if plan_tree.item(iid, "open"):
                            expanded_dirs.add(iid)
                        else:
                            expanded_dirs.discard(iid)

            plan_tree.delete(*plan_tree.get_children())
            existing_dir_iids.clear()
            visible_file_iids.clear()
            if not file_list:
                update_total_tokens()
                return

            if only_heavy:
                plan_tree.configure(displaycolumns=("path", "tokens"))
                plan_tree.heading("#0", text="Файл", anchor="w")
                btn_exp.config(state=tk.DISABLED)
                btn_col.config(state=tk.DISABLED)
                btn_chk_all.config(text="☑ Отм. показанные")
                btn_unchk_all.config(text="⬜ Снять показанные")

                min_tok = get_heavy_threshold()
                heavy_files = [
                    rp for rp in file_list
                    if file_tokens[rp] >= min_tok and (not q or q in rp.casefold())
                ]
                heavy_files.sort(key=lambda rp: (-file_tokens[rp], rp.casefold()))

                for rp in heavy_files:
                    f_iid = f"file:{rp}"
                    txt, img, vals, tag = file_display_info(rp)
                    plan_tree.insert("", tk.END, iid=f_iid, text=txt, image=img, values=vals, tags=(tag,))
                    visible_file_iids.append(f_iid)

                if not heavy_files:
                    msg = (
                        f"ℹ️ Нет файлов >= {self._format_tok(min_tok)} ток. по фильтру «{q}»"
                        if q else
                        f"ℹ️ Нет файлов >= {self._format_tok(min_tok)} ток. — уменьшите порог или снимите галочку"
                    )
                    plan_tree.insert("", tk.END, iid="info:empty", text=msg, values=("", "", ""), tags=("node_off",))

                update_total_tokens()
                return

            plan_tree.configure(displaycolumns=("files", "tokens"))
            plan_tree.heading("#0", text="Папка / Файл", anchor="w")
            btn_exp.config(state=tk.NORMAL)
            btn_col.config(state=tk.NORMAL)
            if q:
                btn_chk_all.config(text="☑ Отм. найденные")
                btn_unchk_all.config(text="⬜ Снять найденные")
            else:
                btn_chk_all.config(text="☑ Выбрать все")
                btn_unchk_all.config(text="⬜ Снять все")

            allowed_files = {rp for rp in file_list if q in rp.casefold()} if q else None

            def has_visible_desc(dp: str) -> bool:
                if allowed_files is None:
                    return True
                return any(f in allowed_files for f in dir_files.get(dp, ()))

            def insert_branch(parent_iid: str, node_dict: dict, dp: str):
                subfolders = sorted(
                    [k for k in node_dict.keys() if k != "__files__"],
                    key=lambda fname: (-dir_total_tokens.get(f"{dp}/{fname}" if dp else fname, 0), fname.casefold()),
                )
                for fname in subfolders:
                    sub_dp = f"{dp}/{fname}" if dp else fname
                    if not has_visible_desc(sub_dp):
                        continue
                    sub_iid = f"dir:{sub_dp}"
                    txt, img, vals, tag = dir_display_info(sub_dp)
                    is_open = True if q else (sub_iid in expanded_dirs)
                    plan_tree.insert(parent_iid, tk.END, iid=sub_iid, text=txt, image=img, values=vals, open=is_open, tags=(tag,))
                    existing_dir_iids.append(sub_iid)
                    insert_branch(sub_iid, node_dict[fname], sub_dp)

                sorted_files = sorted(
                    node_dict["__files__"],
                    key=lambda item: (-file_tokens.get(item[1], 0), item[0].casefold()),
                )
                for _, rp in sorted_files:
                    if allowed_files is not None and rp not in allowed_files:
                        continue
                    f_iid = f"file:{rp}"
                    txt, img, vals, tag = file_display_info(rp)
                    plan_tree.insert(parent_iid, tk.END, iid=f_iid, text=txt, image=img, values=vals, tags=(tag,))
                    visible_file_iids.append(f_iid)

            r_txt, r_img, r_vals, r_tag = dir_display_info("")
            plan_tree.insert("", tk.END, iid="dir:", text=r_txt, image=r_img, values=r_vals, open=True, tags=(r_tag,))
            existing_dir_iids.append("dir:")
            insert_branch("dir:", dir_tree, "")
            update_total_tokens()

        def schedule_filter_refresh(*_):
            if flt_after_id[0] is not None:
                try:
                    win.after_cancel(flt_after_id[0])
                except Exception:
                    pass
            flt_after_id[0] = win.after(140, lambda: win.winfo_exists() and populate_plan_tree())

        filter_var.trace_add("write", schedule_filter_refresh)
        only_heavy_cb.config(command=populate_plan_tree)
        thresh_cb.bind("<<ComboboxSelected>>", lambda e: (self._save_config(), populate_plan_tree()))
        thresh_cb.bind("<Return>", lambda e: (self._save_config(), populate_plan_tree()))
        thresh_cb.bind("<KeyRelease>", schedule_filter_refresh)

        def check_or_uncheck_all(state: bool):
            q = filter_var.get().strip().casefold()
            if not only_heavy_var.get() and not q:
                set_dir_checked("", state)
                refresh_dir_and_desc_nodes("")
                for f in file_list:
                    update_file_node(f)
            else:
                for f_iid in visible_file_iids:
                    rp = f_iid[5:]
                    set_file_checked(rp, state)
                    update_file_node(rp)
                for iid in existing_dir_iids:
                    if iid.startswith("dir:"):
                        update_dir_node(iid[4:])
            save_exclusions()
            update_total_tokens()

        def expand_or_collapse_all(open_state: bool):
            for iid in existing_dir_iids:
                if plan_tree.exists(iid):
                    target = True if iid == "dir:" else open_state
                    plan_tree.item(iid, open=target)
                    if target:
                        expanded_dirs.add(iid)
                    else:
                        expanded_dirs.discard(iid)

        def on_tree_click(event):
            if plan_tree.identify_region(event.x, event.y) in ("heading", "separator"):
                return
            iid = plan_tree.identify_row(event.y)
            if not iid or iid.startswith("info:"):
                return
            elem = plan_tree.identify_element(event.x, event.y)
            if elem and "indicator" in elem.lower():
                return
            plan_tree.selection_set(iid)
            toggle_iid(iid)

        def on_tree_space(event):
            sel = plan_tree.selection()
            if sel:
                for iid in sel:
                    if not iid.startswith("info:"):
                        toggle_iid(iid)
            return "break"

        btn_chk_all.config(command=lambda: check_or_uncheck_all(True))
        btn_unchk_all.config(command=lambda: check_or_uncheck_all(False))
        btn_exp.config(command=lambda: expand_or_collapse_all(True))
        btn_col.config(command=lambda: expand_or_collapse_all(False))
        plan_tree.bind("<Button-1>", on_tree_click)
        plan_tree.bind("<space>", on_tree_space)
        task_txt.bind("<KeyRelease>", schedule_token_update)

        def build_prompt() -> str:
            t = task_txt.get("1.0", tk.END).strip()
            selected_files = [rp for rp in file_list if rp in checked_files]
            skeletons = [file_skeletons[rp] for rp in selected_files]
            map_body = "\n\n".join(skeletons) if skeletons else "(файлы карты проекта не выбраны)"
            return PLAN_HEADER + map_body + PLAN_FOOTER + t

        def close_cleanly(save: bool = True):
            for aid in (tok_after_id[0], flt_after_id[0]):
                if aid is not None:
                    try:
                        win.after_cancel(aid)
                    except Exception:
                        pass
            if save:
                save_exclusions()
            win.destroy()

        def send_to_ai():
            if not task_txt.get("1.0", tk.END).strip():
                messagebox.showwarning("Пусто", "Введите текст задания!", parent=win)
                return
            if file_list and not checked_files:
                if not messagebox.askyesno("Нет выбранных файлов", "Все файлы сняты с галочек (карта проекта будет пустой).\nПродолжить отправку?", parent=win):
                    return
            pr = build_prompt()
            tok_est = self._estimate_tokens(pr)
            sel_cnt = len(checked_files)
            self.set_clipboard(pr)
            close_cleanly(save=True)
            saved_chat_url = self._get_active_project_chat_url()
            allow_auto_switch = bool(saved_chat_url and not getattr(self, "_browser_new_chat_pending", False))
            if (time.time() - self._browser_last_ping) < 6.0:
                self._autopilot_enqueue_prompt(
                    pr,
                    expect_reply=False,
                    target_url=(saved_chat_url if allow_auto_switch else ""),
                )
                self.log_write(
                    f"\n📝 [АВТО-ШАГИ] Запрос плана отправлен в AI Studio ({sel_cnt}/{len(file_list)} ф., ~{self._format_tok(tok_est)} ток.).\n",
                    "log_info",
                )
                cur_u = str(getattr(self, "_browser_current_url", "") or "").strip()
                if allow_auto_switch and not self._is_chat_url_match(cur_u, saved_chat_url):
                    self.status_var.set(f"🔀 Переключаю на чат проекта и отправляю план (~{self._format_tok(tok_est)} ток.)...")
                else:
                    self.status_var.set(f"📝 Промпт плана (~{self._format_tok(tok_est)} ток.) отправлен в AI Studio — жду PLAN_STEPS!")
            else:
                if allow_auto_switch:
                    self.switch_to_project_chat(saved_chat_url, reason="для отправки плана", open_fallback=True)
                self.log_write(
                    f"\n📋 [АВТО-ШАГИ] Промпт плана скопирован в буфер ({sel_cnt}/{len(file_list)} ф., ~{self._format_tok(tok_est)} ток.).\n",
                    "log_info",
                )
                self.status_var.set(f"📋 Промпт плана (~{self._format_tok(tok_est)} ток.) скопирован в буфер (Ctrl+V)!")

        def copy_only():
            if file_list and not checked_files:
                if not messagebox.askyesno("Нет выбранных файлов", "Все файлы сняты с галочек (карта проекта будет пустой).\nПродолжить копирование?", parent=win):
                    return
            pr = build_prompt()
            tok_est = self._estimate_tokens(pr)
            sel_cnt = len(checked_files)
            self.set_clipboard(pr)
            close_cleanly(save=True)
            self.status_var.set(
                f"📋 Промпт плана ({sel_cnt}/{len(file_list)} ф., ~{self._format_tok(tok_est)} ток.) скопирован в буфер (Ctrl+V)!"
            )

        win.protocol("WM_DELETE_WINDOW", lambda: close_cleanly(save=True))

        bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", ui_sz, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}
        tk.Button(btn_row, text="🚀 Отправить в AI Studio", bg="#1f6f54", fg="white", activebackground="#29916e", command=send_to_ai, **bs_d).pack(side=tk.LEFT)
        tk.Button(btn_row, text="📋 Только скопировать", bg="#0e639c", fg="white", activebackground="#1479bd", command=copy_only, **bs_d).pack(side=tk.LEFT, padx=8)
        tk.Button(btn_row, text="Отмена", bg="#333337", fg="#cccccc", command=lambda: close_cleanly(save=True), **bs_d).pack(side=tk.RIGHT)

        populate_plan_tree()
        saved_plan_chat = self._get_active_project_chat_url()
        if (
            saved_plan_chat
            and not getattr(self, "_browser_new_chat_pending", False)
            and (time.time() - getattr(self, "_browser_last_ping", 0.0)) < 6.0
        ):
            self.switch_to_project_chat(saved_plan_chat, reason="при открытии плана", open_fallback=False)

    def _render_autopilot_board_in_editor(
        self,
        focus_idx: int | None = None,
        scroll_prev_green: bool = True,
        preserve_scroll: bool = False,
    ):
        """Отображает ВСЕ авто-шаги и их актуальные статусы в центральном окне с автопрокруткой (1 зелёный + текущий жёлтый)."""
        steps = self._get_active_steps()
        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")

        prev_y = None
        if preserve_scroll:
            try:
                prev_y = self.editor.yview()[0]
            except Exception:
                prev_y = None

        done_cnt = sum(1 for s in steps if s.get("status") == "done")
        pend_cnt = sum(1 for s in steps if s.get("status", "pending") == "pending")
        err_cnt = sum(1 for s in steps if s.get("status") == "error")
        run_idx = next((i for i, s in enumerate(steps) if s.get("status") == "running"), None)
        err_idx = next((i for i, s in enumerate(steps) if s.get("status") == "error"), None)
        steps_t_str = self._format_duration(self._get_steps_total_sec(steps))
        proj_t_str = self._format_duration(self._get_project_total_sec(self.active_project))

        if focus_idx is None:
            if run_idx is not None:
                focus_idx = run_idx
            elif err_idx is not None:
                focus_idx = err_idx
            elif steps:
                focus_idx = len(steps) - 1
            else:
                focus_idx = 0

        if run_idx is not None:
            state_lbl = f"🟡 Выполняется шаг {self._get_step_num(run_idx, steps[run_idx])}"
        elif err_idx is not None:
            state_lbl = f"🔴 Остановлен на шаге {self._get_step_num(err_idx, steps[err_idx])}"
        elif steps and done_cnt == len(steps):
            state_lbl = "🟢 Все шаги выполнены!"
        else:
            state_lbl = "⏸ Ожидание запуска"

        self.view_mode_lbl.config(
            text=f"🤖 Авто-шаги (🟢{done_cnt} | ⬜{pend_cnt}/{len(steps)}) • ⏱ {steps_t_str} — {state_lbl}"
        )

        self.editor.config(wrap=tk.WORD)
        self.editor.delete("1.0", tk.END)
        err_part = f" | 🔴 ошибок: {err_cnt}" if err_cnt else ""
        self.editor.insert(
            tk.END,
            f"=== 🤖 АВТО-ШАГИ (🟢 выполнено: {done_cnt} | ⬜ ожидает: {pend_cnt}{err_part} из {len(steps)}) • ⏱ Шаги: {steps_t_str} | Проект: {proj_t_str} — {state_lbl} ===\n\n",
            "header",
        )

        if not steps:
            self.editor.insert(tk.END, "Список шагов пуст. Нажмите «📝 План» или «📥 Буфер» слева.\n", "step_ed_meta")
            return

        status_meta = {
            "done": ("🟢 ВЫПОЛНЕН", "step_ed_done_hdr", "step_ed_done_body"),
            "running": ("🟡 В ПРОЦЕССЕ", "step_ed_run_hdr", "step_ed_run_body"),
            "error": ("🔴 ОШИБКА", "step_ed_err_hdr", "step_ed_err_body"),
            "pending": ("⬜ ОЖИДАЕТ", "step_ed_pend_hdr", "step_ed_pend_body"),
        }

        step_start_lines: dict[int, int] = {}
        for i, st in enumerate(steps):
            st_code = st.get("status", "pending")
            badge_txt, hdr_tag, body_tag = status_meta.get(st_code, status_meta["pending"])
            num_s = self._get_step_num(i, st)
            depth = self._step_depth(num_s)
            ind = "   " * depth
            clean_title = self._strip_step_num_prefix(st.get("title", ""))
            el_s = self._get_step_elapsed_sec(st)
            t_badge = f"   •   ⏱ {self._format_duration(el_s)}" if (el_s > 0 or st_code in ("running", "done", "error")) else ""
            step_start_lines[i] = int(self.editor.index("end-1c").split(".")[0])

            sub_mark = "↳ " if depth > 0 else ""
            self.editor.insert(tk.END, f"{ind}  {sub_mark}ШАГ {num_s}  ({i + 1} из {len(steps)})   —   {badge_txt}{t_badge}  \n", hdr_tag)

            self.editor.insert(tk.END, f"{ind}  📝 Описание: ", "step_ed_lbl_task")
            self.editor.insert(tk.END, f"{clean_title}\n", body_tag)

            if st_code == "running" and self._autopilot_phase_note:
                self.editor.insert(tk.END, f"{ind}  ⚡ Сейчас: {self._autopilot_phase_note}\n", "step_ed_phase")

            m_list = st.get("methods") or []
            f_list = st.get("files") or []
            if m_list:
                self.editor.insert(tk.END, f"{ind}  🔧 Методы / классы: ", "step_ed_lbl_meth")
                for m_idx, raw_m in enumerate(m_list):
                    if m_idx > 0:
                        self.editor.insert(tk.END, ", ", "step_ed_sep")
                    item_s = str(raw_m).strip()
                    if "::" in item_s:
                        f_part, sym_part = item_s.split("::", 1)
                        self.editor.insert(tk.END, f_part, "step_ed_file_val")
                        self.editor.insert(tk.END, "::", "step_ed_sep")
                    else:
                        sym_part = item_s
                    if "." in sym_part:
                        cls_part, meth_part = sym_part.rsplit(".", 1)
                        self.editor.insert(tk.END, cls_part, "step_ed_cls_val")
                        self.editor.insert(tk.END, ".", "step_ed_sep")
                        self.editor.insert(tk.END, meth_part, "step_ed_meth_val")
                    else:
                        self.editor.insert(tk.END, sym_part, "step_ed_meth_val")
                self.editor.insert(tk.END, "\n")

            if f_list:
                self.editor.insert(tk.END, f"{ind}  📄 Файлы: ", "step_ed_lbl_file")
                for f_idx, raw_f in enumerate(f_list):
                    if f_idx > 0:
                        self.editor.insert(tk.END, ", ", "step_ed_sep")
                    self.editor.insert(tk.END, str(raw_f).strip(), "step_ed_file_val")
                self.editor.insert(tk.END, "\n")

            if not m_list and not f_list:
                self.editor.insert(tk.END, f"{ind}  🗺️ Контекст: ", "step_ed_lbl_file")
                self.editor.insert(tk.END, "карта проекта\n", "step_ed_meta")

            if st.get("error"):
                self.editor.insert(tk.END, f"{ind}  ❌ Ошибка: ", "step_ed_lbl_err")
                self.editor.insert(tk.END, f"{st['error']}\n", "step_ed_err_body")

            self.editor.insert(tk.END, f"{ind}  " + "─" * max(20, 56 - depth * 3) + "\n\n", "step_ed_div")

        # Небольшой отступ снизу, чтобы даже на последних шагах автопрокрутка ставила сверху 1 зелёный + жёлтый
        if len(steps) > 1:
            self.editor.insert(tk.END, "\n" * 18)

        self._board_step_hdr_lines = dict(step_start_lines)
        self._board_rendered_steps_count = len(steps)

        self.editor.update_idletasks()
        if preserve_scroll and prev_y is not None:
            self.editor.yview_moveto(prev_y)
            return
        if 0 <= focus_idx < len(steps):
            anchor_idx = focus_idx
            if scroll_prev_green and focus_idx > 0:
                prev_green = next((j for j in range(focus_idx - 1, -1, -1) if steps[j].get("status") == "done"), None)
                if prev_green is not None:
                    anchor_idx = prev_green
            if anchor_idx == 0:
                self.editor.yview_moveto(0.0)
            else:
                self.editor.yview(f"{step_start_lines.get(anchor_idx, 1)}.0")

    def _on_step_select(self, event=None):
        idx = self._get_selected_step_index()
        steps = self._get_active_steps()
        if idx is None or idx >= len(steps):
            return
        st_code = steps[idx].get("status", "pending")
        self._render_autopilot_board_in_editor(
            focus_idx=idx,
            scroll_prev_green=(st_code in ("running", "error")),
        )

    def _on_step_double_click(self, event=None):
        idx = self._get_selected_step_index()
        if idx is not None:
            self._edit_step_dialog(idx)

    def _on_step_right_click(self, event):
        iid = self.steps_tree.identify_row(event.y)
        if iid:
            self.steps_tree.selection_set(iid)
            self.steps_menu.post(event.x_root, event.y_root)

    def _add_step_dialog(self):
        self._edit_step_dialog(None)

    def _edit_step_dialog(self, idx: int | None):
        steps = self._get_active_steps()
        cur = steps[idx] if (idx is not None and 0 <= idx < len(steps)) else None

        win = tk.Toplevel(self)
        win.title("✏️ Редактировать шаг" if cur else "➕ Новый авто-шаг")
        win.geometry("560x365")
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        body = tk.Frame(win, bg="#1e1e1e", padx=12, pady=10)
        body.pack(fill=tk.BOTH, expand=True)

        tk.Label(body, text="Номер / позиция (напр. 1.1, 1.2, 1.1.3 — пусто = в конец):", bg="#1e1e1e", fg="#dcdcaa", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
        old_num = self._get_step_num(idx, cur) if (cur is not None and idx is not None) else ""
        num_var = tk.StringVar(value=old_num)
        tk.Entry(body, textvariable=num_var, bg="#2d2d30", fg="#ffd166", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10, "bold")).pack(fill=tk.X, ipady=4, pady=(2, 8))

        tk.Label(body, text="Описание задачи шага:", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        title_ent = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
        title_ent.pack(fill=tk.X, pady=(3, 8))
        if cur:
            title_ent.insert("1.0", self._strip_step_num_prefix(cur.get("title", "")))

        tk.Label(body, text="Методы / классы через запятую (напр. main.py::AIBridgeApp._build_ui):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
        meth_var = tk.StringVar(value=", ".join(cur.get("methods", [])) if cur else "")
        tk.Entry(body, textvariable=meth_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).pack(fill=tk.X, ipady=4, pady=(2, 8))

        tk.Label(body, text="Файлы целиком через запятую (опционально, напр. Program.cs):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
        file_var = tk.StringVar(value=", ".join(cur.get("files", [])) if cur else "")
        tk.Entry(body, textvariable=file_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).pack(fill=tk.X, ipady=4, pady=(2, 10))

        def save_step():
            t = self._strip_step_num_prefix(title_ent.get("1.0", tk.END).strip())
            if not t:
                messagebox.showwarning("Пусто", "Введите описание шага!", parent=win)
                return
            raw_num = num_var.get().strip()
            if raw_num and not re.match(r'^\d+(?:\.\d+)*$', raw_num):
                messagebox.showwarning("Неверный номер", "Укажите номер в формате 1, 1.1, 1.2 или 1.1.3 (либо оставьте поле пустым).", parent=win)
                return
            m_list = [x.strip() for x in re.split(r'[,;]+', meth_var.get()) if x.strip()]
            f_list = [x.strip() for x in re.split(r'[,;]+', file_var.get()) if x.strip()]
            updated_steps = steps
            if cur is not None and idx is not None:
                cur["title"] = t
                cur["methods"] = m_list
                cur["files"] = f_list
                if raw_num and raw_num != old_num:
                    others = [s for i_o, s in enumerate(steps) if i_o != idx]
                    updated_steps = self._insert_step_into_hierarchy(others, cur, raw_num)
                elif not cur.get("num"):
                    cur["num"] = old_num
            else:
                new_st = {
                    "id": f"st_{len(steps) + 1}_{int(time.time() * 1000)}",
                    "num": raw_num,
                    "title": t,
                    "methods": m_list,
                    "files": f_list,
                    "status": "pending",
                    "error": "",
                }
                updated_steps = self._insert_step_into_hierarchy(steps, new_st, raw_num)
            self._set_active_steps(updated_steps)
            win.destroy()

        row = tk.Frame(body, bg="#1e1e1e")
        row.pack(fill=tk.X)
        bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 5, "cursor": "hand2"}
        tk.Button(row, text="💾 Сохранить", bg="#1f6f54", fg="white", command=save_step, **bs_d).pack(side=tk.LEFT)
        tk.Button(row, text="Отмена", bg="#333337", fg="#cccccc", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
        title_ent.focus_set()

    def _set_step_status(self, new_status: str):
        idx = self._get_selected_step_index()
        steps = self._get_active_steps()
        if idx is None or idx >= len(steps):
            return
        steps[idx]["status"] = new_status
        if new_status != "error":
            steps[idx]["error"] = ""
        if new_status == "pending":
            steps[idx]["elapsed_sec"] = 0.0
        self._set_active_steps(steps)
        self._on_step_select()

    def _move_step(self, delta: int):
        idx = self._get_selected_step_index()
        steps = self._get_active_steps()
        if idx is None or self._autopilot_running:
            return
        ni = idx + delta
        if 0 <= ni < len(steps):
            moved_id = steps[idx].get("id")
            steps[idx], steps[ni] = steps[ni], steps[idx]
            steps = self._renumber_steps_after_move(steps)
            self._set_active_steps(steps)
            children = self.steps_tree.get_children()
            sel_i = next((i_s for i_s, s_it in enumerate(steps) if s_it.get("id") == moved_id), ni)
            if 0 <= sel_i < len(children):
                self.steps_tree.selection_set(children[sel_i])

    def _delete_step(self):
        idx = self._get_selected_step_index()
        steps = self._get_active_steps()
        if idx is None or idx >= len(steps):
            return
        if self._autopilot_running and self._autopilot_step_idx == idx:
            self.stop_autopilot(silent=True)
        steps.pop(idx)
        self._set_active_steps(steps)

    def _clear_all_steps(self):
        steps = self._get_active_steps()
        if not steps:
            return
        if messagebox.askyesno("Очистить шаги", f"Удалить все авто-шаги ({len(steps)} шт.) для текущего проекта?"):
            self.stop_autopilot(silent=True)
            self._set_active_steps([])

    # ================= АККУМУЛЯТОР ПУШЕЙ (ОЧЕРЕДЬ КОММИТОВ В ОДИН PUSH) =================
    def _get_active_pending_pushes(self) -> list[dict]:
        key = self._norm_proj_key(self.active_project)
        if not key:
            return []
        return self._project_pending_pushes.setdefault(key, [])

    def _set_active_pending_pushes(self, items: list[dict]):
        key = self._norm_proj_key(self.active_project)
        if not key:
            return
        self._project_pending_pushes[key] = items
        self._refresh_pending_pushes_tree()
        self._save_config()

    def _add_pending_push_item(self, title: str, desc: str = "", files: list[str] | None = None):
        key = self._norm_proj_key(self.active_project)
        if not key:
            return
        clean_title = (title or "").strip() or f"Update ({datetime.now().strftime('%H:%M')})"
        clean_desc = (desc or "").strip()
        clean_files = sorted({str(f).strip() for f in (files or []) if str(f).strip()})
        items = self._project_pending_pushes.setdefault(key, [])
        items.append({
            "id": f"pq_{int(time.time() * 1000)}_{len(items) + 1}",
            "time": datetime.now().strftime("%H:%M"),
            "title": clean_title,
            "desc": clean_desc,
            "files": clean_files,
        })
        self._refresh_pending_pushes_tree()
        self._save_config()
        self.log_write(f"📦 [АККУМУЛЯТОР ПУШЕЙ] Добавлено в очередь ({len(items)} шт.): {clean_title}\n", "log_info")

    def _build_accumulated_commit_message(self, items: list[dict]) -> tuple[str, str]:
        if not items:
            return f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})", ""
        if len(items) == 1:
            return (items[0].get("title") or "").strip(), (items[0].get("desc") or "").strip()

        titles = [(it.get("title") or "").strip() for it in items if (it.get("title") or "").strip()]
        raw_hdr = f"Пакет ({len(items)}): " + "; ".join(titles)
        if len(raw_hdr) > 72:
            raw_hdr = raw_hdr[:69].rstrip(" ;,.-") + "..."

        desc_lines = [f"Объединённые изменения ({len(items)} шт.):"]
        for i, it in enumerate(items, 1):
            t_p = (it.get("title") or "").strip()
            d_p = (it.get("desc") or "").strip()
            tm = (it.get("time") or "").strip()
            tm_s = f"[{tm}] " if tm else ""
            if d_p and d_p.casefold() != t_p.casefold():
                desc_lines.append(f"{i}. {tm_s}{t_p} — {d_p}")
            else:
                desc_lines.append(f"{i}. {tm_s}{t_p}")

        all_files = sorted({f for it in items for f in (it.get("files") or [])})
        if all_files:
            desc_lines.append("")
            desc_lines.append(f"Изменённые файлы: {', '.join(all_files)}")
        return raw_hdr, "\n".join(desc_lines)

    def _refresh_pending_pushes_tree(self):
        items = self._get_active_pending_pushes()
        cnt = len(items)
        if hasattr(self, "code_push_counter_lbl"):
            self.code_push_counter_lbl.config(
                text=f"📦 Накоплено пушей: {cnt}",
                fg="#ffd166" if cnt > 0 else "#7ee787",
            )
        if not hasattr(self, "push_queue_tree"):
            return
        self.push_queue_tree.delete(*self.push_queue_tree.get_children())
        self.push_queue_title_lbl.config(
            text=f"📦 ПУШИ В ОЧЕРЕДИ ({cnt})",
            fg="#ffd166" if cnt > 0 else "#7ee787",
        )
        if hasattr(self, "push_batch_btn"):
            if getattr(self, "_push_batch_busy", False):
                self.push_batch_btn.config(
                    text="⏳ Отправляю...",
                    bg="#8c6d1f",
                    state=tk.DISABLED,
                )
            else:
                btn_txt = f"🚀 Закоммитить и запушить ({cnt})" if cnt > 0 else "🚀 Закоммитить и запушить"
                self.push_batch_btn.config(
                    text=btn_txt,
                    bg="#238636" if cnt > 0 else "#1f6f54",
                    state=tk.NORMAL,
                )
        for idx, it in enumerate(items):
            tm = it.get("time", "")
            tm_s = f"[{tm}] " if tm else ""
            title = it.get("title", "")
            p_iid = self.push_queue_tree.insert(
                "", tk.END, text=f"📝 {idx + 1}. {tm_s}{title}",
                values=(idx,), open=True, tags=("pq_item",),
            )
            desc = (it.get("desc") or "").strip()
            files = it.get("files") or []
            sub_parts = []
            if desc:
                sub_parts.append(desc)
            if files:
                sub_parts.append(f"({', '.join(files[:4])}{'…' if len(files) > 4 else ''})")
            if sub_parts:
                self.push_queue_tree.insert(
                    p_iid, tk.END, text="↳ " + " ".join(sub_parts),
                    values=(idx,), tags=("pq_desc",),
                )

    def _get_selected_pending_push_index(self) -> int | None:
        if not hasattr(self, "push_queue_tree"):
            return None
        sel = self.push_queue_tree.selection()
        if not sel:
            return None
        vals = self.push_queue_tree.item(sel[0], "values")
        if not vals:
            return None
        try:
            return int(vals[0])
        except Exception:
            return None

    def _show_pending_pushes_preview_in_editor(self, focus_idx: int | None = None):
        if self.active_view_mode != "code":
            self.show_code_view()
        items = self._get_active_pending_pushes()
        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(text=f"📦 Аккумулятор пушей ({len(items)} шт.) — единый коммит")
        self.editor.config(wrap=tk.WORD)
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, f"=== 📦 АККУМУЛЯТОР ПУШЕЙ ({len(items)} записей) ===\n\n", "header")
        if not items:
            self.editor.insert(tk.END, "Очередь пуста. Все применённые правки ИИ автоматически попадают сюда и отправляются одним коммитом.\n", "step_ed_meta")
            return
        comb_title, comb_desc = self._build_accumulated_commit_message(items)
        self.editor.insert(tk.END, "Итоговый заголовок коммита:\n", "header")
        self.editor.insert(tk.END, f"  {comb_title}\n\n", "diff_add")
        if comb_desc:
            self.editor.insert(tk.END, "Итоговое описание коммита:\n", "header")
            self.editor.insert(tk.END, comb_desc + "\n\n", "step_ed_pend_body")
        self.editor.insert(tk.END, "─" * 68 + "\nСписок накопленных изменений:\n\n", "header")
        for i, it in enumerate(items):
            hdr_tag = "step_ed_run_hdr" if (focus_idx is not None and i == focus_idx) else "step_ed_done_hdr"
            tm = f"[{it.get('time', '')}] " if it.get("time") else ""
            self.editor.insert(tk.END, f"  #{i + 1}. {tm}{it.get('title', '')}  \n", hdr_tag)
            if it.get("desc"):
                self.editor.insert(tk.END, "  📝 Описание: ", "step_ed_lbl_task")
                self.editor.insert(tk.END, f"{it['desc']}\n", "step_ed_done_body")
            if it.get("files"):
                self.editor.insert(tk.END, "  📄 Файлы: ", "step_ed_lbl_file")
                for f_idx, fp in enumerate(it["files"]):
                    if f_idx > 0:
                        self.editor.insert(tk.END, ", ", "step_ed_sep")
                    self.editor.insert(tk.END, fp, "step_ed_file_val")
                self.editor.insert(tk.END, "\n")
            self.editor.insert(tk.END, "\n")

    def _on_pending_push_select(self, event=None):
        idx = self._get_selected_pending_push_index()
        if idx is not None:
            self._show_pending_pushes_preview_in_editor(focus_idx=idx)

    def _on_pending_push_double_click(self, event=None):
        idx = self._get_selected_pending_push_index()
        if idx is not None:
            self._edit_pending_push_dialog(idx)

    def _on_pending_push_right_click(self, event):
        iid = self.push_queue_tree.identify_row(event.y)
        if iid:
            self.push_queue_tree.selection_set(iid)
        self.push_queue_menu.post(event.x_root, event.y_root)

    def _add_pending_push_dialog(self):
        self._edit_pending_push_dialog(None)

    def _edit_pending_push_dialog(self, idx: int | None):
        items = self._get_active_pending_pushes()
        cur = items[idx] if (idx is not None and 0 <= idx < len(items)) else None

        win = tk.Toplevel(self)
        win.title("✏️ Редактировать запись пуша" if cur else "➕ Добавить запись в очередь пушей")
        win.geometry("520x250")
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        body = tk.Frame(win, bg="#1e1e1e", padx=12, pady=10)
        body.pack(fill=tk.BOTH, expand=True)

        tk.Label(body, text="Название изменения (COMMIT_TITLE):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        t_var = tk.StringVar(value=cur.get("title", "") if cur else "")
        t_ent = tk.Entry(body, textvariable=t_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
        t_ent.pack(fill=tk.X, ipady=4, pady=(3, 8))

        tk.Label(body, text="Описание (COMMIT_DESC):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        d_txt = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
        d_txt.pack(fill=tk.BOTH, expand=True, pady=(3, 10))
        if cur and cur.get("desc"):
            d_txt.insert("1.0", cur["desc"])

        def save_item():
            nt = t_var.get().strip()
            nd = d_txt.get("1.0", tk.END).strip()
            if not nt:
                messagebox.showwarning("Пусто", "Введите название изменения!", parent=win)
                return
            if cur is not None:
                cur["title"] = nt
                cur["desc"] = nd
                self._set_active_pending_pushes(items)
            else:
                self._add_pending_push_item(nt, nd, [])
            win.destroy()

        row = tk.Frame(body, bg="#1e1e1e")
        row.pack(fill=tk.X)
        bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 5, "cursor": "hand2"}
        tk.Button(row, text="💾 Сохранить", bg="#1f6f54", fg="white", command=save_item, **bs_d).pack(side=tk.LEFT)
        tk.Button(row, text="Отмена", bg="#333337", fg="#cccccc", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
        t_ent.focus_set()

    def _delete_selected_pending_push(self):
        idx = self._get_selected_pending_push_index()
        items = self._get_active_pending_pushes()
        if idx is None or idx >= len(items):
            return
        items.pop(idx)
        self._set_active_pending_pushes(items)

    def _clear_pending_pushes_dialog(self):
        items = self._get_active_pending_pushes()
        if not items:
            return
        if messagebox.askyesno("Очистить очередь пушей", f"Удалить все накопленные записи ({len(items)} шт.) без отправки на GitHub?"):
            self._set_active_pending_pushes([])

    def _remove_pushed_items_by_ids(self, proj_key: str, pushed_ids: set[str], fallback_count: int = 0):
        cur_list = self._project_pending_pushes.get(proj_key, [])
        if pushed_ids:
            rem = [it for it in cur_list if it.get("id") not in pushed_ids]
        elif fallback_count > 0:
            rem = cur_list[fallback_count:]
        else:
            rem = []
        removed_cnt = len(cur_list) - len(rem)
        self._project_pending_pushes[proj_key] = rem
        self._save_config()
        if self._norm_proj_key(self.active_project) == proj_key:
            self._refresh_pending_pushes_tree()
        self.log_write(f"🧹 [АККУМУЛЯТОР ПУШЕЙ] Отправлено и очищено из очереди: {removed_cnt} зап.\n", "log_ok")

    def commit_and_push_accumulated(self, is_auto: bool = False):
        try:
            if not self.active_project or not os.path.isdir(self.active_project):
                self.log_write("⚠️ [АККУМУЛЯТОР ПУШЕЙ] Не выбран активный проект.\n", "log_err")
                self.status_var.set("⚠️ Не выбран активный проект для Push.")
                return
            if getattr(self, "_push_batch_busy", False):
                self.status_var.set("⏳ Отправка пушей уже выполняется...")
                return

            proj_key = self._norm_proj_key(self.active_project)
            items = list(self._get_active_pending_pushes())
            if not items:
                if not is_auto:
                    self.open_manual_commit_dialog()
                return

            comb_title, comb_desc = self._build_accumulated_commit_message(items)
            pushed_ids = {it.get("id") for it in items if it.get("id")}
            fallback_cnt = len(items)
            self.last_ai_commit_title = comb_title
            self.last_ai_commit_desc = comb_desc

            self._push_batch_busy = True
            self._refresh_pending_pushes_tree()
            self.log_write(f"\n📦 [АККУМУЛЯТОР ПУШЕЙ] Запускаю коммит и push ({len(items)} зап.)...\n", "log_info")

            def _on_done():
                self._push_batch_busy = False
                self._refresh_pending_pushes_tree()

            def _on_not_repo():
                if not is_auto and messagebox.askyesno(
                    "Git не настроен",
                    "Эта папка ещё не является Git-репозиторием.\nОткрыть настройки GitHub / Git для подключения?",
                ):
                    self.open_github_settings_dialog()

            self._git_commit_and_push_async(
                comb_title,
                comb_desc,
                is_auto=is_auto,
                on_success=lambda pk=proj_key, ids=pushed_ids, fc=fallback_cnt: self._remove_pushed_items_by_ids(pk, ids, fallback_count=fc),
                on_done=_on_done,
                on_not_repo=_on_not_repo,
            )
        except Exception as ex:
            self._push_batch_busy = False
            self._refresh_pending_pushes_tree()
            self.log_write(f"❌ [АККУМУЛЯТОР ПУШЕЙ] Ошибка запуска Push: {ex}\n", "log_err")
            self.status_var.set(f"🔴 Ошибка Push: {str(ex)[:80]}")
            if not is_auto:
                messagebox.showerror("Ошибка Commit & Push", str(ex))

    def _autopilot_enqueue_prompt(self, prompt_text: str, expect_reply: bool = True, target_url: str | None = None):
        if target_url is None:
            if getattr(self, "_browser_new_chat_pending", False):
                resolved_url = ""
            else:
                resolved_url = self._get_active_project_chat_url() if hasattr(self, "_get_active_project_chat_url") else ""
        else:
            resolved_url = str(target_url or "").strip()
        if resolved_url and hasattr(self, "_is_permanent_aistudio_chat_url") and not self._is_permanent_aistudio_chat_url(resolved_url):
            resolved_url = ""
        if resolved_url and hasattr(self, "switch_to_project_chat"):
            self.switch_to_project_chat(resolved_url, reason="для отправки промпта", open_fallback=True)
        with self._autopilot_prompt_lock:
            self._autopilot_pending_prompt = {
                "id": f"ap_{int(time.time() * 1000)}_{id(prompt_text) & 0xffff}",
                "text": prompt_text,
                "target_url": resolved_url,
                "dispatched": False,
                "dispatched_at": 0.0,
                "expect_reply": expect_reply,
            }

    def _autopilot_clear_pending_prompt(self):
        with self._autopilot_prompt_lock:
            self._autopilot_pending_prompt = None

    def _autopilot_cancel_verify_timer(self):
        if self._autopilot_verify_timer_id is not None:
            try:
                self.after_cancel(self._autopilot_verify_timer_id)
            except Exception:
                pass
            self._autopilot_verify_timer_id = None

    def start_autopilot(self, start_from_idx: int | None = None):
        steps = self._get_active_steps()
        if not steps:
            messagebox.showinfo("Нет шагов", "Список авто-шагов пуст! Нажмите «📝 Промпт» или «📥 Из буфера», чтобы загрузить шаги.")
            return

        if start_from_idx is None:
            target_idx = next((i for i, s in enumerate(steps) if s.get("status") != "done"), None)
            if target_idx is None:
                if messagebox.askyesno("Все шаги выполнены", "Все шаги уже отмечены зелёным (выполнены).\nСбросить статусы и запустить заново с шага 1?"):
                    for s in steps:
                        s["status"] = "pending"
                        s["error"] = ""
                        s["elapsed_sec"] = 0.0
                    self._set_active_steps(steps)
                    target_idx = 0
                else:
                    return
        else:
            target_idx = start_from_idx
            for i in range(target_idx, len(steps)):
                if steps[i].get("status") == "error":
                    steps[i]["status"] = "pending"
                    steps[i]["error"] = ""

        if (time.time() - self._browser_last_ping) > 8.0:
            self.log_write(
                "\n⚠️ [АВТОПИЛОТ] Мост с Google AI Studio v4.0 ещё не отвечает! "
                "Обновите Tampermonkey-скрипт (кнопка «🌐 Скрипт») и откройте вкладку AI Studio — промпт отправится автоматически сразу при подключении.\n",
                "log_reason",
            )

        self._autopilot_running = True
        self._autopilot_phase = "idle"
        self._autopilot_pending_commit = None
        self._autopilot_run_step(target_idx)

    def _autopilot_cancel_retry_timer(self):
        tid = getattr(self, "_autopilot_retry_timer_id", None)
        if tid is not None:
            try:
                self.after_cancel(tid)
            except Exception:
                pass
            self._autopilot_retry_timer_id = None

    def _autopilot_handle_gen_error(self, err_msg: str):
        if not self._autopilot_running or self._autopilot_step_idx is None:
            return
        if self._autopilot_phase == "retry_wait":
            return
        self._autopilot_cancel_verify_timer()
        self._autopilot_clear_pending_prompt()

        cur_retry = int(getattr(self, "_autopilot_retry_count", 0))
        max_retries = 3
        cur_idx = self._autopilot_step_idx

        if cur_retry >= max_retries:
            self._autopilot_fail_step(f"Ошибка/обрыв генерации AI Studio (после {max_retries} авто-повторов): {err_msg}")
            return

        self._autopilot_retry_count = cur_retry + 1
        low_e = (err_msg or "").lower()
        wait_sec = 65 if any(k in low_e for k in ("available", "wait a minute", "rate limit", "quota", "429", "overloaded", "exhausted", "лимит")) else 18
        self._autopilot_phase = "retry_wait"
        self.log_write(
            f"\n⚠️ [АВТОПИЛОТ] Ошибка/обрыв генерации AI Studio на шаге #{cur_idx + 1}: {err_msg}\n"
            f"⏳ [АВТОПИЛОТ] Авто-повтор #{self._autopilot_retry_count}/{max_retries} через {wait_sec} сек...\n",
            "log_reason",
        )
        self.bell()

        rem = [wait_sec]

        def _countdown_tick():
            self._autopilot_retry_timer_id = None
            if not self._autopilot_running or self._autopilot_phase != "retry_wait":
                return
            if rem[0] <= 0:
                self._autopilot_phase = "idle"
                self.log_write(f"🔁 [АВТОПИЛОТ] Выполняю авто-повтор #{self._autopilot_retry_count}/{max_retries} шага #{cur_idx + 1}...\n", "log_info")
                self._autopilot_run_step(cur_idx, is_retry=True)
                return
            self._autopilot_phase_note = (
                f"⏳ Ошибка AI Studio ({err_msg[:70]}) — авто-повтор #{self._autopilot_retry_count}/{max_retries} через {rem[0]}с..."
            )
            self.status_var.set(f"⏳ Автопилот: пауза {rem[0]}с перед повтором шага #{cur_idx + 1} ({self._autopilot_retry_count}/{max_retries})")
            self._render_autopilot_board_in_editor(focus_idx=cur_idx, preserve_scroll=True)
            rem[0] -= 1
            self._autopilot_retry_timer_id = self.after(1000, _countdown_tick)

        _countdown_tick()

    def stop_autopilot(self, silent: bool = False):
        was_running = self._autopilot_running
        stopped_idx = self._autopilot_step_idx
        self._autopilot_running = False
        self._autopilot_phase = "idle"
        self._autopilot_phase_note = ""
        self._autopilot_pending_commit = None
        self._autopilot_retry_count = 0
        self._autopilot_verify_fix_attempts = 0
        self._autopilot_cancel_verify_timer()
        self._autopilot_cancel_retry_timer()
        self._stop_autopilot_timer_tick()
        self._autopilot_clear_pending_prompt()

        if self._autopilot_stop_by_verify or was_running:
            self._autopilot_stop_by_verify = True
            self.stop_project(silent=True)
            self._autopilot_stop_by_verify = False

        steps = self._get_active_steps()
        changed = False
        if self._flush_active_step_elapsed(steps, stopped_idx) > 0:
            changed = True
        for s in steps:
            if s.get("status") == "running":
                s["status"] = "pending"
                changed = True
        self._autopilot_step_idx = None
        if changed:
            self._set_active_steps(steps)
        else:
            self._refresh_steps_tree()

        if not silent and was_running:
            self.log_write("\n⏹ [АВТОПИЛОТ] Выполнение шагов остановлено пользователем.\n", "log_reason")
            self.status_var.set("⏹ Автопилот остановлен.")
            self._render_autopilot_board_in_editor(focus_idx=stopped_idx)

    def _format_missing_items_note(self, missing_items: list[str]) -> str:
        clean_miss = list(dict.fromkeys(m.strip() for m in missing_items if m and m.strip()))
        if not clean_miss:
            return ""
        files_keys = list(self.files_cache.keys())
        proj_name = os.path.basename(self.active_project.rstrip('/\\')).casefold() if self.active_project else ""
        lines = ["⚠️ Следующие запрошенные файлы/методы НЕ НАЙДЕНЫ в проекте:"]
        for item in clean_miss:
            hint_extra = ""
            if "::" in item:
                f_part = item.split("::", 1)[0].strip()
                f_res = self._resolve_requested_file_in_keys(f_part, files_keys, proj_name, None, None, set())
                if f_res:
                    meths = []
                    for st_it in self.struct_cache.get(f_res, []):
                        if st_it.get("kind") == "class":
                            for sub in st_it.get("children", []):
                                meths.append(f"{st_it['raw_name']}.{sub['raw_name']}")
                        elif st_it.get("raw_name"):
                            meths.append(st_it["raw_name"])
                    if meths:
                        preview = ", ".join(meths[:20]) + (f" (+ещё {len(meths) - 20})" if len(meths) > 20 else "")
                        hint_extra = f" (файл `{f_res}` существует; доступные методы: {preview})"
                    else:
                        hint_extra = f" (файл `{f_res}` существует — можно запросить его целиком через NEED_FILES)"
            lines.append(f"  - {item}{hint_extra}")
        lines.append(
            "Если нужно увидеть существующий файл или метод — запроси его через NEED_FILES / NEED_METHODS с точным именем; "
            "если файл отсутствует и его нужно создать — создай его с пустым блоком SEARCH."
        )
        return "\n".join(lines)

    def _autopilot_run_step(self, idx: int, is_retry: bool = False):
        if not self._autopilot_running:
            return
        self._autopilot_cancel_retry_timer()
        steps = self._get_active_steps()
        while idx < len(steps) and steps[idx].get("status") == "done":
            idx += 1

        if idx >= len(steps):
            self._stop_autopilot_timer_tick()
            self._autopilot_step_started_at = None
            self._autopilot_running = False
            self._autopilot_phase = "idle"
            self._autopilot_phase_note = ""
            self._autopilot_step_idx = None
            self._autopilot_retry_count = 0
            self._refresh_steps_tree()
            self._render_autopilot_board_in_editor(focus_idx=max(0, len(steps) - 1), scroll_prev_green=True)
            self.bell()
            self.log_write("\n🎉 [АВТОПИЛОТ] ВСЕ ШАГИ ПЛАНА УСПЕШНО ВЫПОЛНЕНЫ!\n", "log_ok")
            pending_cnt = len(self._get_active_pending_pushes())
            if pending_cnt > 0:
                self.log_write(
                    f"📦 [АВТОПИЛОТ] В очереди пушей накоплено: {pending_cnt} шт. — нажмите «🚀 Закоммитить и запушить» для отправки на GitHub.\n",
                    "log_info",
                )
                self.status_var.set(f"🎉 Все шаги выполнены! В очереди пушей: {pending_cnt} шт. (нажмите «🚀 Закоммитить и запушить»).")
            else:
                self.status_var.set("🎉 Автопилот: все шаги успешно выполнены!")
            return

        step = steps[idx]
        step["status"] = "running"
        step["error"] = ""
        self._autopilot_step_idx = idx
        if not is_retry:
            self._autopilot_retry_count = 0
            self._autopilot_verify_fix_attempts = 0
            self._autopilot_step_started_at = time.time()
        elif not getattr(self, "_autopilot_step_started_at", None):
            self._autopilot_step_started_at = time.time()
        self._autopilot_need_rounds = 0
        self._autopilot_pending_commit = None
        self._autopilot_phase_note = "📦 Подготовка контекста и отправка промпта в Google AI Studio..."
        self._set_active_steps(steps)
        self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
        self._start_autopilot_timer_tick()

        step_num_str = self._get_step_num(idx, step)
        step_clean_title = self._strip_step_num_prefix(step['title'])
        now_t = datetime.now().strftime("%H:%M:%S")
        self.log_write(f"\n{'═' * 70}\n🕒 [{now_t}] 🟡 [АВТОПИЛОТ] ЗАПУСК ШАГА {step_num_str} ({idx + 1}/{len(steps)}): {step_clean_title}\n", "log_head")
        self.status_var.set(f"🟡 Автопилот — Шаг {step_num_str} ({idx + 1}/{len(steps)}): {step_clean_title[:65]}")

        self.reload_project()

        # Собираем запрошенные для шага методы/классы и файлы; ненайденные не останавливают шаг, а передаются ИИ!
        code_parts = []
        missing_all = []
        found_f_list: list[str] = []
        found_m_list: list[dict] = []

        if step.get("files"):
            f_req = "NEED_FILES:\n" + "\n".join(step["files"])
            found_f, miss_f = self._extract_and_resolve_requested_files(
                f_req, self.active_project, self.files_cache, self.struct_cache
            )
            found_f_list = found_f
            if miss_f:
                missing_all.extend(miss_f)
            elif not found_f:
                missing_all.extend(step["files"])

        if step.get("methods"):
            m_req = "NEED_METHODS:\n" + "\n".join(step["methods"])
            found_m, miss_m = self._extract_and_resolve_requested_methods(
                m_req, self.active_project, self.files_cache, self.struct_cache
            )
            found_m_list = found_m
            if miss_m:
                missing_all.extend(miss_m)
            elif not found_m:
                missing_all.extend(step["methods"])

        found_f_low = {rp.casefold() for rp in found_f_list}
        for it in found_m_list:
            rel_p = it["rel_path"]
            if rel_p.casefold() in found_f_low:
                continue
            content = self.files_cache.get(rel_p, "")
            lines = content.split('\n')
            s_ln = max(1, min(int(it["start"]), len(lines)))
            e_ln = max(s_ln, min(int(it["end"]), len(lines)))
            real_s = s_ln
            while real_s > 1:
                prev = lines[real_s - 2].strip()
                if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
                    real_s -= 1
                else:
                    break
            snip = '\n'.join(lines[real_s - 1:e_ln]).rstrip('\n')
            lang = self._guess_code_lang(rel_p)
            k_ru = "класс" if it["kind"] == "class" else "метод"
            code_parts.append(f"FILE: {rel_p} ({k_ru} {it['label']}, стр. {real_s}-{e_ln})\n```{lang}\n{snip}\n```")

        for rel_p in found_f_list:
            content = self.files_cache.get(rel_p)
            if content is None and self.active_project:
                try:
                    content = read_text_file_smart(os.path.join(self.active_project, rel_p))
                except Exception:
                    content = None
            if content is None:
                missing_all.append(rel_p)
                continue
            lang = self._guess_code_lang(rel_p)
            code_parts.append(f"FILE: {rel_p}\n```{lang}\n{content.rstrip()}\n```")

        missing_all = list(dict.fromkeys(missing_all))
        miss_note = self._format_missing_items_note(missing_all)
        if missing_all:
            self.log_write(
                f"⚠️ [АВТОПИЛОТ] Не найдены в проекте (передаю предупреждение ИИ без остановки): {', '.join(missing_all)}\n",
                "log_reason",
            )

        done_summary = [
            f"  - Шаг {self._get_step_num(i, s)} (выполнен): {self._strip_step_num_prefix(s['title'])}"
            for i, s in enumerate(steps[:idx])
            if s.get("status") == "done"
        ]
        plan_ctx = ""
        if done_summary:
            plan_ctx = "Уже выполненные шаги:\n" + "\n".join(done_summary) + "\n\n"

        if code_parts:
            context_block = "Актуальный код нужных классов/методов/файлов для этого шага:\n\n" + "\n\n".join(code_parts)
            self.log_write(f"📦 [АВТОПИЛОТ] Подготовлено блоков контекста для AI Studio: {len(code_parts)} шт.\n", "log_info")
        else:
            target_files = (
                self._get_filtered_project_files()
                if self.apply_ctx_filter_to_all_var.get()
                else list(self.files_cache.keys())
            )
            skeletons = [self._get_file_skeleton_cached(rp, self.files_cache[rp])[0] for rp in target_files]
            context_block = "Актуальная архитектурная карта проекта:\n\n" + "\n\n".join(skeletons)
            excl_n = len(self.files_cache) - len(target_files)
            excl_note = f" (исключено фильтром: {excl_n})" if excl_n > 0 else ""
            self.log_write(f"🗺️ [АВТОПИЛОТ] Отправляю карту проекта ({len(target_files)} ф.{excl_note}) в AI Studio.\n", "log_info")

        miss_section = f"\n\n{miss_note}" if miss_note else ""
        sheet = self._get_active_cheatsheet()
        prompt_text = (
            f"{plan_ctx}"
            f"{context_block}{miss_section}\n\n"
            f"{sheet}"
            f"Выполни ТОЛЬКО ШАГ {step_num_str} ({idx + 1} из {len(steps)}): {step_clean_title}"
        )

        self._autopilot_phase = "waiting_ai"
        self._autopilot_phase_note = "📤 Промпт шага поставлен в очередь отправки в Google AI Studio..."
        self._autopilot_enqueue_prompt(prompt_text, expect_reply=True)
        self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
        self.log_write(f"📤 [АВТОПИЛОТ] Промпт шага #{idx + 1} поставлен в очередь отправки в Google AI Studio...\n", "log_info")

    def _autopilot_handle_ai_need_request(self, raw_text: str):
        if not self._autopilot_running or self._autopilot_step_idx is None:
            return
        self._autopilot_need_rounds += 1
        if self._autopilot_need_rounds > 4:
            self._autopilot_fail_step("Превышен лимит повторных запросов кода ИИ на одном шаге (>4).")
            return

        self.reload_project()
        has_nm = bool(re.search(r'^\s*NEED_METHODS\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
        has_nf = bool(re.search(r'^\s*NEED_FILES\s*:', raw_text, re.IGNORECASE | re.MULTILINE))

        parts = []
        missing_all = []
        collected_names = []
        found_f_list: list[str] = []
        found_m_list: list[dict] = []

        if has_nf:
            found_f, miss_f = self._extract_and_resolve_requested_files(
                raw_text, self.active_project, self.files_cache, self.struct_cache
            )
            found_f_list = found_f
            missing_all.extend(miss_f)

        if has_nm or not has_nf:
            found_m, miss_m = self._extract_and_resolve_requested_methods(
                raw_text, self.active_project, self.files_cache, self.struct_cache
            )
            found_m_list = found_m
            missing_all.extend(miss_m)

        found_f_low = {rp.casefold() for rp in found_f_list}
        for it in found_m_list:
            rel_p = it["rel_path"]
            if rel_p.casefold() in found_f_low:
                continue
            content = self.files_cache.get(rel_p, "")
            lines = content.split('\n')
            s_ln = max(1, min(int(it["start"]), len(lines)))
            e_ln = max(s_ln, min(int(it["end"]), len(lines)))
            real_s = s_ln
            while real_s > 1:
                prev = lines[real_s - 2].strip()
                if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
                    real_s -= 1
                else:
                    break
            snip = '\n'.join(lines[real_s - 1:e_ln]).rstrip('\n')
            lang = self._guess_code_lang(rel_p)
            k_ru = "класс" if it["kind"] == "class" else "метод"
            parts.append(f"FILE: {rel_p} ({k_ru} {it['label']}, стр. {real_s}-{e_ln})\n```{lang}\n{snip}\n```")
            collected_names.append(f"{rel_p}::{it['label']}")

        for rel_p in found_f_list:
            content = self.files_cache.get(rel_p)
            if content is None and self.active_project:
                try:
                    content = read_text_file_smart(os.path.join(self.active_project, rel_p))
                except Exception:
                    content = None
            if content is None:
                missing_all.append(rel_p)
                continue
            lang = self._guess_code_lang(rel_p)
            parts.append(f"FILE: {rel_p}\n```{lang}\n{content.rstrip()}\n```")
            collected_names.append(rel_p)

        missing_all = list(dict.fromkeys(missing_all))
        miss_block = self._format_missing_items_note(missing_all)
        if not parts and not miss_block:
            miss_block = (
                "⚠️ Не удалось распознать ни одного существующего файла или метода из запроса NEED_METHODS / NEED_FILES.\n"
                "Укажи точные пути из карты проекта через NEED_FILES / NEED_METHODS либо сразу верни блоки SEARCH/REPLACE."
            )

        if self._wants_commit_block():
            reply_rule = (
                "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
                "и блоками кода с FILE: и SEARCH/REPLACE (либо новым запросом NEED_METHODS / NEED_FILES без лишнего текста)."
            )
        else:
            reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (либо новым запросом NEED_METHODS / NEED_FILES без объяснений)."

        if parts:
            miss_tail = f"\n\n{miss_block}" if miss_block else ""
            bundle = f"Вот запрошенный код ({len(parts)} шт.):\n\n" + "\n\n".join(parts) + miss_tail + reply_rule
            self.log_write(f"🔁 [АВТОПИЛОТ] ИИ запросил код — автоматически отправляю в AI Studio: {', '.join(collected_names)}\n", "log_info")
            if missing_all:
                self.log_write(f"⚠️ [АВТОПИЛОТ] Не найдены (сообщил ИИ): {', '.join(missing_all)}\n", "log_reason")
            self._autopilot_phase_note = f"🔁 Отправлен запрошенный ИИ код ({len(collected_names)} шт.) — жду ответ..."
        else:
            bundle = miss_block + reply_rule
            self.log_write(f"⚠️ [АВТОПИЛОТ] Запрошенные ИИ элементы не найдены — отправляю уведомление ИИ: {', '.join(missing_all) or 'пустой запрос'}\n", "log_reason")
            self._autopilot_phase_note = "⚠️ Сообщил ИИ о ненайденных файлах/методах — жду уточнение..."

        self._autopilot_enqueue_prompt(bundle, expect_reply=True)
        self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)

    def _autopilot_on_apply_finished(self, result_info: dict):
        if not self._autopilot_running or self._autopilot_step_idx is None:
            return
        failed = int(result_info.get("failed", 0))
        applied = int(result_info.get("applied", 0))
        already = int(result_info.get("already", 0))
        errors = result_info.get("errors") or []

        if failed > 0:
            reason = "; ".join(errors[:3]) if errors else f"Не применено блоков: {failed}"
            self._autopilot_fail_step(f"Ошибка применения кода: {reason}")
            return

        if applied == 0 and already == 0:
            self._autopilot_fail_step("Ответ ИИ не внёс ни одного изменения (0 блоков применено).")
            return

        if result_info.get("modified_files"):
            self._autopilot_pending_commit = (
                result_info.get("commit_title", ""),
                result_info.get("commit_desc", ""),
                list(result_info.get("modified_files") or []),
            )

        self.log_write(f"✅ [АВТОПИЛОТ] Код шага #{self._autopilot_step_idx + 1} применён (изменено блоков: {applied}).\n", "log_ok")
        self._autopilot_phase_note = f"✅ Код применён (блоков: {applied}) — запуск проверки..."
        self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
        self._autopilot_start_verification()

    def _format_short_errors_summary(self, rc: int | None = None) -> str:
        parts = []
        for e in self.build_errors[:3]:
            loc = f"{e.get('file')}:{e.get('line', 0)}" if e.get('file') else ""
            msg = (e.get('message') or e.get('msg') or "").strip()
            txt = " ".join(p for p in (e.get('code', ''), loc, msg) if p)
            if txt:
                parts.append(txt)
        if parts:
            return " | ".join(parts)
        return f"код выхода {rc}" if rc is not None else "неизвестная ошибка"

    def _autopilot_send_verify_errors_to_ai(self, stage_label: str, summary: str, rc: int | None = None) -> bool:
        if not self._autopilot_running or self._autopilot_step_idx is None:
            return False
        max_fix_attempts = 3
        attempts = int(getattr(self, "_autopilot_verify_fix_attempts", 0))
        if attempts >= max_fix_attempts:
            self._autopilot_verify_fix_attempts = 0
            self._autopilot_fail_step(
                f"Ошибка при {stage_label} (после {max_fix_attempts} авто-попыток исправления через ИИ): {summary}"
            )
            return False

        attempts += 1
        self._autopilot_verify_fix_attempts = attempts
        self._autopilot_need_rounds = 0
        self._autopilot_retry_count = 0

        idx = self._autopilot_step_idx
        steps = self._get_active_steps()
        step_title = steps[idx].get("title", "") if (0 <= idx < len(steps)) else ""
        step_info = f"Шаг {idx + 1}: {step_title}" if step_title else ""

        self.reload_project()
        err_prompt = self._build_errors_prompt_for_ai(
            stage_label=stage_label,
            step_info=step_info,
            attempt_num=attempts,
            max_attempts=max_fix_attempts,
            fallback_summary=summary,
            include_reply_rules=True,
        )

        self._autopilot_phase = "waiting_ai"
        self._autopilot_phase_note = (
            f"🛠️ Ошибка при {stage_label} ({len(self.build_errors)} ош.) — авто-отправка ИИ ({attempts}/{max_fix_attempts})..."
        )
        self._autopilot_enqueue_prompt(err_prompt, expect_reply=True)
        self.log_write(
            f"\n🛠️ [АВТОПИЛОТ] Ошибка при {stage_label} ({len(self.build_errors)} ош.) — автоматически отправляю в AI Studio "
            f"(попытка {attempts}/{max_fix_attempts}):\n   ↳ {summary}\n",
            "log_reason",
        )
        self.status_var.set(
            f"🛠️ Автопилот: ошибка при {stage_label} — отправляю в AI Studio ({attempts}/{max_fix_attempts})"
        )
        self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
        return True

    def _autopilot_start_verification(self):
        if not self._autopilot_running or self._autopilot_step_idx is None:
            return
        mode_lbl = self.step_verify_mode_var.get()
        if mode_lbl == "Без проверки":
            self._autopilot_complete_current_step()
            return

        kind, target, cwd = self._find_run_target()
        if not kind:
            self.log_write("ℹ️ [АВТОПИЛОТ] Цель сборки (.csproj / main.py) не найдена — пропускаю проверку.\n", "log_info")
            self._autopilot_complete_current_step()
            return

        self._autopilot_phase = "verifying_build"
        self._autopilot_phase_note = f"🔨 Проверка сборки ({os.path.basename(target)})..."
        self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
        self.log_write(f"🔨 [АВТОПИЛОТ] Запускаю проверку сборки ({os.path.basename(target)})...\n", "log_info")

        def on_build_done(rc: int, err_cnt: int):
            if not self._autopilot_running or self._autopilot_phase != "verifying_build":
                return
            if rc != 0 or err_cnt > 0:
                summary = self._format_short_errors_summary(rc)
                self._autopilot_send_verify_errors_to_ai("сборке проекта", summary, rc=rc)
                return
            self.log_write("✅ [АВТОПИЛОТ] Сборка прошла без ошибок!\n", "log_ok")
            if mode_lbl == "Только сборка":
                self._autopilot_complete_current_step()
            else:
                self._autopilot_start_run_smoke_test(kind, target, cwd)

        if kind == "dotnet":
            self._run_background_cmd(
                ["dotnet", "build", target, "--nologo", "-v", "minimal"],
                cwd,
                f"🔨 Авто-проверка сборки C#: {os.path.basename(target)}",
                is_run=False,
                open_browser=False,
                on_finished=on_build_done,
            )
        else:
            py_exe = os.path.join(cwd, ".venv", "Scripts", "python.exe")
            if not os.path.isfile(py_exe):
                py_exe = sys.executable or "python"
            self._run_background_cmd(
                [py_exe, "-m", "py_compile", target],
                cwd,
                f"🔨 Авто-проверка синтаксиса Python: {os.path.basename(target)}",
                is_run=False,
                open_browser=False,
                on_finished=on_build_done,
            )

    def _autopilot_start_run_smoke_test(self, kind: str, target: str, cwd: str):
        if not self._autopilot_running:
            return
        self._autopilot_phase = "verifying_run"
        self._autopilot_phase_note = f"▶️ Пробный запуск проекта ({os.path.basename(target)})..."
        self._autopilot_stop_by_verify = False
        self._autopilot_run_ok_scheduled = False
        self._autopilot_cancel_verify_timer()
        self._render_autopilot_board_in_editor(focus_idx=self._autopilot_step_idx, scroll_prev_green=True)
        self.log_write(f"▶️ [АВТОПИЛОТ] Пробный запуск проекта для проверки ({os.path.basename(target)})...\n", "log_info")

        def finish_run_success(note: str):
            if not self._autopilot_running or self._autopilot_phase != "verifying_run":
                return
            self._autopilot_cancel_verify_timer()
            if self.build_errors:
                summary = self._format_short_errors_summary()
                self._autopilot_stop_by_verify = True
                self.stop_project(silent=True)
                self._autopilot_send_verify_errors_to_ai("запуске проекта", summary)
                self._autopilot_stop_by_verify = False
                return
            self.log_write(f"✅ [АВТОПИЛОТ] {note} — останавливаю проект и перехожу дальше.\n", "log_ok")
            self._autopilot_stop_by_verify = True
            self.stop_project(silent=True)
            self._autopilot_complete_current_step()

        def on_run_ready(url_msg: str):
            if not self._autopilot_running or self._autopilot_phase != "verifying_run" or self._autopilot_run_ok_scheduled:
                return
            self._autopilot_run_ok_scheduled = True
            self._autopilot_cancel_verify_timer()
            self._autopilot_verify_timer_id = self.after(1500, lambda u=url_msg: finish_run_success(f"Проект успешно запустился ({u})"))

        def on_run_finished(rc: int, err_cnt: int):
            self._autopilot_cancel_verify_timer()
            if self._autopilot_stop_by_verify or not self._autopilot_running or self._autopilot_phase != "verifying_run":
                return
            if rc == 0 and err_cnt == 0:
                finish_run_success("Проект успешно запустился и корректно завершился (код 0)")
            else:
                summary = self._format_short_errors_summary(rc)
                self._autopilot_send_verify_errors_to_ai("запуске проекта", summary, rc=rc)

        if kind == "dotnet":
            exe_name = os.path.splitext(os.path.basename(target))[0] + ".exe"
            try:
                flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
                subprocess.run(["taskkill", "/F", "/IM", exe_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags)
            except Exception:
                pass
            self._run_background_cmd(
                ["dotnet", "run", "--no-build", "--project", target],
                cwd,
                f"▶️ Авто-проверка запуска C#: {os.path.basename(target)}",
                is_run=True,
                open_browser=False,
                on_finished=on_run_finished,
                on_run_ready=on_run_ready,
            )
            self._autopilot_verify_timer_id = self.after(6500, lambda: finish_run_success("Проект стабильно запустился без ошибок"))
        else:
            py_exe = os.path.join(cwd, ".venv", "Scripts", "python.exe")
            if not os.path.isfile(py_exe):
                py_exe = sys.executable or "python"
            self._run_background_cmd(
                [py_exe, target],
                cwd,
                f"▶️ Авто-проверка запуска Python: {os.path.basename(target)}",
                is_run=True,
                open_browser=False,
                on_finished=on_run_finished,
                on_run_ready=on_run_ready,
            )
            self._autopilot_verify_timer_id = self.after(4500, lambda: finish_run_success("Скрипт Python запустился без ошибок"))

    def _autopilot_complete_current_step(self):
        if not self._autopilot_running or self._autopilot_step_idx is None:
            return
        idx = self._autopilot_step_idx
        self._stop_autopilot_timer_tick()
        steps = self._get_active_steps()
        self._flush_active_step_elapsed(steps, idx)
        self._autopilot_phase_note = ""
        if idx < len(steps):
            steps[idx]["status"] = "done"
            steps[idx]["error"] = ""
            t_str = self._format_duration(steps[idx].get("elapsed_sec", 0.0))
            self._set_active_steps(steps)
            self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
            self.log_write(f"🟢 [АВТОПИЛОТ] ШАГ #{idx + 1} ВЫПОЛНЕН ({t_str}): {steps[idx]['title']}\n", "log_ok")

        if self._autopilot_pending_commit:
            c_title, c_desc, c_files = self._autopilot_pending_commit
            self._autopilot_pending_commit = None
            self._add_pending_push_item(c_title, c_desc, c_files)

        self._autopilot_phase = "idle"
        next_idx = idx + 1
        self.after(1400, lambda ni=next_idx: self._autopilot_run_step(ni))

    def _autopilot_fail_step(self, reason: str):
        self._autopilot_cancel_verify_timer()
        self._autopilot_cancel_retry_timer()
        self._stop_autopilot_timer_tick()
        self._autopilot_clear_pending_prompt()
        self._autopilot_retry_count = 0
        self._autopilot_pending_commit = None
        self._autopilot_running = False
        self._autopilot_phase = "idle"
        self._autopilot_phase_note = ""

        idx = self._autopilot_step_idx
        self._autopilot_step_idx = None
        steps = self._get_active_steps()
        self._flush_active_step_elapsed(steps, idx)
        if idx is not None and 0 <= idx < len(steps):
            steps[idx]["status"] = "error"
            steps[idx]["error"] = reason
            t_str = self._format_duration(steps[idx].get("elapsed_sec", 0.0))
            self._set_active_steps(steps)
            self._render_autopilot_board_in_editor(focus_idx=idx, scroll_prev_green=True)
            self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] Ошибка на шаге #{idx + 1} ({t_str}, {steps[idx]['title']}):\n   ↳ {reason}\n", "log_err")
            self.status_var.set(f"🔴 Автопилот остановлен на шаге #{idx + 1}: {reason[:80]}")
        else:
            self.log_write(f"\n🔴 [АВТОПИЛОТ ОСТАНОВЛЕН] {reason}\n", "log_err")
            self.status_var.set(f"🔴 Автопилот остановлен: {reason[:80]}")
        self.bell()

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
                if file in IGNORE_FILES or not file.lower().endswith(CODE_EXTS):
                    continue
                abs_p = os.path.join(root, file)
                try:
                    if os.path.getsize(abs_p) > MAX_FILE_SIZE:
                        continue
                    rel_p = os.path.relpath(abs_p, proj_path).replace('\\', '/')
                    res[rel_p] = read_text_file_smart(abs_p)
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
                if "СТРОГИЕ ПРАВИЛА ОТВЕТА" not in norm and "(точные старые строчки кода из файла)" not in norm:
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
        self._ttk_style = style
        style.theme_use("clam")
        base = max(10, min(20, int(getattr(self, "ui_font_size_var", None).get() if hasattr(self, "ui_font_size_var") else 11)))
        ui_sz = max(10, base - 1)
        style.configure("Treeview", background="#1f1f22", foreground="#dcdcdc", fieldbackground="#1f1f22", rowheight=max(26, int(ui_sz * 2.5)), borderwidth=0, font=("Segoe UI", ui_sz))
        style.map("Treeview", background=[("selected", "#264f78")], foreground=[("selected", "#ffffff")])
        style.configure("Search.Treeview", background="#252526", foreground="#e0e0e0", fieldbackground="#252526", rowheight=max(28, int(ui_sz * 2.7)), borderwidth=0, font=("Consolas", ui_sz))
        style.map("Search.Treeview", background=[("selected", "#094771")], foreground=[("selected", "#ffffff")])

    def _change_font_size(self, delta: int):
        if not hasattr(self, "ui_font_size_var"):
            self.ui_font_size_var = tk.IntVar(value=11)
        cur = int(self.ui_font_size_var.get())
        new_sz = max(8, min(18, cur + delta))
        if new_sz == cur:
            return
        self.ui_font_size_var.set(new_sz)
        self._apply_font_scale()
        self._save_config()
        self.status_var.set(f"🔤 Размер шрифта: {new_sz}")

    def _apply_font_scale(self):
        if not hasattr(self, "ui_font_size_var"):
            self.ui_font_size_var = tk.IntVar(value=11)
        sz = max(9, min(20, int(self.ui_font_size_var.get())))
        ui_sz = max(10, sz - 1)
        small_sz = max(9, sz - 1)
        hdr_sz = sz + 1

        if hasattr(self, "font_size_lbl"):
            self.font_size_lbl.config(text=f"🔤 {sz}")

        style = getattr(self, "_ttk_style", None)
        if style is not None:
            style.configure("Treeview", font=("Segoe UI", ui_sz), rowheight=max(26, int(ui_sz * 2.5)))
            style.configure("Search.Treeview", font=("Consolas", ui_sz), rowheight=max(28, int(ui_sz * 2.7)))

        if hasattr(self, "editor"):
            self.editor.config(font=("Consolas", sz))
            self.editor.tag_configure("header", font=("Consolas", hdr_sz, "bold"))
            self.editor.tag_configure("step_ed_done_hdr", font=("Segoe UI", hdr_sz, "bold"))
            self.editor.tag_configure("step_ed_done_body", font=("Segoe UI", sz))
            self.editor.tag_configure("step_ed_run_hdr", font=("Segoe UI", hdr_sz, "bold"))
            self.editor.tag_configure("step_ed_run_body", font=("Segoe UI", sz))
            self.editor.tag_configure("step_ed_phase", font=("Segoe UI", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_err_hdr", font=("Segoe UI", hdr_sz, "bold"))
            self.editor.tag_configure("step_ed_err_body", font=("Segoe UI", sz))
            self.editor.tag_configure("step_ed_pend_hdr", font=("Segoe UI", hdr_sz, "bold"))
            self.editor.tag_configure("step_ed_pend_body", font=("Segoe UI", sz))
            self.editor.tag_configure("step_ed_meta", font=("Consolas", ui_sz))
            self.editor.tag_configure("step_ed_lbl_task", font=("Segoe UI", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_lbl_meth", font=("Segoe UI", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_lbl_file", font=("Segoe UI", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_lbl_err", font=("Segoe UI", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_file_val", font=("Consolas", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_cls_val", font=("Consolas", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_meth_val", font=("Consolas", ui_sz, "bold"))
            self.editor.tag_configure("step_ed_sep", font=("Consolas", ui_sz))
            self.editor.tag_configure("step_ed_div", font=("Consolas", small_sz))

        log_boxes = getattr(self, "_log_boxes", None)
        if isinstance(log_boxes, dict) and log_boxes:
            for _box in log_boxes.values():
                _box.config(font=("Consolas", ui_sz))
                _box.tag_configure("log_head", font=("Consolas", ui_sz, "bold"))
                _box.tag_configure("log_err", font=("Consolas", ui_sz, "bold"))
        elif hasattr(self, "log_box"):
            self.log_box.config(font=("Consolas", ui_sz))
            self.log_box.tag_configure("log_head", font=("Consolas", ui_sz, "bold"))
            self.log_box.tag_configure("log_err", font=("Consolas", ui_sz, "bold"))

        tab_btns = getattr(self, "_log_tab_btns", None)
        if isinstance(tab_btns, dict):
            for _btn in tab_btns.values():
                _btn.config(font=("Segoe UI", small_sz, "bold"))

        if hasattr(self, "err_box"):
            self.err_box.config(font=("Consolas", ui_sz))
            self.err_box.tag_configure("err_code", font=("Consolas", ui_sz, "bold"))
            self.err_box.tag_configure("err_file", font=("Consolas", ui_sz, "bold"))
            self.err_box.tag_configure("err_ok", font=("Consolas", ui_sz, "bold"))

        if hasattr(self, "tree"):
            self.tree.tag_configure("root_sln", font=("Segoe UI", ui_sz, "bold"))
            self.tree.tag_configure("folder", font=("Segoe UI", ui_sz))
            self.tree.tag_configure("file_cs", font=("Segoe UI", ui_sz))
            self.tree.tag_configure("file_other", font=("Segoe UI", ui_sz))
            self.tree.tag_configure("file_mod", font=("Segoe UI", ui_sz, "bold"))
            self.tree.tag_configure("class_node", font=("Consolas", ui_sz, "bold"))
            self.tree.tag_configure("method", font=("Consolas", ui_sz))
            self.tree.tag_configure("method_mod", font=("Consolas", ui_sz, "bold"))

        if hasattr(self, "search_tree"):
            self.search_tree.tag_configure("cls_hit", font=("Consolas", ui_sz, "bold"))
            self.search_tree.tag_configure("cls_path", font=("Segoe UI", small_sz))
            self.search_tree.tag_configure("cls_group", font=("Segoe UI", small_sz, "bold"))
            self.search_tree.tag_configure("cls_link", font=("Consolas", small_sz))

        if hasattr(self, "steps_tree"):
            self.steps_tree.tag_configure("step_pending", font=("Segoe UI", small_sz))
            self.steps_tree.tag_configure("step_running", font=("Segoe UI", small_sz, "bold"))
            self.steps_tree.tag_configure("step_done", font=("Segoe UI", small_sz, "bold"))
            self.steps_tree.tag_configure("step_error", font=("Segoe UI", small_sz, "bold"))

        if hasattr(self, "push_queue_tree"):
            self.push_queue_tree.tag_configure("pq_item", font=("Segoe UI", small_sz, "bold"))
            self.push_queue_tree.tag_configure("pq_desc", font=("Segoe UI", small_sz))

        if hasattr(self, "search_entry"):
            self.search_entry.config(font=("Segoe UI", sz))
        if hasattr(self, "view_mode_lbl"):
            self.view_mode_lbl.config(font=("Segoe UI", ui_sz, "bold"))
        if hasattr(self, "sticky_btn"):
            self.sticky_btn.config(font=("Consolas", ui_sz, "bold"))
        if hasattr(self, "steps_title_lbl"):
            self.steps_title_lbl.config(font=("Segoe UI", ui_sz, "bold"))
        if hasattr(self, "steps_stats_lbl"):
            self.steps_stats_lbl.config(font=("Segoe UI", small_sz, "bold"))
        if hasattr(self, "bridge_status_lbl"):
            self.bridge_status_lbl.config(font=("Segoe UI", small_sz, "bold"))
        if hasattr(self, "project_time_lbl"):
            self.project_time_lbl.config(font=("Segoe UI", small_sz, "bold"))
        if hasattr(self, "ai_token_warn_lbl"):
            self.ai_token_warn_lbl.config(font=("Segoe UI", small_sz, "bold"))
        if hasattr(self, "ai_tokens_lbl"):
            self.ai_tokens_lbl.config(font=("Consolas", small_sz, "bold"))
        if hasattr(self, "code_push_counter_lbl"):
            self.code_push_counter_lbl.config(font=("Segoe UI", ui_sz, "bold"))
        if hasattr(self, "err_title_lbl"):
            self.err_title_lbl.config(font=("Segoe UI", ui_sz, "bold"))
        if hasattr(self, "search_count_lbl"):
            self.search_count_lbl.config(font=("Segoe UI", small_sz))
        if hasattr(self, "push_queue_title_lbl"):
            self.push_queue_title_lbl.config(font=("Segoe UI", ui_sz, "bold"))
        if hasattr(self, "status_lbl"):
            self.status_lbl.config(font=("Segoe UI", ui_sz))

        self.after(40, lambda: self._reflow_ribbon(force=True))

    def _reflow_ribbon(self, event=None, force: bool = False):
        """Показывает блоки ленты активного режима (Код / Git) и переносит их на новую строку при узком окне."""
        if not hasattr(self, "_ribbon_cards") or not hasattr(self, "_ribbon_inner"):
            return
        try:
            self.update_idletasks()
            avail_w = self.toolbar.winfo_width() - 16
            if avail_w < 260:
                avail_w = max(600, self.winfo_width() - 24)
            cur_mode = self.active_view_mode or "code"
            if (
                not force
                and getattr(self, "_last_ribbon_w", None) == avail_w
                and getattr(self, "_last_ribbon_mode", None) == cur_mode
                and getattr(self, "_ribbon_placed", False)
            ):
                return
            self._last_ribbon_w = avail_w
            self._last_ribbon_mode = cur_mode

            visible_cards = []
            for entry in self._ribbon_cards:
                card, mode = entry if isinstance(entry, tuple) else (entry, "all")
                if mode == "all" or mode == cur_mode:
                    visible_cards.append(card)
                else:
                    card.place_forget()

            rows: list[list[tuple[tk.Widget, int, int]]] = []
            cur_row: list[tuple[tk.Widget, int, int]] = []
            cur_w = 0
            gap_x = 6
            gap_y = 5

            for card in visible_cards:
                cw = max(110, card.winfo_reqwidth())
                ch = max(56, card.winfo_reqheight())
                if cur_row and (cur_w + cw > avail_w):
                    rows.append(cur_row)
                    cur_row = [(card, cw, ch)]
                    cur_w = cw + gap_x
                else:
                    cur_row.append((card, cw, ch))
                    cur_w += cw + gap_x
            if cur_row:
                rows.append(cur_row)

            cur_y = 4
            for r_cards in rows:
                row_h = max(ch for _, _, ch in r_cards)
                cur_x = 6
                for card, cw, _ in r_cards:
                    card.place(x=cur_x, y=cur_y, width=cw, height=row_h)
                    card.lift()
                    cur_x += cw + gap_x
                cur_y += row_h + gap_y

            self._ribbon_inner.pack_propagate(False)
            self._ribbon_inner.config(height=max(64, cur_y + 1))
            self._ribbon_placed = True
        except Exception:
            pass

    def _build_ui(self):
        # 1. ВКЛАДКИ ПРОЕКТОВ И ПЕРЕКЛЮЧАТЕЛЬ РЕЖИМОВ (СВЕРХУ КАК В FORK)
        top_frame = tk.Frame(self, bg="#16171a", height=40)
        top_frame.pack(side=tk.TOP, fill=tk.X)
        self.tabs_container = tk.Frame(top_frame, bg="#16171a")
        self.tabs_container.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6, pady=4)

        self.top_dropdown_menu = tk.Menu(self, tearoff=0, bg="#252730", fg="#e6edf3", activebackground="#0e639c", activeforeground="#ffffff", font=("Segoe UI", 9))
        self.top_dropdown_menu.add_command(label="➕ Открыть проект (папку)...", command=self.add_project_dialog)
        self.top_dropdown_menu.add_command(
            label="⬇️ Клонировать проект с Git (URL)...",
            command=lambda: getattr(self, "open_git_clone_dialog", self.add_project_dialog)(),
        )
        self.top_dropdown_menu.add_separator()
        self.top_dropdown_menu.add_command(label="➡️ К реализации (F12)", command=self.goto_definition_at_cursor)
        self.top_dropdown_menu.add_command(label="◀ Назад по коду (Alt+←)", command=self.navigate_back)
        self.top_dropdown_menu.add_separator()
        self.top_dropdown_menu.add_command(label="📜 Лог правок (в окне)", command=self.open_changes_log_here)
        self.top_dropdown_menu.add_command(label="↗️ Открыть лог в Windows", command=self.open_changes_log_external)
        self.top_dropdown_menu.add_command(label="↩️ Undo (отменить правку)", command=self.undo_last_apply)
        self.top_dropdown_menu.add_separator()
        self.top_dropdown_menu.add_command(label="🐙 Настройки GitHub / Git", command=self.open_github_settings_dialog)
        self.top_dropdown_menu.add_command(label="🌐 Скрипт авто-моста (Tampermonkey)", command=self.show_and_copy_browser_script)
        self.top_dropdown_menu.add_command(label="📖 Показать шпаргалку ИИ", command=self.show_cheatsheet_in_editor)
        self.top_dropdown_menu.add_command(label="🔄 Обновить файлы проекта", command=self.reload_project)
        self.top_dropdown_menu.add_separator()
        self.top_dropdown_menu.add_command(label="🔤 Шрифт крупнее (Ctrl+)", command=lambda: self._change_font_size(1))
        self.top_dropdown_menu.add_command(label="🔤 Шрифт мельче (Ctrl-)", command=lambda: self._change_font_size(-1))

        def _open_top_menu():
            bx = self.top_menu_btn.winfo_rootx()
            by = self.top_menu_btn.winfo_rooty() + self.top_menu_btn.winfo_height()
            self.top_dropdown_menu.post(bx, by)

        self.top_menu_btn = tk.Button(
            top_frame, text="☰ Меню ▾", bg="#2b2e36", fg="#e6edf3",
            activebackground="#3a3f4a", activeforeground="#ffffff",
            relief=tk.FLAT, font=("Segoe UI", 10, "bold"),
            padx=10, pady=4, command=_open_top_menu, cursor="hand2"
        )
        self.top_menu_btn.pack(side=tk.RIGHT, padx=(4, 8), pady=4)

        mode_sw = tk.Frame(top_frame, bg="#22252c", highlightbackground="#343844", highlightthickness=1)
        mode_sw.pack(side=tk.RIGHT, padx=4, pady=4)
        self.mode_code_btn = tk.Button(
            mode_sw, text="💻 Код", bg="#0e639c", fg="#ffffff", activebackground="#1177bb",
            relief=tk.FLAT, font=("Segoe UI", 10, "bold"), padx=10, pady=3,
            command=self.show_code_view, cursor="hand2"
        )
        self.mode_code_btn.pack(side=tk.LEFT)
        self.mode_git_btn = tk.Button(
            mode_sw, text="🌿 Git / Ветки", bg="#22252c", fg="#b0b8c4", activebackground="#343946",
            relief=tk.FLAT, font=("Segoe UI", 10, "bold"), padx=10, pady=3,
            command=self.show_git_fork_view, cursor="hand2"
        )
        self.mode_git_btn.pack(side=tk.LEFT)

        # 2. КОНТЕКСТНАЯ ЛЕНТА КОМАНД ПО РЕЖИМАМ (КОД / GIT) С АВТО-ПЕРЕНОСОМ
        toolbar = tk.Frame(self, bg="#1c1e23")
        self.toolbar = toolbar
        toolbar.pack(side=tk.TOP, fill=tk.X)

        ribbon_inner = tk.Frame(toolbar, bg="#1c1e23", padx=8, pady=4)
        self._ribbon_inner = ribbon_inner
        ribbon_inner.pack(side=tk.TOP, fill=tk.X)
        tk.Frame(toolbar, bg="#30343e", height=1).pack(side=tk.BOTTOM, fill=tk.X)

        self._ribbon_cards = []
        self._ribbon_reflow_id = None

        def _schedule_ribbon_reflow(e=None):
            if self._ribbon_reflow_id:
                try:
                    self.after_cancel(self._ribbon_reflow_id)
                except Exception:
                    pass
            self._ribbon_reflow_id = self.after(60, self._reflow_ribbon)

        toolbar.bind("<Configure>", _schedule_ribbon_reflow)

        card_bg = "#24272e"
        btn_sec = {"bg": "#30343e", "fg": "#e6edf3", "activebackground": "#3e4350", "activeforeground": "#ffffff"}
        bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 8, "pady": 3, "cursor": "hand2"}
        cb_st = {
            "bg": card_bg, "selectcolor": "#16181d", "activebackground": card_bg,
            "activeforeground": "#ffffff", "font": ("Segoe UI", 9, "bold"), "cursor": "hand2",
        }

        def make_ribbon_group(title: str, accent: str, mode: str = "code"):
            card = tk.Frame(ribbon_inner, bg=card_bg, highlightbackground="#333742", highlightthickness=1)
            self._ribbon_cards.append((card, mode))
            tk.Frame(card, bg=accent, height=2).pack(side=tk.TOP, fill=tk.X)
            body = tk.Frame(card, bg=card_bg, padx=5, pady=3)
            body.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
            r1 = tk.Frame(body, bg=card_bg)
            r1.pack(side=tk.TOP, fill=tk.X, pady=(0, 3))
            r2 = tk.Frame(body, bg=card_bg)
            r2.pack(side=tk.TOP, fill=tk.X)
            tk.Label(card, text=title, bg="#1f2228", fg="#9aa5b1", font=("Segoe UI", 9, "bold"), pady=2).pack(side=tk.BOTTOM, fill=tk.X)
            return r1, r2

        # Блок 1 (режим Код): ИИ-МОСТ
        g1_r1, g1_r2 = make_ribbon_group("ИИ-МОСТ", "#1f8ad6", mode="code")
        tk.Button(g1_r1, text="⚡ Применить", bg="#0e639c", fg="white", activebackground="#1479bd", command=self.apply_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g1_r1, text="📥 Копировать файлы из ответа", bg="#0f7474", fg="white", activebackground="#159191", command=self.collect_requested_files_from_clipboard, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g1_r1, text="🌐 Скрипт", command=self.show_and_copy_browser_script, **btn_sec, **bs).pack(side=tk.RIGHT)
        tk.Checkbutton(g1_r2, text="Авто-применение", variable=self.auto_apply_var, fg="#4ec9b0", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
        tk.Button(g1_r2, text="🔧 Копировать методы из ответа", bg="#1f6a8a", fg="white", activebackground="#2784ab", command=self.collect_requested_methods_from_clipboard, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Блок 2 (режим Код): КОПИРОВАНИЕ ДЛЯ ИИ
        g2_r1, g2_r2 = make_ribbon_group("КОПИРОВАНИЕ ДЛЯ ИИ", "#2ea043", mode="code")
        tk.Button(g2_r1, text="📋 Весь проект", bg="#238636", fg="white", activebackground="#2ea043", command=self.copy_project_with_prompt, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g2_r1, text="📄 Файл / класс", command=self.copy_selected_item, **btn_sec, **bs).pack(side=tk.LEFT)
        tk.Button(g2_r2, text="📖 Шпаргалка", command=self.copy_cheatsheet_only, **btn_sec, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g2_r2, text="📝 С коммитом", bg="#433866", fg="#ffffff", activebackground="#554780", command=self.copy_commit_cheatsheet_only, **bs).pack(side=tk.LEFT)

        # Блок 3 (режим Код): СБОРКА И ЗАПУСК
        g4_r1, g4_r2 = make_ribbon_group("СБОРКА И ЗАПУСК", "#d29922", mode="code")
        tk.Button(g4_r1, text="🔨 Сборка", bg="#5c5218", fg="#fff3b0", activebackground="#756820", command=self.build_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g4_r1, text="▶️ Запуск", bg="#1e6f3d", fg="#ffffff", activebackground="#278f4f", command=self.run_project, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g4_r1, text="⏹ Стоп", bg="#8c2323", fg="#ffffff", activebackground="#b02c2c", command=self.stop_project, **bs).pack(side=tk.LEFT)
        tk.Button(g4_r2, text="🔄 Обновить файлы", command=self.reload_project, **btn_sec, **bs).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Блок 3.5 (режим Код): AI STUDIO ЧАТ И БРАУЗЕР
        b_labels = [row[0] for row in self._get_browser_specs()]
        g5_r1, g5_r2 = make_ribbon_group("AI STUDIO ЧАТ", "#1f6f54", mode="code")
        self.open_chat_btn = tk.Button(g5_r1, text="🔗 Чат", command=self.open_project_chat_url, **btn_sec, **bs)
        self.open_chat_btn.pack(side=tk.LEFT, padx=(0, 4))
        self.open_chat_btn.bind("<Button-3>", self._on_open_chat_right_click)
        tk.Button(g5_r1, text="🆕 Новый чат", bg="#1f6f54", fg="white", activebackground="#29916e", command=self.start_new_ai_dialog, **bs).pack(side=tk.LEFT, padx=(0, 4))
        self.ai_tokens_lbl = tk.Label(g5_r1, text="🪙 — ток.", bg="#24272e", fg="#8b949e", font=("Consolas", 9, "bold"), padx=6, pady=2)
        self.ai_tokens_lbl.pack(side=tk.RIGHT)
        self.browser_cb = ttk.Combobox(g5_r2, textvariable=self.selected_browser_var, values=b_labels, state="readonly", width=18, font=("Segoe UI", 9))
        self.browser_cb.pack(side=tk.LEFT, padx=(0, 6))
        tk.Checkbutton(g5_r2, text="Автозапуск", variable=self.auto_launch_browser_var, fg="#9cdcfe", **cb_st).pack(side=tk.LEFT)
        self.pin_chat_slot = tk.Frame(g5_r2, bg=card_bg)
        self.pin_chat_slot.pack(side=tk.LEFT, padx=(6, 0))
        self.pin_chat_btn = tk.Button(
            self.pin_chat_slot,
            text="📌 Зафиксировать чат",
            bg="#2a2d35",
            fg="#7d8590",
            activebackground="#3b63a0",
            activeforeground="#ffffff",
            disabledforeground="#7d8590",
            command=self.pin_current_project_chat,
            **bs,
        )
        self.pin_chat_btn.bind("<Button-3>", self._on_open_chat_right_click)
        self.pin_chat_btn.pack(side=tk.LEFT)
        self.in_project_chat_lbl = tk.Label(
            self.pin_chat_slot,
            text="Вы находитесь в чате проекта",
            bg=card_bg,
            fg="#7ee787",
            font=("Segoe UI", 9, "bold"),
            padx=6,
            pady=3,
        )
        self.in_project_chat_lbl.bind("<Button-3>", self._on_open_chat_right_click)
        self._pin_chat_ui_mode = None

        # Блок 4 (режим Git / Ветки): GIT И GITHUB (FORK)
        g3_r1, g3_r2 = make_ribbon_group("GIT И GITHUB (FORK)", "#8957e5", mode="git")
        self.ribbon_git_view_btn = tk.Button(g3_r1, text="💻 Вернуться к коду", bg="#4f3d8a", fg="white", activebackground="#634dab", command=self.toggle_git_fork_view, **bs)
        self.ribbon_git_view_btn.pack(side=tk.LEFT, padx=(0, 4))
        self.git_pull_btn = tk.Button(g3_r1, text="⬇️ Pull", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=self._on_git_pull_button_click, **bs)
        self.git_pull_btn.pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g3_r1, text="🚀 Commit & Push", bg="#1f6f54", fg="#ffffff", activebackground="#29916e", command=self.open_manual_commit_dialog, **bs).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(g3_r1, text="⬇️ Clone", bg="#68217a", fg="#ffffff", activebackground="#823099", command=self.open_git_clone_dialog, **bs).pack(side=tk.LEFT)
        tk.Checkbutton(g3_r2, text="Авто-Pull", variable=self.auto_git_pull_var, fg="#9cdcfe", **cb_st).pack(side=tk.LEFT, padx=(0, 4))
        tk.Checkbutton(g3_r2, text="🏷️ Авто-Tags", variable=self.auto_git_tags_var, fg="#f2cc60", **cb_st).pack(side=tk.LEFT, padx=(0, 6))
        self.github_btn = tk.Button(g3_r2, text="🐙 GitHub", bg="#30343e", fg="#ffffff", activebackground="#3e4350", command=self.open_github_settings_dialog, **bs)
        self.github_btn.pack(side=tk.RIGHT)

        # 2.5 ПАНЕЛЬ EF CORE МИГРАЦИЙ (видна только для C# проектов с DbContext)
        self.ef_bar = tk.Frame(self, bg="#1d242d", pady=5, padx=10)
        tk.Label(self.ef_bar, text="🗄️ EF Core Контекст:", bg="#1d242d", fg="#4ec9b0", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(0, 6))
        self.ef_radios_frame = tk.Frame(self.ef_bar, bg="#1d242d")
        self.ef_radios_frame.pack(side=tk.LEFT, padx=(0, 10))

        tk.Label(self.ef_bar, text="Имя миграции (опц.):", bg="#1d242d", fg="#cccccc", font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(6, 4))
        tk.Entry(self.ef_bar, textvariable=self.mig_name_var, bg="#2d333b", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10), width=20).pack(side=tk.LEFT, ipady=3, padx=(0, 8))

        ef_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 4, "cursor": "hand2"}
        tk.Button(self.ef_bar, text="🗄️ Миграция + Update DB", bg="#1b6e78", fg="white", activebackground="#238c99", command=self.run_ef_migrate_and_update, **ef_bs).pack(side=tk.LEFT, padx=3)
        tk.Button(self.ef_bar, text="⬆️ Только Update DB", bg="#33557a", fg="white", activebackground="#416c9c", command=self.run_ef_update_only, **ef_bs).pack(side=tk.LEFT, padx=3)

        # 3. КОНТЕЙНЕР РАБОЧЕЙ ОБЛАСТИ (ПЕРЕКЛЮЧЕНИЕ МЕЖДУ РЕДАКТОРОМ КОДА И GIT FORK VIEW)
        self.workspace_container = tk.Frame(self, bg="#1e1e1e")
        self.workspace_container.pack(fill=tk.BOTH, expand=True)

        # ТРЕХКОЛОНОЧНАЯ ОБЛАСТЬ КОДА: [СЛЕВА ДЕРЕВО VS] | [ЦЕНТР КОД + ЛОГ СНИЗУ] | [СПРАВА ПОИСК ПО КЛАССАМ]
        main_paned = tk.PanedWindow(self.workspace_container, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.main_paned = main_paned
        main_paned.pack(fill=tk.BOTH, expand=True)
        main_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))

        # --- КОЛОНКА 1 (СЛЕВА): АВТО-ШАГИ НА ВСЮ ВЫСОТУ + СЧЁТЧИК ПУШЕЙ СНИЗУ ---
        left_frame = tk.Frame(main_paned, bg="#1f1f22")
        main_paned.add(left_frame, minsize=210, width=310, stretch="never")

        steps_pane = tk.Frame(left_frame, bg="#1b1c20")
        steps_pane.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        st_hdr = tk.Frame(steps_pane, bg="#252730")
        st_hdr.pack(side=tk.TOP, fill=tk.X)
        self.steps_title_lbl = tk.Label(st_hdr, text="🤖 АВТО-ШАГИ (0/0)", bg="#252730", fg="#4ec9b0", font=("Segoe UI", 10, "bold"), anchor="w", padx=8, pady=5)
        self.steps_title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.bridge_status_lbl = tk.Label(st_hdr, text="⚪ Нет моста", bg="#252730", fg="#8b949e", font=("Segoe UI", 9, "bold"), padx=6)
        self.bridge_status_lbl.pack(side=tk.RIGHT)

        st_stats_bar = tk.Frame(steps_pane, bg="#1d222b", padx=8, pady=3)
        st_stats_bar.pack(side=tk.TOP, fill=tk.X)
        self.steps_stats_lbl = tk.Label(
            st_stats_bar,
            text="🟢 Выполнено: 0  |  ⬜ Ожидает: 0",
            bg="#1d222b",
            fg="#d8dee9",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        )
        self.steps_stats_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        st_bar1 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=3)
        st_bar1.pack(side=tk.TOP, fill=tk.X)
        s_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 7, "pady": 3, "cursor": "hand2"}
        tk.Button(st_bar1, text="▶ Старт", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=self.start_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
        tk.Button(st_bar1, text="⏹ Стоп", bg="#8c2323", fg="white", activebackground="#b02c2c", command=self.stop_autopilot, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
        tk.Button(st_bar1, text="📥 Буфер", bg="#0f7474", fg="white", activebackground="#159191", command=self.import_steps_from_clipboard, **s_bs).pack(side=tk.LEFT, padx=(0, 3))
        tk.Button(st_bar1, text="📝 План", bg="#433866", fg="white", activebackground="#554780", command=self.copy_plan_prompt, **s_bs).pack(side=tk.LEFT)

        st_bar2 = tk.Frame(steps_pane, bg="#1f2127", padx=4, pady=3)
        st_bar2.pack(side=tk.TOP, fill=tk.X)
        tk.Label(st_bar2, text="Тест:", bg="#1f2127", fg="#cccccc", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=(2, 4))
        verify_cb = ttk.Combobox(
            st_bar2,
            textvariable=self.step_verify_mode_var,
            values=("Сборка + запуск", "Только сборка", "Без проверки"),
            state="readonly",
            width=15,
            font=("Segoe UI", 9),
        )
        verify_cb.pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(st_bar2, text="🗑", bg="#30343e", fg="#ffaaaa", activebackground="#4b2929", command=self._clear_all_steps, **s_bs).pack(side=tk.RIGHT)
        tk.Button(st_bar2, text="➕", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self._add_step_dialog, **s_bs).pack(side=tk.RIGHT, padx=(0, 3))

        st_bar3 = tk.Frame(steps_pane, bg="#181a20", padx=8, pady=4)
        st_bar3.pack(side=tk.TOP, fill=tk.X)
        self.project_time_lbl = tk.Label(
            st_bar3,
            text="⏱ Проект: 0с  |  Шаги: 0с",
            bg="#181a20",
            fg="#ffd166",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        )
        self.project_time_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.ai_token_warn_lbl = tk.Label(
            steps_pane,
            text="",
            bg="#5c1f1f",
            fg="#ffd6d2",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=8,
            pady=5,
            wraplength=300,
            justify=tk.LEFT,
        )

        st_scroll = ttk.Scrollbar(steps_pane)
        st_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.steps_tree = ttk.Treeview(steps_pane, yscrollcommand=st_scroll.set, show="tree")
        self.steps_tree.pack(fill=tk.BOTH, expand=True)
        st_scroll.config(command=self.steps_tree.yview)

        self.steps_tree.tag_configure("step_pending", foreground="#cccccc", font=("Segoe UI", 8))
        self.steps_tree.tag_configure("step_running", foreground="#ffd166", background="#3b3214", font=("Segoe UI", 8, "bold"))
        self.steps_tree.tag_configure("step_done", foreground="#7ee787", background="#183323", font=("Segoe UI", 8, "bold"))
        self.steps_tree.tag_configure("step_error", foreground="#ff7b72", background="#3d1c1e", font=("Segoe UI", 8, "bold"))

        self.steps_tree.bind("<<TreeviewSelect>>", self._on_step_select)
        self.steps_tree.bind("<Double-1>", self._on_step_double_click)
        self.steps_tree.bind("<Button-3>", self._on_step_right_click)

        self.steps_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        self.steps_menu.add_command(label="▶ Запустить с этого шага", command=lambda: self.start_autopilot(self._get_selected_step_index()))
        self.steps_menu.add_command(label="✏️ Редактировать шаг", command=self._on_step_double_click)
        self.steps_menu.add_separator()
        self.steps_menu.add_command(label="↻ Сбросить статус (в ожидание)", command=lambda: self._set_step_status("pending"))
        self.steps_menu.add_command(label="🟢 Отметить выполненным", command=lambda: self._set_step_status("done"))
        self.steps_menu.add_separator()
        self.steps_menu.add_command(label="⬆️ Поднять выше", command=lambda: self._move_step(-1))
        self.steps_menu.add_command(label="⬇️ Опустить ниже", command=lambda: self._move_step(1))
        self.steps_menu.add_command(label="🗑 Удалить шаг", command=self._delete_step)

        # Компактная строка внизу левой колонки: только счётчик накопленных пушей (без кнопки)
        tk.Frame(left_frame, bg="#30343e", height=1).pack(side=tk.BOTTOM, fill=tk.X)
        pq_mini_bar = tk.Frame(left_frame, bg="#1b2421", padx=8, pady=5)
        pq_mini_bar.pack(side=tk.BOTTOM, fill=tk.X)
        self.code_push_counter_lbl = tk.Label(
            pq_mini_bar,
            text="📦 Накоплено пушей: 0",
            bg="#1b2421",
            fg="#7ee787",
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )
        self.code_push_counter_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # --- КОЛОНКА 2 (ЦЕНТР): РЕДАКТОР КОДА С ПОДСВЕТКОЙ VS + НИЖНИЙ ЛОГ ---
        center_paned = tk.PanedWindow(main_paned, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.center_paned = center_paned
        main_paned.add(center_paned, minsize=400, width=830, stretch="always")
        center_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))

        editor_frame = tk.Frame(center_paned, bg="#1e1e1e")
        center_paned.add(editor_frame, minsize=240, height=540, stretch="always")

        # Одна компактная строка-заголовок + Sticky Line (без лишних кнопок, экономит место для кода)
        ed_slim = tk.Frame(editor_frame, bg="#252526")
        ed_slim.pack(side=tk.TOP, fill=tk.X)
        self.view_mode_lbl = tk.Label(
            ed_slim, text="🤖 Шпаргалка для ИИ", bg="#252526", fg="#569cd6",
            font=("Segoe UI", 8, "bold"), padx=8, pady=3, anchor="w"
        )
        self.view_mode_lbl.pack(side=tk.LEFT)
        self.sticky_var = tk.StringVar(value="")
        self.sticky_btn = tk.Button(
            ed_slim, textvariable=self.sticky_var,
            bg="#252526", fg="#dcdcaa", activebackground="#33333a", activeforeground="#ffffff",
            relief=tk.FLAT, anchor="w", font=("Consolas", 8, "bold"),
            padx=8, pady=2, cursor="hand2", command=self.on_sticky_click
        )
        self.sticky_btn.pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Frame(editor_frame, bg="#333640", height=1).pack(side=tk.TOP, fill=tk.X)

        ed_scroll_y = ttk.Scrollbar(editor_frame)
        ed_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.ed_scroll_y = ed_scroll_y
        ed_scroll_x = ttk.Scrollbar(editor_frame, orient=tk.HORIZONTAL)
        ed_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.editor = tk.Text(editor_frame, bg="#1e1e1e", fg="#dcdcdc", insertbackground="white", font=("Consolas", 11), relief=tk.FLAT, padx=10, pady=8, yscrollcommand=self._on_editor_yscroll, xscrollcommand=ed_scroll_x.set, wrap=tk.WORD)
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
        self.editor.tag_configure("step_ed_done_hdr", foreground="#7ee787", background="#153524", font=("Segoe UI", 10, "bold"))
        self.editor.tag_configure("step_ed_done_body", foreground="#e6f7ea", background="#12261c", font=("Segoe UI", 10))
        self.editor.tag_configure("step_ed_run_hdr", foreground="#ffe066", background="#453710", font=("Segoe UI", 10, "bold"))
        self.editor.tag_configure("step_ed_run_body", foreground="#fff7d6", background="#2d240c", font=("Segoe UI", 10))
        self.editor.tag_configure("step_ed_phase", foreground="#ffcf56", background="#2d240c", font=("Segoe UI", 9, "bold"))
        self.editor.tag_configure("step_ed_err_hdr", foreground="#ff857d", background="#4d1d21", font=("Segoe UI", 10, "bold"))
        self.editor.tag_configure("step_ed_err_body", foreground="#ffd6d2", background="#331619", font=("Segoe UI", 10))
        self.editor.tag_configure("step_ed_pend_hdr", foreground="#9cdcfe", background="#262933", font=("Segoe UI", 10, "bold"))
        self.editor.tag_configure("step_ed_pend_body", foreground="#d8dee9", background="#1f2128", font=("Segoe UI", 10))
        self.editor.tag_configure("step_ed_meta", foreground="#94a3b8", font=("Consolas", 9))
        self.editor.tag_configure("step_ed_lbl_task", foreground="#6ec1ff", font=("Segoe UI", 9, "bold"))
        self.editor.tag_configure("step_ed_lbl_meth", foreground="#d8a0df", font=("Segoe UI", 9, "bold"))
        self.editor.tag_configure("step_ed_lbl_file", foreground="#4ec9b0", font=("Segoe UI", 9, "bold"))
        self.editor.tag_configure("step_ed_lbl_err", foreground="#ff6b6b", background="#331619", font=("Segoe UI", 9, "bold"))
        self.editor.tag_configure("step_ed_file_val", foreground="#7ee787", font=("Consolas", 9, "bold"))
        self.editor.tag_configure("step_ed_cls_val", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
        self.editor.tag_configure("step_ed_meth_val", foreground="#dcdcaa", font=("Consolas", 9, "bold"))
        self.editor.tag_configure("step_ed_sep", foreground="#6e7681", font=("Consolas", 9))
        self.editor.tag_configure("step_ed_div", foreground="#303644", font=("Consolas", 8))

        # Нижняя область: слева Лог/Консоль, справа Ошибки проекта (как в Visual Studio)
        bottom_paned = tk.PanedWindow(center_paned, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.bottom_paned = bottom_paned
        center_paned.add(bottom_paned, minsize=120, height=220, stretch="never")

        # --- Слева снизу: Вкладки Лог / Сборка / Запуск ---
        log_frame = tk.Frame(bottom_paned, bg="#181818")
        bottom_paned.add(log_frame, minsize=220, width=420, stretch="always")

        log_top = tk.Frame(log_frame, bg="#252526")
        log_top.pack(side=tk.TOP, fill=tk.X)

        self._active_log_tab = "log"
        self._log_tab_btns = {}
        tab_defs = (
            ("log", "📊 Лог"),
            ("build", "🔨 Сборка"),
            ("run", "▶️ Запуск"),
        )
        for tab_key, tab_lbl in tab_defs:
            tb = tk.Button(
                log_top,
                text=tab_lbl,
                bg="#23252a",
                fg="#9aa5b1",
                activebackground="#343844",
                activeforeground="#ffffff",
                relief=tk.FLAT,
                font=("Segoe UI", 8, "bold"),
                padx=7,
                pady=3,
                cursor="hand2",
                command=lambda k=tab_key: self._switch_log_tab(k),
            )
            tb.pack(side=tk.LEFT, padx=(0, 1))
            self._log_tab_btns[tab_key] = tb

        tk.Button(
            log_top, text="🧹", bg="#3a3d41", fg="#cccccc", relief=tk.FLAT,
            font=("Segoe UI", 9), padx=6, pady=2, command=self.clear_log, cursor="hand2"
        ).pack(side=tk.RIGHT, padx=4, pady=2)

        log_body = tk.Frame(log_frame, bg="#181818")
        log_body.pack(fill=tk.BOTH, expand=True)

        self._log_panes = {}
        self._log_boxes = {}

        def _make_log_pane(tab_key: str, bg_color: str) -> tk.Text:
            pane = tk.Frame(log_body, bg=bg_color)
            sc = ttk.Scrollbar(pane)
            sc.pack(side=tk.RIGHT, fill=tk.Y)
            txt = tk.Text(
                pane, bg=bg_color, fg="#cccccc", font=("Consolas", 9),
                relief=tk.FLAT, padx=8, pady=6, yscrollcommand=sc.set, wrap=tk.WORD
            )
            txt.pack(fill=tk.BOTH, expand=True)
            sc.config(command=txt.yview)
            txt.tag_configure("log_head", foreground="#569cd6", font=("Consolas", 9, "bold"))
            txt.tag_configure("log_ok", foreground="#4ec9b0")
            txt.tag_configure("log_info", foreground="#9cdcfe")
            txt.tag_configure("log_err", foreground="#f48771", font=("Consolas", 9, "bold"))
            txt.tag_configure("log_reason", foreground="#dcdcaa")
            self._log_panes[tab_key] = pane
            self._log_boxes[tab_key] = txt
            return txt

        self.log_box = _make_log_pane("log", "#181818")
        self.build_log_box = _make_log_pane("build", "#191915")
        self.run_log_box = _make_log_pane("run", "#151918")
        self._switch_log_tab("log")

        # --- Справа снизу: Ошибки сборки/запуска (с полным описанием и копированием для ИИ) ---
        err_frame = tk.Frame(bottom_paned, bg="#1a1414")
        bottom_paned.add(err_frame, minsize=220, width=410, stretch="always")

        err_top = tk.Frame(err_frame, bg="#3a1d1d")
        err_top.pack(side=tk.TOP, fill=tk.X)
        self.err_title_lbl = tk.Label(err_top, text="🔴 ОШИБКИ (0)", bg="#3a1d1d", fg="#ffb3a7",
                                      font=("Segoe UI", 10, "bold"), padx=8, pady=4)
        self.err_title_lbl.pack(side=tk.LEFT)
        tk.Button(err_top, text="🧹", bg="#4f2929", fg="#ffcccc", relief=tk.FLAT, font=("Segoe UI", 9), padx=6, pady=2,
                  command=self.clear_errors, cursor="hand2").pack(side=tk.RIGHT, padx=(2, 4), pady=2)
        tk.Button(err_top, text="📋 Для ИИ", bg="#9c2b2b", fg="white",
                  activebackground="#bd3535", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=8, pady=2,
                  command=self.copy_all_errors_for_ai, cursor="hand2").pack(side=tk.RIGHT, padx=4, pady=2)

        err_scroll = ttk.Scrollbar(err_frame)
        err_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.err_box = tk.Text(err_frame, bg="#1a1414", fg="#f0d0d0", font=("Consolas", 9), relief=tk.FLAT, padx=8,
                               pady=6, yscrollcommand=err_scroll.set, wrap=tk.WORD)
        self.err_box.pack(fill=tk.BOTH, expand=True)
        err_scroll.config(command=self.err_box.yview)

        self.err_box.tag_configure("err_code", foreground="#ff6b6b", font=("Consolas", 9, "bold"))
        self.err_box.tag_configure("err_file", foreground="#4ec9b0", underline=True, font=("Consolas", 9, "bold"))
        self.err_box.tag_configure("err_msg", foreground="#f4d0cc")
        self.err_box.tag_configure("err_ok", foreground="#4ec9b0", font=("Consolas", 9, "bold"))

        # --- КОЛОНКА 3 (СПРАВА): СВЕРХУ ПОИСК ПО КЛАССАМ, СНИЗУ ОБОЗРЕВАТЕЛЬ РЕШЕНИЙ ---
        right_frame = tk.Frame(main_paned, bg="#252526")
        main_paned.add(right_frame, minsize=200, width=320, stretch="never")

        self.right_paned = tk.PanedWindow(right_frame, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.right_paned.pack(fill=tk.BOTH, expand=True)
        self.right_paned.bind("<ButtonRelease-1>", lambda e: self.after(60, self._on_sash_dragged))

        # Верх правой колонки: Поиск по классам
        search_pane = tk.Frame(self.right_paned, bg="#252526")
        self.right_paned.add(search_pane, minsize=160, height=310, stretch="never")

        tk.Label(search_pane, text="🔍 ПОИСК ПО КЛАССАМ", bg="#2d2d30", fg="#4ec9b0", font=("Segoe UI", 10, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)

        s_box = tk.Frame(search_pane, bg="#252526", padx=8, pady=6)
        s_box.pack(side=tk.TOP, fill=tk.X)

        self.search_entry = tk.Entry(s_box, textvariable=self.search_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Segoe UI", 11))
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 4))
        self.search_var.trace_add("write", lambda *_: self.schedule_class_search())

        tk.Button(s_box, text="✕", bg="#3e3e42", fg="white", relief=tk.FLAT, font=("Segoe UI", 10), padx=7, pady=3, command=lambda: self.search_var.set(""), cursor="hand2").pack(side=tk.RIGHT)

        opt_frame = tk.Frame(search_pane, bg="#252526", padx=6, pady=2)
        opt_frame.pack(side=tk.TOP, fill=tk.X)
        cb_st_r = {"bg": "#252526", "selectcolor": "#1e1e1e", "activebackground": "#252526", "font": ("Segoe UI", 9, "bold"), "cursor": "hand2"}

        tk.Checkbutton(opt_frame, text="Aa", variable=self.search_case_var, fg="#9cdcfe", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st_r).pack(side=tk.LEFT, padx=(0, 4))
        tk.Checkbutton(opt_frame, text="Целиком", variable=self.search_whole_var, fg="#dcdcaa", activeforeground="#ffffff", command=self.on_search_options_changed, **cb_st_r).pack(side=tk.LEFT, padx=4)
        tk.Checkbutton(opt_frame, text="✨ Умный", variable=self.smart_search_var, fg="#4ec9b0", activeforeground="#7ee787", **cb_st_r).pack(side=tk.LEFT, padx=4)

        self.search_count_lbl = tk.Label(search_pane, text="Введите слово или 2x клик по слову в коде", bg="#252526", fg="#bbbbbb", font=("Segoe UI", 9), anchor="w", padx=10)
        self.search_count_lbl.pack(side=tk.TOP, fill=tk.X, pady=(2, 4))

        tk.Button(search_pane, text="📋 Копировать выбранный класс (для ИИ)", bg="#0e639c", fg="white", activebackground="#1177bb", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), pady=5, command=self.copy_selected_search_class, cursor="hand2").pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=6)

        s_scroll = ttk.Scrollbar(search_pane)
        s_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.search_tree = ttk.Treeview(search_pane, style="Search.Treeview", yscrollcommand=s_scroll.set, show="tree")
        self.search_tree.pack(fill=tk.BOTH, expand=True, padx=(6, 0), pady=2)
        s_scroll.config(command=self.search_tree.yview)

        self.search_tree.tag_configure("cls_hit", foreground="#4ec9b0", font=("Consolas", 9, "bold"))
        self.search_tree.tag_configure("cls_path", foreground="#888888", font=("Segoe UI", 8))
        self.search_tree.tag_configure("cls_group", foreground="#dcdcaa", font=("Segoe UI", 8, "bold"))
        self.search_tree.tag_configure("cls_link", foreground="#9cdcfe", font=("Consolas", 8))
        self.search_tree.bind("<<TreeviewSelect>>", self.on_search_class_click)

        # Низ правой колонки: Обозреватель решений Visual Studio
        tree_pane = tk.Frame(self.right_paned, bg="#1f1f22")
        self.right_paned.add(tree_pane, minsize=160, height=370, stretch="always")

        tk.Label(tree_pane, text="Обозреватель решений", bg="#2d2d30", fg="#dcdcdc", font=("Segoe UI", 10, "bold"), anchor="w", padx=10, pady=6).pack(side=tk.TOP, fill=tk.X)

        tree_scroll = ttk.Scrollbar(tree_pane)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree = ttk.Treeview(tree_pane, yscrollcommand=tree_scroll.set, show="tree")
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

        # Встроенный Fork-интерфейс просмотра веток и графа коммитов
        self._build_git_fork_view()

        # Статус-бар
        self.status_var = tk.StringVar(value="Готов к работе! Вводите слово в поиске справа, чтобы найти нужные классы.")
        self.status_lbl = tk.Label(self, textvariable=self.status_var, bg="#007acc", fg="white", font=("Segoe UI", 10), anchor="w", padx=10, pady=3)
        self.status_lbl.pack(side=tk.BOTTOM, fill=tk.X)

        self.after(60, lambda: self._reflow_ribbon(force=True))
        self.show_cheatsheet_in_editor()

    # ================= КЭШ И ПЕРЕЗАГРУЗКА ПРОЕКТА =================
    def reload_project(self):
        self.files_cache.clear()
        self.struct_cache.clear()
        self._skeleton_cache.clear()
        if self.active_project and os.path.isdir(self.active_project):
            self._sync_project_repo_stats(
                self.active_project,
                write_if_missing=False,
                write_if_changed=True,
                save_cfg=True,
            )
            for root, dirs, files in os.walk(self.active_project):
                dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith('.')]
                for file in sorted(files):
                    if file in IGNORE_FILES or file == self.PROJECT_STATS_FILE or not file.lower().endswith(CODE_EXTS):
                        continue
                    abs_p = os.path.join(root, file)
                    try:
                        if os.path.getsize(abs_p) > MAX_FILE_SIZE:
                            continue
                        rel_p = os.path.relpath(abs_p, self.active_project).replace('\\', '/')
                        content = read_text_file_smart(abs_p)
                        self.files_cache[rel_p] = content
                        ext = os.path.splitext(rel_p)[1].lower()
                        if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
                            try:
                                self.struct_cache[rel_p] = parse_code_structure(content, ext)
                            except Exception:
                                self.struct_cache[rel_p] = []
                    except Exception:
                        pass
        self.refresh_tree()
        self.run_class_search()
        self._refresh_ef_contexts_bar()
        if hasattr(self, "_update_step_time_headers"):
            self._update_step_time_headers()
        if hasattr(self, "_refresh_project_chat_ui"):
            self._refresh_project_chat_ui()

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

        for rel_path, content in self.files_cache.items():
            short_file = os.path.basename(rel_path)
            name_matched = bool(q_rx and (q_rx.search(short_file) or q_rx.search(rel_path)))
            content_matched = bool(q_rx and q_rx.search(content))

            if q_rx and not name_matched and not content_matched:
                continue

            lines = content.split('\n')
            classes = self.struct_cache.get(rel_path, [])
            matched_any_class = False

            # 1. Если запрос совпал с именем файла (например, Program.cs или Index.cshtml) — показываем сам файл
            if name_matched:
                file_hits = [
                    (ln, lines[ln - 1].strip())
                    for ln in range(1, len(lines) + 1)
                    if q_rx.search(lines[ln - 1])
                ]
                first_ln = file_hits[0][0] if file_hits else 1
                found_count += 1
                f_node = self.search_tree.insert(
                    "", tk.END,
                    text=f"📄 {short_file} — {rel_path}",
                    values=(rel_path, 1, len(lines), first_ln, short_file),
                    open=False, tags=("cls_hit",)
                )
                for ln, snippet in file_hits[:15]:
                    short_snip = snippet if len(snippet) <= 46 else snippet[:43] + "..."
                    self.search_tree.insert(
                        f_node, tk.END,
                        text=f"🔗 стр. {ln}: {short_snip}",
                        values=(rel_path, 1, len(lines), ln, short_file),
                        tags=("cls_link",)
                    )

            # 2. Ищем совпадения по классам внутри файла
            for cls in classes:
                cls_code = "\n".join(lines[cls['start'] - 1:cls['end']])
                hit_lines = []
                if not q_rx:
                    first_hit_ln = cls['start']
                else:
                    if not name_matched and not q_rx.search(cls['raw_name']) and not q_rx.search(cls_code):
                        continue
                    hit_lines = [
                        (ln, lines[ln - 1].strip())
                        for ln in range(cls['start'], min(cls['end'] + 1, len(lines) + 1))
                        if q_rx.search(lines[ln - 1])
                    ]
                    first_hit_ln = hit_lines[0][0] if hit_lines else cls['start']

                matched_any_class = True
                found_count += 1
                badge = f" ({len(hit_lines)} совп.)" if q_rx and hit_lines else ""

                cls_node = self.search_tree.insert(
                    "", tk.END,
                    text=f"📦 {cls['raw_name']}{badge} — {short_file}",
                    values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                    open=False, tags=("cls_hit",)
                )
                self.search_tree.insert(
                    cls_node, tk.END,
                    text=f"📄 {rel_path} (стр. {cls['start']}-{cls['end']})",
                    values=(rel_path, cls['start'], cls['end'], first_hit_ln, cls['raw_name']),
                    tags=("cls_path",)
                )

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

            # 3. Если слово найдено внутри файла без классов (Program.cs, .cshtml, .json) и имя файла ещё не выводилось
            if q_rx and content_matched and not matched_any_class and not name_matched:
                file_hits = [
                    (ln, lines[ln - 1].strip())
                    for ln in range(1, len(lines) + 1)
                    if q_rx.search(lines[ln - 1])
                ]
                first_ln = file_hits[0][0] if file_hits else 1
                found_count += 1
                badge = f" ({len(file_hits)} совп.)" if file_hits else ""
                f_node = self.search_tree.insert(
                    "", tk.END,
                    text=f"📄 {short_file}{badge} — {rel_path}",
                    values=(rel_path, 1, len(lines), first_ln, short_file),
                    open=False, tags=("cls_hit",)
                )
                links_parent = (
                    self.search_tree.insert(
                        f_node, tk.END,
                        text=f"📂 Ссылки в файле ({len(file_hits)} шт.)",
                        values=(rel_path, 1, len(lines), first_ln, short_file),
                        open=False, tags=("cls_group",)
                    )
                    if len(file_hits) > 4 else f_node
                )
                for ln, snippet in file_hits:
                    short_snip = snippet if len(snippet) <= 46 else snippet[:43] + "..."
                    self.search_tree.insert(
                        links_parent, tk.END,
                        text=f"🔗 стр. {ln}: {short_snip}",
                        values=(rel_path, 1, len(lines), ln, short_file),
                        tags=("cls_link",)
                    )

        if query:
            self.search_count_lbl.config(text=f"Найдено по «{query}»: {found_count} шт.",
                                         fg="#4ec9b0" if found_count else "#f48771")
        else:
            self.search_count_lbl.config(text=f"Все классы проекта: {found_count} шт. (введите имя файла или слово)",
                                         fg="#999999")
            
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
        if self.active_view_mode != "code":
            self.show_code_view()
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

        self.editor.config(wrap=tk.NONE)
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
    def _detect_ctrl_action(self, event) -> str:
        ks = (getattr(event, "keysym", "") or "").lower()
        kc = getattr(event, "keycode", 0)
        if os.name == "nt":
            kc_map = {67: "copy", 86: "paste", 88: "cut", 65: "select_all", 90: "undo", 89: "redo"}
            if kc in kc_map:
                return kc_map[kc]
        ks_map = {
            "c": "copy", "cyrillic_es": "copy", "с": "copy",
            "v": "paste", "cyrillic_em": "paste", "м": "paste",
            "x": "cut", "cyrillic_che": "cut", "ч": "cut",
            "a": "select_all", "cyrillic_ef": "select_all", "ф": "select_all",
            "z": "undo", "cyrillic_ya": "undo", "я": "undo",
            "y": "redo", "cyrillic_en": "redo", "н": "redo",
        }
        return ks_map.get(ks, "")

    def _is_widget_readonly_or_disabled(self, w) -> bool:
        try:
            if hasattr(w, "instate"):
                return bool(w.instate(["disabled"]) or w.instate(["readonly"]))
            return str(w.cget("state")).lower() in ("disabled", "readonly")
        except Exception:
            return False

    def _apply_widget_ctrl_action(self, w, action: str):
        if action == "copy":
            if w is self.editor:
                return self.copy_editor_selection()
            try:
                if isinstance(w, tk.Text):
                    txt = w.get("sel.first", "sel.last")
                    if txt:
                        self.set_clipboard(txt)
                elif isinstance(w, (tk.Entry, ttk.Entry)):
                    if w.selection_present():
                        first = w.index("sel.first")
                        last = w.index("sel.last")
                        self.set_clipboard(w.get()[first:last])
                else:
                    w.event_generate("<<Copy>>")
            except tk.TclError:
                pass
            return "break"

        if action == "select_all":
            try:
                if isinstance(w, tk.Text):
                    w.tag_add("sel", "1.0", "end-1c")
                    w.mark_set("insert", "end-1c")
                    w.see("insert")
                elif isinstance(w, (tk.Entry, ttk.Entry)):
                    w.selection_range(0, tk.END)
                    w.icursor(tk.END)
            except tk.TclError:
                pass
            return "break"

        if self._is_widget_readonly_or_disabled(w):
            return "break"

        if action == "paste":
            clip = self.get_clipboard()
            if not clip:
                return "break"
            try:
                if isinstance(w, tk.Text):
                    try:
                        w.delete("sel.first", "sel.last")
                    except tk.TclError:
                        pass
                    w.insert("insert", clip)
                    w.see("insert")
                elif isinstance(w, (tk.Entry, ttk.Entry)):
                    if w.selection_present():
                        w.delete("sel.first", "sel.last")
                    w.insert("insert", clip)
            except tk.TclError:
                pass
            return "break"

        if action == "cut":
            try:
                if isinstance(w, tk.Text):
                    txt = w.get("sel.first", "sel.last")
                    if txt:
                        self.set_clipboard(txt)
                        w.delete("sel.first", "sel.last")
                elif isinstance(w, (tk.Entry, ttk.Entry)):
                    if w.selection_present():
                        first = w.index("sel.first")
                        last = w.index("sel.last")
                        self.set_clipboard(w.get()[first:last])
                        w.delete(first, last)
            except tk.TclError:
                pass
            return "break"

        if action == "undo":
            try:
                w.event_generate("<<Undo>>")
            except tk.TclError:
                pass
            return "break"

        if action == "redo":
            try:
                w.event_generate("<<Redo>>")
            except tk.TclError:
                pass
            return "break"

        return None

    def _on_global_ctrl_key(self, event):
        w = getattr(event, "widget", None)
        if not w or w is self.editor or not isinstance(w, (tk.Text, tk.Entry, ttk.Entry)):
            return None
        if (event.state & 0x0001) or (os.name == "nt" and (event.state & 0x20000)):
            return None
        action = self._detect_ctrl_action(event)
        if not action:
            return None
        ks = (getattr(event, "keysym", "") or "").lower()
        # На английской раскладке штатные привязки Tk уже отработали c/v/x/z/y до bind_all
        if action != "select_all" and ks in ("c", "v", "x", "z", "y"):
            return None
        return self._apply_widget_ctrl_action(w, action)

    def on_editor_ctrl_key(self, event):
        if (event.state & 0x0001) or (os.name == "nt" and (event.state & 0x20000)):
            return None
        action = self._detect_ctrl_action(event)
        if not action:
            return None
        ks = (getattr(event, "keysym", "") or "").lower()
        if action in ("copy", "select_all"):
            return self._apply_widget_ctrl_action(self.editor, action)
        if ks in ("v", "x", "z", "y"):
            return None
        return self._apply_widget_ctrl_action(self.editor, action)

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
        legacy_push, legacy_pull, legacy_tags = False, True, False
        self._suppress_pref_save = True
        try:
            if os.path.exists(CONFIG_FILE):
                try:
                    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                        d = json.load(f)
                        self.projects = [p for p in d.get("projects", []) if os.path.isdir(p)]
                        self.active_project = d.get("active")
                        self.auto_apply_var.set(d.get("auto_apply", True))
                        self.apply_ctx_filter_to_all_var.set(d.get("apply_ctx_filter_to_all", True))
                        self.plan_only_heavy_var.set(bool(d.get("plan_only_heavy", True)))
                        saved_ht = re.sub(r'\D', '', str(d.get("plan_heavy_thresh", "600")))
                        if saved_ht and int(saved_ht) >= 1:
                            self.plan_heavy_thresh_var.set(saved_ht)
                        raw_chat_urls = d.get("project_chat_urls", {})
                        if isinstance(raw_chat_urls, dict):
                            self._project_chat_urls = {
                                self._norm_proj_key(k): str(v).strip()
                                for k, v in raw_chat_urls.items()
                                if isinstance(v, str) and str(v).strip().startswith("http")
                            }
                        raw_chat_pinned = d.get("project_chat_pinned", {})
                        if isinstance(raw_chat_pinned, dict):
                            self._project_chat_pinned = {}
                            for k, v in raw_chat_pinned.items():
                                pk = self._norm_proj_key(k)
                                if bool(v) and pk in self._project_chat_urls:
                                    self._project_chat_pinned[pk] = True
                        raw_chat_counters = d.get("project_chat_counters", {})
                        if isinstance(raw_chat_counters, dict):
                            self._project_chat_counters = {}
                            for k, v in raw_chat_counters.items():
                                try:
                                    num = int(v)
                                    if num >= 0:
                                        self._project_chat_counters[self._norm_proj_key(k)] = num
                                except Exception:
                                    pass
                        raw_chat_titles = d.get("project_chat_titles", {})
                        if isinstance(raw_chat_titles, dict):
                            self._project_chat_titles = {}
                            for k, v in raw_chat_titles.items():
                                pk = self._norm_proj_key(k)
                                if isinstance(v, dict):
                                    cleaned_titles = {}
                                    for u, t in v.items():
                                        if not isinstance(u, str) or not isinstance(t, str):
                                            continue
                                        nu = self._normalize_chat_url(u)
                                        ct = t.strip()
                                        if nu.startswith("http") and ct:
                                            cleaned_titles[nu] = ct
                                    if cleaned_titles:
                                        self._project_chat_titles[pk] = cleaned_titles
                        saved_browser = str(d.get("selected_browser", "Авто (по умолчанию)")).strip()
                        valid_browsers = {row[0] for row in self._get_browser_specs()}
                        self.selected_browser_var.set(saved_browser if saved_browser in valid_browsers else "Авто (по умолчанию)")
                        self.auto_launch_browser_var.set(bool(d.get("auto_launch_browser", True)))
                        self.apply_ctx_filter_to_all_var.set(d.get("apply_ctx_filter_to_all", True))
                        self.apply_ctx_filter_to_all_var.set(d.get("apply_ctx_filter_to_all", True))
                        self.apply_ctx_filter_to_all_var.set(d.get("apply_ctx_filter_to_all", True))
                        legacy_push = bool(d.get("auto_git_push", False))
                        legacy_pull = bool(d.get("auto_git_pull", True))
                        legacy_tags = bool(d.get("auto_git_tags", False))
                        raw_prefs = d.get("project_git_prefs", {})
                        if isinstance(raw_prefs, dict):
                            self._project_git_prefs = {
                                self._norm_proj_key(k): dict(v)
                                for k, v in raw_prefs.items()
                                if isinstance(v, dict)
                            }
                        raw_steps = d.get("project_steps", {})
                        if isinstance(raw_steps, dict):
                            self._project_steps = {}
                            for k, st_list in raw_steps.items():
                                if isinstance(st_list, list):
                                    cleaned = []
                                    for st in st_list:
                                        if isinstance(st, dict) and st.get("title"):
                                            sc = dict(st)
                                            if sc.get("status") == "running":
                                                sc["status"] = "pending"
                                            cleaned.append(sc)
                                    self._project_steps[self._norm_proj_key(k)] = cleaned
                        raw_pushes = d.get("project_pending_pushes", {})
                        if isinstance(raw_pushes, dict):
                            self._project_pending_pushes = {
                                self._norm_proj_key(k): [dict(it) for it in v if isinstance(it, dict) and it.get("title")]
                                for k, v in raw_pushes.items()
                                if isinstance(v, list)
                            }
                        raw_plan_excl = d.get("project_plan_excluded", {})
                        if isinstance(raw_plan_excl, dict):
                            self._project_plan_excluded = {}
                            for k, v in raw_plan_excl.items():
                                if isinstance(v, dict):
                                    self._project_plan_excluded[self._norm_proj_key(k)] = {
                                        "files": [str(x) for x in v.get("files", []) if isinstance(x, str) and x],
                                        "dirs": [str(x) for x in v.get("dirs", []) if isinstance(x, str)],
                                    }
                        raw_plan_excl = d.get("project_plan_excluded", {})
                        if isinstance(raw_plan_excl, dict):
                            self._project_plan_excluded = {}
                            for k, v in raw_plan_excl.items():
                                if isinstance(v, dict):
                                    self._project_plan_excluded[self._norm_proj_key(k)] = {
                                        "files": [str(x) for x in v.get("files", []) if x],
                                        "dirs": [str(x) for x in v.get("dirs", []) if x],
                                    }
                        raw_plan_excl = d.get("project_plan_excluded", {})
                        if isinstance(raw_plan_excl, dict):
                            self._project_plan_excluded = {}
                            for k, v in raw_plan_excl.items():
                                if isinstance(v, dict):
                                    self._project_plan_excluded[self._norm_proj_key(k)] = {
                                        "files": [str(x) for x in v.get("files", []) if x],
                                        "dirs": [str(x) for x in v.get("dirs", []) if x],
                                    }
                        raw_plan_excl = d.get("project_plan_excluded", {})
                        if isinstance(raw_plan_excl, dict):
                            self._project_plan_excluded = {}
                            for k, v in raw_plan_excl.items():
                                if isinstance(v, dict):
                                    self._project_plan_excluded[self._norm_proj_key(k)] = {
                                        "files": [str(x) for x in v.get("files", []) if x],
                                        "dirs": [str(x) for x in v.get("dirs", []) if x],
                                    }
                        saved_cid = str(d.get("stats_client_id", "") or "").strip()
                        if saved_cid:
                            self._stats_client_id = saved_cid
                        else:
                            self._get_stats_client_id()
                        raw_times = d.get("project_total_time_sec", {})
                        if isinstance(raw_times, dict):
                            self._project_total_time_sec = {
                                self._norm_proj_key(k): max(0.0, float(v))
                                for k, v in raw_times.items()
                                if isinstance(v, (int, float)) and not isinstance(v, bool)
                            }
                        raw_time_hosts = d.get("project_time_by_host", {})
                        if isinstance(raw_time_hosts, dict):
                            self._project_time_by_host = {}
                            for k, v in raw_time_hosts.items():
                                pk = self._norm_proj_key(k)
                                if not pk or not isinstance(v, dict):
                                    continue
                                cleaned_hosts = {}
                                for hid, sec_val in v.items():
                                    if not isinstance(hid, str) or isinstance(sec_val, bool):
                                        continue
                                    chid = hid.strip()
                                    if chid and isinstance(sec_val, (int, float)):
                                        cleaned_hosts[chid] = round(max(0.0, float(sec_val)), 2)
                                if cleaned_hosts:
                                    self._project_time_by_host[pk] = cleaned_hosts
                        raw_chat_tokens = d.get("project_chat_tokens", {})
                        if isinstance(raw_chat_tokens, dict):
                            self._project_chat_tokens = {}
                            for k, v in raw_chat_tokens.items():
                                pk = self._norm_proj_key(k)
                                if not pk or not isinstance(v, dict):
                                    continue
                                cleaned_tok = {}
                                for u, t_val in v.items():
                                    if not isinstance(u, str) or isinstance(t_val, bool):
                                        continue
                                    nu = self._normalize_chat_url(u)
                                    try:
                                        tv = int(t_val)
                                    except Exception:
                                        continue
                                    if nu.startswith("http") and tv > 0 and self._is_permanent_aistudio_chat_url(nu):
                                        cleaned_tok[nu] = max(cleaned_tok.get(nu, 0), tv)
                                if cleaned_tok:
                                    self._project_chat_tokens[pk] = cleaned_tok
                        raw_total_tokens = d.get("project_total_tokens", {})
                        if isinstance(raw_total_tokens, dict):
                            self._project_total_tokens = {}
                            for k, v in raw_total_tokens.items():
                                pk = self._norm_proj_key(k)
                                if not pk or isinstance(v, bool):
                                    continue
                                try:
                                    tv = int(v)
                                    if tv >= 0:
                                        self._project_total_tokens[pk] = tv
                                except Exception:
                                    pass
                        for pk, cmap in self._get_project_chat_tokens_map().items():
                            c_sum = sum(cmap.values())
                            tot_map = self._get_project_total_tokens_map()
                            if c_sum > int(tot_map.get(pk, 0) or 0):
                                tot_map[pk] = c_sum
                        v_mode = d.get("step_verify_mode", "Сборка + запуск")
                        if v_mode in ("Сборка + запуск", "Только сборка", "Без проверки"):
                            self.step_verify_mode_var.set(v_mode)
                        saved_fs = d.get("ui_font_size", 11)
                        if isinstance(saved_fs, (int, float)):
                            self.ui_font_size_var.set(max(8, min(18, int(saved_fs))))
                        self.search_case_var.set(d.get("search_case", False))
                        self.search_whole_var.set(d.get("search_whole", False))
                        self.smart_search_var.set(d.get("smart_search", True))
                        self._saved_contexts = d.get("selected_contexts", {})
                        self.github_auth_mode = d.get("github_auth_mode", "browser")
                        self.github_token = d.get("github_token", "")
                        self.github_user = d.get("github_user", "")
                        self.github_email = d.get("github_email", "")
                        self._saved_layout = {
                            "geometry": d.get("geometry"),
                            "zoomed": d.get("zoomed", False),
                            "left_width": d.get("left_width", 300),
                            "right_width": d.get("right_width", 310),
                            "log_height": d.get("log_height", 210),
                            "push_queue_height": d.get("push_queue_height", d.get("steps_height", 260)),
                            "tree_height": d.get("tree_height", 360),
                        }
                except Exception:
                    pass
        finally:
            self._suppress_pref_save = False

        if not self.projects:
            self.projects.append(cur)
        if not self.active_project or self.active_project not in self.projects:
            self.active_project = self.projects[0]

        self._load_project_git_prefs(self.active_project, legacy_push, legacy_pull, legacy_tags)
        self._apply_font_scale()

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

        for p in self.projects:
            if p != self.active_project and os.path.isdir(p):
                self._sync_project_repo_stats(p, write_if_missing=False, write_if_changed=False, save_cfg=False)
        self._render_project_tabs()
        self.reload_project()
        self._refresh_steps_tree()
        self._refresh_pending_pushes_tree()
        self._refresh_project_chat_ui()
        self.after(120, self._restore_sashes)
        self.after(400, self._restore_sashes)
        self.after(200, lambda: self._reflow_ribbon(force=True))

    def _on_window_configure(self, event):
        if event.widget is not self:
            return
        if self._resize_after_id:
            self.after_cancel(self._resize_after_id)

        def _after_resize():
            self._reflow_ribbon()
            if self._layout_restored:
                self._restore_sashes()

        self._resize_after_id = self.after(80, _after_resize)

    def _on_sash_dragged(self):
        """Запоминаем ширину/высоту панелей ТОЛЬКО когда пользователь сам двигает разделитель."""
        if self.active_view_mode != "code" or not self._layout_restored or self.winfo_width() <= 500:
            return
        try:
            total_w = self.main_paned.winfo_width()
            total_h = self.center_paned.winfo_height()
            s0 = self.main_paned.sash_coord(0)[0]
            s1 = self.main_paned.sash_coord(1)[0]
            sc = self.center_paned.sash_coord(0)[1]
            self._saved_layout["left_width"] = max(200, s0)
            self._saved_layout["right_width"] = max(180, total_w - s1)
            self._saved_layout["log_height"] = max(110, total_h - sc)
            if hasattr(self, "left_paned"):
                left_h = self.left_paned.winfo_height()
                if left_h > 260:
                    sl = self.left_paned.sash_coord(0)[1]
                    self._saved_layout["push_queue_height"] = max(140, left_h - sl)
            if hasattr(self, "right_paned"):
                right_h = self.right_paned.winfo_height()
                if right_h > 260:
                    sr = self.right_paned.sash_coord(0)[1]
                    self._saved_layout["tree_height"] = max(150, right_h - sr)
            self._save_config()
        except Exception:
            pass

    def _restore_sashes(self):
        if self.active_view_mode != "code":
            return
        self.update_idletasks()
        try:
            total_w = self.main_paned.winfo_width()
            total_h = self.center_paned.winfo_height()
            if total_w > 500 and total_h > 260:
                saved_lw = int(self._saved_layout.get("left_width") or 300)
                saved_rw = int(self._saved_layout.get("right_width") or 310)
                if total_w < 1150:
                    max_side = max(210, int(total_w * 0.27))
                    lw = max(210, min(saved_lw, max_side))
                    rw = max(200, min(saved_rw, max_side))
                else:
                    lw = max(210, min(saved_lw, total_w - 460))
                    rw = max(200, min(saved_rw, total_w - lw - 280))
                lh = max(110, min(int(self._saved_layout.get("log_height") or 210), total_h - 180))
                self.main_paned.sash_place(0, lw, 0)
                self.main_paned.sash_place(1, total_w - rw, 0)
                self.center_paned.sash_place(0, 0, total_h - lh)
                if hasattr(self, "left_paned"):
                    left_h = self.left_paned.winfo_height()
                    if left_h > 260:
                        pqh = max(140, min(int(self._saved_layout.get("push_queue_height") or 260), left_h - 150))
                        self.left_paned.sash_place(0, 0, left_h - pqh)
                if hasattr(self, "right_paned"):
                    right_h = self.right_paned.winfo_height()
                    if right_h > 260:
                        th = max(150, min(int(self._saved_layout.get("tree_height") or 360), right_h - 160))
                        self.right_paned.sash_place(0, 0, right_h - th)
                self._layout_restored = True
        except Exception:
            pass

    PROJECT_STATS_FILE = ".ai_bridge_stats.json"

    def _get_stats_client_id(self) -> str:
        cid = str(getattr(self, "_stats_client_id", "") or "").strip()
        if not cid:
            cid = os.urandom(4).hex()
            self._stats_client_id = cid
        return cid

    def _get_project_time_by_host_map(self) -> dict[str, dict[str, float]]:
        h_map = getattr(self, "_project_time_by_host", None)
        if not isinstance(h_map, dict):
            h_map = {}
            self._project_time_by_host = h_map
        return h_map

    def _get_project_stats_path(self, proj_path: str | None = None) -> str:
        target = self.active_project if proj_path is None else proj_path
        if not target:
            return ""
        return os.path.join(target, self.PROJECT_STATS_FILE)

    def _sync_project_repo_stats(
        self,
        proj_path: str | None = None,
        write_if_missing: bool = False,
        write_if_changed: bool = True,
        save_cfg: bool = True,
    ) -> bool:
        target_proj = self.active_project if proj_path is None else proj_path
        if not target_proj or not os.path.isdir(target_proj):
            return False
        norm_proj = self._norm_proj_key(target_proj)
        if not norm_proj:
            return False

        if not hasattr(self, "_stats_lock"):
            self._stats_lock = threading.RLock()

        with self._stats_lock:
            self._ensure_project_chat_state()
            stats_path = self._get_project_stats_path(target_proj)
            file_existed = os.path.isfile(stats_path)
            file_data: dict = {}
            if file_existed:
                try:
                    with open(stats_path, "r", encoding="utf-8") as f:
                        loaded = json.load(f)
                    if not isinstance(loaded, dict):
                        return False
                    file_data = loaded
                except Exception:
                    return False

            client_id = self._get_stats_client_id()
            time_map = self._get_project_total_time_map()
            by_host_map = self._get_project_time_by_host_map()
            chat_tokens_map = self._get_project_chat_tokens_map()
            total_tokens_map = self._get_project_total_tokens_map()

            local_changed = False

            # 1. Время по проекту с учётом работы на разных ПК (без двойного подсчёта и потери параллельных сессий)
            local_by_host: dict[str, float] = {}
            raw_lh = by_host_map.get(norm_proj)
            if isinstance(raw_lh, dict):
                for hid, sec in raw_lh.items():
                    if isinstance(hid, str) and hid.strip() and isinstance(sec, (int, float)) and not isinstance(sec, bool):
                        local_by_host[hid.strip()] = round(max(0.0, float(sec)), 2)

            try:
                raw_lt = time_map.get(norm_proj, 0.0)
                local_total_t = round(max(0.0, float(raw_lt)), 2) if (isinstance(raw_lt, (int, float)) and not isinstance(raw_lt, bool)) else 0.0
            except Exception:
                local_total_t = 0.0

            sum_lh = round(sum(local_by_host.values()), 2)
            unattributed_local = round(max(0.0, local_total_t - sum_lh), 2)
            if unattributed_local > 0.0:
                local_by_host[client_id] = round(local_by_host.get(client_id, 0.0) + unattributed_local, 2)
                by_host_map[norm_proj] = dict(local_by_host)

            file_by_host: dict[str, float] = {}
            raw_fh = file_data.get("time_by_host")
            if isinstance(raw_fh, dict):
                for hid, sec in raw_fh.items():
                    if isinstance(hid, str) and hid.strip() and isinstance(sec, (int, float)) and not isinstance(sec, bool):
                        file_by_host[hid.strip()] = round(max(0.0, float(sec)), 2)

            raw_ft = file_data.get("total_time_sec", 0.0)
            file_total_t = round(max(0.0, float(raw_ft)), 2) if (isinstance(raw_ft, (int, float)) and not isinstance(raw_ft, bool)) else 0.0
            sum_fh = round(sum(file_by_host.values()), 2)
            if file_total_t > sum_fh:
                legacy_diff = round(file_total_t - sum_fh, 2)
                file_by_host["_legacy"] = round(file_by_host.get("_legacy", 0.0) + legacy_diff, 2)

            merged_by_host: dict[str, float] = {}
            for hid in set(local_by_host.keys()) | set(file_by_host.keys()):
                val = round(max(local_by_host.get(hid, 0.0), file_by_host.get(hid, 0.0)), 2)
                if val > 0.0:
                    merged_by_host[hid] = val

            sum_mh = round(sum(merged_by_host.values()), 2)
            merged_total_t = round(max(local_total_t, file_total_t, sum_mh), 2)
            if merged_total_t != local_total_t:
                time_map[norm_proj] = merged_total_t
                local_changed = True
            if merged_by_host != (by_host_map.get(norm_proj) or {}):
                if merged_by_host:
                    by_host_map[norm_proj] = dict(merged_by_host)
                else:
                    by_host_map.pop(norm_proj, None)
                local_changed = True

            # 2. Токены по каждому URL чата и общий счётчик токенов проекта
            local_ct: dict[str, int] = {}
            raw_lct = chat_tokens_map.get(norm_proj)
            if isinstance(raw_lct, dict):
                for u, tv in raw_lct.items():
                    if isinstance(u, str) and not isinstance(tv, bool):
                        nu = self._normalize_chat_url(u)
                        try:
                            iv = int(tv)
                        except Exception:
                            continue
                        if nu.startswith("http") and iv > 0 and self._is_permanent_aistudio_chat_url(nu):
                            local_ct[nu] = max(local_ct.get(nu, 0), iv)

            file_ct: dict[str, int] = {}
            raw_fct = file_data.get("chat_tokens")
            if isinstance(raw_fct, dict):
                for u, tv in raw_fct.items():
                    if isinstance(u, str) and not isinstance(tv, bool):
                        nu = self._normalize_chat_url(u)
                        try:
                            iv = int(tv)
                        except Exception:
                            continue
                        if nu.startswith("http") and iv > 0 and self._is_permanent_aistudio_chat_url(nu):
                            file_ct[nu] = max(file_ct.get(nu, 0), iv)

            merged_ct: dict[str, int] = {}
            for nu in sorted(set(local_ct.keys()) | set(file_ct.keys())):
                mv = max(local_ct.get(nu, 0), file_ct.get(nu, 0))
                if mv > 0:
                    merged_ct[nu] = mv

            local_tt = self._get_project_total_tokens(target_proj)
            raw_ftt = file_data.get("total_tokens", 0)
            file_tt = 0
            if not isinstance(raw_ftt, bool):
                try:
                    file_tt = max(0, int(raw_ftt))
                except Exception:
                    file_tt = 0

            merged_tt = max(local_tt, file_tt, sum(merged_ct.values()))
            if merged_ct != local_ct:
                if merged_ct:
                    chat_tokens_map[norm_proj] = dict(merged_ct)
                else:
                    chat_tokens_map.pop(norm_proj, None)
                local_changed = True
            if merged_tt != local_tt:
                total_tokens_map[norm_proj] = merged_tt
                local_changed = True

            # 3. Метаданные чатов (URL, закрепление, счётчик номеров и названия)
            local_counter = self._get_project_chat_counter(target_proj)
            raw_fc = file_data.get("chat_counter", 0)
            file_counter = 0
            if not isinstance(raw_fc, bool):
                try:
                    file_counter = max(0, int(raw_fc))
                except Exception:
                    file_counter = 0
            merged_counter = max(local_counter, file_counter)
            if merged_counter != local_counter:
                self._project_chat_counters[norm_proj] = merged_counter
                local_changed = True

            local_titles: dict[str, str] = {}
            raw_ltitles = self._project_chat_titles.get(norm_proj)
            if isinstance(raw_ltitles, dict):
                for u, t in raw_ltitles.items():
                    if isinstance(u, str) and isinstance(t, str):
                        nu = self._normalize_chat_url(u)
                        ct = t.strip()
                        if nu.startswith("http") and ct:
                            local_titles[nu] = ct

            file_titles: dict[str, str] = {}
            raw_ftitles = file_data.get("chat_titles")
            if isinstance(raw_ftitles, dict):
                for u, t in raw_ftitles.items():
                    if isinstance(u, str) and isinstance(t, str):
                        nu = self._normalize_chat_url(u)
                        ct = t.strip()
                        if nu.startswith("http") and ct and self._is_permanent_aistudio_chat_url(nu):
                            file_titles[nu] = ct

            merged_titles = dict(file_titles)
            merged_titles.update(local_titles)
            if merged_titles != local_titles:
                if merged_titles:
                    self._project_chat_titles[norm_proj] = dict(merged_titles)
                local_changed = True

            local_url = str(self._project_chat_urls.get(norm_proj) or "").strip()
            local_pinned = bool(self._project_chat_pinned.get(norm_proj, False) and local_url)
            file_url = str(file_data.get("chat_url") or "").strip()
            file_pinned = bool(file_data.get("chat_pinned", False) and file_url.startswith("https://aistudio.google.com/"))

            merged_url, merged_pinned = local_url, local_pinned
            if file_pinned and not local_pinned:
                merged_url, merged_pinned = file_url, True
            elif not local_url and file_url.startswith("https://aistudio.google.com/"):
                merged_url, merged_pinned = file_url, file_pinned

            if merged_url != local_url or merged_pinned != local_pinned:
                if merged_url:
                    self._project_chat_urls[norm_proj] = merged_url
                if merged_pinned:
                    self._project_chat_pinned[norm_proj] = True
                local_changed = True

            if local_changed and save_cfg and not getattr(self, "_suppress_pref_save", False):
                self._save_config(sync_repo=False)

            payload = {
                "version": 1,
                "project_name": self._get_project_chat_display_name(target_proj),
                "total_time_sec": merged_total_t,
                "time_by_host": merged_by_host,
                "total_tokens": merged_tt,
                "chat_tokens": merged_ct,
                "chat_url": merged_url,
                "chat_pinned": merged_pinned,
                "chat_counter": merged_counter,
                "chat_titles": merged_titles,
            }
            has_data = bool(
                merged_total_t > 0
                or merged_tt > 0
                or merged_ct
                or merged_url
                or merged_pinned
                or merged_counter > 0
                or merged_titles
            )
            can_create = file_existed or write_if_missing or os.path.isdir(os.path.join(target_proj, ".git"))
            if write_if_changed and has_data and can_create:
                file_comparable = {
                    "version": file_data.get("version", 1),
                    "project_name": file_data.get("project_name", ""),
                    "total_time_sec": file_total_t,
                    "time_by_host": file_by_host,
                    "total_tokens": file_tt,
                    "chat_tokens": file_ct,
                    "chat_url": file_url,
                    "chat_pinned": file_pinned,
                    "chat_counter": file_counter,
                    "chat_titles": file_titles,
                }
                if (not file_existed) or (payload != file_comparable):
                    disk_obj = dict(payload)
                    disk_obj["updated_at"] = datetime.now().isoformat(timespec="seconds")
                    try:
                        with open(stats_path, "w", encoding="utf-8") as f:
                            json.dump(disk_obj, f, ensure_ascii=False, indent=2)
                    except Exception:
                        pass

            return local_changed

    def _save_config(self, sync_repo: bool = True):
        try:
            if self._layout_restored and self.winfo_width() > 500:
                is_zoomed = (self.state() == "zoomed")
                self._saved_layout["zoomed"] = is_zoomed
                if not is_zoomed:
                    self._saved_layout["geometry"] = self.geometry()
            if self.active_project and not self._suppress_pref_save:
                self._project_git_prefs[self._norm_proj_key(self.active_project)] = {
                    "auto_git_push": self.auto_git_push_var.get(),
                    "auto_git_pull": self.auto_git_pull_var.get(),
                    "auto_git_tags": self.auto_git_tags_var.get(),
                }
            data = {
                "projects": self.projects,
                "active": self.active_project,
                "stats_client_id": self._get_stats_client_id(),
                "auto_apply": self.auto_apply_var.get(),
                "auto_git_push": self.auto_git_push_var.get(),
                "auto_git_pull": self.auto_git_pull_var.get(),
                "auto_git_tags": self.auto_git_tags_var.get(),
                "project_git_prefs": self._project_git_prefs,
                "project_steps": self._project_steps,
                "project_pending_pushes": self._project_pending_pushes,
                "project_plan_excluded": self._project_plan_excluded,
                "apply_ctx_filter_to_all": self.apply_ctx_filter_to_all_var.get(),
                "plan_only_heavy": self.plan_only_heavy_var.get(),
                "plan_heavy_thresh": (re.sub(r'\D', '', self.plan_heavy_thresh_var.get() or "") or "600"),
                "project_plan_excluded": self._project_plan_excluded,
                "apply_ctx_filter_to_all": self.apply_ctx_filter_to_all_var.get(),
                "project_plan_excluded": self._project_plan_excluded,
                "apply_ctx_filter_to_all": self.apply_ctx_filter_to_all_var.get(),
                "project_plan_excluded": self._project_plan_excluded,
                "apply_ctx_filter_to_all": self.apply_ctx_filter_to_all_var.get(),
                "project_total_time_sec": self._get_project_total_time_map(),
                "project_time_by_host": self._get_project_time_by_host_map(),
                "project_chat_tokens": self._get_project_chat_tokens_map(),
                "project_total_tokens": self._get_project_total_tokens_map(),
                "step_verify_mode": self.step_verify_mode_var.get(),
                "ui_font_size": int(self.ui_font_size_var.get()) if hasattr(self, "ui_font_size_var") else 11,
                "search_case": self.search_case_var.get(),
                "search_whole": self.search_whole_var.get(),
                "smart_search": self.smart_search_var.get(),
                "selected_contexts": self._saved_contexts,
                "project_chat_urls": self._project_chat_urls,
                "project_chat_pinned": getattr(self, "_project_chat_pinned", {}),
                "project_chat_counters": getattr(self, "_project_chat_counters", {}),
                "project_chat_titles": getattr(self, "_project_chat_titles", {}),
                "selected_browser": self.selected_browser_var.get(),
                "auto_launch_browser": self.auto_launch_browser_var.get(),
                "github_auth_mode": self.github_auth_mode,
                "github_token": self.github_token,
                "github_user": self.github_user,
                "github_email": self.github_email,
                "geometry": self._saved_layout.get("geometry"),
                "zoomed": self._saved_layout.get("zoomed", False),
                "left_width": self._saved_layout.get("left_width", 300),
                "right_width": self._saved_layout.get("right_width", 310),
                "log_height": self._saved_layout.get("log_height", 210),
                "push_queue_height": self._saved_layout.get("push_queue_height", 260),
                "tree_height": self._saved_layout.get("tree_height", 360),
            }
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            if sync_repo and self.active_project and os.path.isdir(self.active_project) and not getattr(self, "_suppress_pref_save", False):
                self._sync_project_repo_stats(
                    self.active_project,
                    write_if_missing=False,
                    write_if_changed=True,
                    save_cfg=False,
                )
        except Exception:
            pass

    def _on_close(self):
        pending_total = 0
        pending_projs = []
        for pk, items in self._project_pending_pushes.items():
            if items:
                pending_total += len(items)
                proj_name = os.path.basename(pk.rstrip("/\\"))
                pending_projs.append(f"• {proj_name} ({len(items)} шт.)")

        if pending_total > 0:
            win = tk.Toplevel(self)
            win.title("⚠️ Неотправленные изменения")
            win.geometry("500x280")
            win.configure(bg="#1e1e1e")
            win.transient(self)
            win.grab_set()

            tk.Label(
                win, text=f"В очереди осталось {pending_total} неотправленных пушей!",
                bg="#1e1e1e", fg="#ffb86c", font=("Segoe UI", 10, "bold"), pady=10
            ).pack(fill=tk.X)

            txt = tk.Text(win, height=5, bg="#252526", fg="#dcdcdc", font=("Segoe UI", 9), relief=tk.FLAT, padx=10, pady=10)
            txt.pack(fill=tk.BOTH, expand=True, padx=15)
            txt.insert("1.0", "Проекты с ожидающими изменениями:\n" + "\n".join(pending_projs))
            txt.config(state=tk.DISABLED)

            btn_frame = tk.Frame(win, bg="#1e1e1e", pady=15)
            btn_frame.pack(fill=tk.X)

            def _push_and_close():
                win.destroy()
                self.status_var.set("⏳ Отправляю пуши перед закрытием...")
                self.update_idletasks()
                for pk, items in list(self._project_pending_pushes.items()):
                    if items:
                        if self._norm_proj_key(self.active_project) != pk:
                            self.switch_project(pk)
                        self.commit_and_push_accumulated(is_auto=True)
                self.after(1500, self._wait_pushes_and_close)

            def _close_without_push():
                win.destroy()
                self._force_close()

            bs = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
            tk.Button(btn_frame, text="🚀 Запушить сейчас и закрыть", bg="#1f6f54", fg="white", command=_push_and_close, **bs).pack(side=tk.LEFT, padx=(15, 5))
            tk.Button(btn_frame, text="🚪 Закрыть без пуша", bg="#6e3630", fg="white", command=_close_without_push, **bs).pack(side=tk.LEFT, padx=5)
            tk.Button(btn_frame, text="Отмена", bg="#333337", fg="#cccccc", command=win.destroy, **bs).pack(side=tk.RIGHT, padx=(5, 15))
            return

        self._force_close()

    def _wait_pushes_and_close(self):
        if getattr(self, "_push_batch_busy", False):
            self.after(1000, self._wait_pushes_and_close)
        else:
            self._force_close()

    def _force_close(self):
        self.stop_autopilot(silent=True)
        self.stop_project(silent=True)
        cur_tok = getattr(self, "_browser_current_tokens", -1)
        cur_url = str(getattr(self, "_browser_current_url", "") or "").strip()
        if not isinstance(cur_tok, bool) and isinstance(cur_tok, int) and cur_tok > 0 and cur_url:
            if hasattr(self, "_is_permanent_aistudio_chat_url") and self._is_permanent_aistudio_chat_url(cur_url):
                self._record_project_chat_tokens(cur_url, cur_tok, save=False)
        self._save_config(sync_repo=False)
        if self.active_project and os.path.isdir(self.active_project):
            self._sync_project_repo_stats(
                self.active_project,
                write_if_missing=False,
                write_if_changed=True,
                save_cfg=False,
            )
        self.destroy()

    # ================= СБОРКА, ЗАПУСК И ОШИБКИ ПРОЕКТА (C# .NET / PYTHON) =================
    def _find_run_target(self):
        if not self.active_project or not os.path.isdir(self.active_project):
            return None, None, None
        csprojs = [k for k in self.files_cache if k.endswith(".csproj")]
        if csprojs:
            csprojs.sort(key=lambda p: (p.count("/"), len(p)))
            abs_cs = os.path.join(self.active_project, csprojs[0])
            return "dotnet", abs_cs, os.path.dirname(abs_cs)
        for cand in ("main.py", "app.py", "bot.py"):
            p = os.path.join(self.active_project, cand)
            if os.path.isfile(p):
                return "python", p, self.active_project
        return None, None, None

    def clear_errors(self):
        self.build_errors.clear()
        self._seen_err_keys.clear()
        self.err_box.delete("1.0", tk.END)
        self.err_title_lbl.config(text="🔴 ОШИБКИ ПРОЕКТА (0)")

    def _add_build_error(self, code: str, rel_file: str, line_no: int, col_no: int, message: str):
        key = (code, rel_file, line_no, message[:100])
        if key in self._seen_err_keys:
            return
        self._seen_err_keys.add(key)

        idx = len(self.build_errors) + 1
        self.build_errors.append({
            "code": code,
            "file": rel_file,
            "line": line_no,
            "col": col_no,
            "message": message
        })
        self.err_title_lbl.config(text=f"🔴 ОШИБКИ ПРОЕКТА ({len(self.build_errors)})")

        self.err_box.insert(tk.END, f"#{idx} [{code}] ", "err_code")
        if rel_file:
            tag_name = f"err_jump_{idx}"
            loc = f"{rel_file} (стр. {line_no}" + (f", кол. {col_no})" if col_no else ")")
            self.err_box.insert(tk.END, loc + "\n", ("err_file", tag_name))
            self.err_box.tag_bind(tag_name, "<Button-1>", lambda e, rf=rel_file, ln=line_no: self._open_file_in_editor(rf, target_line=max(1, ln)))
            self.err_box.tag_bind(tag_name, "<Enter>", lambda e: self.err_box.config(cursor="hand2"))
            self.err_box.tag_bind(tag_name, "<Leave>", lambda e: self.err_box.config(cursor="xterm"))
        else:
            self.err_box.insert(tk.END, "\n")

        self.err_box.insert(tk.END, f"   {message}\n\n", "err_msg")
        self.err_box.see(tk.END)

    def _resolve_abs_to_rel(self, path_str: str, base_dir: str) -> str:
        p = path_str.strip().strip('"')
        if not os.path.isabs(p):
            p = os.path.join(base_dir, p)
        try:
            rel = os.path.relpath(p, self.active_project).replace("\\", "/")
            if not rel.startswith(".."):
                return rel
        except Exception:
            pass
        return path_str.replace("\\", "/")

    def _parse_process_line(self, line: str, base_dir: str, is_run: bool, open_browser: bool = True, on_run_ready=None):
        clean = line.rstrip("\r\n")
        if not clean.strip():
            return
        log_target = "run" if is_run else "build"

        m_cs = re.match(r'^\s*(.+?)\((\d+)(?:,(\d+))?\)\s*:\s*(error)\s+([A-Z0-9]+)\s*:\s*(.+?)(?:\s+\[[^\]]+\.csproj\])?$', clean, re.IGNORECASE)
        if m_cs:
            fpath, ln, col, _, code, msg = m_cs.groups()
            rel_f = self._resolve_abs_to_rel(fpath, base_dir)
            self._add_build_error(code.upper(), rel_f, int(ln), int(col or 0), msg.strip())
            self.log_write(clean + "\n", "log_err", target=log_target)
            return

        m_msb = re.match(r'^\s*([^:]+)\s*:\s*error\s+([A-Z0-9]+)\s*:\s*(.+)$', clean, re.IGNORECASE)
        if m_msb:
            _, code, msg = m_msb.groups()
            self._add_build_error(code.upper(), "", 0, 0, msg.strip())
            self.log_write(clean + "\n", "log_err", target=log_target)
            return

        m_rt = re.search(r'\bin\s+(.+?\.(?:cs|cshtml)):line\s+(\d+)', clean)
        if m_rt:
            rel_f = self._resolve_abs_to_rel(m_rt.group(1), base_dir)
            self._add_build_error("RUNTIME", rel_f, int(m_rt.group(2)), 0, clean.strip())
            self.log_write(clean + "\n", "log_err", target=log_target)
            return

        m_py = re.match(r'^\s*File\s+"([^"]+)",\s+line\s+(\d+)', clean)
        if m_py:
            rel_f = self._resolve_abs_to_rel(m_py.group(1), base_dir)
            self._add_build_error("PYTHON", rel_f, int(m_py.group(2)), 0, clean.strip())
            self.log_write(clean + "\n", "log_err", target=log_target)
            return

        if re.search(
            r'\b(Unhandled exception|fail:|crit:|SyntaxError|IndentationError|ImportError|ModuleNotFoundError|NameError|AttributeError|TypeError|ValueError|RuntimeError|TclError|Exception:|Error:)\b',
            clean,
            re.IGNORECASE,
        ) and not clean.strip().startswith("0 Error"):
            low_c = clean.lower()
            if any(k in low_c for k in ("fail:", "crit:", "unhandled exception", "syntaxerror", "indentationerror", "importerror", "modulenotfounderror", "nameerror", "attributeerror", "typeerror", "valueerror", "runtimeerror", "tclerror")):
                self._add_build_error("EXCEPTION", "", 0, 0, clean.strip())
                self.log_write(clean + "\n", "log_err", target=log_target)
                return

        if is_run and not self._opened_run_url:
            m_url = re.search(r'Now listening on:\s*(https?://[^\s]+)', clean, re.IGNORECASE)
            if m_url:
                url = m_url.group(1).strip()
                self._opened_run_url = True
                self.log_write(f"🌐 Сервер запущен! {url}\n", "log_ok", target=log_target)
                self.status_var.set(f"▶️ Сервер работает: {url} (для остановки нажмите ⏹ Стоп)")
                if open_browser:
                    webbrowser.open(url)
                if on_run_ready:
                    on_run_ready(url)
                return
            if "application started." in clean.lower() and on_run_ready:
                self._opened_run_url = True
                on_run_ready("Application started")
                return

        tag = "log_ok" if ("Build succeeded" in clean or "Сборка успешно завершена" in clean) else ""
        self.log_write(clean + "\n", tag, target=log_target)

    def _run_background_cmd(
        self,
        cmd: list[str],
        cwd: str,
        title: str,
        is_run: bool = False,
        open_browser: bool = True,
        on_finished=None,
        on_run_ready=None,
    ):
        self.stop_project(silent=True)
        self._autopilot_stop_by_verify = False
        self.clear_errors()
        self._opened_run_url = False

        log_target = "run" if is_run else "build"
        self._switch_log_tab(log_target)
        target_box = self._get_log_box(log_target)

        now_t = datetime.now().strftime("%H:%M:%S")
        if target_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 60 + "\n", "log_head", target=log_target)
        self.log_write(f"🕒 [{now_t}] {title}\n$ {' '.join(cmd)}\n", "log_head", target=log_target)
        self.status_var.set(f"⏳ {title}...")

        def worker():
            flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            env = os.environ.copy()
            env["PYTHONUNBUFFERED"] = "1"
            env["DOTNET_CLI_UI_LANGUAGE"] = "en"
            try:
                proc = subprocess.Popen(
                    cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    text=True, encoding="utf-8", errors="replace",
                    creationflags=flags, env=env
                )
                self.run_proc = proc
                for raw_line in iter(proc.stdout.readline, ""):
                    self.after(0, lambda l=raw_line: self._parse_process_line(l, cwd, is_run, open_browser=open_browser, on_run_ready=on_run_ready))
                rc = proc.wait()
                self.run_proc = None

                def on_done():
                    was_verify_stop = self._autopilot_stop_by_verify
                    if rc == 0 and not self.build_errors:
                        self.err_box.insert(tk.END, "✅ Ошибок нет! Сборка прошла успешно.\n", "err_ok")
                        self.log_write("✅ Готово (код выхода: 0)\n", "log_ok", target=log_target)
                        self.status_var.set(f"✅ {title} — успешно! Ошибок: 0")
                    elif not was_verify_stop:
                        self.log_write(f"⛔ Завершено с кодом: {rc} (Ошибок: {len(self.build_errors)})\n", "log_err", target=log_target)
                        self.status_var.set(f"🔴 {title} — найдено ошибок: {len(self.build_errors)} (можно скопировать для ИИ)")
                    if on_finished:
                        on_finished(rc, len(self.build_errors))
                    if was_verify_stop:
                        self._autopilot_stop_by_verify = False
                self.after(0, on_done)
            except FileNotFoundError:
                def on_fnf():
                    msg = f"Не найдена команда '{cmd[0]}'. Убедитесь, что .NET SDK / Python установлен в PATH."
                    self._add_build_error("ENV", "", 0, 0, msg)
                    self.log_write(f"❌ {msg}\n", "log_err", target=log_target)
                    if on_finished:
                        on_finished(-1, len(self.build_errors))
                self.after(0, on_fnf)
            except Exception as ex:
                def on_ex(e=str(ex)):
                    self._add_build_error("RUN", "", 0, 0, e)
                    self.log_write(f"❌ {e}\n", "log_err", target=log_target)
                    if on_finished:
                        on_finished(-2, len(self.build_errors))
                self.after(0, on_ex)

        threading.Thread(target=worker, daemon=True).start()

    def build_project(self):
        self.reload_project()
        kind, target, cwd = self._find_run_target()
        if kind == "dotnet":
            self._run_background_cmd(["dotnet", "build", target, "--nologo", "-v", "minimal"], cwd, f"🔨 Сборка C# (.NET): {os.path.basename(target)}", is_run=False)
        elif kind == "python":
            py_exe = os.path.join(cwd, ".venv", "Scripts", "python.exe")
            if not os.path.isfile(py_exe):
                py_exe = sys.executable or "python"
            self._run_background_cmd([py_exe, "-m", "py_compile", target], cwd, f"🔨 Проверка синтаксиса Python: {os.path.basename(target)}", is_run=False)
        else:
            messagebox.showwarning("Проект не распознан", "В папке активного проекта не найден ни .csproj (C#), ни main.py (Python).")

    def run_project(self):
        self.reload_project()
        kind, target, cwd = self._find_run_target()
        if kind == "dotnet":
            # Автоматически закрываем старый запущенный экземпляр сайта (<Project>.exe), чтобы порт не был занят!
            exe_name = os.path.splitext(os.path.basename(target))[0] + ".exe"
            try:
                flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
                r = subprocess.run(["taskkill", "/F", "/IM", exe_name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags)
                if r.returncode == 0:
                    self.log_write(f"🔄 Закрыт старый процесс {exe_name} (освобождён порт)\n", "log_info")
            except Exception:
                pass
            self._run_background_cmd(["dotnet", "run", "--project", target], cwd, f"▶️ Запуск C# (.NET): {os.path.basename(target)}", is_run=True)
        elif kind == "python":
            py_exe = os.path.join(cwd, ".venv", "Scripts", "python.exe")
            if not os.path.isfile(py_exe):
                py_exe = sys.executable or "python"
            self._run_background_cmd([py_exe, target], cwd, f"▶️ Запуск Python: {os.path.basename(target)}", is_run=True)
        else:
            messagebox.showwarning("Проект не распознан", "В папке активного проекта не найден ни .csproj (C#), ни main.py (Python).")

    def stop_project(self, silent: bool = False):
        proc = self.run_proc
        if proc and proc.poll() is None:
            pid = proc.pid
            self.run_proc = None
            try:
                flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
            if not silent:
                self.log_write("⏹ Проект остановлен (процесс и веб-сервер завершены).\n", "log_info")
                self.status_var.set("⏹ Проект остановлен.")
        elif not silent:
            self.status_var.set("ℹ️ Сейчас нет запущенного проекта.")

    def _get_enclosing_method_for_error(self, rel_file: str, line_no: int) -> tuple[str, str]:
        """Возвращает (название_метода_и_строки, чистый_код_метода) для строки с ошибкой."""
        f_lines = self.files_cache.get(rel_file, "").split('\n')
        if not f_lines or line_no < 1 or line_no > len(f_lines):
            return "", ""

        for item in self.struct_cache.get(rel_file, []):
            for sub in item.get('children', []):
                if sub['start'] <= line_no <= sub['end']:
                    end_ln = min(int(sub['end']), len(f_lines))
                    if (end_ln - sub['start']) <= 160:
                        real_s = max(1, int(sub['start']))
                        while real_s > 1:
                            prev = f_lines[real_s - 2].strip()
                            if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
                                real_s -= 1
                            else:
                                break
                        code = "\n".join(f_lines[real_s - 1:end_ln])
                        return f"Метод {item['raw_name']}.{sub['raw_name']}() (стр. {real_s}-{end_ln})", code
            if item['kind'] == 'func' and item['start'] <= line_no <= item['end']:
                end_ln = min(int(item['end']), len(f_lines))
                if (end_ln - item['start']) <= 160:
                    real_s = max(1, int(item['start']))
                    while real_s > 1:
                        prev = f_lines[real_s - 2].strip()
                        if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
                            real_s -= 1
                        else:
                            break
                    code = "\n".join(f_lines[real_s - 1:end_ln])
                    return f"Функция {item['raw_name']}() (стр. {real_s}-{end_ln})", code

        s_i = max(0, line_no - 19)
        e_i = min(len(f_lines), line_no + 18)
        code = "\n".join(f_lines[s_i:e_i])
        return f"Фрагмент файла (стр. {s_i + 1}-{e_i})", code

    def _build_errors_prompt_for_ai(
        self,
        stage_label: str = "сборке/запуске",
        step_info: str = "",
        attempt_num: int = 0,
        max_attempts: int = 0,
        fallback_summary: str = "",
        include_reply_rules: bool = False,
    ) -> str:
        err_cnt = len(self.build_errors)
        if step_info:
            header = f"При {stage_label} после выполнения шага ({step_info}) возникло ошибок: {err_cnt} шт."
        else:
            header = f"При {stage_label} проекта возникло ошибок: {err_cnt} шт."
        if attempt_num > 0 and max_attempts > 0:
            header += f" (авто-попытка исправления {attempt_num}/{max_attempts})."

        lines_out = [header + " Исправь их через блоки SEARCH/REPLACE:\n"]
        if self.build_errors:
            seen_snippets = set()
            for i, err in enumerate(self.build_errors, 1):
                rel_f = err.get('file') or ""
                line_no = int(err.get('line') or 0)
                col_no = int(err.get('col') or 0)
                code = err.get('code') or "ERR"
                msg = err.get('message') or err.get('msg') or ""
                loc = f"{rel_f} (стр. {line_no}, кол. {col_no})" if rel_f else "(без файла)"
                lines_out.append(f"{i}) [{code}] {loc}:\n   {msg}")
                if rel_f and line_no > 0 and rel_f in self.files_cache:
                    f_lines = self.files_cache[rel_f].split('\n')
                    if 1 <= line_no <= len(f_lines):
                        lines_out.append(f"   Ошибочная строка #{line_no}: {f_lines[line_no - 1].strip()}")
                    label, method_code = self._get_enclosing_method_for_error(rel_f, line_no)
                    snip_key = (rel_f, label)
                    if method_code and snip_key not in seen_snippets:
                        seen_snippets.add(snip_key)
                        lang = self._guess_code_lang(rel_f)
                        lines_out.append(f"   FILE: {rel_f} — {label}:\n```{lang}\n{method_code}\n```")
                lines_out.append("")
        else:
            if fallback_summary:
                lines_out.append(f"Детали сбоя: {fallback_summary}")
            try:
                log_txt = self.log_box.get("1.0", "end-1c")
                tail_lines = [ln for ln in log_txt.split("\n") if ln.strip()][-30:]
                if tail_lines:
                    lines_out.append("\nПоследние строки консоли:\n```text\n" + "\n".join(tail_lines) + "\n```")
            except Exception:
                pass
            lines_out.append("")

        if include_reply_rules:
            if self._wants_commit_block():
                lines_out.append(
                    "Ответь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
                    "и блоками кода с FILE: и SEARCH/REPLACE (либо NEED_METHODS / NEED_FILES, если не хватает кода, без лишнего текста)."
                )
            else:
                lines_out.append(
                    "Ответь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE "
                    "(либо NEED_METHODS / NEED_FILES, если не хватает кода, без объяснений)."
                )
        return "\n".join(lines_out).rstrip() + "\n"

    def copy_all_errors_for_ai(self):
        if not self.build_errors:
            messagebox.showinfo("Нет ошибок", "Список ошибок пуст!")
            return
        self.set_clipboard(self._build_errors_prompt_for_ai(stage_label="сборке/запуске", include_reply_rules=False))
        self.status_var.set(
            f"📋 Все ошибки ({len(self.build_errors)} шт.) + полные методы с ошибками скопированы для AI Studio!")

    # ================= АВТОМИГРАЦИИ EF CORE (ВЫБОР DBCONTEXT ЧЕРЕЗ RADIOBUTTON) =================
    def _find_db_contexts(self) -> list[str]:
        contexts = set()
        ctx_rx = re.compile(r'\bclass\s+([A-Za-z_][A-Za-z0-9_]*)\s*:\s*[^{;\n]*\b(?:IdentityDbContext|DbContext)\b')
        for rel_path, content in self.files_cache.items():
            if not rel_path.endswith(".cs"):
                continue
            low = rel_path.lower()
            if "/migrations/" in low or low.startswith("migrations/") or low.endswith("snapshot.cs"):
                continue
            for m in ctx_rx.finditer(content):
                contexts.add(m.group(1))
        return sorted(contexts)

    def _on_context_changed(self):
        ctx = self.selected_context_var.get().strip()
        if self.active_project and ctx:
            self._saved_contexts[self.active_project] = ctx
            self._save_config()

    def _refresh_ef_contexts_bar(self):
        for w in self.ef_radios_frame.winfo_children():
            w.destroy()

        contexts = self._find_db_contexts()
        if not contexts:
            self.ef_bar.pack_forget()
            return

        if not self.ef_bar.winfo_ismapped():
            self.ef_bar.pack(side=tk.TOP, fill=tk.X, after=self.toolbar)

        saved_ctx = self._saved_contexts.get(self.active_project)
        target_ctx = saved_ctx if saved_ctx in contexts else contexts[0]
        self.selected_context_var.set(target_ctx)
        self._saved_contexts[self.active_project] = target_ctx

        for ctx in contexts:
            tk.Radiobutton(
                self.ef_radios_frame, text=ctx, value=ctx, variable=self.selected_context_var,
                bg="#1d242d", fg="#e0e0e0", selectcolor="#0e639c",
                activebackground="#1d242d", activeforeground="#ffffff",
                font=("Consolas", 9, "bold"), cursor="hand2"
            ).pack(side=tk.LEFT, padx=4)

    def _run_ef_sequence(self, steps: list[tuple[str, list[str]]], cwd: str):
        self.stop_project(silent=True)
        self.clear_errors()
        self._switch_log_tab("build")
        target_box = self._get_log_box("build")

        now_t = datetime.now().strftime("%H:%M:%S")
        if target_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 60 + "\n", "log_head", target="build")
        self.log_write(f"🕒 [{now_t}] 🗄️ ЗАПУСК EF CORE МИГРАЦИИ ({len(steps)} шаг.)\n", "log_head", target="build")

        def worker():
            flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            env = os.environ.copy()
            env["DOTNET_CLI_UI_LANGUAGE"] = "en"
            all_ok = True
            for step_title, cmd in steps:
                self.after(0, lambda t=step_title, c=cmd: (
                    self.log_write(f"\n▶ {t}\n$ {' '.join(c)}\n", "log_info", target="build"),
                    self.status_var.set(f"⏳ {t}...")
                ))
                try:
                    proc = subprocess.Popen(
                        cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                        text=True, encoding="utf-8", errors="replace",
                        creationflags=flags, env=env
                    )
                    self.run_proc = proc
                    out_lines = []
                    for raw_line in iter(proc.stdout.readline, ""):
                        out_lines.append(raw_line)
                        self.after(0, lambda l=raw_line: self._parse_process_line(l, cwd, is_run=False))
                    rc = proc.wait()
                    self.run_proc = None
                    if rc != 0:
                        all_ok = False
                        joined = "".join(out_lines)
                        if "not found" in joined.lower() or "could not execute" in joined.lower():
                            self.after(0, lambda: self._add_build_error(
                                "EF_CLI", "", 0, 0,
                                "Инструмент dotnet-ef не найден! Установите его 1 раз в терминале: dotnet tool install --global dotnet-ef (или dotnet tool restore)"
                            ))
                        elif not self.build_errors:
                            tail = next((l.strip() for l in reversed(out_lines) if l.strip()), f"Код ошибки {rc}")
                            self.after(0, lambda m=tail: self._add_build_error("EF_ERR", "", 0, 0, m))
                        break
                except Exception as ex:
                    all_ok = False
                    self.after(0, lambda e=str(ex): self._add_build_error("EF_RUN", "", 0, 0, e))
                    break

            def on_done():
                if all_ok:
                    for k in list(self.files_cache.keys()):
                        if k.endswith(".csproj"):
                            try:
                                os.utime(os.path.join(self.active_project, k), None)
                            except Exception:
                                pass
                    self.reload_project()
                    self.err_box.insert(tk.END, "✅ Миграция и обновление БД успешно выполнены!\n", "err_ok")
                    self.log_write("✅ EF Core: все шаги завершены успешно!\n", "log_ok", target="build")
                    self.status_var.set("✅ EF Core: база данных успешно обновлена!")
                    self.bell()
                else:
                    self.log_write(f"⛔ EF Core: ошибка выполнения (Ошибок: {len(self.build_errors)})\n", "log_err", target="build")
                    self.status_var.set("🔴 EF Core: ошибка! Подробности в панели ошибок справа.")

            self.after(0, on_done)

        threading.Thread(target=worker, daemon=True).start()

    def run_ef_migrate_and_update(self):
        kind, target, cwd = self._find_run_target()
        if kind != "dotnet":
            messagebox.showwarning("Не C# проект", "Миграции EF Core работают только для C# (.csproj) проектов.")
            return
        ctx = self.selected_context_var.get().strip()
        if not ctx:
            messagebox.showwarning("Контекст не выбран",
                                   "Выберите DbContext с помощью переключателя (RadioButton).")
            return
        raw_name = self.mig_name_var.get().strip()
        mig_name = re.sub(r'[^A-Za-z0-9_]', '',
                          raw_name) if raw_name else f"AutoMig_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.mig_name_var.set("")

        steps = [
            (f"Шаг 1/2: Создание миграции '{mig_name}' ({ctx})",
             ["dotnet", "ef", "migrations", "add", mig_name, "--context", ctx, "--project", target]),
            (f"Шаг 2/2: Обновление БД ({ctx})",
             ["dotnet", "ef", "database", "update", "--context", ctx, "--project", target]),
        ]
        self._run_ef_sequence(steps, cwd)

    def run_ef_update_only(self):
        kind, target, cwd = self._find_run_target()
        if kind != "dotnet":
            messagebox.showwarning("Не C# проект", "Update DB работает только для C# (.csproj) проектов.")
            return
        ctx = self.selected_context_var.get().strip()
        if not ctx:
            messagebox.showwarning("Контекст не выбран",
                                   "Выберите DbContext с помощью переключателя (RadioButton).")
            return
        steps = [
            (f"Обновление БД ({ctx})",
             ["dotnet", "ef", "database", "update", "--context", ctx, "--project", target]),
        ]
        self._run_ef_sequence(steps, cwd)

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
            tk.Button(tf, text=f"📁 {name}", bg=bg, fg=fg, activebackground="#333337", relief=tk.FLAT, font=("Segoe UI", 10, "bold" if active else "normal"), padx=10, pady=4, cursor="hand2", command=lambda x=p: self.switch_project(x)).pack(side=tk.LEFT)
            if len(self.projects) > 1:
                tk.Button(tf, text="✕", bg=bg, fg="#999999", activebackground="#c42b1c", activeforeground="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=5, pady=4, cursor="hand2", command=lambda x=p: self.close_project_tab(x)).pack(side=tk.RIGHT)

    def add_project_dialog(self):
        folder = filedialog.askdirectory(title="Выберите папку проекта")
        if folder:
            folder = os.path.abspath(folder)
            if folder not in self.projects:
                self.projects.append(folder)
            self.switch_project(folder)

    def open_git_clone_dialog(self):
        win = tk.Toplevel(self)
        win.title("⬇️ Клонировать репозиторий (Git Clone)")
        win.geometry("600x260")
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        body = tk.Frame(win, bg="#1e1e1e", padx=14, pady=12)
        body.pack(fill=tk.BOTH, expand=True)

        tk.Label(body, text="URL репозитория (HTTPS или SSH):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        url_var = tk.StringVar()
        url_ent = tk.Entry(body, textvariable=url_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
        url_ent.pack(fill=tk.X, ipady=4, pady=(4, 12))

        clip = self.get_clipboard().strip()
        if clip.startswith(("http://", "https://", "git@")) and (".git" in clip or "github.com" in clip):
            url_var.set(clip)

        tk.Label(body, text="Папка для сохранения (куда клонировать):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        dir_row = tk.Frame(body, bg="#1e1e1e")
        dir_row.pack(fill=tk.X, pady=(4, 12))

        def_dir = os.path.abspath(os.path.join(self.active_project or ".", ".."))
        dir_var = tk.StringVar(value=def_dir)
        dir_ent = tk.Entry(dir_row, textvariable=dir_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
        dir_ent.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)

        def _browse_dir():
            d = filedialog.askdirectory(title="Выберите папку для клонирования", initialdir=dir_var.get())
            if d:
                dir_var.set(os.path.abspath(d))

        tk.Button(dir_row, text="Обзор...", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=8, command=_browse_dir, cursor="hand2").pack(side=tk.LEFT, padx=(6, 0))

        tk.Label(body, text="Имя папки проекта (оставьте пустым для авто-определения):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        name_var = tk.StringVar()
        name_ent = tk.Entry(body, textvariable=name_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
        name_ent.pack(fill=tk.X, ipady=4, pady=(4, 16))

        def _on_url_change(*_):
            u = url_var.get().strip()
            if u and not name_var.get().strip():
                base = u.rstrip("/").split("/")[-1]
                if base.endswith(".git"):
                    base = base[:-4]
                if base:
                    name_var.set(base)

        url_var.trace_add("write", _on_url_change)
        if url_var.get():
            _on_url_change()

        btn_row = tk.Frame(body, bg="#1e1e1e")
        btn_row.pack(fill=tk.X)

        def do_clone():
            url = url_var.get().strip()
            base_dir = dir_var.get().strip()
            p_name = name_var.get().strip()
            if not url or not base_dir:
                messagebox.showwarning("Ошибка", "Укажите URL и папку для сохранения!", parent=win)
                return
            if not p_name:
                p_name = url.rstrip("/").split("/")[-1]
                if p_name.endswith(".git"):
                    p_name = p_name[:-4]
            if not p_name:
                p_name = "cloned_repo"

            target_path = os.path.join(base_dir, p_name)
            if os.path.exists(target_path) and os.listdir(target_path):
                messagebox.showerror("Ошибка", f"Папка уже существует и не пуста:\n{target_path}", parent=win)
                return

            win.destroy()
            self.log_write(f"\n⬇️ [Git Clone] Клонирую {url} в {target_path}...\n", "log_head")
            self.status_var.set(f"⏳ Клонирую репозиторий: {p_name}...")

            def worker():
                os.makedirs(base_dir, exist_ok=True)
                rc, out = self._run_git(["clone", url, p_name], cwd=base_dir, use_auth=True, timeout=300)
                if rc == 0:
                    self.after(0, lambda: (
                        self.log_write(f"✅ [Git Clone] Успешно клонировано в {target_path}!\n", "log_ok"),
                        self.status_var.set(f"✅ Проект {p_name} успешно клонирован!"),
                        self.projects.append(target_path) if target_path not in self.projects else None,
                        self.switch_project(target_path)
                    ))
                else:
                    self.after(0, lambda: (
                        self.log_write(f"❌ [Git Clone] Ошибка клонирования:\n{out.strip()}\n", "log_err"),
                        self.status_var.set("🔴 Ошибка клонирования (см. лог).")
                    ))

            threading.Thread(target=worker, daemon=True).start()

        bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}
        tk.Button(btn_row, text="⬇️ Клонировать", bg="#1f6f54", fg="white", activebackground="#29916e", command=do_clone, **bs_d).pack(side=tk.LEFT)
        tk.Button(btn_row, text="Отмена", bg="#333337", fg="#cccccc", activebackground="#44444a", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
        url_ent.focus_set()

    def close_project_tab(self, proj_path):
        if proj_path in self.projects and len(self.projects) > 1:
            self.projects.remove(proj_path)
            if self.active_project == proj_path:
                self.active_project = self.projects[0]
            self._save_config()
            self._render_project_tabs()
            self.reload_project()

    def switch_project(self, proj_path):
        prev_proj = self.active_project
        if self._autopilot_running and self._norm_proj_key(proj_path) != self._norm_proj_key(prev_proj):
            self.stop_autopilot(silent=True)
        if prev_proj and prev_proj != proj_path and os.path.isdir(prev_proj):
            self._sync_project_repo_stats(prev_proj, write_if_missing=False, write_if_changed=True, save_cfg=False)
        self.active_project = proj_path
        self._load_project_git_prefs(proj_path)
        self.modified_methods.clear()
        self.modified_files.clear()
        self.file_diffs.clear()
        self.last_ai_commit_title = ""
        self.last_ai_commit_desc = ""
        self._git_branch_filter = None
        self._git_selected_sha = None
        self._git_show_local_changes = False
        self.search_var.set("")
        self._update_git_pull_button_ui(conflicts=0, behind=0)
        self._save_config()
        self._render_project_tabs()
        self.reload_project()
        self._refresh_steps_tree()
        self._refresh_pending_pushes_tree()
        self._refresh_project_chat_ui()
        if self.active_view_mode == "git":
            self.refresh_git_fork_view()
        saved_u = self._get_active_project_chat_url()
        is_pinned = self._is_project_chat_pinned()
        if saved_u and is_pinned:
            u_note = " | 📌 Чат закреплён"
        elif saved_u:
            u_note = " | 🔗 Чат сохранён"
        else:
            u_note = ""
        self.status_var.set(f"Активный проект: {proj_path}{u_note}")
        if self.auto_git_pull_var.get():
            self.after(400, lambda: self._git_sync_pull_async(is_auto=True, silent_auth=True))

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

    def _wants_commit_block(self) -> bool:
        if self.auto_git_push_var.get():
            return True
        if self.active_project and os.path.isdir(os.path.join(self.active_project, ".git")):
            return True
        return False

    def _get_active_cheatsheet(self) -> str:
        return AI_CHEATSHEET_COMMIT if self._wants_commit_block() else AI_CHEATSHEET

    def copy_selected_file_with_cheatsheet(self):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0], "values")
        if vals:
            code = self.files_cache.get(vals[0], "")
            sheet = self._get_active_cheatsheet()
            self.set_clipboard(f"Вот актуальный код файла:\n\nFILE: {vals[0]}\n```\n{code}\n```\n\n{sheet}")
            mode_lbl = "Шпаргалка (Коммит)" if self.auto_git_push_var.get() else "Шпаргалка"
            self.status_var.set(f"📋 Файл [{vals[0]}] + {mode_lbl} скопированы!")

    def show_cheatsheet_in_editor(self):
        if self.active_view_mode != "code":
            self.show_code_view()
        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(text="🤖 Мини-шпаргалка для ИИ-агентов (только код)")
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, AI_CHEATSHEET)

    def copy_cheatsheet_only(self):
        self.show_cheatsheet_in_editor()
        self.set_clipboard(AI_CHEATSHEET)
        self.status_var.set("📖 Шпаргалка (только код) скопирована в буфер!")

    def show_commit_cheatsheet_in_editor(self):
        if self.active_view_mode != "code":
            self.show_code_view()
        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(text="📝 Шпаргалка для ИИ (Название коммита + 1–2 предложения + код)")
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, AI_CHEATSHEET_COMMIT)

    def copy_commit_cheatsheet_only(self):
        self.show_commit_cheatsheet_in_editor()
        self.set_clipboard(AI_CHEATSHEET_COMMIT)
        self.status_var.set("📝 Шпаргалка с коммитом (COMMIT_TITLE + COMMIT_DESC) скопирована в буфер!")

    def show_and_copy_browser_script(self):
        if self.active_view_mode != "code":
            self.show_code_view()
        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(text="🌐 Инструкция и JS-скрипт авто-отправки из браузера (скрипт уже скопирован в буфер!)")
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, BROWSER_JS_GUIDE)
        self.set_clipboard(BROWSER_JS_SCRIPT)
        self.status_var.set("🌐 Чистый JS-скрипт для браузера скопирован в буфер обмена! Следуйте инструкции на экране.")

    def _extract_file_skeleton(self, rel_path: str, content: str) -> str:
        """Вытаскивает из файла только структуру: namespace, классы, поля, свойства и сигнатуры методов без их тел."""
        ext = os.path.splitext(rel_path)[1].lower()
        lines = content.split('\n')
        out = [f"📄 FILE: {rel_path}"]

        # 1. PYTHON (.py)
        if ext == '.py':
            try:
                tree = ast.parse(content)
                for node in tree.body:
                    if isinstance(node, ast.ClassDef):
                        bases = ", ".join(ast.unparse(b) for b in node.bases) if getattr(node, 'bases', None) else ""
                        base_str = f"({bases})" if bases else ""
                        cls_hdr_idx = len(out)
                        out.append(f"  📦 class {node.name}{base_str}:")
                        init_fields = []
                        for sub in node.body:
                            if isinstance(sub, ast.AnnAssign) and isinstance(sub.target, ast.Name):
                                t_str = ast.unparse(sub.annotation) if sub.annotation else "Any"
                                out.append(f"    • [Поле] {sub.target.id}: {t_str}")
                            elif isinstance(sub, ast.Assign):
                                for t in sub.targets:
                                    if isinstance(t, ast.Name):
                                        out.append(f"    • [Поле] {t.id}")
                            elif isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                                if sub.name == "__init__":
                                    for stmt in ast.walk(sub):
                                        if isinstance(stmt, (ast.Assign, ast.AnnAssign)):
                                            targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
                                            for tg in targets:
                                                if isinstance(tg, ast.Attribute) and isinstance(tg.value, ast.Name) and tg.value.id == "self":
                                                    if tg.attr not in init_fields:
                                                        init_fields.append(tg.attr)
                                args_str = ast.unparse(sub.args) if hasattr(ast, "unparse") else "..."
                                ret_str = f" -> {ast.unparse(sub.returns)}" if getattr(sub, "returns", None) else ""
                                pref = "async def" if isinstance(sub, ast.AsyncFunctionDef) else "def"
                                out.append(f"    🔧 {pref} {sub.name}({args_str}){ret_str}")
                        for f_name in reversed(init_fields):
                            out.insert(cls_hdr_idx + 1, f"    • [Поле] self.{f_name}")
                    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        args_str = ast.unparse(node.args) if hasattr(ast, "unparse") else "..."
                        ret_str = f" -> {ast.unparse(node.returns)}" if getattr(node, "returns", None) else ""
                        pref = "async def" if isinstance(node, ast.AsyncFunctionDef) else "def"
                        out.append(f"  🔧 {pref} {node.name}({args_str}){ret_str}")
                return "\n".join(out)
            except Exception:
                pass

        # 2. C# / JAVA / TS / JS / C++ (.cs, .ts, .js, .java, .cpp, .h)
        if ext in ('.cs', '.java', '.ts', '.tsx', '.js', '.jsx', '.cpp', '.h', '.hpp'):
            m_ns = re.search(r'^\s*namespace\s+([A-Za-z0-9_.]+)', content, re.MULTILINE)
            if m_ns:
                out[0] += f"  (namespace {m_ns.group(1)})"

            clean_lines = []
            in_blk = False
            in_verb = False
            raw_q = 0
            for ln in lines:
                cl, in_blk, in_verb, raw_q = _strip_c_comments_and_strings_line(ln, in_blk, in_verb, raw_q)
                clean_lines.append(cl)

            type_rx = re.compile(
                r'^\s*((?:(?:public|private|protected|internal|static|sealed|abstract|partial|readonly|ref|file|unsafe|new|export|default|declare)\s+)*'
                r'(record\s+(?:class|struct)|class|struct|interface|record|enum)\s+([A-Za-z_][A-Za-z0-9_<>]*)(?:\s*:\s*([^{;]+))?)'
            )

            idx = 0
            while idx < len(lines):
                line = clean_lines[idx]
                m_type = type_rx.match(line)
                if m_type:
                    full_hdr = " ".join(m_type.group(1).strip().split())
                    kind = m_type.group(2)
                    end_ln = find_brace_block_end(lines, idx)

                    # Собираем атрибуты над классом ([Area], [Route], [ApiController])
                    cls_attrs = []
                    k = idx - 1
                    while k >= 0 and lines[k].strip().startswith('['):
                        cls_attrs.insert(0, lines[k].strip())
                        k -= 1
                    attr_prefix = (" ".join(cls_attrs) + " ") if cls_attrs else ""
                    out.append(f"  📦 {attr_prefix}{full_hdr}")

                    if kind == 'enum':
                        body_txt = " ".join(cl.strip() for cl in clean_lines[idx + 1:end_ln])
                        body_txt = body_txt.strip('{} ').strip()
                        if body_txt:
                            out.append(f"    • [Значения] {body_txt[:140]}")
                        idx = max(end_ln, idx + 1)
                        continue

                    # Сканируем только уровень самого класса (rel_depth == 1), пропуская внутренности методов
                    rel_depth = 0
                    pending_attrs = []
                    for i in range(idx, min(end_ln, len(lines))):
                        code_line = clean_lines[i].strip()
                        if not code_line:
                            continue

                        if i == idx:
                            rel_depth += code_line.count('{') - code_line.count('}')
                            continue

                        if rel_depth == 1:
                            raw_stripped = lines[i].strip()
                            if raw_stripped.startswith('['):
                                pending_attrs.append(raw_stripped)
                                continue

                            at_str = (" ".join(pending_attrs) + " ") if pending_attrs else ""

                            # Свойство C# ({ get; set; })
                            if re.search(r'\{\s*(?:get|set|init)\b', code_line):
                                prop_sig = code_line.split('{')[0].strip()
                                out.append(f"    • [Свойство] {at_str}{prop_sig} {{ get; set; }}")
                                pending_attrs.clear()

                            # Метод или конструктор
                            elif '(' in code_line and (
                                    '=' not in code_line.split('(')[0]
                                    or 'operator ' in code_line.split('(')[0]
                            ):
                                sig_parts = [code_line]
                                k_ln = i
                                while ')' not in sig_parts[-1] and k_ln + 1 < min(end_ln, len(lines)):
                                    k_ln += 1
                                    nxt = clean_lines[k_ln].strip()
                                    if nxt:
                                        sig_parts.append(nxt)
                                full_sig = " ".join(sig_parts)
                                full_sig = full_sig.split('{')[0].split('=>')[0].strip().rstrip(';')
                                if full_sig and not full_sig.startswith(
                                        ('if ', 'for ', 'foreach ', 'while ', 'switch ', 'catch ')):
                                    out.append(f"    🔧 {at_str}{full_sig}")
                                pending_attrs.clear()

                            # Выражение-свойство (public string Name => ...)
                            elif '=>' in code_line and '(' not in code_line.split('=>')[0]:
                                prop_sig = code_line.split('=>')[0].strip()
                                out.append(f"    • [Свойство] {at_str}{prop_sig}")
                                pending_attrs.clear()

                            # Поле класса (private readonly AppDbContext _context;)
                            elif code_line.endswith(';') and not code_line.startswith(('using ', 'return ')):
                                field_sig = code_line.split('=')[0].strip().rstrip(';')
                                out.append(f"    • [Поле] {at_str}{field_sig}")
                                pending_attrs.clear()

                            elif not code_line.startswith('{'):
                                pending_attrs.clear()

                        rel_depth += code_line.count('{') - code_line.count('}')

                    idx = max(end_ln, idx + 1)
                    continue
                idx += 1

            # Добавляем top-level функции вне классов (например, локальные методы в Program.cs)
            for item in self.struct_cache.get(rel_path) or parse_code_structure(content, ext):
                if item.get('kind') == 'func':
                    s_i = max(0, int(item['start']) - 1)
                    e_i = min(len(lines), max(s_i + 1, min(int(item['end']), s_i + 5)))
                    sig_parts = []
                    for k_ln in range(s_i, e_i):
                        part = clean_lines[k_ln].strip()
                        if part:
                            sig_parts.append(part)
                        if ')' in part:
                            break
                    full_sig = " ".join(sig_parts).split('{')[0].split('=>')[0].strip().rstrip(';')
                    if full_sig:
                        out.append(f"  🔧 {full_sig}")

            return "\n".join(out)

        # 3. RAZOR VIEWS (.cshtml, .razor)
        if ext in ('.cshtml', '.razor'):
            for l in lines[:35]:
                s = l.strip()
                if s.startswith(('@model ', '@page', '@inject ')):
                    out.append(f"    • {s}")
            if len(out) == 1:
                out[0] += f"  (View, {len(lines)} стр.)"
            return "\n".join(out)

        # 4. ФАЙЛ ПРОЕКТА (.csproj)
        if ext == '.csproj':
            pkgs = re.findall(r'<PackageReference\s+Include="([^"]+)"', content)
            if pkgs:
                out.append(f"    • [Пакеты] {', '.join(pkgs)}")
            return "\n".join(out)

        # 5. ОСТАЛЬНЫЕ ФАЙЛЫ (.json, .css, .html, .sql и т.д.)
        out[0] += f"  ({len(lines)} стр.)"
        return "\n".join(out)

    def _estimate_tokens(self, text: str) -> int:
        if not text:
            return 0
        return max(1, round(len(text.encode("utf-8")) / 3.55))

    def _format_tok(self, tokens: int) -> str:
        return f"{int(tokens):,}".replace(",", " ")

    def _get_file_skeleton_cached(self, rel_path: str, content: str | None = None) -> tuple[str, int]:
        cached = self._skeleton_cache.get(rel_path)
        if cached is not None:
            return cached
        if content is None:
            content = self.files_cache.get(rel_path, "")
        skel = self._extract_file_skeleton(rel_path, content)
        tok = self._estimate_tokens(skel)
        self._skeleton_cache[rel_path] = (skel, tok)
        return skel, tok

    def _get_filtered_project_files(self, proj_path: str | None = None, files_map: dict | None = None) -> list[str]:
        target_proj = proj_path or self.active_project
        f_map = files_map if files_map is not None else self.files_cache
        key = self._norm_proj_key(target_proj)
        excl_cfg = self._project_plan_excluded.get(key) or {}
        excl_files = set(excl_cfg.get("files", []))
        excl_dirs = set(excl_cfg.get("dirs", []))
        if "" in excl_dirs:
            return []
        res = []
        stats_name = getattr(self, "PROJECT_STATS_FILE", ".ai_bridge_stats.json")
        for rp in f_map.keys():
            if rp == stats_name or rp.endswith("/" + stats_name):
                continue
            if rp in excl_files:
                continue
            parts = rp.split("/")
            if any("/".join(parts[:i]) in excl_dirs for i in range(1, len(parts))):
                continue
            res.append(rp)
        return res

    def copy_project_with_prompt(self):
        if not self.files_cache:
            return
        target_files = (
            self._get_filtered_project_files()
            if self.apply_ctx_filter_to_all_var.get()
            else list(self.files_cache.keys())
        )
        skeletons = [self._get_file_skeleton_cached(rp, self.files_cache[rp])[0] for rp in target_files]
        sheet = self._get_active_cheatsheet()
        project_map = (
                "Вот полная архитектурная структура проекта (все файлы, классы, поля, свойства и сигнатуры методов).\n"
                "Используй эти точные названия классов, свойств, полей и путей к файлам:\n\n"
                + "\n\n".join(skeletons)
                + "\n\n"
                + sheet
        )
        tok_est = self._estimate_tokens(project_map)
        self.set_clipboard(project_map)
        excl_cnt = len(self.files_cache) - len(target_files)
        excl_note = f" | исключено фильтром: {excl_cnt}" if excl_cnt > 0 else ""
        self.view_mode_lbl.config(
            text=f"🗺️ Архитектурная карта проекта ({len(target_files)}/{len(self.files_cache)} ф., ~{self._format_tok(tok_est)} ток.{excl_note})"
        )
        self.editor.delete("1.0", tk.END)
        self.editor.insert(tk.END, project_map)
        mode_lbl = "Шпаргалка (Коммит)" if self.auto_git_push_var.get() else "Шпаргалка"
        self.status_var.set(
            f"📋 Скопирована структура ({len(target_files)}/{len(self.files_cache)} ф., ~{self._format_tok(tok_est)} ток.{excl_note}) + {mode_lbl}!"
        )

    # ================= АВТОСБОР ФАЙЛОВ ПО ЗАПРОСУ ИЗ ОТВЕТА ИИ =================
    def _guess_code_lang(self, rel_path: str) -> str:
        ext = os.path.splitext(rel_path)[1].lower()
        return {
            '.cs': 'csharp', '.cshtml': 'cshtml', '.razor': 'razor', '.py': 'python',
            '.js': 'javascript', '.ts': 'typescript', '.tsx': 'tsx', '.jsx': 'jsx',
            '.html': 'html', '.css': 'css', '.scss': 'scss', '.json': 'json',
            '.xml': 'xml', '.csproj': 'xml', '.xaml': 'xml', '.config': 'xml',
            '.sql': 'sql', '.cpp': 'cpp', '.h': 'cpp', '.hpp': 'cpp', '.java': 'java',
            '.md': 'markdown', '.yml': 'yaml', '.yaml': 'yaml',
        }.get(ext, '')

    def _match_dir_hint(self, dir_cand: str, all_dirs: dict[str, str]) -> str | None:
        norm_d = dir_cand.strip().replace('\\', '/').strip('/')
        if not norm_d:
            return None
        low_d = norm_d.casefold()
        if low_d in all_dirs:
            return all_dirs[low_d]
        suf = [v for k, v in all_dirs.items() if k.endswith('/' + low_d)]
        if suf:
            return min(suf, key=len)
        parts = low_d.split('/')
        for cut in range(1, len(parts)):
            sub = '/'.join(parts[cut:])
            if sub in all_dirs:
                return all_dirs[sub]
            suf = [v for k, v in all_dirs.items() if k.endswith('/' + sub)]
            if suf:
                return min(suf, key=len)
        return None

    def _resolve_requested_file_in_keys(
        self,
        cand: str,
        files_keys: list[str],
        proj_name: str,
        line_dir: str | None,
        last_dir: str | None,
        line_tokens: set[str],
    ) -> str | None:
        norm = cand.strip().replace('\\', '/')
        while norm.startswith(('./', '/')):
            norm = norm[2:] if norm.startswith('./') else norm[1:]
        if not norm:
            return None
        norm_low = norm.casefold()
        base_low = os.path.basename(norm).casefold()

        for k in files_keys:
            if k.casefold() == norm_low:
                return k

        def pick_best(cands: list[str]) -> str:
            if len(cands) == 1:
                return cands[0]

            def score(k: str):
                d_low = os.path.dirname(k).casefold()
                ld_low = line_dir.casefold() if line_dir else ""
                prev_low = last_dir.casefold() if last_dir else ""
                same_line_dir = 1 if (ld_low and d_low == ld_low) else 0
                rel_line_dir = 1 if (ld_low and (d_low.startswith(ld_low + '/') or ld_low.startswith(d_low + '/'))) else 0
                dir_parts = {p for p in d_low.split('/') if p}
                tok_hits = len(dir_parts & line_tokens)
                same_last_dir = 1 if (prev_low and d_low == prev_low) else 0
                return (same_line_dir, rel_line_dir, tok_hits, same_last_dir, -k.count('/'), -len(k))

            return max(cands, key=score)

        if '/' in norm_low:
            suffix_hits = [k for k in files_keys if k.casefold().endswith('/' + norm_low)]
            if suffix_hits:
                return pick_best(suffix_hits)

            parts = norm_low.split('/')
            for cut in range(1, len(parts)):
                sub = '/'.join(parts[cut:])
                if '/' not in sub:
                    same_base = [k for k in files_keys if os.path.basename(k).casefold() == sub]
                    if len(same_base) == 1:
                        return same_base[0]
                    if proj_name and parts[0] == proj_name and same_base:
                        exact_root = [k for k in same_base if k.casefold() == sub]
                        if exact_root:
                            return exact_root[0]
                        return pick_best(same_base)
                    break
                exact_sub = [k for k in files_keys if k.casefold() == sub]
                if exact_sub:
                    return pick_best(exact_sub)
                suf_sub = [k for k in files_keys if k.casefold().endswith('/' + sub)]
                if suf_sub:
                    return pick_best(suf_sub)
            return None

        same_base = [k for k in files_keys if os.path.basename(k).casefold() == base_low]
        if not same_base:
            return None
        return pick_best(same_base)

    def _try_resolve_on_disk(self, cand: str, proj_path: str | None, proj_name: str) -> str | None:
        if not proj_path or not os.path.isdir(proj_path):
            return None
        norm = cand.strip().replace('\\', '/')
        while norm.startswith(('./', '/')):
            norm = norm[2:] if norm.startswith('./') else norm[1:]
        if not norm:
            return None

        attempts = [norm]
        parts = norm.split('/')
        if len(parts) > 1 and proj_name and parts[0].casefold() == proj_name:
            attempts.append('/'.join(parts[1:]))

        for rel_try in attempts:
            abs_p = os.path.normpath(os.path.join(proj_path, rel_try))
            try:
                if os.path.isfile(abs_p) and os.path.getsize(abs_p) <= MAX_FILE_SIZE:
                    rel_real = os.path.relpath(abs_p, proj_path).replace('\\', '/')
                    if not rel_real.startswith('..') and not any(seg in IGNORE_DIRS for seg in rel_real.split('/')):
                        return rel_real
            except Exception:
                pass
        return None

    def _extract_and_resolve_requested_files(
        self,
        raw_text: str,
        proj_path: str | None,
        files_map: dict[str, str],
        struct_map: dict | None = None,
    ) -> tuple[list[str], list[str]]:
        files_keys = list(files_map.keys())
        proj_name = os.path.basename(proj_path.rstrip('/\\')).casefold() if proj_path else ""
        all_dirs = {os.path.dirname(k).casefold(): os.path.dirname(k) for k in files_keys if '/' in k}

        all_exts = tuple(dict.fromkeys(CODE_EXTS + ('.config', '.yml', '.yaml', '.txt', '.sln', '.props')))
        ext_pat = "|".join(re.escape(e.lstrip('.')) for e in sorted(all_exts, key=len, reverse=True))
        mention_rx = re.compile(
            rf'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))(?![A-Za-z0-9_])',
            re.IGNORECASE,
        )
        dir_rx = re.compile(r'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_.-]+(?:[/\\][A-Za-z0-9_.-]+)+[/\\]?)(?![A-Za-z0-9_.-])')

        has_need_files = bool(re.search(r'^\s*(?:[*#`>\s]*)?NEED_FILES\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
        parse_text = raw_text
        if has_need_files:
            nf_lines = []
            in_nf = False
            for ln in raw_text.split('\n'):
                s = ln.strip()
                if re.match(r'^(?:[*#`>\s]*)?NEED_FILES\s*:', s, re.IGNORECASE):
                    in_nf = True
                    after = re.sub(r'^(?:[*#`>\s]*)?NEED_FILES\s*:', '', s, flags=re.IGNORECASE).strip()
                    if after and not after.startswith('```'):
                        nf_lines.append(after)
                    continue
                if in_nf:
                    if s.startswith('```'):
                        if nf_lines:
                            in_nf = False
                        continue
                    if re.match(r'^(?:[*#`>\s]*)?(?:NEED_METHODS|COMMIT_TITLE|COMMIT_DESC|PLAN_STEPS)\s*:', s, re.IGNORECASE):
                        in_nf = False
                        continue
                    if s:
                        nf_lines.append(ln)
            if nf_lines:
                parse_text = '\n'.join(nf_lines)

        stem_map: dict[str, list[str]] = {}
        for k in files_keys:
            st = os.path.splitext(os.path.basename(k))[0].casefold()
            stem_map.setdefault(st, []).append(k)

        class_map: dict[str, list[str]] = {}
        if struct_map:
            for rel_p, items in struct_map.items():
                for it in items:
                    if it.get('kind') == 'class':
                        class_map.setdefault(it['raw_name'].casefold(), []).append(rel_p)

        found, seen_found = [], set()
        missing, seen_missing = [], set()
        last_dir = None

        for line in parse_text.split('\n'):
            clean_line = re.sub(r'^\s*(?:[-*•–—]|\d+[.)])\s+', '', line).strip()
            if not clean_line or clean_line.startswith('```'):
                continue
            line_tokens = {w.casefold() for w in re.findall(r'[A-Za-z0-9_]{2,}', clean_line)}
            line_dir = None

            for dm in dir_rx.finditer(clean_line):
                before_d = clean_line[max(0, dm.start() - 8):dm.start()].lower()
                if before_d.endswith(('http://', 'https://')):
                    continue
                matched_d = self._match_dir_hint(dm.group(1), all_dirs)
                if matched_d:
                    line_dir = matched_d
                    last_dir = matched_d
                    break

            raw_matches = []
            for m in mention_rx.finditer(clean_line):
                before = clean_line[max(0, m.start() - 8):m.start()].lower()
                if before.endswith(('http://', 'https://')) or '://' in m.group(1):
                    continue
                raw_matches.append(m.group(1))

            if not raw_matches:
                if has_need_files:
                    stem_cands = re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{2,})\b', clean_line)
                    matched_stem = False
                    for tok in stem_cands:
                        tl = tok.casefold()
                        if tl in ('file', 'files', 'need_files', 'text', 'code', 'none', 'нет'):
                            continue
                        hits = stem_map.get(tl) or class_map.get(tl) or []
                        for h in hits:
                            if h not in seen_found:
                                seen_found.add(h)
                                found.append(h)
                            matched_stem = True
                    if not matched_stem:
                        plain_f = clean_line.strip(' `*"\',;')
                        if plain_f and re.search(r'[A-Za-z_]', plain_f) and plain_f.lower() not in ('file', 'files', 'none', 'нет'):
                            if plain_f.casefold() not in seen_missing:
                                seen_missing.add(plain_f.casefold())
                                missing.append(plain_f)
                continue

            # Если на строке есть полный путь, используем его папку как контекст даже если короткое имя стоит раньше
            if line_dir is None:
                for cand in raw_matches:
                    if '/' in cand or '\\' in cand:
                        pre_res = self._resolve_requested_file_in_keys(cand, files_keys, proj_name, None, last_dir, line_tokens)
                        if pre_res:
                            d = os.path.dirname(pre_res)
                            if d:
                                line_dir = d
                                break

            for cand in raw_matches:
                resolved = self._resolve_requested_file_in_keys(cand, files_keys, proj_name, line_dir, last_dir, line_tokens)
                if not resolved:
                    resolved = self._try_resolve_on_disk(cand, proj_path, proj_name)
                if resolved:
                    if resolved not in seen_found:
                        seen_found.add(resolved)
                        found.append(resolved)
                    d = os.path.dirname(resolved)
                    if d and ('/' in cand or '\\' in cand or line_dir is None):
                        line_dir = d
                        last_dir = d
                else:
                    norm_m = cand.replace('\\', '/')
                    if norm_m.casefold() not in seen_missing:
                        seen_missing.add(norm_m.casefold())
                        missing.append(norm_m)

        # Запасной режим (только если в тексте вообще не было имен с расширениями): ищем по именам файлов/классов в `...` или **...**
        if not found and not missing:
            toks = re.findall(r'`([A-Za-z_][A-Za-z0-9_]{2,})`|\*\*([A-Za-z_][A-Za-z0-9_]{2,})\*\*', raw_text)
            candidates = [a or b for a, b in toks]
            if not candidates:
                candidates = re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{3,})\b', raw_text)

            for tok in candidates:
                tl = tok.casefold()
                hits = stem_map.get(tl) or class_map.get(tl) or []
                for h in hits:
                    if h not in seen_found:
                        seen_found.add(h)
                        found.append(h)

        return found, missing

    def collect_requested_files_from_clipboard(self):
        raw_clip = self.get_clipboard().replace('\r\n', '\n')
        if not raw_clip.strip():
            self.status_var.set("⚠️ Буфер обмена пуст! Скопируйте ответ ИИ со списком нужных файлов.")
            messagebox.showinfo("Буфер пуст", "Сначала скопируйте сообщение нейросети со списком файлов, затем нажмите эту кнопку.")
            return

        if (
            (self._last_collected_bundle and raw_clip.strip() == self._last_collected_bundle.strip())
            or raw_clip.lstrip().startswith(("Вот запрошенные файлы (", "Вот запрошенные методы ("))
        ):
            self.status_var.set("ℹ️ Собранный код уже в буфере обмена — просто нажмите Ctrl+V в чате с ИИ!")
            return

        self.reload_project()

        found_paths, missing_mentions = self._extract_and_resolve_requested_files(
            raw_clip, self.active_project, self.files_cache, self.struct_cache
        )

        # Если открыта не та вкладка проекта — автоматически находим проект, где этих файлов больше!
        switched_to = None
        if len(self.projects) > 1 and (not found_paths or missing_mentions):
            best_proj = self.active_project
            best_count = len(found_paths)
            for proj_path in self.projects:
                if proj_path == self.active_project:
                    continue
                p_files = self._read_project_files_quick(proj_path)
                cand_found, _ = self._extract_and_resolve_requested_files(raw_clip, proj_path, p_files, None)
                if len(cand_found) > best_count:
                    best_count = len(cand_found)
                    best_proj = proj_path
            if best_proj != self.active_project:
                self.switch_project(best_proj)
                switched_to = os.path.basename(best_proj.rstrip('/\\'))
                found_paths, missing_mentions = self._extract_and_resolve_requested_files(
                    raw_clip, self.active_project, self.files_cache, self.struct_cache
                )

        now_t = datetime.now().strftime("%H:%M:%S")
        if self.log_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 70 + "\n", "log_head")

        if not found_paths:
            self.log_write(f"🕒 [{now_t}] 📥 ПОИСК ФАЙЛОВ ИЗ ОТВЕТА ИИ: совпадений не найдено.\n", "log_err")
            if missing_mentions:
                self.log_write(f"❌ Упомянуты, но не найдены в проекте: {', '.join(missing_mentions)}\n", "log_reason")
            else:
                self.log_write("ℹ️ В тексте из буфера не обнаружено названий файлов проекта.\n", "log_info")
            self.status_var.set("⚠️ Не удалось найти файлы проекта в тексте из буфера обмена.")
            return

        collected = []
        for rel_path in found_paths:
            content = self.files_cache.get(rel_path)
            if content is None and self.active_project:
                abs_p = os.path.join(self.active_project, rel_path)
                try:
                    with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
                        content = f.read().replace('\r\n', '\n')
                except Exception:
                    content = None
            if content is not None:
                collected.append((rel_path, content))
            elif rel_path not in missing_mentions:
                missing_mentions.append(rel_path)

        parts = []
        total_lines = 0
        for rel_path, content in collected:
            lang = self._guess_code_lang(rel_path)
            clean_c = content.rstrip('\n')
            total_lines += clean_c.count('\n') + 1 if clean_c else 0
            parts.append(f"FILE: {rel_path}\n```{lang}\n{clean_c}\n```")

        if self._wants_commit_block():
            reply_rule = (
                "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
                "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
            )
        else:
            reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."

        bundle = (
            f"Вот запрошенные файлы ({len(collected)} шт.):\n\n"
            + "\n\n".join(parts)
            + reply_rule
        )
        total_kb = len(bundle.encode("utf-8")) / 1024.0

        self._last_collected_bundle = bundle
        self.set_clipboard(bundle)

        if switched_to:
            self.log_write(f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info")
        self.log_write(
            f"🕒 [{now_t}] 📥 СОБРАНО ФАЙЛОВ ИЗ ОТВЕТА ИИ: {len(collected)} шт. | Не найдено: {len(missing_mentions)} | {total_lines} стр. ({total_kb:.1f} КБ)\n",
            "log_head",
        )
        self.log_write("-" * 70 + "\n", "log_head")
        for idx, (rel_path, content) in enumerate(collected, 1):
            ln_cnt = content.count('\n') + 1 if content else 0
            self.log_write(f"✅ {idx:2d}. {rel_path} ({ln_cnt} стр.)\n", "log_ok")
        for miss in missing_mentions:
            self.log_write(f"❌ Не найден: {miss}\n", "log_err")
        self.log_write("📋 Готовый пакет файлов скопирован в буфер обмена — просто нажмите Ctrl+V в чате!\n", "log_info")

        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(
            text=f"📥 Собрано файлов для ИИ: {len(collected)} шт. ({total_kb:.1f} КБ) — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
        )
        self.editor.delete("1.0", tk.END)
        self.editor.insert(
            tk.END,
            f"=== 📥 СОБРАНО ФАЙЛОВ: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ) — УЖЕ В БУФЕРЕ (Ctrl+V)! ===\n",
            "header",
        )
        for idx, (rel_path, content) in enumerate(collected, 1):
            ln_cnt = content.count('\n') + 1 if content else 0
            self.editor.insert(tk.END, f"+ {idx:2d}. {rel_path} ({ln_cnt} стр.)\n", "diff_add")
        if missing_mentions:
            self.editor.insert(tk.END, "\n=== ❌ НЕ НАЙДЕНО В ПРОЕКТЕ ===\n", "header")
            for miss in missing_mentions:
                self.editor.insert(tk.END, f"- {miss}\n", "diff_del")
        self.editor.insert(tk.END, f"\n{'=' * 70}\n=== 📋 ТЕКСТ, СКОПИРОВАННЫЙ В БУФЕР ОБМЕНА ===\n\n", "header")
        self.editor.insert(tk.END, bundle)

        miss_note = f" | ❌ Не найдено: {len(missing_mentions)}" if missing_mentions else ""
        self.status_var.set(
            f"📥 Собрано файлов: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ){miss_note} — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
        )

    def _build_struct_map_quick(self, files_map: dict[str, str]) -> dict:
        s_map = {}
        for rel_p, content in files_map.items():
            ext = os.path.splitext(rel_p)[1].lower()
            if ext in ('.py', '.cs', '.cpp', '.h', '.hpp', '.java', '.js', '.ts', '.tsx', '.jsx'):
                try:
                    s_map[rel_p] = parse_code_structure(content, ext)
                except Exception:
                    s_map[rel_p] = []
        return s_map

    def _extract_and_resolve_requested_methods(
        self,
        raw_text: str,
        proj_path: str | None,
        files_map: dict[str, str],
        struct_map: dict | None = None,
    ) -> tuple[list[dict], list[str]]:
        if struct_map is None:
            struct_map = self._build_struct_map_quick(files_map)

        files_keys = list(files_map.keys())
        proj_name = os.path.basename(proj_path.rstrip('/\\')).casefold() if proj_path else ""

        by_name: dict[str, list[dict]] = {}
        by_file_class: dict[tuple[str, str], dict] = {}
        class_names_set: set[str] = set()
        for rel_p, items in struct_map.items():
            for it in items:
                kind = it.get('kind', 'func')
                rname = it.get('raw_name', '')
                if not rname:
                    continue
                if kind == 'class':
                    class_names_set.add(rname.casefold())
                    cls_entry = {
                        'rel_path': rel_p,
                        'class_name': rname,
                        'method_name': '',
                        'raw_name': rname,
                        'kind': 'class',
                        'start': int(it['start']),
                        'end': int(it['end']),
                        'label': rname,
                    }
                    by_name.setdefault(rname.casefold(), []).append(cls_entry)
                    by_file_class[(rel_p.casefold(), rname.casefold())] = cls_entry
                    for sub in it.get('children', []):
                        sname = sub.get('raw_name', '')
                        if not sname:
                            continue
                        sub_entry = {
                            'rel_path': rel_p,
                            'class_name': rname,
                            'method_name': sname,
                            'raw_name': sname,
                            'kind': sub.get('kind', 'func'),
                            'start': int(sub['start']),
                            'end': int(sub['end']),
                            'label': f"{rname}.{sname}",
                        }
                        by_name.setdefault(sname.casefold(), []).append(sub_entry)
                else:
                    fn_entry = {
                        'rel_path': rel_p,
                        'class_name': '',
                        'method_name': rname,
                        'raw_name': rname,
                        'kind': 'func',
                        'start': int(it['start']),
                        'end': int(it['end']),
                        'label': rname,
                    }
                    by_name.setdefault(rname.casefold(), []).append(fn_entry)

        all_exts = tuple(dict.fromkeys(CODE_EXTS + ('.config', '.yml', '.yaml', '.txt', '.sln', '.props')))
        ext_set = {e.lower() for e in all_exts} | {'.user', '.xpi', '.exe', '.dll', '.pdb', '.png', '.jpg', '.svg', '.ico', '.log'}
        ext_pat = "|".join(re.escape(e.lstrip('.')) for e in sorted(all_exts, key=len, reverse=True))

        file_rx = re.compile(
            rf'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))(?![A-Za-z0-9_])',
            re.IGNORECASE,
        )
        explicit_pair_rx = re.compile(
            rf'(?<![A-Za-z0-9_./\\])([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))\s*(?:::|->|→|:(?=\s+[A-Za-z_~]))\s*'
            rf'([A-Za-z_~][A-Za-z0-9_.]*(?:<[^>\n]*>)?(?:\.+[A-Za-z_~][A-Za-z0-9_.]*(?:<[^>\n]*>)?)*(?:\s*\([^)\n]*\))?)',
            re.IGNORECASE,
        )
        dotted_rx = re.compile(
            r'(?<![A-Za-z0-9_./\\])([A-Za-z_][A-Za-z0-9_]*)(?:<[^>\n]*>)?\.+([A-Za-z_~][A-Za-z0-9_]*)(?:<[^>\n]*>)?(\s*\([^)\n]*\))?(?![A-Za-z0-9_])'
        )
        call_rx = re.compile(r'(?<![A-Za-z0-9_.])([A-Za-z_~][A-Za-z0-9_]*)(?:<[^>\n]*>)?\s*\(')
        stop_words = {
            'file', 'files', 'method', 'methods', 'class', 'def', 'async', 'return', 'self', 'this',
            'true', 'false', 'none', 'null', 'void', 'string', 'int', 'bool', 'var', 'public',
            'private', 'protected', 'internal', 'static', 'override', 'virtual', 'text', 'code',
            'search', 'replace', 'need_methods', 'need_files', 'commit_title', 'commit_desc',
            'http', 'https', 'json', 'csharp', 'python', 'html', 'css', 'sql', 'plan_steps',
        }

        def find_symbol_in_file_fallback(rel_p: str, sym_name: str, class_hint: str | None = None) -> list[dict]:
            content = files_map.get(rel_p)
            if not content or not sym_name:
                return []
            lines = content.split('\n')
            ext = os.path.splitext(rel_p)[1].lower()
            esc = re.escape(sym_name)
            if ext == '.py':
                pat = re.compile(rf'^\s*(?:async\s+)?(?:def|class)\s+{esc}\b')
            else:
                pat = re.compile(
                    rf'^\s*(?:\[[^\]]*\]\s*)*'
                    rf'(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new|extern|unsafe|partial|abstract|readonly|export|default)\s+)*'
                    rf'(?:(?:(?:record\s+(?:class|struct)|class|struct|interface|record|enum)\s+{esc}\b)|'
                    rf'(?:(?:\([^)]*\)|[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\*\s]*?)\s+)?(?:[A-Za-z_][A-Za-z0-9_]*\.)?{esc}(?:<[^>()]+>)?\s*\()'
                )
            skip_head = {'if', 'for', 'foreach', 'while', 'switch', 'return', 'await', 'throw', 'var', 'new', 'yield', 'else', 'catch', 'lock', 'using'}
            hits = []
            for i, ln in enumerate(lines):
                if sym_name not in ln:
                    continue
                stripped = ln.strip()
                if not stripped or stripped.startswith(('//', '#', '/*', '*')):
                    continue
                if not pat.match(ln):
                    continue
                is_cls = bool(re.search(rf'\b(?:class|struct|interface|record|enum)\s+{esc}\b', ln))
                if ext != '.py' and not is_cls:
                    before_sym = ln.split(sym_name, 1)[0].strip()
                    first_tok = before_sym.split()[0] if before_sym else ''
                    if first_tok in skip_head:
                        continue
                    if '=' in before_sym and 'operator' not in before_sym:
                        continue
                    joined = ' '.join(lines[i:min(i + 6, len(lines))])
                    sym_pos = joined.find(sym_name)
                    p_open = joined.find('(', sym_pos) if sym_pos != -1 else -1
                    if p_open != -1:
                        p_depth, p_close = 0, -1
                        for k in range(p_open, len(joined)):
                            if joined[k] == '(':
                                p_depth += 1
                            elif joined[k] == ')':
                                p_depth -= 1
                                if p_depth == 0:
                                    p_close = k
                                    break
                        if p_close == -1:
                            continue
                        after = joined[p_close + 1:].lstrip()
                        is_decl = (
                            after.startswith(('{', '=>', ':'))
                            or after.startswith('where ')
                            or (after.startswith(';') and bool(re.search(r'\b(?:abstract|extern|partial)\b', before_sym)))
                        )
                        if not is_decl:
                            continue
                end_ln = find_indent_block_end(lines, i) if ext == '.py' else find_brace_block_end(lines, i)
                lbl = f"{class_hint}.{sym_name}" if (class_hint and not is_cls) else sym_name
                hits.append({
                    'rel_path': rel_p,
                    'class_name': class_hint or '',
                    'method_name': '' if is_cls else sym_name,
                    'raw_name': sym_name,
                    'kind': 'class' if is_cls else 'func',
                    'start': i + 1,
                    'end': end_ln,
                    'label': lbl,
                })
            return hits[:8]

        def resolve_symbol(
            sym_name: str,
            explicit_file: str | None = None,
            ctx_file: str | None = None,
            class_hint: str | None = None,
            prefer_func: bool = True,
            allow_class: bool = True,
        ) -> list[dict]:
            clean_s = re.sub(r'<[^>]*>', '', sym_name.strip().rstrip('()')).strip()
            if not clean_s or clean_s.lower() in stop_words:
                return []
            cands = list(by_name.get(clean_s.casefold(), []))
            if not cands:
                return []
            if not allow_class:
                cands = [c for c in cands if c['kind'] != 'class']
                if not cands:
                    return []
            if explicit_file:
                ef_low = explicit_file.casefold()
                cands = [c for c in cands if c['rel_path'].casefold() == ef_low]
                if not cands:
                    return []
            elif ctx_file:
                cf_low = ctx_file.casefold()
                ctx_hits = [c for c in cands if c['rel_path'].casefold() == cf_low]
                if ctx_hits:
                    cands = ctx_hits
            if class_hint:
                ch_low = re.sub(r'<[^>]*>', '', class_hint).strip().casefold()
                cl_hits = [c for c in cands if c['class_name'].casefold() == ch_low and c['kind'] != 'class']
                if cl_hits:
                    cands = cl_hits
                else:
                    return []
            exact_case = [c for c in cands if c['raw_name'] == clean_s]
            if exact_case:
                cands = exact_case
            if prefer_func:
                fn_only = [c for c in cands if c['kind'] != 'class']
                if fn_only:
                    cands = fn_only
            else:
                cls_only = [c for c in cands if c['kind'] == 'class']
                if cls_only:
                    cands = cls_only
            return cands[:8]

        def resolve_pair_smart(f_res: str | None, sym_raw: str, ctx_fallback: str | None = None) -> list[dict]:
            had_parens = '(' in sym_raw
            sym_clean = re.sub(r'\s*\([^)]*\)\s*$', '', sym_raw).strip()
            sym_no_gen = re.sub(r'<[^>]*>', '', sym_clean).strip()
            if not sym_no_gen:
                return []

            if '.' in sym_no_gen:
                cls_part, m_name = sym_no_gen.rsplit('.', 1)
                cls_h = cls_part.rstrip('.').rsplit('.', 1)[-1]
                is_ctor = m_name.lower() in ('ctor', 'constructor') or (bool(cls_h) and m_name.casefold() == cls_h.casefold())
                if m_name.lower() in ('ctor', 'constructor') and cls_h:
                    m_name = '__init__' if (f_res and f_res.lower().endswith('.py')) else cls_h

                hits = []
                if f_res:
                    hits = resolve_symbol(m_name, explicit_file=f_res, class_hint=cls_h, prefer_func=True, allow_class=False)
                    if not hits:
                        hits = resolve_symbol(m_name, explicit_file=f_res, class_hint=None, prefer_func=True, allow_class=is_ctor)
                    if not hits:
                        hits = find_symbol_in_file_fallback(f_res, m_name, class_hint=cls_h)
                    if not hits and is_ctor and cls_h:
                        hits = resolve_symbol(cls_h, explicit_file=f_res, prefer_func=False, allow_class=True)
                if not hits:
                    hits = resolve_symbol(m_name, ctx_file=f_res or ctx_fallback, class_hint=cls_h, prefer_func=True, allow_class=False)
                if not hits and is_ctor and cls_h:
                    hits = resolve_symbol(cls_h, ctx_file=f_res or ctx_fallback, prefer_func=False, allow_class=True)
                return hits

            want_ctor = had_parens
            hits = []
            if f_res:
                is_cls_in_file = (f_res.casefold(), sym_no_gen.casefold()) in by_file_class
                pref_fn = want_ctor or not is_cls_in_file
                hits = resolve_symbol(sym_no_gen, explicit_file=f_res, prefer_func=pref_fn, allow_class=not want_ctor)
                if not hits:
                    hits = find_symbol_in_file_fallback(f_res, sym_no_gen)
            if not hits:
                hits = resolve_symbol(sym_no_gen, ctx_file=f_res or ctx_fallback, prefer_func=True, allow_class=not want_ctor)
            return hits

        def extract_name_from_token(tok: str) -> tuple[str | None, str | None, bool]:
            s = tok.strip()
            if not s or '/' in s or '\\' in s:
                return None, None, False
            if '.' in s and '(' not in s and ('.' + s.rsplit('.', 1)[1].lower()) in ext_set:
                return None, None, False
            had_parens = '(' in s
            if had_parens:
                s = s.split('(', 1)[0].strip()
            parts = s.split()
            if not parts:
                return None, None, False
            last = re.sub(r'<[^>]*>', '', parts[-1].strip()).strip()
            if '.' in last:
                left, right = last.rsplit('.', 1)
                left = left.rstrip('.').rsplit('.', 1)[-1]
                if ('.' + right.lower()) in ext_set:
                    return None, None, False
                if left.lower() in ('self', 'this', 'base', 'super', 'cls'):
                    return None, right, had_parens
                return left, right, had_parens
            if re.match(r'^[A-Za-z_~][A-Za-z0-9_]*$', last):
                return None, last, had_parens
            return None, None, False

        found: list[dict] = []
        seen_keys: set[tuple[str, int, int]] = set()
        missing: list[str] = []
        seen_missing: set[str] = set()

        def add_found(items_list: list[dict]) -> bool:
            added = False
            for item in items_list:
                key = (item['rel_path'], item['start'], item['end'])
                if key not in seen_keys:
                    seen_keys.add(key)
                    found.append(item)
                added = True
            return added

        def add_missing(label: str):
            norm = label.strip()
            if norm and norm.casefold() not in seen_missing:
                seen_missing.add(norm.casefold())
                missing.append(norm)

        # Выделяем секцию NEED_METHODS:, если ИИ использовал структурированный формат
        has_need_block = bool(re.search(r'^\s*(?:[*#`>\s]*)?NEED_METHODS\s*:', raw_text, re.IGNORECASE | re.MULTILINE))
        target_lines = []
        if has_need_block:
            in_nm = False
            for ln in raw_text.split('\n'):
                s = ln.strip()
                if re.match(r'^(?:[*#`>\s]*)?NEED_METHODS\s*:', s, re.IGNORECASE):
                    in_nm = True
                    after = re.sub(r'^(?:[*#`>\s]*)?NEED_METHODS\s*:', '', s, flags=re.IGNORECASE).strip()
                    if after and not after.startswith('```'):
                        target_lines.append(after)
                    continue
                if in_nm:
                    if s.startswith('```'):
                        if target_lines:
                            in_nm = False
                        continue
                    if re.match(r'^(?:[*#`>\s]*)?(?:NEED_FILES|COMMIT_TITLE|COMMIT_DESC|PLAN_STEPS)\s*:', s, re.IGNORECASE):
                        in_nm = False
                        continue
                    if s:
                        target_lines.append(ln)

        lines_to_scan = target_lines if (has_need_block and target_lines) else raw_text.split('\n')
        ctx_file = None

        for raw_line in lines_to_scan:
            line = re.sub(r'^\s*(?:[*#`>\s]*)?(?:METHOD|FILE)\s*:\s*', '', raw_line, flags=re.IGNORECASE)
            if not line.strip() or line.strip().startswith('```'):
                continue
            line_tokens = {w.casefold() for w in re.findall(r'[A-Za-z0-9_]{2,}', line)}

            # Определяем файловый контекст строки
            line_file = None
            for fm in file_rx.finditer(line):
                before = line[max(0, fm.start() - 8):fm.start()].lower()
                if before.endswith(('http://', 'https://')):
                    continue
                f_res = (
                    self._resolve_requested_file_in_keys(fm.group(1), files_keys, proj_name, None, None, line_tokens)
                    or self._try_resolve_on_disk(fm.group(1), proj_path, proj_name)
                )
                if f_res:
                    line_file = f_res
                    ctx_file = f_res
                    break

            line_rem = line
            matched_on_line = False

            # 1. Явные пары: путь/к/файлу.cs::Класс.Метод или файл.py -> метод
            def _handle_explicit(m):
                nonlocal matched_on_line
                f_raw, sym_raw = m.group(1), m.group(2)
                f_res = (
                    self._resolve_requested_file_in_keys(f_raw, files_keys, proj_name, None, None, line_tokens)
                    or self._try_resolve_on_disk(f_raw, proj_path, proj_name)
                )
                sym_clean = re.sub(r'\s*\([^)]*\)\s*$', '', sym_raw).strip()
                hits = resolve_pair_smart(f_res, sym_raw, ctx_fallback=line_file or ctx_file)
                if hits:
                    add_found(hits)
                    matched_on_line = True
                else:
                    add_missing(f"{f_raw}::{sym_clean}")
                return ' ' * (m.end() - m.start())

            line_rem = explicit_pair_rx.sub(_handle_explicit, line_rem)

            # 2. Обращения вида ClassName.MethodName или self.method_name
            def _handle_dotted(m):
                nonlocal matched_on_line
                left, right, parens = m.group(1), m.group(2), m.group(3)
                if ('.' + right.lower()) in ext_set:
                    return m.group(0)
                if left.lower() in ('self', 'this', 'base', 'super', 'cls'):
                    hits = resolve_pair_smart(line_file or ctx_file, right + (parens or ""), ctx_fallback=ctx_file)
                    if hits:
                        add_found(hits)
                        matched_on_line = True
                        return ' ' * (m.end() - m.start())
                    return m.group(0)
                if left.casefold() in class_names_set:
                    hits = resolve_pair_smart(line_file or ctx_file, f"{left}.{right}{parens or ''}", ctx_fallback=ctx_file)
                    if hits:
                        add_found(hits)
                        matched_on_line = True
                        return ' ' * (m.end() - m.start())
                    if has_need_block or parens:
                        add_missing(f"{left}.{right}")
                        return ' ' * (m.end() - m.start())
                return m.group(0)

            line_rem = dotted_rx.sub(_handle_dotted, line_rem)

            # 3. Имена в `...` или **...**
            def _handle_markup(m):
                nonlocal matched_on_line
                inner = m.group(1) or m.group(2) or ""
                cls_h, sym_n, had_p = extract_name_from_token(inner)
                if sym_n:
                    sym_expr = f"{cls_h}.{sym_n}" if cls_h else sym_n
                    if had_p:
                        sym_expr += "()"
                    hits = resolve_pair_smart(line_file or ctx_file, sym_expr, ctx_fallback=ctx_file)
                    if hits:
                        add_found(hits)
                        matched_on_line = True
                        return ' ' * (m.end() - m.start())
                    if has_need_block and sym_n.lower() not in stop_words:
                        add_missing(f"{cls_h}.{sym_n}" if cls_h else sym_n)
                return m.group(0)

            line_rem = re.sub(r'`([^`\n]+)`|\*\*([^*\n]+)\*\*', _handle_markup, line_rem)

            # 4. Вызовы/сигнатуры со скобками: MethodName()
            for cm in call_rx.finditer(line_rem):
                hits = resolve_pair_smart(line_file or ctx_file, cm.group(1) + "()", ctx_fallback=ctx_file)
                if hits:
                    add_found(hits)
                    matched_on_line = True

            # 5. Простые идентификаторы в блоке NEED_METHODS: или в маркированных списках (- / * / 1.)
            is_bullet = bool(re.match(r'^\s*(?:[-*•–—]|\d+[.)])\s+', line))
            if has_need_block or is_bullet:
                cleaned_list = re.sub(r'^\s*(?:[-*•–—]|\d+[.)])\s+', '', line_rem)
                cleaned_list = file_rx.sub(' ', cleaned_list)
                toks = re.findall(r'\b([A-Za-z_~][A-Za-z0-9_]{2,})\b', cleaned_list)
                for tok in toks:
                    if tok.lower() in stop_words:
                        continue
                    hits = resolve_symbol(tok, ctx_file=line_file or ctx_file, prefer_func=True, allow_class=has_need_block)
                    if not hits and (line_file or ctx_file):
                        hits = find_symbol_in_file_fallback(line_file or ctx_file, tok)
                    if hits:
                        add_found(hits)
                        matched_on_line = True
                if has_need_block and not matched_on_line:
                    meaningful_toks = [t for t in toks if t.lower() not in stop_words]
                    plain_cand = cleaned_list.strip(' ,;:`*:-—–')
                    if meaningful_toks and plain_cand:
                        add_missing(plain_cand)

        # 6. Запасной поиск по всему тексту, если ничего не нашлось в структурированных форматах
        if not found and not has_need_block:
            cleaned_all = file_rx.sub(' ', raw_text)
            for tok in re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{2,})\b', cleaned_all):
                if tok.lower() in stop_words:
                    continue
                hits = resolve_symbol(tok, prefer_func=True, allow_class=False)
                if hits:
                    add_found(hits)
            if not found:
                for tok in re.findall(r'\b([A-Za-z_][A-Za-z0-9_]{2,})\b', cleaned_all):
                    if tok.lower() in stop_words:
                        continue
                    hits = resolve_symbol(tok, prefer_func=False, allow_class=True)
                    if hits:
                        add_found(hits)

        return found, missing

    def collect_requested_methods_from_clipboard(self):
        raw_clip = self.get_clipboard().replace('\r\n', '\n')
        if not raw_clip.strip():
            self.status_var.set("⚠️ Буфер обмена пуст! Скопируйте ответ ИИ со списком нужных методов.")
            messagebox.showinfo("Буфер пуст", "Сначала скопируйте сообщение нейросети со списком методов, затем нажмите эту кнопку.")
            return

        if (
            (self._last_collected_bundle and raw_clip.strip() == self._last_collected_bundle.strip())
            or raw_clip.lstrip().startswith(("Вот запрошенные методы (", "Вот запрошенные файлы ("))
        ):
            self.status_var.set("ℹ️ Собранные методы уже в буфере обмена — просто нажмите Ctrl+V в чате с ИИ!")
            return

        self.reload_project()

        found_items, missing_mentions = self._extract_and_resolve_requested_methods(
            raw_clip, self.active_project, self.files_cache, self.struct_cache
        )

        # Авто-переключение вкладки проекта, если нужные методы находятся в другом открытом проекте
        switched_to = None
        if len(self.projects) > 1 and (not found_items or missing_mentions):
            best_proj = self.active_project
            best_count = len(found_items)
            for proj_path in self.projects:
                if proj_path == self.active_project:
                    continue
                p_files = self._read_project_files_quick(proj_path)
                p_struct = self._build_struct_map_quick(p_files)
                cand_found, _ = self._extract_and_resolve_requested_methods(raw_clip, proj_path, p_files, p_struct)
                if len(cand_found) > best_count:
                    best_count = len(cand_found)
                    best_proj = proj_path
            if best_proj != self.active_project:
                self.switch_project(best_proj)
                switched_to = os.path.basename(best_proj.rstrip('/\\'))
                found_items, missing_mentions = self._extract_and_resolve_requested_methods(
                    raw_clip, self.active_project, self.files_cache, self.struct_cache
                )

        now_t = datetime.now().strftime("%H:%M:%S")
        if self.log_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 70 + "\n", "log_head")

        if not found_items:
            self.log_write(f"🕒 [{now_t}] 🔧 ПОИСК МЕТОДОВ ИЗ ОТВЕТА ИИ: совпадений не найдено.\n", "log_err")
            if missing_mentions:
                self.log_write(f"❌ Упомянуты, но не найдены в проекте: {', '.join(missing_mentions)}\n", "log_reason")
            else:
                self.log_write("ℹ️ В тексте из буфера не обнаружено названий методов/классов проекта.\n", "log_info")
            self.status_var.set("⚠️ Не удалось найти методы проекта в тексте из буфера обмена.")
            return

        collected = []
        parts = []
        total_lines = 0
        for item in found_items:
            rel_path = item['rel_path']
            content = self.files_cache.get(rel_path)
            if content is None:
                continue
            lines = content.split('\n')
            start_ln = max(1, min(int(item['start']), len(lines)))
            end_ln = max(start_ln, min(int(item['end']), len(lines)))

            # Подхватываем декораторы Python (@...) и атрибуты C# ([...]) прямо над методом
            real_start = start_ln
            while real_start > 1:
                prev = lines[real_start - 2].strip()
                if prev.startswith('@') or (prev.startswith('[') and prev.endswith(']')):
                    real_start -= 1
                else:
                    break

            snippet = '\n'.join(lines[real_start - 1:end_ln]).rstrip('\n')
            ln_cnt = snippet.count('\n') + 1 if snippet else 0
            total_lines += ln_cnt
            lang = self._guess_code_lang(rel_path)
            kind_ru = "класс" if item['kind'] == 'class' else "метод"
            parts.append(
                f"FILE: {rel_path} ({kind_ru} {item['label']}, стр. {real_start}-{end_ln})\n"
                f"```{lang}\n{snippet}\n```"
            )
            collected.append((rel_path, item['label'], real_start, end_ln, ln_cnt))

        if self._wants_commit_block():
            reply_rule = (
                "\n\nОтветь ТОЛЬКО коротким блоком COMMIT_TITLE / COMMIT_DESC (1–2 предложения) "
                "и блоками кода с FILE: и SEARCH/REPLACE (без лишнего текста)."
            )
        else:
            reply_rule = "\n\nОтветь ТОЛЬКО блоками кода с FILE: и SEARCH/REPLACE (без объяснений)."

        bundle = (
            f"Вот запрошенные методы ({len(collected)} шт.):\n\n"
            + "\n\n".join(parts)
            + reply_rule
        )
        total_kb = len(bundle.encode("utf-8")) / 1024.0

        self._last_collected_bundle = bundle
        self.set_clipboard(bundle)

        if switched_to:
            self.log_write(f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info")
        self.log_write(
            f"🕒 [{now_t}] 🔧 СОБРАНО МЕТОДОВ ИЗ ОТВЕТА ИИ: {len(collected)} шт. | Не найдено: {len(missing_mentions)} | {total_lines} стр. ({total_kb:.1f} КБ)\n",
            "log_head",
        )
        self.log_write("-" * 70 + "\n", "log_head")
        for idx, (rel_path, label, s_ln, e_ln, ln_cnt) in enumerate(collected, 1):
            self.log_write(f"✅ {idx:2d}. {rel_path} :: {label} (стр. {s_ln}-{e_ln}, {ln_cnt} стр.)\n", "log_ok")
        for miss in missing_mentions:
            self.log_write(f"❌ Не найден: {miss}\n", "log_err")
        self.log_write("📋 Готовый пакет методов скопирован в буфер обмена — просто нажмите Ctrl+V в чате!\n", "log_info")

        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
        self.view_mode_lbl.config(
            text=f"🔧 Собрано методов для ИИ: {len(collected)} шт. ({total_kb:.1f} КБ) — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
        )
        self.editor.delete("1.0", tk.END)
        self.editor.insert(
            tk.END,
            f"=== 🔧 СОБРАНО МЕТОДОВ: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ) — УЖЕ В БУФЕРЕ (Ctrl+V)! ===\n",
            "header",
        )
        for idx, (rel_path, label, s_ln, e_ln, ln_cnt) in enumerate(collected, 1):
            self.editor.insert(tk.END, f"+ {idx:2d}. {rel_path} :: {label} (стр. {s_ln}-{e_ln}, {ln_cnt} стр.)\n", "diff_add")
        if missing_mentions:
            self.editor.insert(tk.END, "\n=== ❌ НЕ НАЙДЕНО В ПРОЕКТЕ ===\n", "header")
            for miss in missing_mentions:
                self.editor.insert(tk.END, f"- {miss}\n", "diff_del")
        self.editor.insert(tk.END, f"\n{'=' * 70}\n=== 📋 ТЕКСТ, СКОПИРОВАННЫЙ В БУФЕР ОБМЕНА ===\n\n", "header")
        self.editor.insert(tk.END, bundle)

        miss_note = f" | ❌ Не найдено: {len(missing_mentions)}" if missing_mentions else ""
        self.status_var.set(
            f"🔧 Собрано методов: {len(collected)} шт. ({total_lines} стр., {total_kb:.1f} КБ){miss_note} — ГОТОВО К ВСТАВКЕ (Ctrl+V)!"
        )

    # ================= GIT И GITHUB: ВХОД (БРАУЗЕР / КЛЮЧ), АВТО-КОММИТ И PUSH =================
    def _sanitize_git_output(self, text: str) -> str:
        out = text or ""
        tok = self.github_token.strip()
        if tok:
            out = out.replace(tok, "***")
        return out

    def _run_git(
        self,
        args: list[str],
        cwd: str | None = None,
        use_auth: bool = False,
        interactive: bool = False,
        timeout: int = 60,
        silent_auth: bool = False,
        extra_env: dict | None = None,
    ) -> tuple[int, str]:
        work_dir = cwd or self.active_project or os.path.abspath(".")
        cmd = ["git", "-c", "core.quotepath=false"]
        env = os.environ.copy()
        env["LC_ALL"] = "C"
        flags = 0 if interactive else getattr(subprocess, "CREATE_NO_WINDOW", 0)

        if use_auth:
            tok = self.github_token.strip()
            if self.github_auth_mode == "token" and tok:
                auth_b64 = base64.b64encode(f"x-access-token:{tok}".encode("utf-8")).decode("ascii")
                cmd += [
                    "-c", "credential.helper=",
                    "-c", f"http.https://github.com/.extraheader=AUTHORIZATION: basic {auth_b64}",
                ]
                env["GIT_TERMINAL_PROMPT"] = "0"
                env["GCM_INTERACTIVE"] = "never"
                env["GCM_GUI_PROMPT"] = "false"
            elif silent_auth:
                env["GIT_TERMINAL_PROMPT"] = "0"
                env["GCM_INTERACTIVE"] = "never"
                env["GCM_GUI_PROMPT"] = "false"
                env["GIT_ASKPASS"] = "echo"
                env.setdefault("GIT_SSH_COMMAND", "ssh -o BatchMode=yes")
            else:
                env["GCM_INTERACTIVE"] = "auto"
                env["GCM_GUI_PROMPT"] = "true"
        elif interactive:
            env["GCM_INTERACTIVE"] = "always"
            env["GCM_GUI_PROMPT"] = "true"
        else:
            env["GIT_TERMINAL_PROMPT"] = "0"
            env["GCM_INTERACTIVE"] = "never"
            env["GCM_GUI_PROMPT"] = "false"

        if extra_env:
            env.update(extra_env)

        cmd += args
        proc = None
        try:
            proc = subprocess.Popen(
                cmd,
                cwd=work_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=flags,
                env=env,
            )
            chunks: list[str] = []

            def _read_stdout():
                try:
                    if proc.stdout:
                        chunks.append(proc.stdout.read())
                except Exception:
                    pass

            reader = threading.Thread(target=_read_stdout, daemon=True)
            reader.start()

            try:
                rc = proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                pid = proc.pid
                try:
                    kill_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
                    subprocess.run(
                        ["taskkill", "/F", "/T", "/PID", str(pid)],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        creationflags=kill_flags,
                        timeout=5,
                    )
                except Exception:
                    try:
                        proc.kill()
                    except Exception:
                        pass
                try:
                    if proc.stdout:
                        proc.stdout.close()
                except Exception:
                    pass
                reader.join(timeout=1.5)
                return -2, f"Таймаут выполнения команды ({timeout}с): git {' '.join(args[:3])}"

            reader.join(timeout=3.0)
            try:
                if proc.stdout:
                    proc.stdout.close()
            except Exception:
                pass
            return rc, self._sanitize_git_output("".join(chunks))
        except FileNotFoundError:
            return -1, "Git не найден! Установите Git for Windows (https://git-scm.com)."
        except Exception as ex:
            if proc is not None and proc.poll() is None:
                try:
                    proc.kill()
                except Exception:
                    pass
            return -3, str(ex)

    def _detect_browser_github_accounts(self) -> list[str]:
        accounts = []
        rc, out = self._run_git(["credential-manager", "github", "list"], timeout=10)
        if rc == 0:
            for ln in out.splitlines():
                s = ln.strip()
                if s and not s.lower().startswith(("no ", "warning", "error", "usage")):
                    accounts.append(s)
        if accounts:
            return accounts

        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        try:
            proc = subprocess.run(
                ["gh", "api", "user", "--jq", ".login"],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=flags,
                timeout=10,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                accounts.append(proc.stdout.strip())
        except Exception:
            pass
        return accounts

    def _verify_github_token(self, token: str) -> tuple[bool, dict | str]:
        tok = token.strip()
        if not tok:
            return False, "Токен пустой."
        req = urllib.request.Request(
            "https://api.github.com/user",
            headers={
                "Authorization": f"Bearer {tok}",
                "Accept": "application/vnd.github+json",
                "User-Agent": "AI-Studio-Bridge",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
            login = data.get("login", "")
            name = data.get("name") or login
            email = data.get("email") or ""
            uid = data.get("id", "")
            if not email and login:
                try:
                    req_e = urllib.request.Request(
                        "https://api.github.com/user/emails",
                        headers={
                            "Authorization": f"Bearer {tok}",
                            "Accept": "application/vnd.github+json",
                            "User-Agent": "AI-Studio-Bridge",
                        },
                    )
                    with urllib.request.urlopen(req_e, timeout=8) as resp_e:
                        emails = json.loads(resp_e.read().decode("utf-8", errors="replace"))
                        prim = next((e["email"] for e in emails if e.get("primary") and e.get("email")), "")
                        email = prim or (emails[0].get("email", "") if emails else "")
                except Exception:
                    pass
            if not email and login:
                email = f"{uid}+{login}@users.noreply.github.com" if uid else f"{login}@users.noreply.github.com"
            return True, {"login": login, "name": name, "email": email}
        except urllib.error.HTTPError as e:
            if e.code == 401:
                return False, "Неверный или истёкший токен (401 Unauthorized)."
            return False, f"Ошибка GitHub API: HTTP {e.code}"
        except Exception as ex:
            return False, f"Не удалось подключиться к GitHub: {ex}"

    def _create_github_repo_api(self, token: str, repo_name: str, private: bool = True) -> tuple[bool, str]:
        payload = json.dumps({"name": repo_name, "private": private}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/user/repos",
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {token.strip()}",
                "Accept": "application/vnd.github+json",
                "Content-Type": "application/json",
                "User-Agent": "AI-Studio-Bridge",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
            return True, data.get("clone_url", "")
        except urllib.error.HTTPError as e:
            try:
                err_body = json.loads(e.read().decode("utf-8", errors="replace"))
                msg = err_body.get("message", f"HTTP {e.code}")
                errs = err_body.get("errors") or []
                if errs and isinstance(errs, list) and isinstance(errs[0], dict) and errs[0].get("message"):
                    msg += f" ({errs[0]['message']})"
            except Exception:
                msg = f"HTTP {e.code}"
            return False, msg
        except Exception as ex:
            return False, str(ex)

    def _get_git_repo_info(self, cwd: str | None = None) -> dict:
        info = {
            "is_repo": False,
            "branch": "main",
            "remote_url": "",
            "user_name": "",
            "user_email": "",
            "dirty_files": [],
        }
        work_dir = cwd or self.active_project
        if not work_dir or not os.path.isdir(work_dir):
            return info

        rc, out = self._run_git(["--no-optional-locks", "rev-parse", "--is-inside-work-tree"], cwd=work_dir, timeout=6)
        if rc == 0 and out.strip().lower() == "true":
            info["is_repo"] = True
            rc_b, out_b = self._run_git(["--no-optional-locks", "branch", "--show-current"], cwd=work_dir, timeout=6)
            if rc_b == 0 and out_b.strip():
                info["branch"] = out_b.strip()
            rc_r, out_r = self._run_git(["--no-optional-locks", "remote", "get-url", "origin"], cwd=work_dir, timeout=6)
            if rc_r == 0 and out_r.strip():
                info["remote_url"] = out_r.strip()
            rc_s, out_s = self._run_git(["--no-optional-locks", "status", "--porcelain"], cwd=work_dir, timeout=8)
            if rc_s == 0:
                info["dirty_files"] = [ln for ln in out_s.splitlines() if ln.strip()]

        rc_n, out_n = self._run_git(["--no-optional-locks", "config", "user.name"], cwd=work_dir, timeout=6)
        if rc_n == 0 and out_n.strip():
            info["user_name"] = out_n.strip()
        rc_e, out_e = self._run_git(["--no-optional-locks", "config", "user.email"], cwd=work_dir, timeout=6)
        if rc_e == 0 and out_e.strip():
            info["user_email"] = out_e.strip()
        return info

    def _update_github_button_ui(self, label: str, connected: bool):
        if hasattr(self, "github_btn") and self.github_btn.winfo_exists():
            self.github_btn.config(
                text=label,
                bg="#1d5c46" if connected else "#3a3d41",
                activebackground="#26785c" if connected else "#4b4e52",
            )
            if self.active_view_mode == "git":
                self.after(20, lambda: self._reflow_ribbon(force=True))

    def _refresh_github_status_async(self):
        def worker():
            connected = False
            user_lbl = ""
            if self.github_auth_mode == "token" and self.github_token.strip():
                if self.github_user:
                    connected = True
                    user_lbl = self.github_user
                else:
                    ok, res = self._verify_github_token(self.github_token)
                    if ok and isinstance(res, dict):
                        self.github_user = res.get("login", "")
                        if not self.github_email:
                            self.github_email = res.get("email", "")
                        connected = True
                        user_lbl = self.github_user
                        self.after(0, self._save_config)
            else:
                accs = self._detect_browser_github_accounts()
                if accs:
                    connected = True
                    user_lbl = accs[0]
                    if self.github_user != user_lbl:
                        self.github_user = user_lbl
                        self.after(0, self._save_config)

            btn_text = f"🐙 @{user_lbl}" if (connected and user_lbl) else "🐙 Войти"
            self.after(0, lambda t=btn_text, c=connected: self._update_github_button_ui(t, c))

        threading.Thread(target=worker, daemon=True).start()

    def _extract_commit_message(self, raw_text: str, modified_files: set[str], applied: int) -> tuple[str, str, bool]:
        title, desc = "", ""
        m_title = re.search(
            r'^\s*(?:[*#>-]+\s*)?(?:COMMIT_TITLE|COMMIT|ЗАГОЛОВОК\s*КОММИТА)\s*:\s*(.+)$',
            raw_text,
            re.IGNORECASE | re.MULTILINE,
        )
        if m_title:
            cand_t = re.sub(r'[`*]+', '', m_title.group(1)).strip()
            low_t = cand_t.casefold()
            if cand_t and "краткое название коммита" not in low_t and "(до 70 символов)" not in low_t:
                title = cand_t[:120]

        m_desc = re.search(
            r'^\s*(?:[*#>-]+\s*)?(?:COMMIT_DESC|DESCRIPTION|ОПИСАНИЕ\s*КОММИТА)\s*:\s*(.+?)(?=\n\s*\n|\n\s*```|\n\s*FILE\s*:|\n\s*<{5,12}\s*SEARCH|\Z)',
            raw_text,
            re.IGNORECASE | re.MULTILINE | re.DOTALL,
        )
        if m_desc:
            cand_d = " ".join(
                re.sub(r'[`*]+', '', ln).strip()
                for ln in m_desc.group(1).splitlines()
                if ln.strip() and not ln.strip().startswith("```")
            ).strip()
            low_d = cand_d.casefold()
            if cand_d and "краткое описание сделанных изменений" not in low_d:
                desc = cand_d[:500]

        if title:
            return title, desc, True

        if modified_files:
            short_names = [os.path.basename(f) for f in sorted(modified_files)]
            head_names = ", ".join(short_names[:3])
            extra = f" (+{len(short_names) - 3})" if len(short_names) > 3 else ""
            fallback_title = f"AI Bridge: update {head_names}{extra}"
            fallback_desc = f"Применено изменений: {applied}. Файлы: {', '.join(sorted(modified_files))}"
            return fallback_title, fallback_desc, False

        return f"AI Bridge: update ({datetime.now().strftime('%H:%M:%S')})", "", False

    def _compute_next_auto_tag(self, cwd: str, include_remote: bool = False) -> str:
        """Вычисляет следующую версию тега (v1.0.0 -> v1.0.1 и т.д.) по локальным и (опц.) удалённым тегам."""
        all_tags: set[str] = set()
        rc_l, out_l = self._run_git(["tag", "-l"], cwd=cwd, timeout=10)
        if rc_l == 0 and out_l:
            for ln in out_l.splitlines():
                t = ln.strip()
                if t:
                    all_tags.add(t)

        if include_remote:
            rc_r, out_r = self._run_git(
                ["ls-remote", "--tags", "--refs", "origin"],
                cwd=cwd,
                use_auth=True,
                silent_auth=True,
                timeout=20,
            )
            if rc_r == 0 and out_r:
                for ln in out_r.splitlines():
                    parts = ln.strip().split()
                    if len(parts) >= 2 and parts[1].startswith("refs/tags/"):
                        t = parts[1][len("refs/tags/"):].strip()
                        if t:
                            all_tags.add(t)

        ver_rx = re.compile(r'^([vV]?)(\d+(?:\.\d+){1,3})$')
        best_key = None
        best_prefix = "v"
        best_parts = None

        for t in all_tags:
            m = ver_rx.match(t)
            if not m:
                continue
            pref = m.group(1)
            nums = [int(x) for x in m.group(2).split('.')]
            cmp_key = tuple(nums + [0] * (4 - len(nums))) + (len(nums),)
            if best_key is None or cmp_key > best_key:
                best_key = cmp_key
                best_prefix = pref
                best_parts = nums

        all_low = {t.casefold() for t in all_tags}
        if best_parts is None:
            new_parts = [1, 0, 0]
            best_prefix = "v"
        else:
            new_parts = list(best_parts)
            new_parts[-1] += 1

        while True:
            cand = f"{best_prefix}{'.'.join(str(x) for x in new_parts)}"
            if cand.casefold() not in all_low:
                return cand
            new_parts[-1] += 1

    def _create_and_push_tag_inside_lock(
        self,
        cwd: str,
        title: str = "",
        desc: str = "",
        custom_tag: str = "",
    ) -> tuple[bool, str, str]:
        """Создаёт аннотированный тег на HEAD и отправляет его на origin. Возвращает (ok, tag_name, msg)."""
        rc_pt, out_pt = self._run_git(["tag", "--points-at", "HEAD"], cwd=cwd, timeout=10)
        head_tags = [ln.strip() for ln in (out_pt or "").splitlines() if ln.strip()] if rc_pt == 0 else []

        desired_tag = re.sub(r'\s+', '-', (custom_tag or "").strip())

        if not desired_tag and head_tags:
            existing_tag = head_tags[-1]
            rc_tp, out_tp = self._run_git(
                ["push", "origin", f"refs/tags/{existing_tag}"],
                cwd=cwd,
                use_auth=True,
                timeout=60,
            )
            if rc_tp == 0:
                return True, existing_tag, f"Тег {existing_tag} уже стоит на текущем коммите и синхронизирован с GitHub."
            return False, existing_tag, f"Не удалось отправить тег {existing_tag}: {out_tp.strip()}"

        tag_name = desired_tag or self._compute_next_auto_tag(cwd, include_remote=True)
        tag_msg = (title or "").strip() or f"Release {tag_name}"
        if (desc or "").strip():
            tag_msg = f"{tag_msg}\n\n{desc.strip()}"

        rc_ex, out_ex = self._run_git(["tag", "-l", tag_name], cwd=cwd, timeout=10)
        already_local = bool(rc_ex == 0 and any(ln.strip() == tag_name for ln in out_ex.splitlines()))

        if not already_local:
            tag_args = self._build_git_identity_args(cwd) + ["tag", "-a", tag_name, "-m", tag_msg]
            rc_mk, out_mk = self._run_git(tag_args, cwd=cwd, timeout=20)
            if rc_mk != 0:
                return False, tag_name, f"Ошибка создания тега {tag_name}: {out_mk.strip()}"

        rc_tp, out_tp = self._run_git(
            ["push", "origin", f"refs/tags/{tag_name}"],
            cwd=cwd,
            use_auth=True,
            timeout=60,
        )
        if rc_tp == 0:
            return True, tag_name, f"Создан и отправлен тег {tag_name} на GitHub!"
        return False, tag_name, f"Тег {tag_name} создан локально, но ошибка отправки на GitHub: {out_tp.strip()}"

    def _git_commit_and_push_async(
        self,
        title: str,
        desc: str = "",
        is_auto: bool = False,
        create_tag: bool | None = None,
        custom_tag: str = "",
        on_success=None,
        on_done=None,
        on_not_repo=None,
    ):
        cwd = self.active_project
        if not cwd or not os.path.isdir(cwd):
            if on_done:
                on_done()
            return

        should_tag = self.auto_git_tags_var.get() if create_tag is None else bool(create_tag)
        clean_title = (title or "").strip() or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
        clean_desc = (desc or "").strip()
        prefix = "🐙 [АВТО-PUSH]" if is_auto else "🚀 [GIT PUSH]"

        self._sync_project_repo_stats(cwd, write_if_missing=True, write_if_changed=True, save_cfg=True)
        self.log_write(f"\n{prefix} Коммит: {clean_title}\n", "log_head")
        if clean_desc:
            self.log_write(f"   Описание: {clean_desc}\n", "log_reason")
        self.status_var.set(f"⏳ {prefix} Выполняю git commit & push...")

        def worker():
            acquired = False
            try:
                acquired = self._git_lock.acquire(blocking=False)
                if not acquired:
                    holder = getattr(self, "_git_lock_holder", "") or "auto-pull/fetch"
                    self.after(0, lambda h=holder: self.log_write(
                        f"⏳ [Git] Ожидаю завершения предыдущей Git-операции ({h})...\n",
                        "log_info",
                    ))
                    acquired = self._git_lock.acquire(timeout=25)
                    if not acquired:
                        holder_now = getattr(self, "_git_lock_holder", "") or holder
                        self.after(0, lambda h=holder_now: (
                            self.log_write(
                                f"❌ [Git] Git занят операцией «{h}» больше 25 сек. Повторите нажатие.\n",
                                "log_err",
                            ),
                            self.status_var.set(f"🔴 [Git] Git занят ({h}) — повторите попытку."),
                        ))
                        return
                self._git_lock_holder = f"Push ({clean_title[:35]})"

                rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=15)
                if rc != 0 or out.strip().lower() != "true":
                    def _no_repo():
                        self.log_write(
                            "⚠️ [Git] Папка проекта не является Git-репозиторием! Нажмите «🐙 GitHub» для инициализации и привязки.\n",
                            "log_err",
                        )
                        self.status_var.set("⚠️ [Git] Нет Git-репозитория — откройте «🐙 GitHub» для настройки.")
                        if on_not_repo:
                            on_not_repo()
                    self.after(0, _no_repo)
                    return

                existing_conflicts = self._get_conflicted_files(cwd)
                if existing_conflicts:
                    self.after(0, lambda n=len(existing_conflicts): (
                        self._update_git_pull_button_ui(conflicts=n, behind=0),
                        self.log_write(f"⚠️ [Git] Обнаружены неразрешённые конфликты ({n} файл.) — открываю помощник решения конфликтов!\n", "log_err"),
                        self.open_conflict_resolver_dialog(push_after=True),
                    ))
                    return

                rc_add, out_add = self._run_git(["add", "-A"], cwd=cwd, timeout=30)
                if rc_add != 0:
                    self.after(0, lambda o=out_add: (
                        self.log_write(f"❌ [Git] Ошибка git add: {o.strip()}\n", "log_err"),
                        self.status_var.set("🔴 [Git] Ошибка git add (подробности в логе)."),
                    ))
                    return

                rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=15)
                has_changes = bool(rc_st == 0 and out_st.strip())

                if has_changes:
                    commit_args = self._build_git_identity_args(cwd) + ["commit", "-m", clean_title]
                    if clean_desc:
                        commit_args += ["-m", clean_desc]

                    rc_cm, out_cm = self._run_git(commit_args, cwd=cwd, timeout=30)
                    if rc_cm != 0:
                        self.after(0, lambda o=out_cm: (
                            self.log_write(f"❌ [Git] Ошибка коммита:\n{o.strip()}\n", "log_err"),
                            self.status_var.set("🔴 [Git] Ошибка создания коммита (см. лог)."),
                        ))
                        return
                    first_ln = next((l.strip() for l in out_cm.splitlines() if l.strip()), "Коммит создан")
                    self.after(0, lambda m=first_ln: self.log_write(f"✅ [Git] {m}\n", "log_ok"))
                else:
                    self.after(0, lambda: self.log_write("ℹ️ [Git] Новых локальных изменений нет — проверяю отправку на GitHub...\n", "log_info"))

                rc_rem, out_rem = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=10)
                if rc_rem != 0 or not out_rem.strip():
                    self.after(0, lambda: (
                        self.log_write("⚠️ [GitHub] Коммит сохранён локально, но remote 'origin' не задан. Откройте «🐙 GitHub» и укажите URL репозитория.\n", "log_reason"),
                        self.status_var.set("⚠️ [Git] Коммит создан локально (укажите URL GitHub в «🐙 GitHub»)."),
                    ))
                    return

                rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
                branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"

                # Авто-Pull перед Push (как в Fork): если на GitHub появились коммиты, подтягиваем и объединяем!
                if self.auto_git_pull_var.get():
                    outcome, pull_conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=False, is_auto=False)
                    if outcome == "pulled":
                        self.after(0, lambda d=details: (
                            self.log_write(f"⬇️ [Авто-Pull] {d} — продолжаю отправку на GitHub...\n", "log_ok"),
                            self._update_git_pull_button_ui(conflicts=0, behind=0),
                            self.reload_project(),
                        ))
                    elif outcome == "conflicts":
                        self.after(0, lambda n=len(pull_conflicts), d=details: (
                            self._update_git_pull_button_ui(conflicts=n, behind=0),
                            self.log_write(f"⚠️ [Авто-Pull] {d} ({n} файл.) — открываю помощник решения конфликтов!\n", "log_err"),
                            self.status_var.set(f"⚠️ Конфликты слияния ({n} файл.) — решите их в открытом окне."),
                            self.open_conflict_resolver_dialog(push_after=True),
                        ))
                        return

                self.after(0, lambda br=branch: self.log_write(f"⏳ [GitHub] Отправляю в origin/{br}...\n", "log_info"))
                rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
                if rc_p != 0 and any(k in out_p.lower() for k in ("rejected", "non-fast-forward", "fetch first")):
                    self.after(0, lambda: self.log_write("⬇️ [GitHub] Удалённая ветка обновилась — автоматически выполняю Pull и повторяю Push...\n", "log_info"))
                    outcome, pull_conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=False, is_auto=False)
                    if outcome == "pulled":
                        self.after(0, lambda d=details: (
                            self.log_write(f"✅ [Авто-Pull] {d}\n", "log_ok"),
                            self.reload_project(),
                        ))
                        rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
                    elif outcome == "conflicts":
                        self.after(0, lambda n=len(pull_conflicts), d=details: (
                            self._update_git_pull_button_ui(conflicts=n, behind=0),
                            self.log_write(f"⚠️ [Авто-Pull] {d} ({n} файл.) — открываю помощник решения конфликтов!\n", "log_err"),
                            self.status_var.set(f"⚠️ Конфликты слияния ({n} файл.) — решите их в открытом окне."),
                            self.open_conflict_resolver_dialog(push_after=True),
                        ))
                        return

                if rc_p == 0:
                    tag_ok, tag_name, tag_msg = None, "", ""
                    if should_tag:
                        self.after(0, lambda: self.log_write("🏷️ [GitHub Tag] Создаю и отправляю тег...\n", "log_info"))
                        tag_ok, tag_name, tag_msg = self._create_and_push_tag_inside_lock(
                            cwd, clean_title, clean_desc, custom_tag=custom_tag
                        )

                    def _finish_push_ui(
                        br=branch,
                        t=clean_title,
                        t_ok=tag_ok,
                        t_name=tag_name,
                        t_msg=tag_msg,
                    ):
                        self._update_git_pull_button_ui(conflicts=0, behind=0)
                        self.log_write(f"🚀 [GitHub] Успешно отправлено в origin/{br}!\n", "log_ok")
                        if t_ok is True:
                            self.log_write(f"🏷️ [GitHub Tag] {t_msg}\n", "log_ok")
                            self.status_var.set(f"🚀 [GitHub] Push в {br} [🏷️ {t_name}]: {t[:55]}")
                        elif t_ok is False:
                            self.log_write(f"⚠️ [GitHub Tag] {t_msg}\n", "log_err")
                            self.status_var.set(f"🚀 [GitHub] Push в {br} (ошибка тега {t_name} — см. лог)")
                        else:
                            self.status_var.set(f"🚀 [GitHub] Push в {br}: {t[:65]}")
                        if on_success:
                            try:
                                on_success()
                            except Exception as cb_ex:
                                self.log_write(f"⚠️ [АККУМУЛЯТОР ПУШЕЙ] Ошибка очистки очереди: {cb_ex}\n", "log_err")
                        if self.active_view_mode == "git":
                            self.refresh_git_fork_view()

                    self.after(0, _finish_push_ui)
                else:
                    low_err = out_p.lower()
                    hint = ""
                    if any(k in low_err for k in ("authentication failed", "could not read username", "permission", "403", "401", "logon failed")):
                        hint = "💡 Нажмите «🐙 GitHub» и войдите через браузер (Email/Google) или по токену (PAT).\n"
                    elif "rejected" in low_err or "non-fast-forward" in low_err or "fetch first" in low_err:
                        hint = "💡 На GitHub есть более новые коммиты — нажмите «⬇️ Pull».\n"
                    self.after(0, lambda o=out_p, h=hint: (
                        self.log_write(f"❌ [GitHub] Ошибка push:\n{o.strip()}\n{h}", "log_err"),
                        self.status_var.set("🔴 [GitHub] Ошибка Push! Подробности в логе."),
                    ))
            except Exception as ex:
                err_s = str(ex)
                self.after(0, lambda m=err_s: (
                    self.log_write(f"❌ [Git] Неожиданная ошибка при Push: {m}\n", "log_err"),
                    self.status_var.set(f"🔴 [Git] Ошибка Push: {m[:80]}"),
                ))
            finally:
                if acquired:
                    self._git_lock_holder = ""
                    self._git_lock.release()
                if on_done:
                    self.after(0, on_done)

        threading.Thread(target=worker, daemon=True).start()

    # ================= АВТО-PULL И ВИЗУАЛЬНЫЙ ПОМОЩНИК КОНФЛИКТОВ (КАК В FORK) =================
    def _build_git_identity_args(self, cwd: str) -> list[str]:
        args = []
        rc_un, out_un = self._run_git(["config", "user.name"], cwd=cwd, timeout=8)
        rc_ue, out_ue = self._run_git(["config", "user.email"], cwd=cwd, timeout=8)
        if rc_un != 0 or not out_un.strip():
            args += ["-c", f"user.name={self.github_user or 'AI Studio Bridge'}"]
        if rc_ue != 0 or not out_ue.strip():
            fallback_mail = self.github_email or (
                f"{self.github_user}@users.noreply.github.com" if self.github_user else "ai-bridge@users.noreply.github.com"
            )
            args += ["-c", f"user.email={fallback_mail}"]
        return args

    def _get_git_dir(self, cwd: str) -> str:
        rc, out = self._run_git(["rev-parse", "--git-dir"], cwd=cwd, timeout=8)
        if rc != 0 or not out.strip():
            return os.path.join(cwd, ".git")
        gd = out.strip()
        return gd if os.path.isabs(gd) else os.path.normpath(os.path.join(cwd, gd))

    def _get_git_operation_state(self, cwd: str) -> str:
        gd = self._get_git_dir(cwd)
        if os.path.exists(os.path.join(gd, "MERGE_HEAD")):
            return "merge"
        if os.path.isdir(os.path.join(gd, "rebase-merge")) or os.path.isdir(os.path.join(gd, "rebase-apply")):
            return "rebase"
        if os.path.exists(os.path.join(gd, "CHERRY_PICK_HEAD")):
            return "cherry-pick"
        return "normal"

    def _get_conflicted_files(self, cwd: str) -> list[tuple[str, str]]:
        unmerged_codes = {"UU", "AA", "DU", "UD", "DD", "AU", "UA"}
        found: list[tuple[str, str]] = []
        seen = set()

        rc, out = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
        if rc == 0:
            for ln in out.splitlines():
                if len(ln) < 4:
                    continue
                code = ln[:2]
                raw_path = ln[3:].strip()
                if " -> " in raw_path:
                    raw_path = raw_path.split(" -> ", 1)[1].strip()
                if raw_path.startswith('"') and raw_path.endswith('"'):
                    raw_path = raw_path[1:-1]
                rel_p = raw_path.replace("\\", "/")

                if code in unmerged_codes:
                    if rel_p not in seen:
                        seen.add(rel_p)
                        found.append((rel_p, code))
                elif code.strip() in ("M", "MM", "AM", "A"):
                    abs_p = os.path.join(cwd, rel_p)
                    try:
                        if os.path.isfile(abs_p) and os.path.getsize(abs_p) <= MAX_FILE_SIZE:
                            with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
                                txt = f.read()
                            has_hunk = False
                            if "<<<<<<<" in txt and "=======" in txt and ">>>>>>>" in txt:
                                stage = 0
                                for ln in txt.replace("\r\n", "\n").split("\n"):
                                    if ln.startswith("<<<<<<< "):
                                        stage = 1
                                    elif stage == 1 and ln.rstrip() == "=======":
                                        stage = 2
                                    elif stage == 2 and ln.startswith(">>>>>>> "):
                                        has_hunk = True
                                        break
                            if has_hunk and rel_p not in seen:
                                seen.add(rel_p)
                                found.append((rel_p, "UU"))
                    except Exception:
                        pass
        return found

    def _update_git_pull_button_ui(self, conflicts: int = 0, behind: int = 0):
        if hasattr(self, "git_pull_btn") and self.git_pull_btn.winfo_exists():
            if conflicts > 0:
                self.git_pull_btn.config(
                    text=f"⚠️ Конфликты ({conflicts})",
                    bg="#b02c2c",
                    fg="#ffffff",
                    activebackground="#d43838",
                )
            elif behind > 0:
                self.git_pull_btn.config(
                    text=f"⬇️ Pull (↓{behind})",
                    bg="#b36b00",
                    fg="#ffffff",
                    activebackground="#d17f00",
                )
            else:
                self.git_pull_btn.config(
                    text="⬇️ Pull",
                    bg="#2b5b84",
                    fg="#ffffff",
                    activebackground="#3773a6",
                )
            if self.active_view_mode == "git":
                self.after(20, lambda: self._reflow_ribbon(force=True))

        if hasattr(self, "mode_git_btn") and self.mode_git_btn.winfo_exists():
            if conflicts > 0:
                self.mode_git_btn.config(text=f"🌿 Git ⚠️{conflicts}")
            elif behind > 0:
                self.mode_git_btn.config(text=f"🌿 Git ↓{behind}")
            else:
                self.mode_git_btn.config(text="🌿 Git / Ветки")

    def _on_git_pull_button_click(self):
        if not self.active_project or not os.path.isdir(self.active_project):
            return
        conflicts = self._get_conflicted_files(self.active_project)
        if conflicts:
            self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
            self.open_conflict_resolver_dialog(push_after=False)
        else:
            self._git_sync_pull_async(is_auto=False, silent_auth=False)

    def _periodic_auto_pull_tick(self):
        if self.auto_git_pull_var.get() and self.active_project and os.path.isdir(self.active_project):
            win_open = bool(self._conflict_win and self._conflict_win.winfo_exists())
            if not win_open and not self._auto_pull_busy and not self._autopilot_running:
                self._git_sync_pull_async(is_auto=True, silent_auth=True)
        self.after(45_000, self._periodic_auto_pull_tick)

    def _pull_inside_lock(
        self,
        cwd: str,
        branch: str,
        silent_auth: bool = False,
        is_auto: bool = False,
    ) -> tuple[str, list[tuple[str, str]], str]:
        conflicts = self._get_conflicted_files(cwd)
        if conflicts:
            return "conflicts", conflicts, "В проекте есть неразрешённые конфликты."

        rc_rem, out_rem = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=10)
        if rc_rem != 0 or not out_rem.strip():
            return "no_remote", [], ""

        fetch_timeout = 15 if is_auto else 45
        rc_f, out_f = self._run_git(["fetch", "origin", branch], cwd=cwd, use_auth=True, silent_auth=silent_auth, timeout=fetch_timeout)
        if rc_f != 0:
            low_f = out_f.lower()
            if "couldn't find remote ref" in low_f or "no such ref" in low_f:
                return "up_to_date", [], ""
            return "error", [], out_f.strip()

        rc_head, _ = self._run_git(["rev-parse", "--verify", "HEAD"], cwd=cwd, timeout=8)
        if rc_head != 0:
            return "up_to_date", [], ""

        rc_cnt, out_cnt = self._run_git(["rev-list", "--left-right", "--count", f"HEAD...origin/{branch}"], cwd=cwd, timeout=10)
        ahead, behind = 0, 0
        if rc_cnt == 0 and len(out_cnt.strip().split()) == 2:
            parts = out_cnt.strip().split()
            ahead, behind = int(parts[0]), int(parts[1])
        else:
            return "up_to_date", [], ""

        if behind == 0:
            return "up_to_date", [], ""

        if is_auto and not self.auto_git_pull_var.get():
            return "behind_only", [], str(behind)

        rc_st, out_st = self._run_git(["status", "--porcelain"], cwd=cwd, timeout=12)
        dirty_lines = [ln for ln in out_st.splitlines() if ln.strip()] if rc_st == 0 else []
        tracked_dirty = [ln for ln in dirty_lines if not ln.startswith("??")]

        # В фоновом Авто-Pull НИКОГДА не прячем несохранённые правки в stash — просто показываем бейдж ↓N
        if is_auto and tracked_dirty:
            return "behind_only", [], str(behind)

        stashed = False
        if tracked_dirty:
            rc_sh, out_sh = self._run_git(["stash", "push", "-m", "AI Bridge auto-pull"], cwd=cwd, timeout=30)
            if rc_sh == 0 and "no local changes" not in out_sh.lower():
                stashed = True

        id_args = self._build_git_identity_args(cwd)
        if ahead == 0:
            rc_pl, out_pl = self._run_git(
                id_args + ["pull", "--ff-only", "origin", branch],
                cwd=cwd,
                use_auth=True,
                silent_auth=silent_auth,
                timeout=60,
            )
            if rc_pl != 0:
                rc_pl, out_pl = self._run_git(
                    id_args + ["pull", "--no-rebase", "--no-edit", "origin", branch],
                    cwd=cwd,
                    use_auth=True,
                    silent_auth=silent_auth,
                    timeout=60,
                    extra_env={"GIT_EDITOR": "true"},
                )
        else:
            rc_pl, out_pl = self._run_git(
                id_args + ["pull", "--no-rebase", "--no-edit", "origin", branch],
                cwd=cwd,
                use_auth=True,
                silent_auth=silent_auth,
                timeout=60,
                extra_env={"GIT_EDITOR": "true"},
            )

        conflicts = self._get_conflicted_files(cwd)
        if conflicts:
            if stashed:
                self._pending_stash_pop = True
            return "conflicts", conflicts, f"При Pull ({behind} комм.) возникли конфликты слияния."

        if rc_pl != 0:
            if stashed:
                self._run_git(["stash", "pop"], cwd=cwd, timeout=20)
            return "error", [], out_pl.strip()

        if stashed:
            rc_pop, out_pop = self._run_git(["stash", "pop"], cwd=cwd, timeout=30)
            conflicts = self._get_conflicted_files(cwd)
            if conflicts:
                return "conflicts", conflicts, "Конфликт между локальными правками и коммитами с GitHub (stash pop)."
            if rc_pop != 0:
                return "error", [], f"Pull выполнен, но ошибка при восстановлении stash: {out_pop.strip()}"

        return "pulled", [], f"Подтянуто коммитов с GitHub: {behind} шт. (origin/{branch})"

    def _git_sync_pull_async(self, is_auto: bool = False, silent_auth: bool = False):
        cwd = self.active_project
        if not cwd or not os.path.isdir(cwd):
            return
        if is_auto and self._auto_pull_busy:
            return
        self._auto_pull_busy = True

        if not is_auto:
            self.log_write("\n⬇️ [GitHub Pull] Проверяю обновления на GitHub...\n", "log_info")
            self.status_var.set("⏳ Проверяю и подтягиваю изменения с GitHub (Pull)...")

        def worker():
            try:
                if is_auto:
                    if not self._git_lock.acquire(blocking=False):
                        return
                else:
                    if not self._git_lock.acquire(blocking=False):
                        holder = getattr(self, "_git_lock_holder", "") or "другая Git-операция"
                        self.after(0, lambda h=holder: self.log_write(
                            f"⏳ [Git Pull] Ожидаю завершения операции: {h}...\n",
                            "log_info",
                        ))
                        if not self._git_lock.acquire(timeout=25):
                            holder_now = getattr(self, "_git_lock_holder", "") or holder
                            self.after(0, lambda h=holder_now: (
                                self.log_write(f"❌ [Git Pull] Git занят ({h}) больше 25 сек. Повторите попытку.\n", "log_err"),
                                self.status_var.set("🔴 [Git Pull] Git занят другой операцией."),
                            ))
                            return
                self._git_lock_holder = "Авто-Pull (fetch)" if is_auto else "Ручной Pull"
                try:
                    rc, out = self._run_git(["rev-parse", "--is-inside-work-tree"], cwd=cwd, timeout=10)
                    if rc != 0 or out.strip().lower() != "true":
                        if not is_auto:
                            self.after(0, lambda: (
                                self.log_write("⚠️ [Git] Папка не является Git-репозиторием. Откройте «🐙 GitHub».\n", "log_reason"),
                                self.status_var.set("⚠️ Нет Git-репозитория в активном проекте."),
                            ))
                        return

                    rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
                    branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"

                    outcome, conflicts, details = self._pull_inside_lock(cwd, branch, silent_auth=silent_auth, is_auto=is_auto)
                finally:
                    self._git_lock_holder = ""
                    self._git_lock.release()

                def on_ui():
                    if cwd != self.active_project:
                        return
                    if outcome == "pulled":
                        self._update_git_pull_button_ui(conflicts=0, behind=0)
                        tag_p = "⬇️ [АВТО-PULL]" if is_auto else "⬇️ [PULL]"
                        self.log_write(f"✅ {tag_p} {details}\n", "log_ok")
                        self.reload_project()
                        self._refresh_steps_tree()
                        self._refresh_project_chat_ui()
                        if self.active_view_mode == "git":
                            self.refresh_git_fork_view()
                        self.status_var.set(f"✅ {tag_p} {details}")
                        if is_auto:
                            self.bell()
                    elif outcome == "conflicts":
                        self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
                        self.log_write(f"⚠️ [Git Pull] {details} (файлов: {len(conflicts)})\n", "log_err")
                        self.status_var.set(f"⚠️ Конфликты Git ({len(conflicts)} файл.) — нажмите «⚠️ Конфликты» или решите в окне!")
                        if not (self._conflict_win and self._conflict_win.winfo_exists()):
                            self.open_conflict_resolver_dialog(push_after=False)
                    elif outcome == "behind_only":
                        b_cnt = int(details) if details.isdigit() else 1
                        self._update_git_pull_button_ui(conflicts=0, behind=b_cnt)
                    elif outcome == "up_to_date":
                        self._update_git_pull_button_ui(conflicts=0, behind=0)
                        if not is_auto:
                            self.log_write("✅ [GitHub Pull] Всё актуально — новых коммитов нет.\n", "log_ok")
                            self.status_var.set("✅ Git: ветка актуальна, новых коммитов на GitHub нет.")
                    elif outcome == "no_remote":
                        self._update_git_pull_button_ui(conflicts=0, behind=0)
                        if not is_auto:
                            self.log_write("⚠️ [GitHub Pull] Не задан remote 'origin'. Настройте его в «🐙 GitHub».\n", "log_reason")
                            self.status_var.set("⚠️ Не задан URL репозитория GitHub.")
                    elif outcome == "error":
                        if not is_auto:
                            self.log_write(f"❌ [GitHub Pull] Ошибка:\n{details}\n", "log_err")
                            self.status_var.set("🔴 Ошибка Git Pull! Подробности в логе.")

                self.after(0, on_ui)
            finally:
                self._auto_pull_busy = False

        threading.Thread(target=worker, daemon=True).start()

    def _parse_conflict_hunks(self, text: str) -> list[dict]:
        lines = text.replace("\r\n", "\n").split("\n")
        segments: list[dict] = []
        common_buf: list[str] = []
        i = 0
        hunk_idx = 0

        while i < len(lines):
            if lines[i].startswith("<<<<<<<"):
                if common_buf:
                    segments.append({"type": "common", "lines": common_buf})
                    common_buf = []
                start_ln = i + 1
                ours_label = lines[i][7:].strip() or "HEAD (Наш код)"
                ours_lines, base_lines, theirs_lines = [], [], []
                theirs_label = "Remote (GitHub)"
                mode = "ours"
                i += 1
                closed = False
                while i < len(lines):
                    ln = lines[i]
                    if ln.startswith("|||||||"):
                        mode = "base"
                    elif ln.startswith("======="):
                        mode = "theirs"
                    elif ln.startswith(">>>>>>>"):
                        theirs_label = ln[7:].strip() or "Remote (GitHub)"
                        closed = True
                        i += 1
                        break
                    else:
                        if mode == "ours":
                            ours_lines.append(ln)
                        elif mode == "base":
                            base_lines.append(ln)
                        else:
                            theirs_lines.append(ln)
                    i += 1

                if closed:
                    hunk_idx += 1
                    segments.append({
                        "type": "conflict",
                        "id": hunk_idx,
                        "start_line": start_ln,
                        "ours_label": ours_label,
                        "theirs_label": theirs_label,
                        "ours": ours_lines,
                        "base": base_lines,
                        "theirs": theirs_lines,
                        "choice": None,
                        "resolved_lines": None,
                    })
                else:
                    common_buf.append("<<<<<<< " + ours_label)
                    common_buf.extend(ours_lines)
            else:
                common_buf.append(lines[i])
                i += 1

        if common_buf:
            segments.append({"type": "common", "lines": common_buf})
        return segments

    def open_conflict_resolver_dialog(self, push_after: bool = False):
        cwd = self.active_project
        if not cwd or not os.path.isdir(cwd):
            return

        if self._conflict_win and self._conflict_win.winfo_exists():
            self._conflict_win.lift()
            self._conflict_win.focus_force()
            return

        conflicts_list = self._get_conflicted_files(cwd)
        if not conflicts_list:
            self._update_git_pull_button_ui(conflicts=0, behind=0)
            messagebox.showinfo("Нет конфликтов", "В проекте нет конфликтных файлов!")
            return

        win = tk.Toplevel(self)
        self._conflict_win = win
        op_state = self._get_git_operation_state(cwd)
        state_badge = {"merge": "MERGE", "rebase": "REBASE", "cherry-pick": "CHERRY-PICK"}.get(op_state, "CONFLICT")
        win.title(f"⚠️ Решение конфликтов Git (как в Fork) — {os.path.basename(cwd)}")
        win.geometry("1260x780")
        win.configure(bg="#1e1e1e")
        win.transient(self)

        def on_close_win():
            self._conflict_win = None
            win.destroy()

        win.protocol("WM_DELETE_WINDOW", on_close_win)

        # Состояние всех конфликтных файлов
        files_state: dict[str, dict] = {}
        file_order: list[str] = []

        def load_file_state(rel_p: str, code: str):
            abs_p = os.path.join(cwd, rel_p)
            exists = os.path.isfile(abs_p)
            raw_txt = ""
            if exists:
                try:
                    with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
                        raw_txt = f.read().replace("\r\n", "\n")
                except Exception:
                    raw_txt = ""
            segs = self._parse_conflict_hunks(raw_txt) if exists else []
            hunks = [s for s in segs if s["type"] == "conflict"]
            is_del_mod = (code in ("DU", "UD", "DD") and not hunks)
            files_state[rel_p] = {
                "path": rel_p,
                "code": code,
                "exists": exists,
                "raw": raw_txt,
                "segments": segs,
                "hunks": hunks,
                "is_del_mod": is_del_mod,
                "resolved": False,
                "cur_hunk_idx": 0,
            }

        for rel_p, code in conflicts_list:
            file_order.append(rel_p)
            load_file_state(rel_p, code)

        cur_file_ref = [file_order[0]]
        bs_c = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}

        # --- ШАПКА ---
        top_bar = tk.Frame(win, bg="#3a1d1d", padx=12, pady=8)
        top_bar.pack(side=tk.TOP, fill=tk.X)
        header_var = tk.StringVar()
        tk.Label(top_bar, textvariable=header_var, bg="#3a1d1d", fg="#ffcccc", font=("Segoe UI", 10, "bold"), anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Label(top_bar, text=f"Режим: {state_badge}", bg="#5c2828", fg="#ffd6d6", font=("Consolas", 9, "bold"), padx=8, pady=2).pack(side=tk.RIGHT)

        # --- ОСНОВНАЯ ОБЛАСТЬ (СЛЕВА СПИСОК ФАЙЛОВ | СПРАВА FORK-РЕЗОЛВЕР) ---
        body_paned = tk.PanedWindow(win, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
        body_paned.pack(fill=tk.BOTH, expand=True)

        # Слева: список конфликтных файлов
        left_p = tk.Frame(body_paned, bg="#1f1f22")
        body_paned.add(left_p, minsize=220, width=290, stretch="never")
        tk.Label(left_p, text="📂 Конфликтные файлы", bg="#2d2d30", fg="#ffffff", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=6).pack(fill=tk.X)

        f_scroll = ttk.Scrollbar(left_p)
        f_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        file_tree = ttk.Treeview(left_p, yscrollcommand=f_scroll.set, show="tree")
        file_tree.pack(fill=tk.BOTH, expand=True)
        f_scroll.config(command=file_tree.yview)
        file_tree.tag_configure("unres", foreground="#ffb86c", font=("Consolas", 9, "bold"))
        file_tree.tag_configure("res", foreground="#7ee787", font=("Consolas", 9))

        # Справа: панель решения выбранного файла
        right_p = tk.Frame(body_paned, bg="#1e1e1e")
        body_paned.add(right_p, minsize=620, stretch="always")

        # Панель действий на весь файл
        file_bar = tk.Frame(right_p, bg="#252526", padx=10, pady=6)
        file_bar.pack(side=tk.TOP, fill=tk.X)
        cur_file_lbl = tk.Label(file_bar, text="", bg="#252526", fg="#4ec9b0", font=("Consolas", 9, "bold"), anchor="w")
        cur_file_lbl.pack(side=tk.TOP, fill=tk.X, pady=(0, 5))

        file_act_row = tk.Frame(file_bar, bg="#252526")
        file_act_row.pack(side=tk.TOP, fill=tk.X)

        # Панель навигации по блокам конфликта
        hunk_nav = tk.Frame(right_p, bg="#2d2d30", padx=10, pady=5)
        hunk_nav.pack(side=tk.TOP, fill=tk.X)
        hunk_info_var = tk.StringVar(value="")
        hunk_state_var = tk.StringVar(value="")

        # Контейнер содержимого (либо Side-by-Side Hunks, либо Delete/Modify)
        content_holder = tk.Frame(right_p, bg="#1e1e1e")
        content_holder.pack(fill=tk.BOTH, expand=True)

        # --- РЕЖИМ 1: SIDE-BY-SIDE HUNKS (как в Fork) ---
        hunk_pane_wrap = tk.Frame(content_holder, bg="#1e1e1e")
        vpane = tk.PanedWindow(hunk_pane_wrap, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
        vpane.pack(fill=tk.BOTH, expand=True)

        # Верх: НАШ (слева) vs ИХ (справа)
        compare_paned = tk.PanedWindow(vpane, orient=tk.HORIZONTAL, bg="#1e1e1e", sashwidth=5, bd=0)
        vpane.add(compare_paned, minsize=180, height=300, stretch="always")

        ours_frame = tk.Frame(compare_paned, bg="#1a241e")
        compare_paned.add(ours_frame, minsize=240, stretch="always")
        ours_hdr = tk.Label(ours_frame, text="💻 НАШ КОД (Local / HEAD)", bg="#1e3a29", fg="#7ee787", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=5)
        ours_hdr.pack(fill=tk.X)
        ours_sy = ttk.Scrollbar(ours_frame)
        ours_sy.pack(side=tk.RIGHT, fill=tk.Y)
        ours_txt = tk.Text(ours_frame, bg="#171f1a", fg="#e6f4ea", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6, yscrollcommand=ours_sy.set, wrap=tk.NONE)
        ours_txt.pack(fill=tk.BOTH, expand=True)
        ours_sy.config(command=ours_txt.yview)
        ours_txt.tag_configure("ctx", foreground="#7a8c80")
        ours_txt.tag_configure("blk", background="#1e3a29", foreground="#e6f4ea")

        theirs_frame = tk.Frame(compare_paned, bg="#1b1f2e")
        compare_paned.add(theirs_frame, minsize=240, stretch="always")
        theirs_hdr = tk.Label(theirs_frame, text="☁️ КОД С GITHUB (Remote / Incoming)", bg="#243152", fg="#9cdcfe", font=("Segoe UI", 9, "bold"), anchor="w", padx=10, pady=5)
        theirs_hdr.pack(fill=tk.X)
        theirs_sy = ttk.Scrollbar(theirs_frame)
        theirs_sy.pack(side=tk.RIGHT, fill=tk.Y)
        theirs_txt = tk.Text(theirs_frame, bg="#171a24", fg="#e4ecff", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6, yscrollcommand=theirs_sy.set, wrap=tk.NONE)
        theirs_txt.pack(fill=tk.BOTH, expand=True)
        theirs_sy.config(command=theirs_txt.yview)
        theirs_txt.tag_configure("ctx", foreground="#7e879c")
        theirs_txt.tag_configure("blk", background="#243152", foreground="#e4ecff")

        # Низ: Кнопки выбора для текущего блока + редактируемый результат
        out_frame = tk.Frame(vpane, bg="#1e1e1e")
        vpane.add(out_frame, minsize=160, height=230, stretch="always")

        pick_bar = tk.Frame(out_frame, bg="#252526", padx=8, pady=5)
        pick_bar.pack(side=tk.TOP, fill=tk.X)
        tk.Label(pick_bar, text="📝 РЕЗУЛЬТАТ БЛОКА:", bg="#252526", fg="#dcdcaa", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=(0, 8))

        res_sy = ttk.Scrollbar(out_frame)
        res_sy.pack(side=tk.RIGHT, fill=tk.Y)
        result_txt = tk.Text(out_frame, bg="#181818", fg="#ffffff", insertbackground="white", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6, yscrollcommand=res_sy.set, wrap=tk.NONE)
        result_txt.pack(fill=tk.BOTH, expand=True)
        res_sy.config(command=result_txt.yview)

        # --- РЕЖИМ 2: DELETE/MODIFY КОНФЛИКТ (DU / UD / DD) ---
        delmod_wrap = tk.Frame(content_holder, bg="#1e1e1e", padx=16, pady=14)
        delmod_msg_var = tk.StringVar()
        tk.Label(delmod_wrap, textvariable=delmod_msg_var, bg="#2d261e", fg="#ffb86c", font=("Segoe UI", 10, "bold"), anchor="w", padx=12, pady=10, justify=tk.LEFT).pack(fill=tk.X, pady=(0, 10))
        dm_btn_row = tk.Frame(delmod_wrap, bg="#1e1e1e")
        dm_btn_row.pack(fill=tk.X, pady=(0, 10))
        dm_preview = tk.Text(delmod_wrap, bg="#181818", fg="#cccccc", font=("Consolas", 9), relief=tk.FLAT, padx=8, pady=6)
        dm_preview.pack(fill=tk.BOTH, expand=True)

        # --- НИЖНЯЯ ПАНЕЛЬ ЗАВЕРШЕНИЯ ---
        bottom_bar = tk.Frame(win, bg="#252526", padx=12, pady=8)
        bottom_bar.pack(side=tk.BOTTOM, fill=tk.X)

        loading_result = [False]

        def refresh_header_and_tree():
            total_f = len(file_order)
            unres_f = sum(1 for p in file_order if not files_state[p]["resolved"])
            header_var.set(
                f"⚠️ Конфликты Git: осталось {unres_f} из {total_f} файл."
                if unres_f > 0
                else f"✅ Все {total_f} конфликтных файлов решены! Нажмите «🚀 Завершить слияние и Push»."
            )
            top_bar.config(bg="#1e3a29" if unres_f == 0 else "#3a1d1d")
            self._update_git_pull_button_ui(conflicts=unres_f, behind=0)

            sel_path = cur_file_ref[0]
            file_tree.delete(*file_tree.get_children())
            for p in file_order:
                st = files_state[p]
                short_n = os.path.basename(p)
                if st["resolved"]:
                    lbl = f"✅ {short_n}"
                    tag = "res"
                elif st["is_del_mod"]:
                    lbl = f"⚠️ [{st['code']}] {short_n}"
                    tag = "unres"
                else:
                    rem_h = sum(1 for h in st["hunks"] if h["choice"] is None)
                    lbl = f"⚠️ {short_n} ({rem_h}/{len(st['hunks'])})"
                    tag = "unres"
                iid = file_tree.insert("", tk.END, iid=p, text=lbl, tags=(tag,))
                if p == sel_path:
                    file_tree.selection_set(iid)

        def save_manual_edit_if_dirty():
            st = files_state.get(cur_file_ref[0])
            if not st or st["is_del_mod"] or not st["hunks"] or loading_result[0]:
                return
            if result_txt.edit_modified():
                h = st["hunks"][st["cur_hunk_idx"]]
                txt = result_txt.get("1.0", "end-1c")
                h["choice"] = "manual"
                h["resolved_lines"] = [] if txt == "" else txt.split("\n")
                result_txt.edit_modified(False)
                hunk_state_var.set("✏️ Отредактировано вручную")
                refresh_header_and_tree()

        result_txt.bind("<KeyRelease>", lambda e: save_manual_edit_if_dirty())

        def get_context_around_hunk(segs: list[dict], target_hunk: dict) -> tuple[list[str], list[str]]:
            idx_s = segs.index(target_hunk)
            before = segs[idx_s - 1]["lines"][-4:] if idx_s > 0 and segs[idx_s - 1]["type"] == "common" else []
            after = segs[idx_s + 1]["lines"][:4] if idx_s + 1 < len(segs) and segs[idx_s + 1]["type"] == "common" else []
            return before, after

        def render_current_hunk():
           st = files_state[cur_file_ref[0]]
           hunks = st["hunks"]
           if not hunks:
               hunk_info_var.set("Маркеров конфликта (<<<<<<<) в файле не осталось — можно сохранить (git add)!")
               hunk_state_var.set("✅ Чисто")
               ours_txt.config(state=tk.NORMAL)
               ours_txt.delete("1.0", tk.END)
               ours_txt.insert("1.0", st["raw"][:8000])
               ours_txt.config(state=tk.DISABLED)
               theirs_txt.config(state=tk.NORMAL)
               theirs_txt.delete("1.0", tk.END)
               theirs_txt.insert("1.0", "(нет маркеров конфликта)")
               theirs_txt.config(state=tk.DISABLED)
               loading_result[0] = True
               result_txt.delete("1.0", tk.END)
               result_txt.insert("1.0", st["raw"])
               result_txt.edit_modified(False)
               loading_result[0] = False
               return

           idx = max(0, min(st["cur_hunk_idx"], len(hunks) - 1))
           st["cur_hunk_idx"] = idx
           h = hunks[idx]
           hunk_info_var.set(f"Конфликт {idx + 1} из {len(hunks)}  (стр. ~{h['start_line']})")
           choice_labels = {
               None: "⏳ Не выбран — нажмите кнопку ниже",
               "ours": "✅ Выбран: НАШ (Local)",
               "theirs": "✅ Выбран: ИХ (Remote)",
               "both_ot": "✅ Выбран: ОБА (Наш → Их)",
               "both_to": "✅ Выбран: ОБА (Их → Наш)",
               "manual": "✏️ Отредактировано вручную",
           }
           hunk_state_var.set(choice_labels.get(h["choice"], "✅ Выбран"))
           ours_hdr.config(text=f"💻 НАШ КОД ({h['ours_label']})")
           theirs_hdr.config(text=f"☁️ КОД С GITHUB ({h['theirs_label']})")

           ctx_b, ctx_a = get_context_around_hunk(st["segments"], h)

           ours_txt.config(state=tk.NORMAL)
           ours_txt.delete("1.0", tk.END)
           if ctx_b:
               ours_txt.insert(tk.END, "  " + "\n  ".join(ctx_b) + "\n", "ctx")
           if h["ours"]:
               ours_txt.insert(tk.END, "+ " + "\n+ ".join(h["ours"]) + "\n", "blk")
           else:
               ours_txt.insert(tk.END, "(пусто — строки удалены локально)\n", "ctx")
           if ctx_a:
               ours_txt.insert(tk.END, "  " + "\n  ".join(ctx_a) + "\n", "ctx")
           ours_txt.config(state=tk.DISABLED)

           theirs_txt.config(state=tk.NORMAL)
           theirs_txt.delete("1.0", tk.END)
           if ctx_b:
               theirs_txt.insert(tk.END, "  " + "\n  ".join(ctx_b) + "\n", "ctx")
           if h["theirs"]:
               theirs_txt.insert(tk.END, "+ " + "\n+ ".join(h["theirs"]) + "\n", "blk")
           else:
               theirs_txt.insert(tk.END, "(пусто — строки удалены на GitHub)\n", "ctx")
           if ctx_a:
               theirs_txt.insert(tk.END, "  " + "\n  ".join(ctx_a) + "\n", "ctx")
           theirs_txt.config(state=tk.DISABLED)
           win.update_idletasks()

           loading_result[0] = True
           result_txt.delete("1.0", tk.END)
           if h["resolved_lines"] is not None:
               result_txt.insert("1.0", "\n".join(h["resolved_lines"]))
           result_txt.edit_modified(False)
           loading_result[0] = False

        def render_current_file():
            st = files_state[cur_file_ref[0]]
            cur_file_lbl.config(text=f"📄 {st['path']}   [{st['code']}]")
            hunk_pane_wrap.pack_forget()
            delmod_wrap.pack_forget()

            if st["is_del_mod"]:
                hunk_nav.pack_forget()
                delmod_wrap.pack(fill=tk.BOTH, expand=True)
                desc_map = {
                    "DU": "⚠️ Конфликт удаления (DU): файл удалён у вас локально, но изменён на GitHub.",
                    "UD": "⚠️ Конфликт удаления (UD): файл изменён у вас локально, но удалён на GitHub.",
                    "DD": "⚠️ Конфликт удаления (DD): файл удалён с обеих сторон.",
                }
                delmod_msg_var.set(desc_map.get(st["code"], f"⚠️ Конфликт файла ({st['code']}).") + "\nВыберите: оставить файл или удалить его.")
                dm_preview.config(state=tk.NORMAL)
                dm_preview.delete("1.0", tk.END)
                dm_preview.insert("1.0", st["raw"][:12000] if st["exists"] else "(файла сейчас нет на диске)")
                dm_preview.config(state=tk.DISABLED)
                win.update_idletasks()
            else:
                if not hunk_nav.winfo_ismapped():
                    hunk_nav.pack(side=tk.TOP, fill=tk.X, before=content_holder)
                hunk_pane_wrap.pack(fill=tk.BOTH, expand=True)
                render_current_hunk()
            refresh_header_and_tree()

        def choose_hunk(kind: str):
            st = files_state[cur_file_ref[0]]
            if not st["hunks"]:
                return
            h = st["hunks"][st["cur_hunk_idx"]]
            if kind == "ours":
                h["choice"], h["resolved_lines"] = "ours", list(h["ours"])
            elif kind == "theirs":
                h["choice"], h["resolved_lines"] = "theirs", list(h["theirs"])
            elif kind == "both_ot":
                h["choice"], h["resolved_lines"] = "both_ot", list(h["ours"]) + list(h["theirs"])
            elif kind == "both_to":
                h["choice"], h["resolved_lines"] = "both_to", list(h["theirs"]) + list(h["ours"])
            elif kind == "reset":
                h["choice"], h["resolved_lines"] = None, None
            render_current_hunk()
            refresh_header_and_tree()

        def choose_whole_file(kind: str):
            st = files_state[cur_file_ref[0]]
            if st["is_del_mod"]:
                return
            for h in st["hunks"]:
                if kind == "ours":
                    h["choice"], h["resolved_lines"] = "ours", list(h["ours"])
                elif kind == "theirs":
                    h["choice"], h["resolved_lines"] = "theirs", list(h["theirs"])
                elif kind == "both":
                    h["choice"], h["resolved_lines"] = "both_ot", list(h["ours"]) + list(h["theirs"])
            render_current_hunk()
            refresh_header_and_tree()

        def step_hunk(delta: int):
            save_manual_edit_if_dirty()
            st = files_state[cur_file_ref[0]]
            if not st["hunks"]:
                return
            st["cur_hunk_idx"] = (st["cur_hunk_idx"] + delta) % len(st["hunks"])
            render_current_hunk()

        def advance_to_next_unresolved():
            for p in file_order:
                if not files_state[p]["resolved"]:
                    cur_file_ref[0] = p
                    render_current_file()
                    return
            refresh_header_and_tree()

        def save_and_stage_current_file():
            save_manual_edit_if_dirty()
            st = files_state[cur_file_ref[0]]
            rel_p = st["path"]
            abs_p = os.path.join(cwd, rel_p)

            if st["is_del_mod"]:
                messagebox.showinfo("Выберите действие", "Для конфликта удаления нажмите «💾 Оставить файл» или «🗑️ Удалить файл».", parent=win)
                return

            if st["hunks"]:
                unres = [i for i, h in enumerate(st["hunks"]) if h["choice"] is None]
                if unres:
                    st["cur_hunk_idx"] = unres[0]
                    render_current_hunk()
                    messagebox.showwarning(
                        "Есть нерешённые блоки",
                        f"Остались нерешённые блоки конфликта ({len(unres)} шт.).\nВыберите вариант для каждого блока (Наш / Их / Оба) или нажмите «Весь файл: ...»!",
                        parent=win,
                    )
                    return

                out_lines = []
                for seg in st["segments"]:
                    if seg["type"] == "common":
                        out_lines.extend(seg["lines"])
                    else:
                        out_lines.extend(seg["resolved_lines"] or [])
                final_txt = "\n".join(out_lines)
            else:
                final_txt = result_txt.get("1.0", "end-1c")

            if re.search(r'^(?:<{7}|>{7})', final_txt, re.MULTILINE):
                messagebox.showwarning("Остались маркеры", "В тексте всё ещё остались маркеры <<<<<<< или >>>>>>>. Удалите их перед сохранением.", parent=win)
                return

            try:
                os.makedirs(os.path.dirname(abs_p) or ".", exist_ok=True)
                with open(abs_p, "w", encoding="utf-8") as f:
                    f.write(final_txt)
            except Exception as ex:
                messagebox.showerror("Ошибка записи", str(ex), parent=win)
                return

            rc_a, out_a = self._run_git(["add", "--", rel_p], cwd=cwd, timeout=20)
            if rc_a != 0:
                messagebox.showerror("Ошибка git add", out_a, parent=win)
                return

            st["raw"] = final_txt
            st["resolved"] = True
            self.log_write(f"✅ [Конфликт решён] {rel_p} (сохранён и добавлен в git)\n", "log_ok")
            advance_to_next_unresolved()

        def resolve_delmod(keep_file: bool):
            st = files_state[cur_file_ref[0]]
            rel_p = st["path"]
            if keep_file:
                if not os.path.isfile(os.path.join(cwd, rel_p)):
                    self._run_git(["checkout", "--theirs", "--", rel_p], cwd=cwd, timeout=15)
                rc, out = self._run_git(["add", "--", rel_p], cwd=cwd, timeout=20)
            else:
                rc, out = self._run_git(["rm", "-f", "--", rel_p], cwd=cwd, timeout=20)
            if rc != 0:
                messagebox.showerror("Ошибка Git", out, parent=win)
                return
            st["resolved"] = True
            self.log_write(f"✅ [Конфликт решён] {rel_p} ({'оставлен' if keep_file else 'удалён'})\n", "log_ok")
            advance_to_next_unresolved()

        def copy_conflict_for_ai():
            st = files_state[cur_file_ref[0]]
            rel_p = st["path"]
            lang = self._guess_code_lang(rel_p)
            prompt = (
                f"В файле `{rel_p}` возник Git merge-конфликт (маркеры `<<<<<<<` / `=======` / `>>>>>>>`).\n"
                "Аккуратно объедини обе версии (сохранив нужную логику без потери функционала) и верни исправление через SEARCH/REPLACE (или полностью перезапиши файл с пустым SEARCH):\n\n"
                f"FILE: {rel_p}\n```{lang}\n{st['raw']}\n```\n"
            )
            self.set_clipboard(prompt)
            self.status_var.set(f"🤖 Конфликт из [{rel_p}] скопирован для ИИ! После применения ответа нажмите «🔄 Перечитать».")

        def reload_current_file_from_disk():
            rel_p = cur_file_ref[0]
            old_code = files_state[rel_p]["code"]
            load_file_state(rel_p, old_code)
            render_current_file()

        def on_file_select(event):
            sel = file_tree.selection()
            if not sel:
                return

            # ИСПРАВЛЕНИЕ: Блокируем бесконечный цикл событий!
            # Если кликнули (или программно выделили) уже открытый файл — ничего не делаем.
            if sel[0] == cur_file_ref[0]:
                return

            save_manual_edit_if_dirty()
            if sel[0] in files_state:
                cur_file_ref[0] = sel[0]
                render_current_file()

        file_tree.bind("<<TreeviewSelect>>", on_file_select)

        def finish_merge(and_push: bool):
            save_manual_edit_if_dirty()
            unres_files = [p for p in file_order if not files_state[p]["resolved"]]
            if unres_files:
                messagebox.showwarning(
                    "Не все файлы решены",
                    f"Остались нерешённые файлы ({len(unres_files)} шт.):\n"
                    + "\n".join(f"• {p}" for p in unres_files[:8])
                    + "\n\nНажмите «💾 Сохранить файл (git add)» для каждого файла.",
                    parent=win,
                )
                cur_file_ref[0] = unres_files[0]
                render_current_file()
                return

            on_close_win()

            def worker():
                with self._git_lock:
                    cur_state = self._get_git_operation_state(cwd)
                    id_args = self._build_git_identity_args(cwd)
                    if cur_state == "merge":
                        rc_f, out_f = self._run_git(
                            id_args + ["commit", "--no-edit"],
                            cwd=cwd,
                            timeout=30,
                            extra_env={"GIT_EDITOR": "true"},
                        )
                    elif cur_state == "rebase":
                        rc_f, out_f = self._run_git(
                            id_args + ["rebase", "--continue"],
                            cwd=cwd,
                            timeout=30,
                            extra_env={"GIT_EDITOR": "true"},
                        )
                    elif cur_state == "cherry-pick":
                        rc_f, out_f = self._run_git(
                            id_args + ["cherry-pick", "--continue"],
                            cwd=cwd,
                            timeout=30,
                            extra_env={"GIT_EDITOR": "true"},
                        )
                    else:
                        rc_f, out_f = 0, "Конфликтные файлы сохранены и проиндексированы."

                    if rc_f != 0:
                        rem_c = self._get_conflicted_files(cwd)
                        self.after(0, lambda o=out_f, n=len(rem_c): (
                            self.log_write(f"⚠️ [Git] Завершение слияния: {o.strip()}\n", "log_err"),
                            self._update_git_pull_button_ui(conflicts=n, behind=0),
                            (n > 0) and self.open_conflict_resolver_dialog(push_after=and_push),
                        ))
                        return

                    if self._pending_stash_pop:
                        self._pending_stash_pop = False
                        self._run_git(["stash", "pop"], cwd=cwd, timeout=25)
                        rem_c = self._get_conflicted_files(cwd)
                        if rem_c:
                            self.after(0, lambda n=len(rem_c): (
                                self._update_git_pull_button_ui(conflicts=n, behind=0),
                                self.log_write("⚠️ [Git] При восстановлении локальных правок (stash pop) возникли конфликты.\n", "log_err"),
                                self.open_conflict_resolver_dialog(push_after=and_push),
                            ))
                            return

                    self.after(0, lambda: (
                        self._update_git_pull_button_ui(conflicts=0, behind=0),
                        self.log_write("✅ [Git] Слияние успешно завершено!\n", "log_ok"),
                        self.reload_project(),
                    ))

                    if and_push:
                        rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
                        branch = out_br.strip() if (rc_br == 0 and out_br.strip()) else "main"
                        rc_p, out_p = self._run_git(["push", "-u", "origin", branch], cwd=cwd, use_auth=True, timeout=90)
                        if rc_p == 0:
                            self.after(0, lambda br=branch: (
                                self.log_write(f"🚀 [GitHub] Изменения после решения конфликтов отправлены в origin/{br}!\n", "log_ok"),
                                self.status_var.set(f"🚀 [GitHub] Конфликты решены и отправлены в origin/{branch}!"),
                            ))
                        else:
                            self.after(0, lambda o=out_p: (
                                self.log_write(f"❌ [GitHub] Ошибка Push после слияния:\n{o.strip()}\n", "log_err"),
                                self.status_var.set("🔴 Слияние завершено, но Push не прошёл (см. лог)."),
                            ))
                    else:
                        self.after(0, lambda: self.status_var.set("✅ Все конфликты решены и слияние завершено!"))

            threading.Thread(target=worker, daemon=True).start()

        def abort_merge():
            cur_state = self._get_git_operation_state(cwd)
            if cur_state == "normal":
                if not messagebox.askyesno("Закрыть окно?", "Активного merge/rebase нет. Просто закрыть окно конфликтов?", parent=win):
                    return
                on_close_win()
                return
            if not messagebox.askyesno("Отменить слияние?", f"Отменить текущую операцию ({cur_state.upper()}) и вернуть файлы в состояние до Pull?", parent=win):
                return
            cmd_abort = [cur_state, "--abort"]
            rc_a, out_a = self._run_git(cmd_abort, cwd=cwd, timeout=25)
            if self._pending_stash_pop:
                self._pending_stash_pop = False
                self._run_git(["stash", "pop"], cwd=cwd, timeout=20)
            on_close_win()
            self._update_git_pull_button_ui(conflicts=0, behind=0)
            self.reload_project()
            if rc_a == 0:
                self.log_write(f"↩️ [Git] Операция {cur_state} отменена.\n", "log_info")
                self.status_var.set(f"↩️ Слияние ({cur_state}) отменено.")
            else:
                self.log_write(f"⚠️ [Git] Abort: {out_a.strip()}\n", "log_err")

        # Кнопки верхней панели файла
        tk.Button(file_act_row, text="◀ Весь файл: НАШ (Local)", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=lambda: choose_whole_file("ours"), **bs_c).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(file_act_row, text="▶ Весь файл: ИХ (Remote)", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: choose_whole_file("theirs"), **bs_c).pack(side=tk.LEFT, padx=4)
        tk.Button(file_act_row, text="🔀 Весь файл: ОБА", bg="#68217a", fg="white", activebackground="#823099", command=lambda: choose_whole_file("both"), **bs_c).pack(side=tk.LEFT, padx=4)
        tk.Button(file_act_row, text="🤖 Копировать для ИИ", bg="#8a5a19", fg="white", activebackground="#a86e20", command=copy_conflict_for_ai, **bs_c).pack(side=tk.LEFT, padx=(10, 4))
        tk.Button(file_act_row, text="🔄 Перечитать", bg="#3a3d41", fg="white", activebackground="#4b4e52", command=reload_current_file_from_disk, **bs_c).pack(side=tk.RIGHT)

        # Кнопки навигации по конфликтам
        tk.Button(hunk_nav, text="◀ Пред.", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=lambda: step_hunk(-1), cursor="hand2").pack(side=tk.LEFT)
        tk.Label(hunk_nav, textvariable=hunk_info_var, bg="#2d2d30", fg="#ffffff", font=("Consolas", 9, "bold"), padx=12).pack(side=tk.LEFT)
        tk.Button(hunk_nav, text="След. ▶", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3, command=lambda: step_hunk(1), cursor="hand2").pack(side=tk.LEFT)
        tk.Label(hunk_nav, textvariable=hunk_state_var, bg="#2d2d30", fg="#dcdcaa", font=("Segoe UI", 9, "bold")).pack(side=tk.RIGHT, padx=8)

        # Кнопки выбора для текущего блока
        bs_h = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 9, "pady": 4, "cursor": "hand2"}
        tk.Button(pick_bar, text="✅ Взять НАШ", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=lambda: choose_hunk("ours"), **bs_h).pack(side=tk.LEFT, padx=3)
        tk.Button(pick_bar, text="✅ Взять ИХ", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: choose_hunk("theirs"), **bs_h).pack(side=tk.LEFT, padx=3)
        tk.Button(pick_bar, text="🔀 ОБА (Наш → Их)", bg="#68217a", fg="white", activebackground="#823099", command=lambda: choose_hunk("both_ot"), **bs_h).pack(side=tk.LEFT, padx=3)
        tk.Button(pick_bar, text="🔀 ОБА (Их → Наш)", bg="#4b3f72", fg="white", activebackground="#605191", command=lambda: choose_hunk("both_to"), **bs_h).pack(side=tk.LEFT, padx=3)
        tk.Button(pick_bar, text="✕ Сбросить", bg="#3a3d41", fg="#cccccc", activebackground="#4b4e52", command=lambda: choose_hunk("reset"), **bs_h).pack(side=tk.RIGHT, padx=3)

        # Кнопки для Delete/Modify конфликтов
        tk.Button(dm_btn_row, text="💾 Оставить файл (git add)", bg="#1e6f3d", fg="white", activebackground="#278f4f", command=lambda: resolve_delmod(True), **bs_c).pack(side=tk.LEFT, padx=(0, 8))
        tk.Button(dm_btn_row, text="🗑️ Удалить файл (git rm)", bg="#8c2323", fg="white", activebackground="#b02c2c", command=lambda: resolve_delmod(False), **bs_c).pack(side=tk.LEFT)

        # Нижние кнопки всего окна
        tk.Button(bottom_bar, text="💾 Сохранить файл и пометить решённым (git add)", bg="#0e639c", fg="white", activebackground="#1177bb", command=save_and_stage_current_file, **bs_c).pack(side=tk.LEFT)
        tk.Button(bottom_bar, text="✅ Завершить слияние", bg="#2ea043", fg="white", activebackground="#3fb950", command=lambda: finish_merge(False), **bs_c).pack(side=tk.LEFT, padx=(12, 4))
        tk.Button(
            bottom_bar,
            text="🚀 Завершить слияние и Push" if not push_after else "🚀 Завершить слияние и Push ★",
            bg="#1f6f54",
            fg="white",
            activebackground="#29916e",
            command=lambda: finish_merge(True),
            **bs_c,
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(bottom_bar, text="↩️ Отменить слияние (Abort)", bg="#8c2323", fg="white", activebackground="#b02c2c", command=abort_merge, **bs_c).pack(side=tk.RIGHT, padx=(8, 0))
        tk.Button(bottom_bar, text="Закрыть", bg="#333337", fg="#cccccc", activebackground="#44444a", command=on_close_win, **bs_c).pack(side=tk.RIGHT)

        render_current_file()

    def open_manual_commit_dialog(self):
        if not self.active_project or not os.path.isdir(self.active_project):
            return
        info = self._get_git_repo_info(self.active_project)
        if not info["is_repo"]:
            if messagebox.askyesno("Git не настроен", "Эта папка ещё не является Git-репозиторием.\nОткрыть настройки GitHub / Git для подключения?"):
                self.open_github_settings_dialog()
            return

        win = tk.Toplevel(self)
        win.title("🚀 Commit & Push на GitHub")
        win.geometry("620x475")
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        head_txt = f"📁 {os.path.basename(self.active_project)}  |  🌿 Ветка: {info['branch']}  |  Изменено файлов: {len(info['dirty_files'])}"
        tk.Label(win, text=head_txt, bg="#252526", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=12, pady=8).pack(fill=tk.X)

        body = tk.Frame(win, bg="#1e1e1e", padx=14, pady=10)
        body.pack(fill=tk.BOTH, expand=True)

        pending_items = list(self._get_active_pending_pushes())
        pushed_ids = {it.get("id") for it in pending_items if it.get("id")}
        proj_key = self._norm_proj_key(self.active_project)
        if pending_items:
            init_title, init_desc = self._build_accumulated_commit_message(pending_items)
        else:
            init_title = self.last_ai_commit_title or f"Update ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
            init_desc = self.last_ai_commit_desc or ""

        tk.Label(body, text="Название коммита (COMMIT_TITLE):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        title_var = tk.StringVar(value=init_title)
        title_ent = tk.Entry(body, textvariable=title_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
        title_ent.pack(fill=tk.X, ipady=5, pady=(4, 10))
        title_ent.select_range(0, tk.END)
        title_ent.focus_set()

        tk.Label(body, text="Описание коммита (опционально):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        desc_txt = tk.Text(body, height=4, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), wrap=tk.WORD, padx=6, pady=6)
        desc_txt.pack(fill=tk.X, pady=(4, 10))
        if init_desc:
            desc_txt.insert("1.0", init_desc)

        auto_next_tag = self._compute_next_auto_tag(self.active_project, include_remote=False)
        tag_row = tk.Frame(body, bg="#252526", padx=8, pady=6)
        tag_row.pack(fill=tk.X, pady=(0, 10))
        push_tag_var = tk.BooleanVar(value=self.auto_git_tags_var.get())
        tag_ver_var = tk.StringVar(value=auto_next_tag)
        tag_ent = tk.Entry(
            tag_row,
            textvariable=tag_ver_var,
            bg="#333337",
            fg="#f2cc60",
            disabledbackground="#222226",
            disabledforeground="#666666",
            insertbackground="white",
            relief=tk.FLAT,
            font=("Consolas", 9, "bold"),
            width=16,
        )

        def _toggle_tag_ent():
            tag_ent.config(state=tk.NORMAL if push_tag_var.get() else tk.DISABLED)

        tk.Checkbutton(
            tag_row,
            text="🏷️ Создать и отправить тег версии на GitHub:",
            variable=push_tag_var,
            command=_toggle_tag_ent,
            bg="#252526",
            fg="#f2cc60",
            selectcolor="#1e1e1e",
            activebackground="#252526",
            activeforeground="#ffffff",
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
        ).pack(side=tk.LEFT)
        tag_ent.pack(side=tk.LEFT, ipady=3, padx=(8, 6))
        tk.Label(tag_row, text="(авто-генерация)", bg="#252526", fg="#888888", font=("Segoe UI", 8)).pack(side=tk.LEFT)
        _toggle_tag_ent()

        tk.Label(body, text="Изменённые файлы (git status):", bg="#1e1e1e", fg="#9cdcfe", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill=tk.X)
        st_box = tk.Text(body, height=6, bg="#181818", fg="#cccccc", relief=tk.FLAT, font=("Consolas", 8), padx=6, pady=4)
        st_box.pack(fill=tk.BOTH, expand=True, pady=(4, 10))
        if info["dirty_files"]:
            st_box.insert("1.0", "\n".join(info["dirty_files"]))
        else:
            st_box.insert("1.0", "Нет новых локальных изменений (если есть неотправленные коммиты, они будут отправлены через Push).")
        st_box.config(state=tk.DISABLED)

        btn_row = tk.Frame(body, bg="#1e1e1e")
        btn_row.pack(fill=tk.X)

        def do_push(event=None):
            t = title_var.get().strip()
            d = desc_txt.get("1.0", tk.END).strip()
            if not t:
                messagebox.showwarning("Пустой заголовок", "Введите название коммита!", parent=win)
                return
            use_tag = push_tag_var.get()
            entered_tag = tag_ver_var.get().strip()
            custom_t = entered_tag if (entered_tag and entered_tag != auto_next_tag) else ""
            self.last_ai_commit_title = t
            self.last_ai_commit_desc = d
            win.destroy()
            on_ok = (lambda pk=proj_key, ids=pushed_ids: self._remove_pushed_items_by_ids(pk, ids)) if pushed_ids else None
            self._git_commit_and_push_async(t, d, is_auto=False, create_tag=use_tag, custom_tag=custom_t, on_success=on_ok)

        bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}
        tk.Button(btn_row, text="🚀 Commit & Push", bg="#1f6f54", fg="white", activebackground="#29916e", command=do_push, **bs_d).pack(side=tk.LEFT)
        tk.Button(btn_row, text="🐙 Настройки GitHub", bg="#3a3d41", fg="white", activebackground="#4b4e52", command=lambda: (win.destroy(), self.open_github_settings_dialog()), **bs_d).pack(side=tk.LEFT, padx=8)
        tk.Button(btn_row, text="Отмена", bg="#333337", fg="#cccccc", activebackground="#44444a", command=win.destroy, **bs_d).pack(side=tk.RIGHT)
        title_ent.bind("<Return>", do_push)

    def open_github_settings_dialog(self):
        win = tk.Toplevel(self)
        win.title("🐙 GitHub & Git — Вход и настройки репозитория")
        win.geometry("700x715")
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        repo_info = self._get_git_repo_info(self.active_project)
        proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else "Проект"

        tk.Label(
            win,
            text=f"🐙 Подключение GitHub и Git — {proj_name}",
            bg="#252526",
            fg="#ffffff",
            font=("Segoe UI", 10, "bold"),
            anchor="w",
            padx=14,
            pady=10,
        ).pack(fill=tk.X)

        wrap = tk.Frame(win, bg="#1e1e1e", padx=16, pady=12)
        wrap.pack(fill=tk.BOTH, expand=True)

        # --- БЛОК 1: АВТОРИЗАЦИЯ НА GITHUB ---
        auth_box = tk.LabelFrame(
            wrap,
            text=" 1. Вход в аккаунт GitHub ",
            bg="#252526",
            fg="#4ec9b0",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=10,
            bd=1,
            relief=tk.GROOVE,
        )
        auth_box.pack(fill=tk.X, pady=(0, 12))

        auth_status_var = tk.StringVar(value="⏳ Проверяю статус подключения к GitHub...")
        auth_status_lbl = tk.Label(auth_box, textvariable=auth_status_var, bg="#252526", fg="#dcdcaa", font=("Segoe UI", 9, "bold"), anchor="w")
        auth_status_lbl.pack(fill=tk.X, pady=(0, 8))

        mode_var = tk.StringVar(value=self.github_auth_mode or "browser")
        mode_row = tk.Frame(auth_box, bg="#252526")
        mode_row.pack(fill=tk.X, pady=(0, 8))
        rb_st = {"bg": "#252526", "fg": "#e0e0e0", "selectcolor": "#0e639c", "activebackground": "#252526", "activeforeground": "#ffffff", "font": ("Segoe UI", 9), "cursor": "hand2"}
        tk.Radiobutton(mode_row, text="🌐 Вход через браузер (Email / Google / GitHub — GCM)", variable=mode_var, value="browser", **rb_st).pack(anchor="w")
        tk.Radiobutton(mode_row, text="🔑 Вход по ключу доступа (Personal Access Token)", variable=mode_var, value="token", **rb_st).pack(anchor="w", pady=(2, 0))

        bs_d = {"relief": tk.FLAT, "font": ("Segoe UI", 9, "bold"), "padx": 10, "pady": 5, "cursor": "hand2"}
        browser_row = tk.Frame(auth_box, bg="#252526")
        browser_row.pack(fill=tk.X, pady=(4, 8))

        token_var = tk.StringVar(value=self.github_token)
        uname_var = tk.StringVar(value=repo_info["user_name"] or self.github_user)
        uemail_var = tk.StringVar(value=repo_info["user_email"] or self.github_email)

        def refresh_auth_status():
            auth_status_var.set("⏳ Проверяю подключение к GitHub...")
            auth_status_lbl.config(fg="#dcdcaa")

            def worker():
                if mode_var.get() == "token":
                    tok = token_var.get().strip()
                    if not tok:
                        msg, col = "⚪ Режим ключа: вставьте Personal Access Token ниже.", "#bbbbbb"
                        ok_c, login = False, ""
                    else:
                        ok_c, res = self._verify_github_token(tok)
                        if ok_c and isinstance(res, dict):
                            login = res.get("login", "")
                            em = res.get("email", "")
                            msg = f"🟢 Вход выполнен по ключу: @{login}" + (f" ({em})" if em else "")
                            col = "#7ee787"
                        else:
                            login = ""
                            msg, col = f"🔴 {res}", "#f48771"
                else:
                    accs = self._detect_browser_github_accounts()
                    if accs:
                        ok_c, login = True, accs[0]
                        msg, col = f"🟢 Вход через браузер (Git Credential Manager): @{login}", "#7ee787"
                    else:
                        ok_c, login = False, ""
                        msg, col = "⚪ Вход через браузер ещё не выполнен — нажмите «🌐 Войти через браузер».", "#bbbbbb"

                def done():
                    if not win.winfo_exists():
                        return
                    auth_status_var.set(msg)
                    auth_status_lbl.config(fg=col)
                    if ok_c and login:
                        self.github_user = login
                        if not uname_var.get().strip():
                            uname_var.set(login)
                        self._update_github_button_ui(f"🐙 GitHub (@{login})", True)
                    else:
                        self._update_github_button_ui("🐙 GitHub (Войти)", False)

                self.after(0, done)

            threading.Thread(target=worker, daemon=True).start()

        def login_via_browser():
            mode_var.set("browser")
            self.github_auth_mode = "browser"
            self._save_config()
            auth_status_var.set("🌐 Открываю окно входа GitHub (войдите через Email / Google / GitHub)...")
            auth_status_lbl.config(fg="#9cdcfe")

            def worker():
                rc_v, _ = self._run_git(["credential-manager", "--version"], timeout=10)
                if rc_v == 0:
                    self._run_git(["config", "--global", "credential.helper", "manager"], timeout=10)
                    rc_l, out_l = self._run_git(["credential-manager", "github", "login"], interactive=True, timeout=180)
                    accs = self._detect_browser_github_accounts()
                    if accs:
                        self.github_user = accs[0]
                        self.github_auth_mode = "browser"
                        self.after(0, self._save_config)
                        self.after(0, lambda: (
                            win.winfo_exists() and auth_status_var.set(f"🟢 Успешный вход через браузер: @{accs[0]}"),
                            win.winfo_exists() and auth_status_lbl.config(fg="#7ee787"),
                            win.winfo_exists() and (not uname_var.get().strip()) and uname_var.set(accs[0]),
                            self._update_github_button_ui(f"🐙 GitHub (@{accs[0]})", True),
                            self.log_write(f"🟢 [GitHub] Успешный вход через браузер: @{accs[0]}\n", "log_ok"),
                        ))
                        return
                    self.after(0, lambda o=out_l, r=rc_l: (
                        win.winfo_exists() and auth_status_var.set(
                            f"⚠️ Вход не завершён (код {r}). Попробуйте снова или используйте ключ доступа."
                        ),
                        win.winfo_exists() and auth_status_lbl.config(fg="#f48771"),
                        self.log_write(f"⚠️ [GitHub] Browser login ({r}): {o.strip()}\n", "log_reason"),
                    ))
                    return

                # Запасной вариант: GitHub CLI (gh), если установлен
                try:
                    proc = subprocess.run(["gh", "auth", "login", "--web", "-h", "github.com"], timeout=180)
                    if proc.returncode == 0:
                        subprocess.run(["gh", "auth", "setup-git"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=15)
                        self.after(0, refresh_auth_status)
                        return
                except FileNotFoundError:
                    pass
                except Exception:
                    pass

                # Если ни GCM, ни gh не найдены — открываем страницу создания токена в браузере
                webbrowser.open("https://github.com/settings/tokens/new?scopes=repo&description=AI+Studio+Bridge")
                self.after(0, lambda: (
                    win.winfo_exists() and mode_var.set("token"),
                    win.winfo_exists() and auth_status_var.set("ℹ️ Git Credential Manager не найден — открыл браузер для создания токена (вставьте его ниже)."),
                    win.winfo_exists() and auth_status_lbl.config(fg="#dcdcaa"),
                ))

            threading.Thread(target=worker, daemon=True).start()

        def verify_and_save_token():
            tok = token_var.get().strip()
            if not tok:
                messagebox.showwarning("Нет ключа", "Вставьте Personal Access Token (ghp_... или github_pat_...).", parent=win)
                return
            mode_var.set("token")
            auth_status_var.set("⏳ Проверяю токен через GitHub API...")
            auth_status_lbl.config(fg="#9cdcfe")

            def worker():
                ok, res = self._verify_github_token(tok)

                def done():
                    if ok and isinstance(res, dict):
                        self.github_auth_mode = "token"
                        self.github_token = tok
                        self.github_user = res.get("login", "")
                        if res.get("email"):
                            self.github_email = res["email"]
                        self._save_config()
                        if win.winfo_exists():
                            if not uname_var.get().strip():
                                uname_var.set(res.get("name") or res.get("login", ""))
                            if not uemail_var.get().strip() and res.get("email"):
                                uemail_var.set(res["email"])
                            auth_status_var.set(f"🟢 Вход выполнен по ключу: @{self.github_user} ({self.github_email})")
                            auth_status_lbl.config(fg="#7ee787")
                        self._update_github_button_ui(f"🐙 GitHub (@{self.github_user})", True)
                        self.log_write(f"🟢 [GitHub] Токен подтверждён: @{self.github_user}\n", "log_ok")
                    else:
                        if win.winfo_exists():
                            auth_status_var.set(f"🔴 {res}")
                            auth_status_lbl.config(fg="#f48771")

                self.after(0, done)

            threading.Thread(target=worker, daemon=True).start()

        def logout_github():
            old_user = self.github_user
            self.github_token = ""
            self.github_user = ""
            token_var.set("")
            self._save_config()
            if old_user:
                threading.Thread(
                    target=lambda: self._run_git(["credential-manager", "github", "logout", old_user], timeout=15),
                    daemon=True,
                ).start()
            auth_status_var.set("⚪ Вы вышли из аккаунта GitHub.")
            auth_status_lbl.config(fg="#bbbbbb")
            self._update_github_button_ui("🐙 GitHub (Войти)", False)

        tk.Button(browser_row, text="🌐 Войти через браузер (Email / Google)", bg="#0e639c", fg="white", activebackground="#1177bb", command=login_via_browser, **bs_d).pack(side=tk.LEFT, padx=(0, 6))
        tk.Button(browser_row, text="🔄 Проверить", bg="#3a3d41", fg="white", activebackground="#4b4e52", command=refresh_auth_status, **bs_d).pack(side=tk.LEFT, padx=4)
        tk.Button(browser_row, text="🚪 Выйти", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=logout_github, **bs_d).pack(side=tk.RIGHT)

        tok_lbl_row = tk.Frame(auth_box, bg="#252526")
        tok_lbl_row.pack(fill=tk.X, pady=(4, 2))
        tk.Label(tok_lbl_row, text="Ключ доступа GitHub (Personal Access Token — scope: repo):", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).pack(side=tk.LEFT)

        tok_row = tk.Frame(auth_box, bg="#252526")
        tok_row.pack(fill=tk.X, pady=(0, 6))
        tok_entry = tk.Entry(tok_row, textvariable=token_var, show="*", bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9))
        tok_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 4))

        show_tok = [False]

        def toggle_tok_vis():
            show_tok[0] = not show_tok[0]
            tok_entry.config(show="" if show_tok[0] else "*")

        tk.Button(tok_row, text="👁", bg="#3a3d41", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), padx=7, pady=3, command=toggle_tok_vis, cursor="hand2").pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(tok_row, text="✅ Войти по ключу", bg="#1f6f54", fg="white", activebackground="#29916e", command=verify_and_save_token, **bs_d).pack(side=tk.LEFT, padx=(0, 4))
        tk.Button(
            tok_row,
            text="🔗 Получить ключ",
            bg="#2b5b84",
            fg="white",
            activebackground="#3773a6",
            command=lambda: webbrowser.open("https://github.com/settings/tokens/new?scopes=repo&description=AI+Studio+Bridge"),
            **bs_d,
        ).pack(side=tk.LEFT)

        # --- БЛОК 2: НАСТРОЙКИ РЕПОЗИТОРИЯ ПРОЕКТА ---
        repo_box = tk.LabelFrame(
            wrap,
            text=f" 2. Репозиторий проекта ({proj_name}) ",
            bg="#252526",
            fg="#4ec9b0",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=10,
            bd=1,
            relief=tk.GROOVE,
        )
        repo_box.pack(fill=tk.X, pady=(0, 12))

        repo_state_txt = (
            f"🟢 Git-репозиторий активен (ветка: {repo_info['branch']}, изменено файлов: {len(repo_info['dirty_files'])})"
            if repo_info["is_repo"]
            else "⚠️ В папке проекта ещё нет .git — при сохранении будет выполнен git init"
        )
        repo_state_lbl = tk.Label(repo_box, text=repo_state_txt, bg="#252526", fg="#7ee787" if repo_info["is_repo"] else "#dcdcaa", font=("Segoe UI", 8, "bold"), anchor="w")
        repo_state_lbl.pack(fill=tk.X, pady=(0, 8))

        tk.Label(repo_box, text="GitHub URL репозитория (origin), например https://github.com/user/repo.git:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8), anchor="w").pack(fill=tk.X)
        remote_var = tk.StringVar(value=repo_info["remote_url"])
        rem_row = tk.Frame(repo_box, bg="#252526")
        rem_row.pack(fill=tk.X, pady=(2, 8))
        tk.Entry(rem_row, textvariable=remote_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 6))

        def create_new_repo():
            tok = token_var.get().strip() or self.github_token.strip()
            if not tok:
                webbrowser.open("https://github.com/new")
                messagebox.showinfo(
                    "Создание репозитория",
                    "Открыта страница github.com/new.\nСоздайте репозиторий, скопируйте его HTTPS URL (https://github.com/.../....git) и вставьте в поле URL.",
                    parent=win,
                )
                return
            r_name = re.sub(r'[^A-Za-z0-9_.-]', '-', proj_name).strip('-') or "ai-bridge-project"
            is_priv = messagebox.askyesno("Приватность репозитория", f"Создать ПРИВАТНЫЙ репозиторий «{r_name}» на GitHub?\n(Нет = публичный)", parent=win)

            def worker():
                ok, res = self._create_github_repo_api(tok, r_name, private=is_priv)
                self.after(0, lambda: (
                    win.winfo_exists() and ok and remote_var.set(res),
                    win.winfo_exists() and (
                        messagebox.showinfo("Репозиторий создан", f"Создан репозиторий:\n{res}\n\nНажмите «💾 Сохранить и привязать Git».", parent=win)
                        if ok else messagebox.showerror("Ошибка создания", f"Не удалось создать репозиторий:\n{res}", parent=win)
                    ),
                ))

            threading.Thread(target=worker, daemon=True).start()

        tk.Button(rem_row, text="✨ Создать репо", bg="#68217a", fg="white", activebackground="#823099", command=create_new_repo, **bs_d).pack(side=tk.RIGHT)

        grid_f = tk.Frame(repo_box, bg="#252526")
        grid_f.pack(fill=tk.X, pady=(0, 6))
        grid_f.columnconfigure(1, weight=1)
        grid_f.columnconfigure(3, weight=1)

        branch_var = tk.StringVar(value=repo_info["branch"] or "main")
        tk.Label(grid_f, text="Ветка:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).grid(row=0, column=0, sticky="w", padx=(0, 6), pady=3)
        tk.Entry(grid_f, textvariable=branch_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9), width=16).grid(row=0, column=1, sticky="ew", ipady=3, padx=(0, 12), pady=3)

        tk.Label(grid_f, text="Git user.name:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).grid(row=1, column=0, sticky="w", padx=(0, 6), pady=3)
        tk.Entry(grid_f, textvariable=uname_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).grid(row=1, column=1, sticky="ew", ipady=3, padx=(0, 12), pady=3)

        tk.Label(grid_f, text="Git user.email:", bg="#252526", fg="#cccccc", font=("Segoe UI", 8)).grid(row=1, column=2, sticky="w", padx=(0, 6), pady=3)
        tk.Entry(grid_f, textvariable=uemail_var, bg="#333337", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 9)).grid(row=1, column=3, sticky="ew", ipady=3, pady=3)

        tk.Checkbutton(
            repo_box,
            text="📝 Всегда просить у ИИ название и описание коммита (COMMIT_TITLE/DESC) для очереди пушей",
            variable=self.auto_git_push_var,
            bg="#252526",
            fg="#7ee787",
            selectcolor="#1e1e1e",
            activebackground="#252526",
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
        ).pack(anchor="w", pady=(6, 0))

        tk.Label(
            repo_box,
            text="ℹ️ Отправка на GitHub выполняется строго вручную по нажатию «🚀 Закоммитить и запушить».",
            bg="#252526",
            fg="#8b949e",
            font=("Segoe UI", 8),
            anchor="w",
        ).pack(fill=tk.X, pady=(2, 2))

        tk.Checkbutton(
            repo_box,
            text="⬇️ Автоматически делать Pull при новых коммитах на GitHub и открывать помощник конфликтов (как в Fork)",
            variable=self.auto_git_pull_var,
            bg="#252526",
            fg="#9cdcfe",
            selectcolor="#1e1e1e",
            activebackground="#252526",
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
        ).pack(anchor="w", pady=(3, 0))

        tk.Checkbutton(
            repo_box,
            text="🏷️ Автоматически генерировать и заливать тег версии (v1.0.x) на GitHub при каждом Push",
            variable=self.auto_git_tags_var,
            bg="#252526",
            fg="#f2cc60",
            selectcolor="#1e1e1e",
            activebackground="#252526",
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
        ).pack(anchor="w", pady=(3, 0))

        # --- КНОПКИ ВНИЗУ ---
        foot = tk.Frame(wrap, bg="#1e1e1e")
        foot.pack(fill=tk.X, pady=(4, 0))

        def save_all_git_settings(close_after: bool = False):
            self.github_auth_mode = mode_var.get()
            self.github_token = token_var.get().strip()
            if uname_var.get().strip():
                self.github_user = uname_var.get().strip()
            if uemail_var.get().strip():
                self.github_email = uemail_var.get().strip()
            self._save_config()

            cwd = self.active_project
            if cwd and os.path.isdir(cwd):
                info_now = self._get_git_repo_info(cwd)
                br = branch_var.get().strip() or "main"
                if not info_now["is_repo"]:
                    rc_i, out_i = self._run_git(["init"], cwd=cwd, timeout=15)
                    if rc_i != 0:
                        messagebox.showerror("Ошибка git init", out_i, parent=win)
                        return
                    self._run_git(["checkout", "-B", br], cwd=cwd, timeout=10)
                    self.log_write(f"🟢 [Git] Инициализирован новый репозиторий в {cwd} (ветка {br})\n", "log_ok")

                rem_url = remote_var.get().strip()
                if rem_url:
                    rc_g, _ = self._run_git(["remote", "get-url", "origin"], cwd=cwd, timeout=8)
                    if rc_g == 0:
                        self._run_git(["remote", "set-url", "origin", rem_url], cwd=cwd, timeout=8)
                    else:
                        self._run_git(["remote", "add", "origin", rem_url], cwd=cwd, timeout=8)

                if uname_var.get().strip():
                    self._run_git(["config", "user.name", uname_var.get().strip()], cwd=cwd, timeout=8)
                if uemail_var.get().strip():
                    self._run_git(["config", "user.email", uemail_var.get().strip()], cwd=cwd, timeout=8)

                repo_state_lbl.config(text=f"🟢 Настройки Git сохранены (ветка: {br})", fg="#7ee787")
                self.status_var.set("🐙 Настройки GitHub / Git сохранены!")

            self._refresh_github_status_async()
            if close_after and win.winfo_exists():
                win.destroy()

        def pull_now():
            save_all_git_settings(close_after=True)
            self._git_sync_pull_async(is_auto=False, silent_auth=False)

        tk.Button(foot, text="💾 Сохранить и привязать Git", bg="#0e639c", fg="white", activebackground="#1177bb", command=lambda: save_all_git_settings(False), **bs_d).pack(side=tk.LEFT)
        tk.Button(foot, text="🚀 Commit & Push сейчас", bg="#1f6f54", fg="white", activebackground="#29916e", command=lambda: (save_all_git_settings(True), self.open_manual_commit_dialog()), **bs_d).pack(side=tk.LEFT, padx=6)
        tk.Button(foot, text="⬇️ Pull сейчас", bg="#2b5b84", fg="#ffffff", activebackground="#3773a6", command=pull_now, **bs_d).pack(side=tk.LEFT, padx=4)
        tk.Button(foot, text="Закрыть", bg="#333337", fg="#cccccc", activebackground="#44444a", command=win.destroy, **bs_d).pack(side=tk.RIGHT)

        refresh_auth_status()

    # ================= ОТДЕЛЬНЫЙ ФАЙЛ ИСТОРИИ ИЗМЕНЕНИЙ (AI_CHANGES_LOG.md) =================
    def _append_to_changes_file(self, applied: int, failed: int, commit_title: str = "", commit_desc: str = ""):
        if not self.active_project or not self.file_diffs:
            return
        log_path = os.path.join(self.active_project, CHANGES_LOG_FILE)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = [f"## ⚡ Изменения от {now}"]
        if commit_title:
            entry.append(f"**Коммит:** {commit_title}")
        if commit_desc:
            entry.append(f"> {commit_desc}")
        entry.append(f"**Файлы ({len(self.modified_files)}):** {', '.join(sorted(self.modified_files))} | **Применено:** {applied} | **Ошибок:** {failed}\n")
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

    # ================= ПРОСМОТР ВЕТОК, ГРАФА КОММИТОВ И DIFF (КАК В FORK) =================
    def show_code_view(self):
        if self.active_view_mode == "code":
            return
        self.active_view_mode = "code"
        self.git_fork_frame.pack_forget()
        self.main_paned.pack(fill=tk.BOTH, expand=True)
        self.mode_code_btn.config(bg="#0e639c", fg="#ffffff")
        self.mode_git_btn.config(bg="#22252c", fg="#b0b8c4")
        self.ribbon_git_view_btn.config(bg="#4f3d8a", text="🌿 Ветки и Граф")
        self._reflow_ribbon(force=True)
        self.after(40, self._restore_sashes)

    def show_git_fork_view(self):
        if self.active_view_mode != "git":
            self.active_view_mode = "git"
            self.main_paned.pack_forget()
            self.git_fork_frame.pack(fill=tk.BOTH, expand=True)
            self.mode_code_btn.config(bg="#22252c", fg="#b0b8c4")
            self.mode_git_btn.config(bg="#4f3d8a", fg="#ffffff")
            self.ribbon_git_view_btn.config(bg="#684cb8", text="💻 Вернуться к коду")
            self._reflow_ribbon(force=True)
        self.refresh_git_fork_view()

    def toggle_git_fork_view(self):
        if self.active_view_mode == "git":
            self.show_code_view()
        else:
            self.show_git_fork_view()

    def _build_git_fork_view(self):
        self.git_fork_frame = tk.Frame(self.workspace_container, bg="#191a1e")

        # Верхняя панель Git-режима (как шапка Fork)
        top_g = tk.Frame(self.git_fork_frame, bg="#22242a", padx=10, pady=6)
        top_g.pack(side=tk.TOP, fill=tk.X)
        tk.Frame(self.git_fork_frame, bg="#32353f", height=1).pack(side=tk.TOP, fill=tk.X)

        self.git_view_title_var = tk.StringVar(value="🌿 Git Репозиторий")
        tk.Label(top_g, textvariable=self.git_view_title_var, bg="#22242a", fg="#ffffff", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(0, 12))

        self.git_filter_badge = tk.Label(top_g, text="Все ветки", bg="#2f333d", fg="#9cdcfe", font=("Consolas", 8, "bold"), padx=8, pady=3)
        self.git_filter_badge.pack(side=tk.LEFT, padx=(0, 10))

        gbs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 9, "pady": 4, "cursor": "hand2"}
        tk.Button(top_g, text="🔄 Fetch & Обновить", bg="#2b5b84", fg="white", activebackground="#3773a6", command=lambda: self.refresh_git_fork_view(do_fetch=True), **gbs).pack(side=tk.LEFT, padx=3)
        tk.Button(top_g, text="➕ Новая ветка", bg="#238636", fg="white", activebackground="#2ea043", command=lambda: self._git_create_branch_dialog(), **gbs).pack(side=tk.LEFT, padx=3)
        tk.Button(top_g, text="🔀 Merge ветку", bg="#68217a", fg="white", activebackground="#823099", command=self._git_merge_selected_sidebar_branch, **gbs).pack(side=tk.LEFT, padx=3)
        tk.Button(top_g, text="💻 К коду", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self.show_code_view, **gbs).pack(side=tk.RIGHT, padx=(6, 0))

        # Поиск по коммитам справа в шапке
        s_wrap = tk.Frame(top_g, bg="#22242a")
        s_wrap.pack(side=tk.RIGHT, padx=6)
        tk.Label(s_wrap, text="🔍", bg="#22242a", fg="#8b949e", font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(0, 3))
        tk.Entry(
            s_wrap, textvariable=self._git_search_var, bg="#2f323b", fg="#ffffff",
            insertbackground="white", relief=tk.FLAT, font=("Segoe UI", 9), width=24
        ).pack(side=tk.LEFT, ipady=3)
        tk.Button(
            s_wrap, text="✕", bg="#3a3e49", fg="#cccccc", relief=tk.FLAT,
            font=("Segoe UI", 8), padx=6, pady=2, command=lambda: self._git_search_var.set(""), cursor="hand2"
        ).pack(side=tk.LEFT, padx=(2, 0))
        self._git_search_var.trace_add("write", lambda *_: self._schedule_git_graph_filter())

        # 3-колоночный PanedWindow как в Fork: [Branches/Remotes] | [Commit Graph] | [Commit Details + Files + Diff]
        git_paned = tk.PanedWindow(self.git_fork_frame, orient=tk.HORIZONTAL, bg="#191a1e", sashwidth=5, bd=0)
        git_paned.pack(fill=tk.BOTH, expand=True)

        # --- КОЛОНКА 1 (СЛЕВА): СВЕРХУ НАВИГАЦИЯ GIT, СНИЗУ АККУМУЛЯТОР ПУШЕЙ ---
        left_git_frame = tk.Frame(git_paned, bg="#1d1e22")
        git_paned.add(left_git_frame, minsize=210, width=280, stretch="never")

        self.git_left_paned = tk.PanedWindow(left_git_frame, orient=tk.VERTICAL, bg="#1e1e1e", sashwidth=5, bd=0)
        self.git_left_paned.pack(fill=tk.BOTH, expand=True)

        # Верх левой колонки Git: Навигация (Local Changes, Branches, Remotes, Tags)
        sb_frame = tk.Frame(self.git_left_paned, bg="#1d1e22")
        self.git_left_paned.add(sb_frame, minsize=150, height=380, stretch="always")

        sb_scroll = ttk.Scrollbar(sb_frame)
        sb_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.git_sidebar_tree = ttk.Treeview(sb_frame, yscrollcommand=sb_scroll.set, show="tree")
        self.git_sidebar_tree.pack(fill=tk.BOTH, expand=True)
        sb_scroll.config(command=self.git_sidebar_tree.yview)

        self.git_sidebar_tree.tag_configure("sec_hdr", foreground="#8b949e", font=("Segoe UI", 9, "bold"))
        self.git_sidebar_tree.tag_configure("nav_item", foreground="#e6edf3", font=("Segoe UI", 9, "bold"))
        self.git_sidebar_tree.tag_configure("dirty_nav", foreground="#ffb86c", font=("Segoe UI", 9, "bold"))
        self.git_sidebar_tree.tag_configure("branch_head", foreground="#7ee787", font=("Consolas", 9, "bold"))
        self.git_sidebar_tree.tag_configure("branch_local", foreground="#dcdcdc", font=("Consolas", 9))
        self.git_sidebar_tree.tag_configure("branch_remote", foreground="#9cdcfe", font=("Consolas", 9))
        self.git_sidebar_tree.tag_configure("tag_item", foreground="#e5c07b", font=("Consolas", 9))

        self.git_sidebar_tree.bind("<<TreeviewSelect>>", self._on_git_sidebar_select)
        self.git_sidebar_tree.bind("<Double-1>", self._on_git_sidebar_double_click)
        self.git_sidebar_tree.bind("<Button-3>", self._on_git_sidebar_right_click)

        # Низ левой колонки Git: Аккумулятор пушей (копим коммиты и отправляем одной пачкой)
        push_pane = tk.Frame(self.git_left_paned, bg="#191c1f")
        self.git_left_paned.add(push_pane, minsize=150, height=280, stretch="never")

        pq_hdr = tk.Frame(push_pane, bg="#1f2a26")
        pq_hdr.pack(side=tk.TOP, fill=tk.X)
        self.push_queue_title_lbl = tk.Label(
            pq_hdr, text="📦 ПУШИ В ОЧЕРЕДИ (0)", bg="#1f2a26", fg="#7ee787",
            font=("Segoe UI", 8, "bold"), anchor="w", padx=8, pady=5
        )
        self.push_queue_title_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)

        pq_bar = tk.Frame(push_pane, bg="#1c2024", padx=4, pady=4)
        pq_bar.pack(side=tk.TOP, fill=tk.X)
        pq_bs = {"relief": tk.FLAT, "font": ("Segoe UI", 8, "bold"), "padx": 6, "pady": 3, "cursor": "hand2"}
        self.push_batch_btn = tk.Button(
            pq_bar, text="🚀 Закоммитить и запушить", bg="#1f6f54", fg="white",
            activebackground="#29916e", command=self.commit_and_push_accumulated, **pq_bs
        )
        self.push_batch_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 3))
        tk.Button(pq_bar, text="➕", bg="#30343e", fg="#e6edf3", activebackground="#3e4350", command=self._add_pending_push_dialog, **pq_bs).pack(side=tk.LEFT, padx=(0, 3))
        tk.Button(pq_bar, text="🗑", bg="#30343e", fg="#ffaaaa", activebackground="#4b2929", command=self._clear_pending_pushes_dialog, **pq_bs).pack(side=tk.LEFT)

        pq_scroll = ttk.Scrollbar(push_pane)
        pq_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.push_queue_tree = ttk.Treeview(push_pane, yscrollcommand=pq_scroll.set, show="tree")
        self.push_queue_tree.pack(fill=tk.BOTH, expand=True)
        pq_scroll.config(command=self.push_queue_tree.yview)

        self.push_queue_tree.tag_configure("pq_item", foreground="#e6edf3", font=("Segoe UI", 8, "bold"))
        self.push_queue_tree.tag_configure("pq_desc", foreground="#9aa5b1", font=("Segoe UI", 8))

        self.push_queue_tree.bind("<<TreeviewSelect>>", self._on_pending_push_select)
        self.push_queue_tree.bind("<Double-1>", self._on_pending_push_double_click)
        self.push_queue_tree.bind("<Button-3>", self._on_pending_push_right_click)

        self.push_queue_menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        self.push_queue_menu.add_command(label="🚀 Закоммитить и запушить всё пачкой", command=self.commit_and_push_accumulated)
        self.push_queue_menu.add_command(label="👁 Показать итоговый коммит", command=self._show_pending_pushes_preview_in_editor)
        self.push_queue_menu.add_separator()
        self.push_queue_menu.add_command(label="✏️ Редактировать запись", command=self._on_pending_push_double_click)
        self.push_queue_menu.add_command(label="🗑 Удалить выбранную запись", command=self._delete_selected_pending_push)
        self.push_queue_menu.add_command(label="🧹 Очистить всю очередь", command=self._clear_pending_pushes_dialog)

        # --- КОЛОНКА 2 (ЦЕНТР): ЦВЕТНОЙ ГРАФ КОММИТОВ НА CANVAS (КАК В FORK) ---
        graph_frame = tk.Frame(git_paned, bg="#1b1c20")
        git_paned.add(graph_frame, minsize=360, width=540, stretch="always")

        g_sy = ttk.Scrollbar(graph_frame, orient=tk.VERTICAL)
        g_sy.pack(side=tk.RIGHT, fill=tk.Y)
        g_sx = ttk.Scrollbar(graph_frame, orient=tk.HORIZONTAL)
        g_sx.pack(side=tk.BOTTOM, fill=tk.X)

        self.git_graph_canvas = tk.Canvas(
            graph_frame, bg="#1b1c20", highlightthickness=0, bd=0,
            yscrollcommand=g_sy.set, xscrollcommand=g_sx.set
        )
        self.git_graph_canvas.pack(fill=tk.BOTH, expand=True)
        g_sy.config(command=self.git_graph_canvas.yview)
        g_sx.config(command=self.git_graph_canvas.xview)

        self.git_graph_canvas.bind("<Button-1>", self._on_git_graph_click)
        self.git_graph_canvas.bind("<Button-3>", self._on_git_graph_right_click)
        self.git_graph_canvas.bind("<MouseWheel>", lambda e: self.git_graph_canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.git_graph_canvas.bind("<Configure>", self._on_git_graph_resize)

        # --- КОЛОНКА 3 (СПРАВА): ДЕТАЛИ КОММИТА + СПИСОК ФАЙЛОВ + ЦВЕТНОЙ DIFF ---
        right_paned = tk.PanedWindow(git_paned, orient=tk.VERTICAL, bg="#191a1e", sashwidth=5, bd=0)
        git_paned.add(right_paned, minsize=340, width=560, stretch="always")

        # Верх справа: Метаданные коммита (или панель Local Changes)
        meta_wrap = tk.Frame(right_paned, bg="#22242a")
        right_paned.add(meta_wrap, minsize=145, height=185, stretch="never")

        self.git_commit_meta_frame = tk.Frame(meta_wrap, bg="#22242a", padx=12, pady=8)
        self.git_commit_meta_frame.pack(fill=tk.BOTH, expand=True)

        m_top = tk.Frame(self.git_commit_meta_frame, bg="#22242a")
        m_top.pack(fill=tk.X, pady=(0, 6))
        self.git_avatar_lbl = tk.Label(m_top, text="?", bg="#68217a", fg="white", font=("Segoe UI", 10, "bold"), width=3, pady=4)
        self.git_avatar_lbl.pack(side=tk.LEFT, padx=(0, 8))

        m_auth = tk.Frame(m_top, bg="#22242a")
        m_auth.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.git_meta_author_var = tk.StringVar(value="Выберите коммит в графе")
        self.git_meta_date_var = tk.StringVar(value="")
        tk.Label(m_auth, textvariable=self.git_meta_author_var, bg="#22242a", fg="#ffffff", font=("Segoe UI", 9, "bold"), anchor="w").pack(fill=tk.X)
        tk.Label(m_auth, textvariable=self.git_meta_date_var, bg="#22242a", fg="#8b949e", font=("Segoe UI", 8), anchor="w").pack(fill=tk.X)

        tk.Button(
            m_top, text="📋 Diff для ИИ", bg="#30343e", fg="#e6edf3", activebackground="#3e4350",
            relief=tk.FLAT, font=("Segoe UI", 8, "bold"), padx=8, pady=3,
            command=self._copy_selected_commit_diff_for_ai, cursor="hand2"
        ).pack(side=tk.RIGHT)

        self.git_meta_info_var = tk.StringVar(value="")
        tk.Label(self.git_commit_meta_frame, textvariable=self.git_meta_info_var, bg="#22242a", fg="#9cdcfe", font=("Consolas", 8), anchor="w").pack(fill=tk.X, pady=(0, 4))

        self.git_parents_row = tk.Frame(self.git_commit_meta_frame, bg="#22242a")
        self.git_parents_row.pack(fill=tk.X, pady=(0, 4))

        self.git_meta_msg_box = tk.Text(
            self.git_commit_meta_frame, height=3, bg="#1b1c20", fg="#e6edf3",
            font=("Segoe UI", 9), relief=tk.FLAT, padx=8, pady=5, wrap=tk.WORD
        )
        self.git_meta_msg_box.pack(fill=tk.BOTH, expand=True)

        # Панель действий для Local Changes (показывается вместо метаданных коммита)
        self.git_local_bar_frame = tk.Frame(meta_wrap, bg="#22242a", padx=12, pady=10)
        self.git_local_title_var = tk.StringVar(value="📝 Локальные изменения")
        tk.Label(self.git_local_bar_frame, textvariable=self.git_local_title_var, bg="#22242a", fg="#ffb86c", font=("Segoe UI", 10, "bold"), anchor="w").pack(fill=tk.X, pady=(0, 8))
        lb_row = tk.Frame(self.git_local_bar_frame, bg="#22242a")
        lb_row.pack(fill=tk.X)
        tk.Button(lb_row, text="🚀 Commit & Push", bg="#1f6f54", fg="white", activebackground="#29916e", command=self.open_manual_commit_dialog, **gbs).pack(side=tk.LEFT, padx=(0, 6))
        tk.Button(lb_row, text="⚠️ Решить конфликты", bg="#b02c2c", fg="white", activebackground="#d43838", command=lambda: self.open_conflict_resolver_dialog(push_after=False), **gbs).pack(side=tk.LEFT, padx=(0, 6))
        tk.Button(lb_row, text="↩️ Откатить выбранный файл", bg="#6e3630", fg="#ffcccc", activebackground="#8a443c", command=self._discard_selected_local_file, **gbs).pack(side=tk.LEFT)

        # Середина справа: Список изменённых файлов
        files_wrap = tk.Frame(right_paned, bg="#1e1f24")
        right_paned.add(files_wrap, minsize=120, height=195, stretch="always")

        self.git_files_hdr_var = tk.StringVar(value="📂 Изменённые файлы")
        tk.Label(files_wrap, textvariable=self.git_files_hdr_var, bg="#282a31", fg="#dcdcdc", font=("Segoe UI", 8, "bold"), anchor="w", padx=10, pady=4).pack(fill=tk.X)

        gf_sy = ttk.Scrollbar(files_wrap)
        gf_sy.pack(side=tk.RIGHT, fill=tk.Y)
        self.git_files_tree = ttk.Treeview(files_wrap, yscrollcommand=gf_sy.set, show="tree")
        self.git_files_tree.pack(fill=tk.BOTH, expand=True)
        gf_sy.config(command=self.git_files_tree.yview)

        self.git_files_tree.tag_configure("st_M", foreground="#e5c07b", font=("Consolas", 9))
        self.git_files_tree.tag_configure("st_A", foreground="#7ee787", font=("Consolas", 9))
        self.git_files_tree.tag_configure("st_D", foreground="#f48771", font=("Consolas", 9))
        self.git_files_tree.tag_configure("st_R", foreground="#9cdcfe", font=("Consolas", 9))
        self.git_files_tree.tag_configure("st_U", foreground="#ff6b6b", font=("Consolas", 9, "bold"))

        self.git_files_tree.bind("<<TreeviewSelect>>", self._on_git_file_select)
        self.git_files_tree.bind("<Double-1>", self._on_git_file_double_click)

        # Низ справа: Цветной Diff выбранного файла
        diff_wrap = tk.Frame(right_paned, bg="#18191c")
        right_paned.add(diff_wrap, minsize=160, height=280, stretch="always")

        self.git_diff_hdr_var = tk.StringVar(value="🔍 Diff файла")
        tk.Label(diff_wrap, textvariable=self.git_diff_hdr_var, bg="#282a31", fg="#9cdcfe", font=("Consolas", 8, "bold"), anchor="w", padx=10, pady=4).pack(fill=tk.X)

        gd_sy = ttk.Scrollbar(diff_wrap)
        gd_sy.pack(side=tk.RIGHT, fill=tk.Y)
        gd_sx = ttk.Scrollbar(diff_wrap, orient=tk.HORIZONTAL)
        gd_sx.pack(side=tk.BOTTOM, fill=tk.X)

        self.git_diff_text = tk.Text(
            diff_wrap, bg="#18191c", fg="#dcdcdc", font=("Consolas", 9),
            relief=tk.FLAT, padx=8, pady=6, yscrollcommand=gd_sy.set, xscrollcommand=gd_sx.set, wrap=tk.NONE
        )
        self.git_diff_text.pack(fill=tk.BOTH, expand=True)
        gd_sy.config(command=self.git_diff_text.yview)
        gd_sx.config(command=self.git_diff_text.xview)

        self.git_diff_text.tag_configure("d_add", background="#1e3a29", foreground="#7ee787")
        self.git_diff_text.tag_configure("d_del", background="#442326", foreground="#ffa198")
        self.git_diff_text.tag_configure("d_hunk", background="#1d2d44", foreground="#79c0ff", font=("Consolas", 9, "bold"))
        self.git_diff_text.tag_configure("d_meta", foreground="#8b949e")

    def _author_avatar_info(self, author: str) -> tuple[str, str]:
        palette = ["#8e44ad", "#2980b9", "#16a085", "#d35400", "#c0392b", "#27ae60", "#2c6fbb", "#a86e20"]
        clean = (author or "?").strip()
        parts = [p for p in re.split(r'[\s._-]+', clean) if p]
        if len(parts) >= 2:
            init = (parts[0][0] + parts[1][0]).upper()
        else:
            init = clean[:2].upper() if clean else "?"
        h = sum(ord(ch) for ch in clean) % len(palette)
        return init, palette[h]

    def _compute_git_graph_lanes(self, commits: list[dict]):
        colors = ["#f0a030", "#56b6c2", "#c678dd", "#98c379", "#e06c75", "#61afef", "#d19a66", "#e5c07b"]
        lanes: list[str | None] = []
        lane_colors: dict[int, str] = {}
        next_color = [0]

        def get_col_color(col_idx: int) -> str:
            if col_idx not in lane_colors:
                lane_colors[col_idx] = colors[next_color[0] % len(colors)]
                next_color[0] += 1
            return lane_colors[col_idx]

        for c in commits:
            sha = c["sha"]
            parents = c["parents"]
            matching = [i for i, h in enumerate(lanes) if h == sha]
            merge_in: list[tuple[int, str]] = []

            if matching:
                col = matching[0]
                has_in = True
                for extra_i in matching[1:]:
                    merge_in.append((extra_i, get_col_color(extra_i)))
                    lanes[extra_i] = None
            else:
                has_in = False
                if None in lanes:
                    col = lanes.index(None)
                else:
                    col = len(lanes)
                    lanes.append(None)
                lane_colors[col] = colors[next_color[0] % len(colors)]
                next_color[0] += 1

            my_color = get_col_color(col)
            pass_cols = [(i, get_col_color(i)) for i, h in enumerate(lanes) if h is not None and i != col]
            edges_down: list[tuple[int, int, str]] = []

            if not parents:
                lanes[col] = None
            else:
                p0 = parents[0]
                if p0 in lanes and lanes.index(p0) != col:
                    t_col = lanes.index(p0)
                    lanes[col] = None
                    edges_down.append((col, t_col, my_color))
                else:
                    lanes[col] = p0
                    edges_down.append((col, col, my_color))

                for p_ext in parents[1:]:
                    if p_ext in lanes:
                        t_col = lanes.index(p_ext)
                        edges_down.append((col, t_col, get_col_color(t_col)))
                    else:
                        if None in lanes:
                            n_col = lanes.index(None)
                            lanes[n_col] = p_ext
                        else:
                            n_col = len(lanes)
                            lanes.append(p_ext)
                        lane_colors[n_col] = colors[next_color[0] % len(colors)]
                        next_color[0] += 1
                        edges_down.append((col, n_col, lane_colors[n_col]))

            while lanes and lanes[-1] is None:
                lanes.pop()

            c["col"] = col
            c["color"] = my_color
            c["has_in"] = has_in
            c["merge_in"] = merge_in
            c["pass_cols"] = pass_cols
            c["edges_down"] = edges_down
            used_cols = [col] + [i for i, _ in pass_cols] + [i for i, _ in merge_in] + [t for _, t, _ in edges_down]
            c["max_lane"] = (max(used_cols) + 1) if used_cols else 1

    def refresh_git_fork_view(self, do_fetch: bool = False):
        cwd = self.active_project
        if not cwd or not os.path.isdir(cwd):
            return
        proj_name = os.path.basename(cwd.rstrip("/\\"))
        gen = getattr(self, "_git_refresh_gen", 0) + 1
        self._git_refresh_gen = gen
        self.git_view_title_var.set(f"⏳ Загрузка Git-истории ({proj_name})...")
        branch_filter = self._git_branch_filter

        def load_local_snapshot():
            # Читаем все ветки, remotes и теги одним вызовом без ожидания _git_lock
            rc_refs, out_refs = self._run_git(
                [
                    "--no-optional-locks",
                    "for-each-ref",
                    "--sort=-committerdate",
                    "--format=%(refname)\x1f%(HEAD)\x1f%(refname:short)\x1f%(objectname)\x1f%(upstream:track)\x1f%(creatordate:unix)",
                    "refs/heads",
                    "refs/remotes",
                    "refs/tags",
                ],
                cwd=cwd,
                timeout=10,
            )
            if rc_refs != 0:
                if "not a git repository" in out_refs.lower():
                    return "not_repo", None
                return "error", out_refs.strip() or f"git for-each-ref завершился с кодом {rc_refs}"

            local_branches = []
            remote_branches = []
            tag_rows = []
            cur_branch = ""
            for ln in out_refs.splitlines():
                parts = ln.split("\x1f")
                if len(parts) < 4:
                    continue
                full_ref = parts[0].strip()
                is_head = parts[1].strip() == "*"
                short_n = parts[2].strip()
                sha = parts[3].strip()
                track = parts[4].strip() if len(parts) > 4 else ""
                ts_raw = parts[5].strip() if len(parts) > 5 else "0"
                if full_ref.startswith("refs/heads/"):
                    local_branches.append({
                        "is_head": is_head,
                        "name": short_n,
                        "sha": sha,
                        "track": track,
                    })
                    if is_head:
                        cur_branch = short_n
                elif full_ref.startswith("refs/remotes/"):
                    if not short_n.endswith("/HEAD"):
                        remote_branches.append({"name": short_n, "sha": sha})
                elif full_ref.startswith("refs/tags/"):
                    ts_val = int(ts_raw) if ts_raw.isdigit() else 0
                    tag_rows.append((ts_val, {"name": short_n, "sha": sha}))

            tag_rows.sort(key=lambda x: x[0], reverse=True)
            tags = [row[1] for row in tag_rows[:25]]

            if not cur_branch:
                rc_b, out_b = self._run_git(["--no-optional-locks", "branch", "--show-current"], cwd=cwd, timeout=6)
                cur_branch = out_b.strip() if (rc_b == 0 and out_b.strip()) else "HEAD"

            dirty_items = []
            rc_st, out_st = self._run_git(["--no-optional-locks", "status", "--porcelain"], cwd=cwd, timeout=10)
            if rc_st == 0:
                for ln in out_st.splitlines():
                    if len(ln) >= 4:
                        code = ln[:2]
                        p = ln[3:].strip()
                        if " -> " in p:
                            p = p.split(" -> ", 1)[1].strip()
                        if p.startswith('"') and p.endswith('"'):
                            p = p[1:-1]
                        dirty_items.append((code, p.replace("\\", "/")))

            log_args = ["--no-optional-locks", "log", "--date-order", "--max-count=220"]
            log_args.append(branch_filter if branch_filter else "--all")
            log_args += ["--format=%H\x1f%h\x1f%P\x1f%an\x1f%ae\x1f%ad\x1f%D\x1f%s", "--date=format:%d.%m.%Y %H:%M"]

            commits = []
            rc_lg, out_lg = self._run_git(log_args, cwd=cwd, timeout=12)
            if rc_lg == 0:
                for ln in out_lg.splitlines():
                    parts = ln.split("\x1f")
                    if len(parts) < 8:
                        continue
                    refs_raw = [r.strip() for r in parts[6].split(",") if r.strip()]
                    is_head = any(r.startswith("HEAD ->") or r == "HEAD" for r in refs_raw)
                    commits.append({
                        "sha": parts[0],
                        "short": parts[1],
                        "parents": [p for p in parts[2].split() if p],
                        "author": parts[3],
                        "email": parts[4],
                        "date": parts[5],
                        "refs": refs_raw,
                        "is_head": is_head,
                        "subject": parts[7],
                    })

            return "ok", (cur_branch, local_branches, remote_branches, tags, dirty_items, commits)

        def is_stale() -> bool:
            return gen != getattr(self, "_git_refresh_gen", 0) or cwd != self.active_project

        def worker():
            try:
                status, data = load_local_snapshot()
                if is_stale():
                    return
                if status == "not_repo":
                    self.after(0, lambda: (not is_stale()) and self._render_git_not_a_repo(proj_name))
                    return
                if status == "error":
                    err_msg = str(data or "Ошибка чтения Git")

                    def _show_err(m=err_msg):
                        if is_stale():
                            return
                        self.git_view_title_var.set(f"⚠️ Ошибка Git ({proj_name})")
                        self.log_write(f"❌ [Git-история] {m}\n", "log_err")
                        self.status_var.set(f"⚠️ Ошибка загрузки Git-истории: {m[:80]}")

                    self.after(0, _show_err)
                    return

                def _apply_snapshot(payload=data, is_after_fetch=False):
                    if is_stale():
                        return
                    cur_b, l_br, r_br, tgs, d_it, cms = payload
                    try:
                        self._populate_git_fork_ui(proj_name, cur_b, l_br, r_br, tgs, d_it, cms)
                        if do_fetch and not is_after_fetch:
                            self.git_view_title_var.set(f"📁 {proj_name}   •   🌿 {cur_b}   •   🔄 Fetch...")
                    except Exception as ui_ex:
                        self.git_view_title_var.set(f"⚠️ Ошибка отображения Git ({proj_name})")
                        self.log_write(f"❌ [Git UI] {ui_ex}\n", "log_err")

                self.after(0, _apply_snapshot)

                if do_fetch:
                    def _restore_title(br=data[0], note=""):
                        if is_stale():
                            return
                        self.git_view_title_var.set(f"📁 {proj_name}   •   🌿 {br}")
                        if note:
                            self.log_write(f"⚠️ [Git Fetch] {note}\n", "log_reason")

                    if self._git_lock.acquire(timeout=2.0):
                        try:
                            rc_f, out_f = self._run_git(
                                ["fetch", "--all", "--prune"],
                                cwd=cwd,
                                use_auth=True,
                                silent_auth=True,
                                timeout=25,
                            )
                        finally:
                            self._git_lock.release()
                        if is_stale():
                            return
                        if rc_f == 0:
                            st2, data2 = load_local_snapshot()
                            if st2 == "ok" and not is_stale():
                                self.after(0, lambda p=data2: _apply_snapshot(p, is_after_fetch=True))
                            else:
                                self.after(0, _restore_title)
                        else:
                            self.after(0, lambda o=out_f.strip(): _restore_title(note=o))
                    else:
                        self.after(0, _restore_title)
            except Exception as ex:
                msg = str(ex)

                def _show_exc(m=msg):
                    if is_stale():
                        return
                    self.git_view_title_var.set(f"⚠️ Ошибка Git ({proj_name})")
                    self.log_write(f"❌ [Git-история] {m}\n", "log_err")

                self.after(0, _show_exc)

        threading.Thread(target=worker, daemon=True).start()

    def _render_git_not_a_repo(self, proj_name: str):
        self.git_view_title_var.set(f"⚠️ {proj_name} — нет Git-репозитория")
        self.git_sidebar_tree.delete(*self.git_sidebar_tree.get_children())
        self.git_graph_canvas.delete("all")
        self.git_graph_canvas.create_text(
            260, 110,
            text="В папке этого проекта ещё нет Git-репозитория.\nНажмите «🐙 GitHub» на ленте сверху, чтобы подключить Git и GitHub!",
            fill="#dcdcaa", font=("Segoe UI", 10, "bold"), justify=tk.CENTER,
        )
        self.git_files_tree.delete(*self.git_files_tree.get_children())
        self.git_diff_text.delete("1.0", tk.END)

    def _populate_git_fork_ui(self, proj_name, cur_branch, local_branches, remote_branches, tags, dirty_items, commits):
        self._git_current_branch = cur_branch
        self._git_commits_data = commits
        self._git_dirty_items = dirty_items
        self._git_branch_tips = {b["name"]: b["sha"] for b in local_branches}
        for rb in remote_branches:
            self._git_branch_tips[rb["name"]] = rb["sha"]
        for tg in tags:
            self._git_branch_tips[tg["name"]] = tg["sha"]

        self.git_view_title_var.set(f"📁 {proj_name}   •   🌿 {cur_branch}")
        if self._git_branch_filter:
            self.git_filter_badge.config(text=f"Ветка: {self._git_branch_filter}", fg="#7ee787")
        else:
            self.git_filter_badge.config(text=f"Все ветки ({len(commits)} комм.)", fg="#9cdcfe")

        # Заполняем левое дерево веток (как в Fork)
        self.git_sidebar_tree.delete(*self.git_sidebar_tree.get_children())
        lc_lbl = f"📝 Local Changes ({len(dirty_items)})" if dirty_items else "📝 Local Changes"
        self.git_sidebar_tree.insert("", tk.END, iid="nav:local", text=lc_lbl, tags=("dirty_nav" if dirty_items else "nav_item",))
        self.git_sidebar_tree.insert("", tk.END, iid="nav:all", text=f"🌐 All Commits ({len(commits)})", tags=("nav_item",))

        br_root = self.git_sidebar_tree.insert("", tk.END, iid="sec:branches", text="Branches", open=True, tags=("sec_hdr",))
        for b in local_branches:
            tr = f" {b['track']}" if b["track"] else ""
            lbl = f"✓ {b['name']}{tr}" if b["is_head"] else f"🌿 {b['name']}{tr}"
            self.git_sidebar_tree.insert(
                br_root, tk.END, iid=f"local:{b['name']}", text=lbl,
                values=("local", b["name"], b["sha"]),
                tags=("branch_head" if b["is_head"] else "branch_local",),
            )

        rem_root = self.git_sidebar_tree.insert("", tk.END, iid="sec:remotes", text="Remotes", open=True, tags=("sec_hdr",))
        for rb in remote_branches:
            self.git_sidebar_tree.insert(
                rem_root, tk.END, iid=f"remote:{rb['name']}", text=f"☁️ {rb['name']}",
                values=("remote", rb["name"], rb["sha"]),
                tags=("branch_remote",),
            )

        if tags:
            tg_root = self.git_sidebar_tree.insert("", tk.END, iid="sec:tags", text="Tags", open=False, tags=("sec_hdr",))
            for tg in tags:
                self.git_sidebar_tree.insert(
                    tg_root, tk.END, iid=f"tag:{tg['name']}", text=f"🏷️ {tg['name']}",
                    values=("tag", tg["name"], tg["sha"]),
                    tags=("tag_item",),
                )

        self._draw_git_graph_canvas()

        if self._git_show_local_changes:
            self._show_git_local_changes_panel()
        elif self._git_filtered_commits:
            target_idx = 0
            if self._git_selected_sha:
                for i, c in enumerate(self._git_filtered_commits):
                    if c["sha"] == self._git_selected_sha:
                        target_idx = i
                        break
            self._select_git_commit_row(target_idx)

    def _schedule_git_graph_filter(self):
        if self._git_search_after_id:
            self.after_cancel(self._git_search_after_id)
        self._git_search_after_id = self.after(180, self._draw_git_graph_canvas)

    def _on_git_graph_resize(self, event):
        if self.active_view_mode != "git" or not self._git_filtered_commits:
            return
        if self._git_canvas_resize_id:
            self.after_cancel(self._git_canvas_resize_id)
        self._git_canvas_resize_id = self.after(120, self._draw_git_graph_canvas)

    def _draw_git_graph_canvas(self):
        q = self._git_search_var.get().strip().casefold()
        if q:
            commits = [
                dict(c) for c in self._git_commits_data
                if q in c["subject"].casefold()
                or q in c["author"].casefold()
                or q in c["short"].casefold()
                or q in c["sha"].casefold()
                or any(q in r.casefold() for r in c["refs"])
            ]
        else:
            commits = [dict(c) for c in self._git_commits_data]

        self._git_filtered_commits = commits
        self._compute_git_graph_lanes(commits)

        cv = self.git_graph_canvas
        cv.delete("all")
        self._git_sel_rect_id = None

        if not commits:
            cv.create_text(220, 80, text="Коммиты не найдены.", fill="#8b949e", font=("Segoe UI", 10))
            cv.configure(scrollregion=(0, 0, 440, 200))
            return

        ROW_H = 44
        LANE_W = 16
        LEFT_PAD = 14
        max_lanes = max((c["max_lane"] for c in commits), default=1)
        graph_w = LEFT_PAD + max(max_lanes, 2) * LANE_W + 10
        canvas_w = max(cv.winfo_width(), graph_w + 460)
        total_h = len(commits) * ROW_H + 12
        cv.configure(scrollregion=(0, 0, canvas_w, total_h))

        # Зебра-фон строк
        for idx in range(len(commits)):
            y0 = idx * ROW_H
            bg_c = "#1e2026" if idx % 2 == 0 else "#191b20"
            cv.create_rectangle(0, y0, canvas_w, y0 + ROW_H, fill=bg_c, outline="")

        # Прямоугольник выделения активного коммита (перемещается мгновенно)
        self._git_sel_rect_id = cv.create_rectangle(-10, -10, -10, -10, fill="#243b55", outline="#3c6ea8", width=1)

        def lane_x(col_idx: int) -> int:
            return LEFT_PAD + col_idx * LANE_W

        for idx, c in enumerate(commits):
            y0 = idx * ROW_H
            y1 = y0 + ROW_H
            ym = y0 + ROW_H // 2
            cx = lane_x(c["col"])

            # 1. Проходящие мимо вертикальные ветки
            for p_col, p_color in c["pass_cols"]:
                px = lane_x(p_col)
                cv.create_line(px, y0, px, y1, fill=p_color, width=2)

            # 2. Входящие в этот коммит линии сверху
            if c["has_in"]:
                cv.create_line(cx, y0, cx, ym, fill=c["color"], width=2)
            for m_col, m_color in c["merge_in"]:
                mx = lane_x(m_col)
                cv.create_line(mx, y0, mx, y0 + 12, cx, ym - 10, cx, ym, fill=m_color, width=2, smooth=True)

            # 3. Исходящие к родителям линии вниз (прямые и кривые merge)
            for f_col, t_col, e_color in c["edges_down"]:
                fx, tx = lane_x(f_col), lane_x(t_col)
                if f_col == t_col:
                    cv.create_line(fx, ym, tx, y1, fill=e_color, width=2)
                else:
                    cv.create_line(fx, ym, fx, ym + 12, tx, y1 - 10, tx, y1, fill=e_color, width=2, smooth=True)

            # 4. Точка коммита (для HEAD — крупнее с золотистым кольцом)
            if c["is_head"]:
                cv.create_oval(cx - 6, ym - 6, cx + 6, ym + 6, fill=c["color"], outline="#ffffff", width=2)
            else:
                cv.create_oval(cx - 4.5, ym - 4.5, cx + 4.5, ym + 4.5, fill=c["color"], outline="#191b20", width=1.5)

            # 5. Верхняя строка: бейджи веток (как в Fork!) + заголовок коммита + дата справа
            cur_x = graph_w
            date_x = canvas_w - 10
            cv.create_text(date_x, y0 + 13, text=c["date"], fill="#8b949e", font=("Segoe UI", 8), anchor="e")

            for ref_txt in c["refs"][:3]:
                if ref_txt.startswith("HEAD -> "):
                    disp = "✓ " + ref_txt[8:]
                    bg_b, bd_b, fg_b = "#264628", "#6cc644", "#b7f5b0"
                elif ref_txt.startswith("tag: "):
                    disp = "🏷 " + ref_txt[5:]
                    bg_b, bd_b, fg_b = "#4a3b1c", "#d29922", "#ffe08a"
                elif "/" in ref_txt:
                    disp = ref_txt
                    bg_b, bd_b, fg_b = "#282c36", "#5c6678", "#b0c4de"
                else:
                    disp = ref_txt
                    bg_b, bd_b, fg_b = "#1e3754", "#4ea1ff", "#cce4ff"

                pill_w = max(36, len(disp) * 7 + 12)
                if cur_x + pill_w < date_x - 110:
                    cv.create_rectangle(cur_x, y0 + 4, cur_x + pill_w, y0 + 21, fill=bg_b, outline=bd_b, width=1)
                    cv.create_text(cur_x + 6, y0 + 13, text=disp, fill=fg_b, font=("Consolas", 8, "bold"), anchor="w")
                    cur_x += pill_w + 5

            avail_chars = max(14, int((date_x - 95 - cur_x) / 7.2))
            subj = c["subject"] if len(c["subject"]) <= avail_chars else (c["subject"][:avail_chars - 1] + "…")
            cv.create_text(cur_x, y0 + 13, text=subj, fill="#e6edf3", font=("Segoe UI", 9, "bold"), anchor="w")

            # 6. Нижняя строка: цветной аватар автора + автор + короткий SHA
            init, av_col = self._author_avatar_info(c["author"])
            ax = graph_w
            cv.create_rectangle(ax, y0 + 24, ax + 18, y0 + 39, fill=av_col, outline="")
            cv.create_text(ax + 9, y0 + 31, text=init, fill="#ffffff", font=("Segoe UI", 7, "bold"))
            cv.create_text(ax + 24, y0 + 31, text=c["author"], fill="#9cdcfe", font=("Segoe UI", 8), anchor="w")
            sha_x = ax + 24 + min(len(c["author"]), 24) * 6.5 + 14
            cv.create_text(sha_x, y0 + 31, text=c["short"], fill="#7d8590", font=("Consolas", 8), anchor="w")

        # Восстанавливаем подсветку выбранного коммита
        if self._git_selected_sha:
            for idx, c in enumerate(commits):
                if c["sha"] == self._git_selected_sha:
                    y0 = idx * ROW_H
                    cv.coords(self._git_sel_rect_id, 0, y0, canvas_w, y0 + ROW_H)
                    break

    def _select_git_commit_row(self, row_idx: int, scroll_to: bool = False):
        if row_idx < 0 or row_idx >= len(self._git_filtered_commits):
            return
        self._git_show_local_changes = False
        c = self._git_filtered_commits[row_idx]
        self._git_selected_sha = c["sha"]

        ROW_H = 44
        cv = self.git_graph_canvas
        if self._git_sel_rect_id:
            sr = cv.cget("scrollregion").split()
            w = float(sr[2]) if len(sr) == 4 else max(cv.winfo_width(), 540)
            y0 = row_idx * ROW_H
            cv.coords(self._git_sel_rect_id, 0, y0, w, y0 + ROW_H)
            if scroll_to and self._git_filtered_commits:
                cv.yview_moveto(max(0.0, (row_idx - 3) / max(len(self._git_filtered_commits), 1)))

        self._load_commit_details_async(c)

    def _on_git_graph_click(self, event):
        if not self._git_filtered_commits:
            return
        y = self.git_graph_canvas.canvasy(event.y)
        row_idx = int(y // 44)
        if 0 <= row_idx < len(self._git_filtered_commits):
            self._select_git_commit_row(row_idx)

    def _on_git_graph_right_click(self, event):
        if not self._git_filtered_commits:
            return
        y = self.git_graph_canvas.canvasy(event.y)
        row_idx = int(y // 44)
        if not (0 <= row_idx < len(self._git_filtered_commits)):
            return
        self._select_git_commit_row(row_idx)
        c = self._git_filtered_commits[row_idx]

        menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        menu.add_command(label=f"🌿 Создать ветку от {c['short']}", command=lambda sha=c["sha"]: self._git_create_branch_dialog(start_point=sha))
        menu.add_command(label=f"🍒 Cherry-pick ({c['short']})", command=lambda sha=c["sha"]: self._git_cherry_pick_commit(sha))
        menu.add_separator()
        menu.add_command(label=f"📋 Копировать SHA ({c['short']})", command=lambda sha=c["sha"]: (self.set_clipboard(sha), self.status_var.set(f"📋 Скопирован SHA: {sha}")))
        menu.add_command(label="📋 Копировать Diff коммита (для ИИ)", command=self._copy_selected_commit_diff_for_ai)
        menu.post(event.x_root, event.y_root)

    def _load_commit_details_async(self, commit: dict):
        cwd = self.active_project
        if not cwd:
            return
        sha = commit["sha"]

        self.git_local_bar_frame.pack_forget()
        if not self.git_commit_meta_frame.winfo_ismapped():
            self.git_commit_meta_frame.pack(fill=tk.BOTH, expand=True)

        init, av_col = self._author_avatar_info(commit["author"])
        self.git_avatar_lbl.config(text=init, bg=av_col)
        self.git_meta_author_var.set(f"{commit['author']}   <{commit['email']}>")
        self.git_meta_date_var.set(commit["date"])
        refs_str = f"REFS: {', '.join(commit['refs'])}   |   " if commit["refs"] else ""
        self.git_meta_info_var.set(f"{refs_str}SHA: {sha}")

        for w in self.git_parents_row.winfo_children():
            w.destroy()
        if commit["parents"]:
            tk.Label(self.git_parents_row, text="PARENTS:", bg="#22242a", fg="#8b949e", font=("Consolas", 8, "bold")).pack(side=tk.LEFT, padx=(0, 6))
            for p_sha in commit["parents"]:
                tk.Button(
                    self.git_parents_row, text=p_sha[:7], bg="#2e3442", fg="#79c0ff",
                    activebackground="#3b4457", relief=tk.FLAT, font=("Consolas", 8, "bold"),
                    padx=6, pady=1, cursor="hand2",
                    command=lambda ps=p_sha: self._jump_to_commit_sha(ps),
                ).pack(side=tk.LEFT, padx=(0, 4))

        def worker():
            rc_m, out_m = self._run_git(["show", "-s", "--format=%B", sha], cwd=cwd, timeout=10)
            full_msg = out_m.strip() if rc_m == 0 else commit["subject"]

            rc_f, out_f = self._run_git(["diff-tree", "--no-commit-id", "--name-status", "-r", "--root", sha], cwd=cwd, timeout=15)
            files = []
            if rc_f == 0:
                for ln in out_f.splitlines():
                    parts = ln.split("\t")
                    if len(parts) >= 2:
                        st_code = parts[0].strip()
                        fpath = parts[-1].strip().replace("\\", "/")
                        files.append((st_code, fpath))

            self.after(0, lambda: self._populate_commit_details_ui(sha, full_msg, files))

        threading.Thread(target=worker, daemon=True).start()

    def _populate_commit_details_ui(self, sha: str, full_msg: str, files: list[tuple[str, str]]):
        if self._git_selected_sha != sha or self._git_show_local_changes:
            return
        self.git_meta_msg_box.config(state=tk.NORMAL)
        self.git_meta_msg_box.delete("1.0", tk.END)
        self.git_meta_msg_box.insert("1.0", full_msg)
        self.git_meta_msg_box.config(state=tk.DISABLED)

        self.git_files_hdr_var.set(f"📂 Изменённые файлы в коммите ({len(files)} шт.)")
        self.git_files_tree.delete(*self.git_files_tree.get_children())
        badge_map = {"M": "M", "A": "+", "D": "-", "R": "R", "C": "C"}
        for st_code, fpath in files:
            k = st_code[0] if st_code else "M"
            icon = badge_map.get(k, k)
            tag = f"st_{k}" if k in ("M", "A", "D", "R") else "st_M"
            self.git_files_tree.insert("", tk.END, text=f"[{icon}]  {fpath}", values=("commit", sha, fpath, st_code), tags=(tag,))

        children = self.git_files_tree.get_children()
        if children:
            self.git_files_tree.selection_set(children[0])
            self._load_git_file_diff_async("commit", sha, files[0][1], files[0][0])
        else:
            self.git_diff_hdr_var.set("🔍 Нет изменённых файлов")
            self.git_diff_text.delete("1.0", tk.END)

    def _show_git_local_changes_panel(self):
        self._git_show_local_changes = True
        self.git_commit_meta_frame.pack_forget()
        if not self.git_local_bar_frame.winfo_ismapped():
            self.git_local_bar_frame.pack(fill=tk.BOTH, expand=True)

        dirty = getattr(self, "_git_dirty_items", [])
        self.git_local_title_var.set(f"📝 Локальные изменения в ветке {self._git_current_branch} ({len(dirty)} файл.)")
        self.git_files_hdr_var.set(f"📂 Изменённые локальные файлы ({len(dirty)} шт.)")
        self.git_files_tree.delete(*self.git_files_tree.get_children())

        for code, fpath in dirty:
            c_strip = code.strip()
            if code in ("UU", "AA", "DU", "UD", "DD", "AU", "UA"):
                icon, tag = "!", "st_U"
            elif "?" in code or "A" in code:
                icon, tag = "+", "st_A"
            elif "D" in code:
                icon, tag = "-", "st_D"
            else:
                icon, tag = "M", "st_M"
            self.git_files_tree.insert("", tk.END, text=f"[{icon} {c_strip or code}]  {fpath}", values=("local", "", fpath, code), tags=(tag,))

        children = self.git_files_tree.get_children()
        if children:
            self.git_files_tree.selection_set(children[0])
            self._load_git_file_diff_async("local", "", dirty[0][1], dirty[0][0])
        else:
            self.git_diff_hdr_var.set("🔍 Локальных изменений нет — рабочее дерево чистое!")
            self.git_diff_text.delete("1.0", tk.END)
            self.git_diff_text.insert("1.0", "✅ Все файлы совпадают с последним коммитом.")

    def _on_git_file_select(self, event):
        sel = self.git_files_tree.selection()
        if not sel:
            return
        vals = self.git_files_tree.item(sel[0], "values")
        if vals and len(vals) >= 4:
            self._load_git_file_diff_async(vals[0], vals[1], vals[2], vals[3])

    def _on_git_file_double_click(self, event):
        sel = self.git_files_tree.selection()
        if not sel:
            return
        vals = self.git_files_tree.item(sel[0], "values")
        if vals and len(vals) >= 3:
            self._open_file_in_editor(vals[2], target_line=1)

    def _load_git_file_diff_async(self, mode: str, sha: str, fpath: str, st_code: str):
        cwd = self.active_project
        if not cwd:
            return
        self.git_diff_hdr_var.set(f"🔍 Diff: {fpath}")

        def worker():
            if mode == "commit":
                rc, out = self._run_git(["show", "--format=", "--patch", sha, "--", fpath], cwd=cwd, timeout=15)
                diff_txt = out if rc == 0 else f"Не удалось получить diff:\n{out}"
            else:
                if "?" in st_code:
                    abs_p = os.path.join(cwd, fpath)
                    try:
                        with open(abs_p, "r", encoding="utf-8", errors="replace") as f:
                            lines = f.read().replace("\r\n", "\n").split("\n")
                        diff_txt = f"+++ Новый неотслеживаемый файл: {fpath}\n" + "\n".join(f"+{l}" for l in lines[:400])
                    except Exception as ex:
                        diff_txt = str(ex)
                else:
                    rc, out = self._run_git(["diff", "HEAD", "--", fpath], cwd=cwd, timeout=15)
                    if rc != 0 or not out.strip():
                        rc, out = self._run_git(["diff", "--", fpath], cwd=cwd, timeout=15)
                    diff_txt = out if out.strip() else "(бинарный файл или нет текстовых отличий)"

            self.after(0, lambda t=diff_txt: self._render_git_diff_text(t))

        threading.Thread(target=worker, daemon=True).start()

    def _render_git_diff_text(self, diff_txt: str):
        self.git_diff_text.delete("1.0", tk.END)
        for ln in diff_txt.replace("\r\n", "\n").split("\n"):
            if ln.startswith("+++") or ln.startswith("---") or ln.startswith(("diff --git", "index ", "new file", "deleted file")):
                self.git_diff_text.insert(tk.END, ln + "\n", "d_meta")
            elif ln.startswith("@@"):
                self.git_diff_text.insert(tk.END, ln + "\n", "d_hunk")
            elif ln.startswith("+"):
                self.git_diff_text.insert(tk.END, ln + "\n", "d_add")
            elif ln.startswith("-"):
                self.git_diff_text.insert(tk.END, ln + "\n", "d_del")
            else:
                self.git_diff_text.insert(tk.END, ln + "\n")

    def _jump_to_commit_sha(self, target_sha: str):
        for i, c in enumerate(self._git_filtered_commits):
            if c["sha"] == target_sha or c["sha"].startswith(target_sha):
                self._select_git_commit_row(i, scroll_to=True)
                return
        self.status_var.set(f"ℹ️ Коммит {target_sha[:7]} за пределами текущего фильтра.")

    def _on_git_sidebar_select(self, event):
        sel = self.git_sidebar_tree.selection()
        if not sel:
            return
        iid = sel[0]
        if iid == "nav:local":
            self._show_git_local_changes_panel()
        elif iid == "nav:all":
            self._git_show_local_changes = False
            if self._git_branch_filter is not None:
                self._git_branch_filter = None
                self.refresh_git_fork_view()
            elif self._git_filtered_commits:
                self._select_git_commit_row(0, scroll_to=True)
        else:
            vals = self.git_sidebar_tree.item(iid, "values")
            if vals and len(vals) >= 3:
                self._git_show_local_changes = False
                self._jump_to_commit_sha(vals[2])

    def _on_git_sidebar_double_click(self, event):
        sel = self.git_sidebar_tree.selection()
        if not sel:
            return
        vals = self.git_sidebar_tree.item(sel[0], "values")
        if not vals or len(vals) < 2:
            return
        kind, bname = vals[0], vals[1]
        if kind == "local" and bname != self._git_current_branch:
            self._git_checkout_branch(bname, is_remote=False)
        elif kind == "remote":
            self._git_checkout_branch(bname, is_remote=True)

    def _on_git_sidebar_right_click(self, event):
        row = self.git_sidebar_tree.identify_row(event.y)
        if not row:
            return
        self.git_sidebar_tree.selection_set(row)
        vals = self.git_sidebar_tree.item(row, "values")
        if not vals or len(vals) < 2:
            return
        kind, bname = vals[0], vals[1]

        menu = tk.Menu(self, tearoff=0, bg="#2d2d30", fg="white", activebackground="#0e639c")
        if kind == "local":
            if bname != self._git_current_branch:
                menu.add_command(label=f"✓ Переключиться на «{bname}» (Checkout)", command=lambda b=bname: self._git_checkout_branch(b, is_remote=False))
                menu.add_command(label=f"🔀 Влить «{bname}» в «{self._git_current_branch}» (Merge)", command=lambda b=bname: self._git_merge_branch(b))
            menu.add_command(label=f"🔍 Показать только ветку «{bname}»", command=lambda b=bname: self._set_git_branch_filter(b))
            menu.add_command(label=f"➕ Новая ветка от «{bname}»", command=lambda b=bname: self._git_create_branch_dialog(start_point=b))
            menu.add_command(label=f"🚀 Push «{bname}» на GitHub", command=lambda b=bname: self._git_push_branch_async(b))
            if bname != self._git_current_branch:
                menu.add_separator()
                menu.add_command(label=f"🗑️ Удалить ветку «{bname}»", command=lambda b=bname: self._git_delete_branch(b))
        elif kind == "remote":
            menu.add_command(label=f"🌿 Checkout «{bname}» как локальную ветку", command=lambda b=bname: self._git_checkout_branch(b, is_remote=True))
            menu.add_command(label=f"🔀 Влить «{bname}» в «{self._git_current_branch}» (Merge)", command=lambda b=bname: self._git_merge_branch(b))
            menu.add_command(label=f"🔍 Показать только «{bname}»", command=lambda b=bname: self._set_git_branch_filter(b))
        elif kind == "tag":
            menu.add_command(label=f"🌿 Создать ветку от тега «{bname}»", command=lambda b=bname: self._git_create_branch_dialog(start_point=b))
        menu.post(event.x_root, event.y_root)

    def _set_git_branch_filter(self, branch_name: str | None):
        self._git_branch_filter = branch_name
        self._git_show_local_changes = False
        self.refresh_git_fork_view()

    def _git_create_branch_dialog(self, start_point: str | None = None):
        cwd = self.active_project
        if not cwd:
            return
        win = tk.Toplevel(self)
        win.title("🌿 Новая ветка Git")
        win.geometry("440x210")
        win.configure(bg="#1e1e1e")
        win.transient(self)
        win.grab_set()

        base_lbl = start_point[:12] if start_point else self._git_current_branch
        tk.Label(win, text=f"🌿 Создать ветку от: {base_lbl}", bg="#252526", fg="#4ec9b0", font=("Segoe UI", 9, "bold"), anchor="w", padx=12, pady=8).pack(fill=tk.X)
        body = tk.Frame(win, bg="#1e1e1e", padx=14, pady=12)
        body.pack(fill=tk.BOTH, expand=True)

        tk.Label(body, text="Название новой ветки (например feature/catalog):", bg="#1e1e1e", fg="#dcdcdc", font=("Segoe UI", 9), anchor="w").pack(fill=tk.X)
        name_var = tk.StringVar()
        ent = tk.Entry(body, textvariable=name_var, bg="#2d2d30", fg="#ffffff", insertbackground="white", relief=tk.FLAT, font=("Consolas", 10))
        ent.pack(fill=tk.X, ipady=5, pady=(4, 8))
        ent.focus_set()

        checkout_var = tk.BooleanVar(value=True)
        tk.Checkbutton(body, text="Сразу переключиться на новую ветку (checkout)", variable=checkout_var, bg="#1e1e1e", fg="#7ee787", selectcolor="#16181d", activebackground="#1e1e1e", font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 10))

        def create_now(event=None):
            raw = re.sub(r'\s+', '-', name_var.get().strip())
            if not raw:
                messagebox.showwarning("Пустое имя", "Введите название ветки!", parent=win)
                return
            args = (["checkout", "-b", raw] if checkout_var.get() else ["branch", raw]) + ([start_point] if start_point else [])
            rc, out = self._run_git(args, cwd=cwd, timeout=20)
            if rc != 0:
                messagebox.showerror("Ошибка создания ветки", out, parent=win)
                return
            win.destroy()
            self.log_write(f"🌿 [Git] Создана ветка «{raw}»" + (" (переключено)\n" if checkout_var.get() else "\n"), "log_ok")
            self.reload_project()
            self.refresh_git_fork_view()

        row_b = tk.Frame(body, bg="#1e1e1e")
        row_b.pack(fill=tk.X)
        tk.Button(row_b, text="✅ Создать ветку", bg="#238636", fg="white", activebackground="#2ea043", relief=tk.FLAT, font=("Segoe UI", 9, "bold"), padx=12, pady=5, command=create_now, cursor="hand2").pack(side=tk.LEFT)
        tk.Button(row_b, text="Отмена", bg="#333337", fg="#cccccc", relief=tk.FLAT, font=("Segoe UI", 9), padx=12, pady=5, command=win.destroy, cursor="hand2").pack(side=tk.RIGHT)
        ent.bind("<Return>", create_now)

    def _git_checkout_branch(self, branch_name: str, is_remote: bool = False):
        cwd = self.active_project
        if not cwd:
            return
        if is_remote and "/" in branch_name:
            local_n = branch_name.split("/", 1)[1]
            rc_ex, _ = self._run_git(["show-ref", "--verify", f"refs/heads/{local_n}"], cwd=cwd, timeout=8)
            args = ["checkout", local_n] if rc_ex == 0 else ["checkout", "-b", local_n, "--track", branch_name]
        else:
            args = ["checkout", branch_name]

        rc, out = self._run_git(args, cwd=cwd, timeout=25)
        if rc != 0:
            messagebox.showerror("Не удалось переключить ветку", out)
            self.log_write(f"❌ [Git Checkout] {out.strip()}\n", "log_err")
            return
        self.log_write(f"✓ [Git] Переключено на ветку «{branch_name}»\n", "log_ok")
        self.reload_project()
        self.refresh_git_fork_view()

    def _git_merge_selected_sidebar_branch(self):
        sel = self.git_sidebar_tree.selection()
        if sel:
            vals = self.git_sidebar_tree.item(sel[0], "values")
            if vals and vals[0] in ("local", "remote") and vals[1] != self._git_current_branch:
                self._git_merge_branch(vals[1])
                return
        messagebox.showinfo("Выбор ветки", "Сначала выберите в списке слева ветку (не текущую), которую хотите влить в текущую ветку.")

    def _git_merge_branch(self, branch_name: str):
        cwd = self.active_project
        if not cwd:
            return
        if not messagebox.askyesno("Слияние веток (Merge)", f"Влить ветку «{branch_name}» в текущую ветку «{self._git_current_branch}»?"):
            return
        id_args = self._build_git_identity_args(cwd)
        rc, out = self._run_git(id_args + ["merge", "--no-edit", branch_name], cwd=cwd, timeout=30, extra_env={"GIT_EDITOR": "true"})
        conflicts = self._get_conflicted_files(cwd)
        if conflicts:
            self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
            self.log_write(f"⚠️ [Git Merge] Конфликты при слиянии «{branch_name}» ({len(conflicts)} файл.)!\n", "log_err")
            self.open_conflict_resolver_dialog(push_after=False)
            return
        if rc != 0:
            messagebox.showerror("Ошибка Merge", out)
            return
        self.log_write(f"🔀 [Git Merge] Ветка «{branch_name}» успешно влита в «{self._git_current_branch}»!\n", "log_ok")
        self.reload_project()
        self.refresh_git_fork_view()

    def _git_delete_branch(self, branch_name: str):
        cwd = self.active_project
        if not cwd or branch_name == self._git_current_branch:
            return
        if not messagebox.askyesno("Удаление ветки", f"Удалить локальную ветку «{branch_name}»?"):
            return
        rc, out = self._run_git(["branch", "-d", branch_name], cwd=cwd, timeout=15)
        if rc != 0:
            if messagebox.askyesno("Ветка не влита", f"Ветка «{branch_name}» содержит невлитые коммиты.\nУдалить принудительно (git branch -D)?"):
                rc, out = self._run_git(["branch", "-D", branch_name], cwd=cwd, timeout=15)
            else:
                return
        if rc == 0:
            self.log_write(f"🗑️ [Git] Ветка «{branch_name}» удалена.\n", "log_info")
            if self._git_branch_filter == branch_name:
                self._git_branch_filter = None
            self.refresh_git_fork_view()
        else:
            messagebox.showerror("Ошибка удаления", out)

    def _git_push_branch_async(self, branch_name: str):
        cwd = self.active_project
        if not cwd:
            return
        should_tag = self.auto_git_tags_var.get()
        self.log_write(f"\n🚀 [GitHub] Отправляю ветку «{branch_name}» на origin...\n", "log_info")

        def worker():
            tag_ok, tag_msg = None, ""
            with self._git_lock:
                rc, out = self._run_git(["push", "-u", "origin", branch_name], cwd=cwd, use_auth=True, timeout=90)
                if rc == 0 and should_tag:
                    rc_br, out_br = self._run_git(["branch", "--show-current"], cwd=cwd, timeout=10)
                    cur_br = out_br.strip() if rc_br == 0 else ""
                    if cur_br == branch_name:
                        tag_ok, _, tag_msg = self._create_and_push_tag_inside_lock(
                            cwd,
                            title=self.last_ai_commit_title or f"Push {branch_name}",
                            desc=self.last_ai_commit_desc,
                        )
                    else:
                        rc_t, out_t = self._run_git(["push", "origin", "--tags"], cwd=cwd, use_auth=True, timeout=60)
                        tag_ok = (rc_t == 0)
                        tag_msg = "Локальные теги отправлены на GitHub!" if rc_t == 0 else f"Ошибка отправки тегов: {out_t.strip()}"

            def _done():
                self.log_write(f"{'✅' if rc == 0 else '❌'} [GitHub Push {branch_name}] {out.strip()}\n", "log_ok" if rc == 0 else "log_err")
                if tag_ok is True:
                    self.log_write(f"🏷️ [GitHub Tag] {tag_msg}\n", "log_ok")
                elif tag_ok is False:
                    self.log_write(f"⚠️ [GitHub Tag] {tag_msg}\n", "log_err")
                self.refresh_git_fork_view()

            self.after(0, _done)

        threading.Thread(target=worker, daemon=True).start()

    def _git_cherry_pick_commit(self, sha: str):
        cwd = self.active_project
        if not cwd:
            return
        if not messagebox.askyesno("Cherry-pick", f"Применить изменения коммита {sha[:7]} в текущую ветку «{self._git_current_branch}»?"):
            return
        id_args = self._build_git_identity_args(cwd)
        rc, out = self._run_git(id_args + ["cherry-pick", sha], cwd=cwd, timeout=25)
        conflicts = self._get_conflicted_files(cwd)
        if conflicts:
            self._update_git_pull_button_ui(conflicts=len(conflicts), behind=0)
            self.open_conflict_resolver_dialog(push_after=False)
            return
        if rc != 0:
            messagebox.showerror("Ошибка Cherry-pick", out)
            return
        self.log_write(f"🍒 [Git] Коммит {sha[:7]} применён (cherry-pick).\n", "log_ok")
        self.reload_project()
        self.refresh_git_fork_view()

    def _copy_selected_commit_diff_for_ai(self):
        cwd = self.active_project
        sha = self._git_selected_sha
        if not cwd or not sha:
            return
        rc, out = self._run_git(["show", "--stat", "--patch", sha], cwd=cwd, timeout=20)
        if rc == 0 and out.strip():
            self.set_clipboard(f"Коммит {sha[:7]}:\n```diff\n{out[:120_000]}\n```")
            self.status_var.set(f"📋 Diff коммита {sha[:7]} скопирован в буфер обмена!")

    def _discard_selected_local_file(self):
        cwd = self.active_project
        sel = self.git_files_tree.selection()
        if not cwd or not sel:
            messagebox.showinfo("Выбор файла", "Выберите изменённый файл в списке.")
            return
        vals = self.git_files_tree.item(sel[0], "values")
        if not vals or vals[0] != "local":
            return
        fpath, st_code = vals[2], vals[3]
        if not messagebox.askyesno("Откатить файл?", f"Отменить ВСЕ локальные изменения в файле:\n{fpath}?"):
            return
        if "?" in st_code:
            try:
                os.remove(os.path.join(cwd, fpath))
            except Exception as ex:
                messagebox.showerror("Ошибка", str(ex))
                return
        else:
            rc, out = self._run_git(["checkout", "--", fpath], cwd=cwd, timeout=15)
            if rc != 0:
                messagebox.showerror("Ошибка отката", out)
                return
        self.log_write(f"↩️ [Git] Откачены локальные изменения в {fpath}\n", "log_info")
        self.reload_project()
        self.refresh_git_fork_view()

    def open_changes_log_here(self):
        if self.active_view_mode != "code":
            self.show_code_view()
        self.current_file = None
        self.sticky_target_line = None
        self.sticky_var.set("")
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
    def _get_log_box(self, target: str | None = None):
        boxes = getattr(self, "_log_boxes", None)
        key = target or getattr(self, "_active_log_tab", "log")
        if isinstance(boxes, dict):
            return boxes.get(key, self.log_box)
        return self.log_box

    def _switch_log_tab(self, tab: str):
        panes = getattr(self, "_log_panes", None)
        btns = getattr(self, "_log_tab_btns", None)
        if not isinstance(panes, dict) or not panes:
            return
        if tab not in panes:
            tab = "log"
        self._active_log_tab = tab
        for k, pane in panes.items():
            if k == tab:
                if not pane.winfo_ismapped():
                    pane.pack(fill=tk.BOTH, expand=True)
            else:
                pane.pack_forget()
        active_colors = {
            "log": ("#0e639c", "#ffffff"),
            "build": ("#5c5218", "#fff3b0"),
            "run": ("#1e6f3d", "#ffffff"),
        }
        if isinstance(btns, dict):
            for k, btn in btns.items():
                if k == tab:
                    bg_c, fg_c = active_colors.get(k, ("#0e639c", "#ffffff"))
                    btn.config(bg=bg_c, fg=fg_c)
                else:
                    btn.config(bg="#23252a", fg="#9aa5b1")
        box = self._get_log_box(tab)
        box.see(tk.END)

    def clear_log(self, tab: str | None = None):
        self._get_log_box(tab).delete("1.0", tk.END)

    def log_write(self, msg: str, tag: str = "", target: str = "log"):
        box = self._get_log_box(target)
        box.insert(tk.END, msg, tag) if tag else box.insert(tk.END, msg)
        box.see(tk.END)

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

        best_err = ""

        for fname in ([hint] if (hint and hint in files_content) else list(files_content.keys())):
            f_lines = files_content[fname].split('\n')
            for ln, line in enumerate(f_lines, 1):
                if first_line and first_line in line:
                    f_idx = ln - 1
                    match_failed = False
                    for s_i, s_ln in enumerate(s_lines):
                        while f_idx < len(f_lines) and not f_lines[f_idx].strip():
                            f_idx += 1
                        if f_idx >= len(f_lines):
                            if not best_err:
                                best_err = f"1-я строка найдена в [{fname}] (стр. {ln}), но файл закончился раньше конца блока SEARCH."
                            match_failed = True
                            break
                        if f_lines[f_idx].strip() != s_ln:
                            if not best_err:
                                best_err = (
                                    f"1-я строка найдена в [{fname}] (стр. {ln}), но на стр. {f_idx + 1} код отличается!\n"
                                    f"      ❗ Искал строку #{s_i + 1}: «{s_ln[:85]}»\n"
                                    f"      ❗ А в файле (стр. {f_idx + 1}): «{f_lines[f_idx].strip()[:85]}»"
                                )
                            match_failed = True
                            break
                        f_idx += 1

                    if not match_failed:
                        return f"Блок найден в [{fname}] (стр. {ln}), но не применился (возможно, из-за невидимых символов или он уже изменён)." + debug_tail

        if best_err:
            return best_err + debug_tail

        return f"Строка «{first_line[:60]}» не найдена ни в одном файле проекта." + debug_tail

    def apply_from_clipboard(self, is_auto: bool = False, direct_text: str | None = None):
        raw_clip = (direct_text if direct_text is not None else self.get_clipboard()).replace('\r\n', '\n')
        if not raw_clip.strip():
            return

        sig = self._get_blocks_signature(raw_clip)
        if sig:
            self._processed_signatures.add(sig)

        self.reload_project()

        # Защита от оборванного ответа ИИ: проверяем наличие разделителей =======
        s_marks = re.findall(r'^[ \t]*<{5,12}(?:\s*SEARCH)?', raw_clip, re.MULTILINE | re.IGNORECASE)
        m_marks = re.findall(r'^[ \t]*={5,12}[ \t]*$', raw_clip, re.MULTILINE)
        r_marks = re.findall(r'^[ \t]*>{5,12}(?:\s*REPLACE)?', raw_clip, re.MULTILINE | re.IGNORECASE)
        
        if s_marks and len(s_marks) > len(m_marks):
            trunc_err = f"Ответ ИИ оборвался на середине (блоков SEARCH: {len(s_marks)}, =======: {len(m_marks)}) — частичное применение отменено."
            now_t = datetime.now().strftime("%H:%M:%S")
            self.log_write(f"\n🕒 [{now_t}] ❌ {trunc_err}\n", "log_err")
            self.status_var.set(f"❌ {trunc_err}")
            res_trunc = {"applied": 0, "already": 0, "failed": 1, "errors": [trunc_err]}
            if self._autopilot_running and self._autopilot_phase == "waiting_ai":
                self._autopilot_handle_gen_error(trunc_err)
            return res_trunc
        elif s_marks and len(s_marks) > len(r_marks):
            self.log_write(f"⚠️ ИИ пропустил маркеры REPLACE (SEARCH: {len(s_marks)}, REPLACE: {len(r_marks)}). Пытаюсь извлечь код...\n", "log_info")

        block_rx = re.compile(
            r'^[ \t]*<{5,12}(?:\s*SEARCH)?[^\n]*\n'
            r'(.*?)'
            r'^[ \t]*={5,12}[ \t]*\n'
            r'(.*?)'
            r'(?:^[ \t]*>{5,12}(?:\s*REPLACE)?[^\n]*\n?|\n?[ \t]*```[ \t]*\n?(?=^[ \t]*<{5,12}|\Z)|(?=^[ \t]*<{5,12})|\Z)',
            re.DOTALL | re.MULTILINE | re.IGNORECASE
        )
        file_rx = re.compile(r'(?:FILE|#\s*===\s*FILE)\s*:\s*([^\n\r`*#]+)', re.IGNORECASE)
        ext_pat = "|".join(e.lstrip(".") for e in CODE_EXTS)
        bare_path_rx = re.compile(rf'([A-Za-z0-9_./\\-]+\.(?:{ext_pat}))\b', re.IGNORECASE)

        blocks = []
        seen_blk_keys = set()
        prev_end = 0
        for m in block_rx.finditer(raw_clip):
            prefix_chunk = raw_clip[max(prev_end, m.start() - 400):m.start()]
            f_matches = file_rx.findall(prefix_chunk)
            hint_file = f_matches[-1].strip() if f_matches else ""
            search_body, replace_body = m.group(1), m.group(2)

            # Если ИИ написал FILE: первой строкой внутри SEARCH или REPLACE (даже внутри <!-- ... --> или @* ... *@)
            if not hint_file and re.match(r'^\s*(?://|#|<!--|@\*)?\s*FILE\s*:', search_body, re.IGNORECASE):
                first_ln, _, rest_s = search_body.lstrip().partition('\n')
                fm = file_rx.search(first_ln)
                if fm:
                    hint_file = re.sub(r'(-->|\*@)\s*$', '', fm.group(1)).strip()
                    search_body = rest_s
            if not hint_file and not search_body.strip() and re.match(r'^\s*(?://|#|<!--|@\*)?\s*FILE\s*:',
                                                                      replace_body, re.IGNORECASE):
                first_ln, _, rest_r = replace_body.lstrip().partition('\n')
                fm = file_rx.search(first_ln)
                if fm:
                    hint_file = re.sub(r'(-->|\*@)\s*$', '', fm.group(1)).strip()
                    replace_body = rest_r
            if hint_file:
                hint_file = re.sub(r'(-->|\*@)\s*$', '', hint_file).strip()

            blk_key = (hint_file.casefold(), search_body.strip(), replace_body.strip())
            if blk_key not in seen_blk_keys:
                seen_blk_keys.add(blk_key)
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

        applied, already, failed, log_entries, failed_files, fail_reasons = 0, 0, 0, [], set(), []
        if switched_to:
            log_entries.append((f"🔀 АВТО-ПЕРЕКЛЮЧЕНИЕ ВКЛАДКИ ПРОЕКТА НА: [{switched_to}]\n", "log_info"))

        if blocks:
            log_entries.append((f"⚡ ПРИМЕНЕНИЕ БЛОКОВ SEARCH/REPLACE ({len(blocks)} шт.)\n", "log_head"))
            proj_name = os.path.basename(self.active_project.rstrip("/\\")) if self.active_project else ""

            # Находим настоящую папку проекта (где лежит .csproj / Program.cs) напрямую на диске и в кэше
            root_has_csproj = any("/" not in k and k.endswith(".csproj") for k in files_content)
            code_root_prefix = ""
            if not root_has_csproj and self.active_project:
                csproj_dirs = sorted({os.path.dirname(k).replace('\\', '/') for k in files_content if k.endswith(".csproj") and "/" in k})
                if csproj_dirs:
                    code_root_prefix = csproj_dirs[0]
                elif proj_name and os.path.isdir(os.path.join(self.active_project, proj_name)):
                    sub_p = os.path.join(self.active_project, proj_name)
                    if any(f.endswith(".csproj") or f == "Program.cs" for f in os.listdir(sub_p)):
                        code_root_prefix = proj_name

            # Авто-перенос: если в корне решения (.sln) ранее случайно создались папки Filters/Services/Models/Views/Areas — переносим их внутрь проекта!
            if code_root_prefix and self.active_project:
                stray_folders = ("Filters", "Services", "ViewModels", "Models", "Controllers", "Views", "Areas", "Middleware", "Data", "Migrations")
                for sf in stray_folders:
                    wrong_dir = os.path.join(self.active_project, sf)
                    if os.path.isdir(wrong_dir) and sf.casefold() != code_root_prefix.casefold():
                        for r_root, _, r_files in os.walk(wrong_dir, topdown=False):
                            for rf in r_files:
                                w_file = os.path.join(r_root, rf)
                                rel_in_sln = os.path.relpath(w_file, self.active_project).replace('\\', '/')
                                right_rel = f"{code_root_prefix}/{rel_in_sln}"
                                right_abs = os.path.join(self.active_project, right_rel)
                                try:
                                    os.makedirs(os.path.dirname(right_abs), exist_ok=True)
                                    if not os.path.exists(right_abs):
                                        with open(w_file, 'r', encoding='utf-8') as src_f:
                                            c_data = src_f.read().replace('\r\n', '\n')
                                        with open(right_abs, 'w', encoding='utf-8') as dst_f:
                                            dst_f.write(c_data)
                                        files_content[right_rel] = c_data
                                        self.files_cache[right_rel] = c_data
                                    os.remove(w_file)
                                    files_content.pop(rel_in_sln, None)
                                    self.files_cache.pop(rel_in_sln, None)
                                except Exception:
                                    pass
                            try:
                                os.rmdir(r_root)
                            except Exception:
                                pass

            for i, (hint_file, search, replace) in enumerate(blocks, 1):
                s_clean, r_clean = search.strip(), replace.strip()
                hint = hint_file.strip().strip('`*# ').replace('\\', '/').lstrip('./') if hint_file else None

                # Если SEARCH пустой и FILE: не захватился — вычисляем путь из namespace и имени класса C#
                if not s_clean and not hint and r_clean:
                    m_ns = re.search(r'\bnamespace\s+([A-Za-z0-9_.]+)', r_clean)
                    # Ищем именно главный class/interface, а не вспомогательный record в начале файла
                    m_cl = re.search(r'\b(?:class|interface|struct)\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean) or re.search(r'\brecord\s+([A-Za-z_][A-Za-z0-9_]*)', r_clean)
                    if m_cl:
                        cls_n = m_cl.group(1)
                        if m_ns:
                            ns_parts = m_ns.group(1).split('.')
                            if proj_name and ns_parts[0].casefold() == proj_name.casefold():
                                ns_parts = ns_parts[1:]
                            hint = "/".join(ns_parts + [f"{cls_n}.cs"]) if ns_parts else f"{cls_n}.cs"
                        else:
                            hint = f"{cls_n}.cs"

                # Всегда привязываем путь к папке проекта (.csproj), чтобы файлы и папки ложились строго в проект!
                if hint:
                    if code_root_prefix and not hint.casefold().startswith(code_root_prefix.casefold() + "/"):
                        hint = f"{code_root_prefix}/{hint}"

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

                # УМНЫЙ ФОЛБЭК ДЛЯ КАРТЫ ПРОЕКТА: если ИИ указал только сигнатуру метода в SEARCH (или угадал тело метода)
                if not found_in and s_clean and r_clean:
                    sig_cand = next((l.strip() for l in s_clean.split('\n') if
                                     l.strip() and not l.strip().startswith(('[', '//', '#'))), "")
                    m_sig = re.match(
                        r'^(?:(?:public|private|protected|internal|static|virtual|override|async|sealed|new)\s+)+'
                        r'(?:[A-Za-z_][A-Za-z0-9_<>,\.\[\]\?\s]*\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(',
                        sig_cand
                    )
                    if m_sig:
                        sig_prefix = m_sig.group(0)
                        for fname in ([hint] if (hint and hint in files_content) else order):
                            f_lines = files_content[fname].split('\n')
                            for l_idx, f_ln in enumerate(f_lines):
                                if sig_prefix in f_ln:
                                    end_b = find_brace_block_end(f_lines, l_idx)
                                    st_b = l_idx
                                    while st_b > 0 and f_lines[st_b - 1].strip().startswith('['):
                                        st_b -= 1
                                    orig_indent = f_lines[l_idx][:len(f_lines[l_idx]) - len(f_lines[l_idx].lstrip())]
                                    adj_r = reindent_code(r_clean, orig_indent)
                                    s_clean = '\n'.join(f_lines[st_b:end_b])
                                    files_content[fname] = '\n'.join(
                                        f_lines[:st_b] + adj_r.split('\n') + f_lines[end_b:])
                                    r_clean = adj_r
                                    found_in = fname
                                    break
                            if found_in:
                                break

                # Если это .cshtml/.razor файл и ИИ прислал новый код View целиком в REPLACE
                if not found_in and hint and hint in files_content and hint.endswith(('.cshtml', '.razor')):
                    if r_clean.startswith(
                            ('@model', '@page', '@using', '@{', '<!DOCTYPE', '<div', '<section')) and r_clean.count(
                            '\n') >= 5:
                        s_clean = files_content[hint]
                        files_content[hint] = r_clean + '\n'
                        found_in = hint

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
                        diag_reason = self._diagnose_failure(hint, s_clean, r_clean, files_content)
                        fail_reasons.append(f"{hint or f'блок #{i}'}: {diag_reason}")
                        log_entries.append((f"❌ #{i} {f'[{hint}] ' if hint else ''}— НЕ ПРИМЕНЕН!\n", "log_err"))
                        log_entries.append((f"   ↳ Причина: {diag_reason}\n", "log_reason"))
        else:
            all_defs = [d for blk in extract_code_blocks_from_text(raw_clip) for d in extract_definitions_from_snippet(blk)]
            if not all_defs:
                now_t = datetime.now().strftime("%H:%M:%S")
                self.log_write(f"\n🕒 [{now_t}] ❌ В буфере нет ни блоков SEARCH/REPLACE, ни классов/функций.\n", "log_err")
                res_empty = {"applied": 0, "already": 0, "failed": 1, "errors": ["В ответе нет ни блоков SEARCH/REPLACE, ни классов/функций."]}
                if self._autopilot_running and self._autopilot_phase == "waiting_ai":
                    self._autopilot_on_apply_finished(res_empty)
                return res_empty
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
                    fail_reasons.append(f"{d['kind']} {d['name']} не найден в проекте")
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

        commit_title, commit_desc, has_ai_commit = self._extract_commit_message(raw_clip, self.modified_files, applied)

        if self.modified_files:
            self.last_ai_commit_title = commit_title
            self.last_ai_commit_desc = commit_desc
            # Обновляем метку времени .csproj, чтобы Visual Studio мгновенно увидела все новые папки и .cs файлы!
            for k in files_content:
                if k.endswith(".csproj"):
                    try:
                        os.utime(os.path.join(self.active_project, k), None)
                    except Exception:
                        pass
            self._append_to_changes_file(applied, failed, commit_title=commit_title, commit_desc=commit_desc)

        now_t = datetime.now().strftime("%H:%M:%S")
        if self.log_box.get("1.0", tk.END).strip():
            self.log_write("\n" + "═" * 70 + "\n", "log_head")
        self.log_write(f"🕒 [{now_t}] 📊 ИТОГ: Изменено: {applied} | Уже были: {already} | Ошибок: {failed} | Записано в {CHANGES_LOG_FILE}\n", "log_head")
        if has_ai_commit:
            self.log_write(f"📝 Коммит от ИИ: {commit_title}\n", "log_info")
            if commit_desc:
                self.log_write(f"   ↳ {commit_desc}\n", "log_reason")
        self.log_write(f"🟢 Измененные файлы: {', '.join(sorted(self.modified_files)) or 'нет'}\n", "log_ok")
        if failed_files:
            self.log_write(f"🔴 Файлы с ошибками: {', '.join(sorted(failed_files))}\n", "log_err")
        self.log_write("-" * 70 + "\n", "log_head")
        for msg, tag in log_entries:
            self.log_write(msg, tag)

        if applied > 0:
            self._standalone_need_streak = 0
        self.reload_project()
        if self.file_diffs and not self._autopilot_running:
            self.open_changes_log_here()
        self.status_var.set(f"⚡ Применено: {applied} | Ошибок: {failed} | Сохранено в {CHANGES_LOG_FILE}")

        result_info = {
            "applied": applied,
            "already": already,
            "failed": failed,
            "errors": fail_reasons,
            "modified_files": sorted(self.modified_files),
            "commit_title": commit_title,
            "commit_desc": commit_desc,
        }

        if self._autopilot_running and self._autopilot_phase == "waiting_ai":
            self._autopilot_on_apply_finished(result_info)
        elif self.modified_files:
            self._add_pending_push_item(commit_title, commit_desc, sorted(self.modified_files))

        return result_info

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
        self.reload_project()
        self.log_write(f"\n↩️ ОТКАТ: возвращено файлов: {cnt} шт.\n", "log_info")


if __name__ == "__main__":
    app = AIBridgeApp()
    app.mainloop()