import sys; sys.path.insert(0, ".")
from helpers import *

C = {
 "cn": dict(
  t="OpenClaw 压缩：12.4 的摘要 vs 12.11 的任务状态检查点",
  l="2026.12.4（safeguard 摘要）", r="2026.12.11（任务状态检查点）",
  l1=["单独发一个摘要请求：不带工具，换成摘要专用 system", "5 个标题：Decisions / Open TODOs /", "Constraints/Rules / Pending user asks /", "Exact identifiers"],
  l2=["另附：拆分回合的前缀摘要", "另附：确定性记录（用户原话、", "高频标识符），不经模型"],
  l3=["质量审计不过 → 重试（maxRetries）", "仍不过 → 写入「degraded」摘要，", "会话照样可用，但细节可能丢"],
  r1=["warm：在下一次请求末尾追加检查点指令，", "前缀和工具不变，能吃到 prompt cache", "装不下才改发 cold 请求"],
  r2=["9 个标题：Goal / Pending asks / In progress /", "Next / Done / Decisions / Constraints /", "Exact identifiers / Unverified；预算 6,000 token"],
  r3=["模型只写 [m:n] 引用，OpenClaw 把", "被引用的用户原话逐字贴回去", "再压缩时在旧检查点上原地更新"],
  r4=["缺标题 / 引用不存在 / 超预算 → 重写一次", "→ cold 请求再来一轮 → 仍失败：", "什么都不写，历史保持原样"],
  m="实测（同一 mock 模型、同一段 5 轮对话）", m1="守格式：12.4 调 2 次模型；12.11 调 1 次", m2="不守格式：12.4 调 6 次，写入 degraded 摘要；12.11 调 4 次，拒绝压缩"),
 "en": dict(
  t="OpenClaw compaction: the 12.4 summary vs the 12.11 task-state checkpoint",
  l="2026.12.4 (safeguard summary)", r="2026.12.11 (task-state checkpoint)",
  l1=["A separate request: no tools, its own summarizer system prompt", "5 headings: Decisions / Open TODOs /", "Constraints/Rules / Pending user asks /", "Exact identifiers"],
  l2=["Plus: a prefix summary for split turns", "Plus: a deterministic record (user", "messages, frequent identifiers), no model"],
  l3=["Quality audit fails -> retry (maxRetries)", "Still failing -> a 'degraded' summary is", "written; session works, details may be lost"],
  r1=["Warm: the checkpoint instruction is appended to", "the next request; same prefix and tools, so the", "prompt cache applies. Cold request only if it won't fit"],
  r2=["9 headings: Goal / Pending asks / In progress /", "Next / Done / Decisions / Constraints /", "Exact identifiers / Unverified; budget 6,000 tokens"],
  r3=["The model writes [m:n] citations; OpenClaw", "pastes the cited user messages back verbatim", "Later compactions update the checkpoint in place"],
  r4=["Missing heading / unknown citation / over budget", "-> one rewrite -> cold request, one more rewrite", "-> still failing: nothing written, history kept"],
  m="Measured (same mock model, same 5-turn conversation)", m1="Compliant model: 12.4 makes 2 model calls; 12.11 makes 1", m2="Non-compliant: 12.4 makes 6 calls and writes a degraded summary; 12.11 makes 4 and refuses"),
 "ja": dict(
  t="OpenClaw の圧縮：12.4 の要約と 12.11 のタスク状態チェックポイント",
  l="2026.12.4（safeguard 要約）", r="2026.12.11（タスク状態チェックポイント）",
  l1=["別の要約リクエスト。ツールなし、要約専用の system", "見出し 5 つ：Decisions / Open TODOs /", "Constraints/Rules / Pending user asks /", "Exact identifiers"],
  l2=["追加：分割ターンの前半要約", "追加：決定的な記録（ユーザー発言、", "頻出識別子）。モデルを通さない"],
  l3=["品質監査に落ちる → 再試行（maxRetries）", "それでも落ちる → 「degraded」要約を書き込む。", "セッションは使えるが細部が欠けうる"],
  r1=["warm：次のリクエスト末尾に指示を足すだけ。", "前置きとツールは同じなので prompt cache が効く", "収まらない時だけ cold リクエスト"],
  r2=["見出し 9 つ：Goal / Pending asks / In progress /", "Next / Done / Decisions / Constraints /", "Exact identifiers / Unverified。予算 6,000 token"],
  r3=["モデルは [m:n] で引用するだけ。引用された", "ユーザー発言は OpenClaw が原文のまま貼り戻す", "再圧縮では前回のチェックポイントをその場で更新"],
  r4=["見出し欠落 / 存在しない引用 / 予算超過 → 1 回書き直し", "→ cold リクエストでもう 1 回 → それでも失敗：", "何も書かず、履歴はそのまま"],
  m="実測（同じ mock モデル、同じ 5 ターンの会話）", m1="形式を守る：12.4 はモデル呼び出し 2 回、12.11 は 1 回", m2="守らない：12.4 は 6 回で degraded 要約を書く。12.11 は 4 回で圧縮を拒否"),
}

