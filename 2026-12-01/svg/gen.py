#!/usr/bin/env python3
"""Inline SVG figures for personal-agent #1 (2026-12-01). Output: one-line SVG files per language."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import *
OUT = os.path.dirname(os.path.abspath(__file__))
COLS = [("OpenClaw 2026.11.12", BLUE), ("Hermes Agent 0.23.5", PURPLE), ("nanobot 0.4.2", GREEN), ("NanoClaw 2026.11.0", AMBER)]

def grid(lang, title, rows, foot, w=800, rowh=None):
    lw = 118; cw = (w - lw - 20) / 4; y0 = 50
    rowh = rowh or [46] * len(rows)
    h = y0 + 30 + sum(rowh) + 40
    b = [T(w / 2, 24, title, 14, "middle", True, 1)]
    for i, (name, col) in enumerate(COLS):
        x = 10 + lw + i * cw
        b += [R(x + 3, y0, cw - 6, 24, col, 0.18), T(x + cw / 2, y0 + 16, name, 11.5, "middle", True, 1)]
    y = y0 + 30
    for (label, cells), rh in zip(rows, rowh):
        b.append(T(12, y + 16, label, 11, bold=True, op=0.8))
        for i, cell in enumerate(cells):
            x = 10 + lw + i * cw; col = COLS[i][1]
            b.append(R(x + 3, y, cw - 6, rh - 4, col, 0.06))
            b += lines(x + 9, y + 15, cell, 10, 13.5, op=0.92)
        y += rh
    for j, f in enumerate(foot):
        b.append(T(12, y + 16 + j * 15, f, 9.8, op=0.65))
    return svg(w, h + 15 * (len(foot) - 1), title, b)

ARCH = {
 "cn": ("四个项目的骨架（2026-12-01 箱子实测）", [
   ("聊天渠道", [["33 个渠道插件", "多数用到时再装"], ["26 个平台插件"], ["19 个渠道，含飞书、", "钉钉、企业微信、QQ"], ["主干只有终端，其余", "用 /add-* skill 拷入"]]),
   ("常驻进程", [["Node gateway :18789", "启动约 10 秒"], ["Python gateway，", "首个 CLI 命令自动拉起"], ["Python gateway", "可装成 systemd 服务"], ["一个 Node 宿主进程", "不带自己的微服务"]]),
   ("agent 跑在哪", [["gateway 进程内", "外加 worker 池"], ["gateway / CLI 进程内"], ["gateway / CLI 进程内"], ["每个会话一个容器", "默认 Claude Agent SDK"]]),
   ("shell 跑在哪", [["宿主机，默认", "security=full ask=off"], ["宿主机，危险命令", "交互时弹确认"], ["宿主机，默认不限目录", "可选 bwrap"], ["容器里，只看得到", "显式挂载的目录"]]),
   ("记忆存哪", [["workspace 里的 Markdown", "+ SQLite 检索索引"], ["memories/ 两个文件", "有字符上限"], ["workspace 里的 Markdown", "+ history.jsonl"], ["groups/<组>/memory/", "Markdown，无向量库"]]),
   ("常驻内存", [["主进程 1,646 MB", "另有多个约 80 MB worker"], ["357 MB"], ["158 MB"], ["未测：箱子没有 Docker"]]),
  ], ["内存为 gateway 空闲时的 RSS，四个项目都接同一个本地 mock 模型服务。渠道数来自各自的 channels 列表或插件目录。"]),
 "en": ("The skeleton of each project (measured on the box, 2026-12-01)", [
   ("Chat channels", [["33 channel plugins,", "most installed on demand"], ["26 platform plugins"], ["19 channels, incl.", "Feishu, DingTalk, WeCom"], ["trunk ships terminal;", "others via /add-* skills"]]),
   ("Resident process", [["Node gateway :18789,", "about 10 s to start"], ["Python gateway, started", "by the first CLI command"], ["Python gateway,", "systemd unit optional"], ["one Node host process,", "no own microservices"]]),
   ("Where the agent runs", [["inside the gateway,", "plus a worker pool"], ["inside gateway or CLI"], ["inside gateway or CLI"], ["one container per session,", "Claude Agent SDK default"]]),
   ("Where shell runs", [["host; default", "security=full ask=off"], ["host; risky commands", "prompt when interactive"], ["host; no dir limit by", "default; bwrap optional"], ["in the container; sees", "only explicit mounts"]]),
   ("Where memory lives", [["Markdown in workspace", "+ SQLite search index"], ["two files in memories/", "with char limits"], ["Markdown in workspace", "+ history.jsonl"], ["groups/<group>/memory/", "Markdown, no vectors"]]),
   ("Resident memory", [["main process 1,646 MB", "+ several ~80 MB workers"], ["357 MB"], ["158 MB"], ["not measured: no Docker"]]),
  ], ["Memory is idle gateway RSS. All four pointed at the same local mock model server. Channel counts come from each channel list or plugin folder."]),
 "ja": ("四つのプロジェクトの骨格（2026-12-01 検証機で実測）", [
   ("チャット経路", [["チャネルプラグイン 33", "多くは必要時に導入"], ["プラットフォーム 26"], ["19 チャネル。Feishu、", "DingTalk、WeCom を含む"], ["本体は端末のみ。他は", "/add-* skill で追加"]]),
   ("常駐プロセス", [["Node gateway :18789", "起動に約 10 秒"], ["Python gateway。最初の", "CLI 実行で自動起動"], ["Python gateway", "systemd 登録も可"], ["Node のホスト 1 本", "独自マイクロサービスなし"]]),
   ("agent の実行場所", [["gateway プロセス内", "＋ worker プール"], ["gateway / CLI 内"], ["gateway / CLI 内"], ["セッションごとに 1 コンテナ", "既定は Claude Agent SDK"]]),
   ("shell の実行場所", [["ホスト。既定は", "security=full ask=off"], ["ホスト。危険コマンドは", "対話時に確認"], ["ホスト。既定で制限なし", "bwrap は任意"], ["コンテナ内。見えるのは", "明示マウントだけ"]]),
   ("記憶の置き場", [["workspace の Markdown", "＋ SQLite 検索索引"], ["memories/ の 2 ファイル", "文字数上限あり"], ["workspace の Markdown", "＋ history.jsonl"], ["groups/<グループ>/memory/", "Markdown、ベクトルなし"]]),
   ("常駐メモリ", [["本体 1,646 MB", "＋ 約 80 MB の worker 数本"], ["357 MB"], ["158 MB"], ["未計測：Docker なし"]]),
  ], ["メモリはアイドル時 gateway の RSS。四つとも同じローカル mock モデルに接続。チャネル数は各チャネル一覧かプラグインフォルダから数えた。"]),
}

CRON = {
 "cn": ("同一个「每分钟写一份日报」任务，在没配任何聊天渠道时的去向", [
   ("怎么建", [["openclaw cron add", "或 automations 工具"], ["hermes cron create", "或 cronjob_manage 工具"], ["agent 的 cron 工具"], ["ncl tasks create"]]),
   ("在哪个会话跑", [["isolated 会话", "system 40,851 字符"], ["全新会话，2 条消息", "前面加一段 cron 说明"], ["回到建它的那个会话", "消息数 6、8 往上涨"], ["独立的 system 会话"]]),
   ("结果发去哪", [["announce -> last", "上次用过的渠道"], ["origin：CLI 下写进", "那条对话的历史"], ["建任务时的渠道"], ["不自动发，prompt 里", "要写明发到哪"]]),
   ("实测结果", [["建的时候就提示 no route", "跑完：ok (not delivered)"], ["两次 completed"], ["每次 status=failed", "channel_disabled"], ["未测"]]),
  ], ["nanobot 的任务在终端里建，记下的渠道是 cli，而 cli 不是可投递的渠道，所以 agent 照跑、结果丢掉。"]),
 "en": ("One 'write a digest every minute' job, with no chat channel configured", [
   ("How it is made", [["openclaw cron add", "or the automations tool"], ["hermes cron create", "or cronjob_manage"], ["the agent's cron tool"], ["ncl tasks create"]]),
   ("Which session runs it", [["an isolated session,", "system 40,851 chars"], ["a fresh session, 2 msgs", "plus a cron preamble"], ["the session that made it;", "msg count grows 6, 8"], ["its own system session"]]),
   ("Where output goes", [["announce -> last,", "the last used channel"], ["origin: from CLI, a note", "in that chat's history"], ["the channel it was", "created from"], ["nowhere by default; the", "prompt names a target"]]),
   ("What happened", [["warned 'no route' at add;", "run: ok (not delivered)"], ["two runs completed"], ["every run status=failed", "channel_disabled"], ["not tested"]]),
  ], ["The nanobot job was created in the terminal, so its saved channel is cli. cli is not a deliverable channel: the turn runs and the result is dropped."]),
 "ja": ("同じ「毎分ダイジェストを書く」ジョブを、チャット経路なしで動かした結果", [
   ("作り方", [["openclaw cron add", "または automations ツール"], ["hermes cron create", "または cronjob_manage"], ["agent の cron ツール"], ["ncl tasks create"]]),
   ("実行セッション", [["isolated セッション", "system 40,851 文字"], ["新規セッション、2 件", "＋ cron 用の前置き"], ["作成元のセッションに戻る", "件数が 6、8 と増える"], ["専用の system セッション"]]),
   ("結果の送り先", [["announce -> last", "最後に使った経路"], ["origin。CLI ではその", "会話履歴にメモとして残る"], ["作成時の経路"], ["自動送信なし。prompt に", "送り先を書く"]]),
   ("実測", [["追加時に no route と警告", "実行後 ok (not delivered)"], ["2 回とも completed"], ["毎回 status=failed", "channel_disabled"], ["未検証"]]),
  ], ["nanobot のジョブは端末で作ったので保存された経路は cli。cli は送信先にならないため、ターンは走るが結果は捨てられる。"]),
}

def bars(lang):
    T_ = {"cn": ("每轮请求里的固定开销：system prompt 与工具 schema（字符）", "system prompt", "工具 schema", "首次（含 BOOTSTRAP）", "日常对话", "cron 任务", "对话", "cron", "同一个 mock 记录下的请求体。OpenClaw 首次对话带出生引导文件，引导结束后降到 47,318。"),
          "en": ("Fixed cost in every request: system prompt and tool schemas (chars)", "system prompt", "tool schemas", "first run (BOOTSTRAP)", "chat", "cron run", "chat", "cron", "Request bodies logged by the same mock. OpenClaw's first chat carries a bootstrap file and drops to 47,318 once it is gone."),
          "ja": ("毎リクエストの固定コスト：system prompt とツール schema（文字数）", "system prompt", "ツール schema", "初回（BOOTSTRAP 付き）", "通常の会話", "cron 実行", "会話", "cron", "同じ mock が記録したリクエスト本文。OpenClaw の初回は起動ガイドを含み、終わると 47,318 に下がる。")}[lang]
    data = [("OpenClaw", T_[3], 58034, 27131, BLUE), ("OpenClaw", T_[4], 47318, 27131, BLUE), ("OpenClaw", T_[5], 40851, 27131, BLUE),
            ("Hermes", T_[6], 8458, 30006, PURPLE), ("Hermes", T_[7], 10363, 31225, PURPLE), ("nanobot", T_[6], 3431, 21422, GREEN)]
    w, h = 780, 310; x0 = 170; scale = (w - x0 - 130) / 86000
    b = [T(w / 2, 24, T_[0], 14, "middle", True, 1)]
    for i, (n, sub, s, t, col) in enumerate(data):
        y = 50 + i * 34
        b += [T(12, y + 13, n, 11.5, bold=True, op=0.95), T(12, y + 26, sub, 9.5, op=0.65)]
        b += [R(x0, y, s * scale, 22, col, 0.55, 3), R(x0 + s * scale, y, t * scale, 22, col, 0.18, 3)]
        b.append(T(x0 + (s + t) * scale + 6, y + 15, f"{s:,} + {t:,}", 10, op=0.85, mono=True))
    y = 50 + len(data) * 34 + 8
    b += [R(x0, y, 14, 10, GRAY, 0.55, 2), T(x0 + 20, y + 9, T_[1], 10, op=0.8), R(x0 + 140, y, 14, 10, GRAY, 0.18, 2), T(x0 + 160, y + 9, T_[2], 10, op=0.8)]
    b.append(T(12, y + 32, T_[8], 9.8, op=0.65))
    return svg(w, h, T_[0], b)

for lang in ("cn", "en", "ja"):
    t, rows, foot = ARCH[lang]; open(f"{OUT}/arch-{lang}.svg", "w").write(grid(lang, t, rows, foot, rowh=[44, 44, 44, 44, 44, 44]))
    t, rows, foot = CRON[lang]; open(f"{OUT}/cron-{lang}.svg", "w").write(grid(lang, t, rows, foot, rowh=[44, 44, 44, 44]))
    open(f"{OUT}/prompt-{lang}.svg", "w").write(bars(lang))
print("ok")