U = {
 "cn": dict(t="从 12.4 升到 12.11：哪一步是单向的",
  a="2026.12.4 的状态", a1=["openclaw.json 里有", "compaction.mode / qualityGuard", "contextLimits.postCompactionMaxChars", "state 库 schema 41"],
  b="先做：openclaw backup create", b1=["测试机上约 6 秒，", "归档 2.1 MB（含 5 个 SQLite 库）"],
  c="12.11 CLI（agent --local）", c1=["config is invalid，直接拒跑", "提示 openclaw doctor --fix"],
  d="12.11 gateway run", d1=["自动删掉退役的键", "state 库原地迁到 schema 42", "照常启动"],
  e="回退到 12.4", e1=["拒绝打开：schema 42 > 41", "只能还原升级前的备份"],
  n="迁移只删不还：回退代码不会把删掉的配置加回来"),
 "en": dict(t="Upgrading 12.4 -> 12.11: which step is one-way",
  a="2026.12.4 state", a1=["openclaw.json has", "compaction.mode / qualityGuard", "contextLimits.postCompactionMaxChars", "state DB at schema 41"],
  b="First: openclaw backup create", b1=["About 6 s on the test box,", "2.1 MB archive (5 SQLite DBs)"],
  c="12.11 CLI (agent --local)", c1=["'config is invalid', refuses to run", "points to openclaw doctor --fix"],
  d="12.11 gateway run", d1=["removes the retired keys itself", "migrates state DB to schema 42", "starts normally"],
  e="Roll back to 12.4", e1=["refuses: schema 42 > 41", "only a pre-upgrade backup helps"],
  n="Migrations only remove: reverting the code does not restore deleted settings"),
 "ja": dict(t="12.4 から 12.11 へ：どこが一方通行か",
  a="2026.12.4 の状態", a1=["openclaw.json に", "compaction.mode / qualityGuard", "contextLimits.postCompactionMaxChars", "state DB は schema 41"],
  b="先に：openclaw backup create", b1=["テスト機で約 6 秒、", "アーカイブ 2.1 MB（SQLite 5 個）"],
  c="12.11 CLI（agent --local）", c1=["config is invalid で実行拒否", "openclaw doctor --fix を案内"],
  d="12.11 gateway run", d1=["廃止キーを自動で削除", "state DB を schema 42 へ移行", "そのまま起動"],
  e="12.4 に戻す", e1=["開けない：schema 42 > 41", "更新前のバックアップを戻すしかない"],
  n="移行は削除のみ。コードを戻しても消えた設定は戻らない"),
}

def comp(lang):
    c = C[lang]; b = [T(400, 26, c["t"], 15, "middle", True, 1)]
    b += [R(20, 44, 370, 360, GRAY, 0.06, stroke=GRAY), T(205, 66, c["l"], 13, "middle", True, 1)]
    b += [R(410, 44, 370, 360, BLUE, 0.06, stroke=BLUE), T(595, 66, c["r"], 13, "middle", True, 1, fill=BLUE)]
    def blk(x, y, h, color, items):
        return [R(x, y, 346, h, color, 0.13, stroke=color)] + lines(x + 10, y + 19, items, 11, 16)
    b += blk(32, 80, 82, GRAY, c["l1"]); b += [A(205, 162, 205, 178)]
    b += blk(32, 180, 66, AMBER, c["l2"]); b += [A(205, 246, 205, 262)]
    b += blk(32, 264, 66, RED, c["l3"])
    b += blk(422, 80, 66, BLUE, c["r1"]); b += [A(595, 146, 595, 156)]
    b += blk(422, 158, 66, BLUE, c["r2"]); b += [A(595, 224, 595, 234)]
    b += blk(422, 236, 66, GREEN, c["r3"]); b += [A(595, 302, 595, 312)]
    b += blk(422, 314, 66, AMBER, c["r4"])
    b += [R(20, 418, 760, 76, PURPLE, 0.1, stroke=PURPLE), T(36, 440, c["m"], 12, bold=True, op=1)]
    b += [T(36, 462, "• " + c["m1"], 11.5), T(36, 482, "• " + c["m2"], 11.5)]
    return svg(800, 510, c["t"], b)

def upg(lang):
    u = U[lang]; b = [T(400, 26, u["t"], 15, "middle", True, 1)]
    def bx(x, y, w, h, color, head, items):
        return [R(x, y, w, h, color, 0.12, stroke=color), T(x + 10, y + 20, head, 12, bold=True, op=1)] + lines(x + 10, y + 40, items, 10.5, 15)
    b += bx(20, 50, 230, 104, GRAY, u["a"], u["a1"]); b += [A(250, 102, 280, 102)]
    b += bx(282, 62, 210, 80, GREEN, u["b"], u["b1"])
    b += [A(492, 90, 540, 70), A(492, 114, 540, 170)]
    b += bx(542, 40, 238, 66, RED, u["c"], u["c1"])
    b += bx(542, 130, 238, 82, BLUE, u["d"], u["d1"])
    b += [A(660, 212, 660, 238)]
    b += bx(542, 240, 238, 66, AMBER, u["e"], u["e1"])
    b += [L(387, 142, 387, 272, dash=True), A(387, 272, 540, 272, color=GREEN)]
    b += [T(20, 336, u["n"], 12, bold=True, op=0.9)]
    return svg(800, 350, u["t"], b)

for lang in ("cn", "en", "ja"):
    open(f"compaction-{lang}.svg", "w").write(comp(lang))
    open(f"upgrade-{lang}.svg", "w").write(upg(lang))
print("ok")
