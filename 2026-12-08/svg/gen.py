import sys; sys.path.insert(0, ".")
from helpers import *

TX = {
 "cn": dict(
  t1="个人微信通道（iLink）的消息往返", phone="你的微信（手机）", srv="腾讯 iLink 服务", srv2="ilinkai.weixin.qq.com",
  agent="agent 进程", agent2="CowAgent / nanobot / QwenPaw / ZeroClaw",
  s1="① 扫码：get_bot_qrcode → get_qrcode_status", s2="② 换到 bot_token，存在本机",
  s3="③ getupdates 长轮询（约 35 秒一轮）", s4="④ 新消息附带 context_token", s5="⑤ 调模型、跑工具",
  s6="⑥ sendmessage 必须带回 context_token", cron="定时任务主动推送：用最近一条消息的 context_token",
  cron2="用户 24 小时没说话 → 推送失败，等对方再发一条才恢复", nopub="出站连接，不需要公网 IP 或回调地址",
  model="模型 API"),
 "en": dict(
  t1="Round trip of a personal WeChat channel (iLink)", phone="Your WeChat (phone)", srv="Tencent iLink service", srv2="ilinkai.weixin.qq.com",
  agent="Agent process", agent2="CowAgent / nanobot / QwenPaw / ZeroClaw",
  s1="1. Scan: get_bot_qrcode -> get_qrcode_status", s2="2. Receive bot_token, stored locally",
  s3="3. getupdates long poll (~35 s per round)", s4="4. Each new message carries a context_token", s5="5. Call model, run tools",
  s6="6. sendmessage must echo the context_token", cron="Scheduled push reuses the context_token of the latest message",
  cron2="User silent for 24 h -> push fails until they send any message", nopub="Outbound only: no public IP or callback URL",
  model="Model API"),
 "ja": dict(
  t1="個人 WeChat チャネル（iLink）のメッセージ往復", phone="あなたの WeChat（スマホ）", srv="Tencent iLink サービス", srv2="ilinkai.weixin.qq.com",
  agent="エージェントプロセス", agent2="CowAgent / nanobot / QwenPaw / ZeroClaw",
  s1="① QR スキャン：get_bot_qrcode → get_qrcode_status", s2="② bot_token を受け取りローカルに保存",
  s3="③ getupdates ロングポーリング（1 回約 35 秒）", s4="④ 新着メッセージに context_token が付く", s5="⑤ モデル呼び出し・ツール実行",
  s6="⑥ sendmessage には context_token を返す", cron="定期タスクのプッシュは直近メッセージの context_token を使う",
  cron2="ユーザーが 24 時間無言 → 失敗。相手が何か送れば復帰", nopub="外向き接続のみ。公開 IP もコールバック URL も不要",
  model="モデル API"),
}

S = {
 "cn": dict(t="个人微信通道（iLink）的消息往返", cols=("你的微信（手机）", "腾讯 iLink 服务", "agent 进程"), host="ilinkai.weixin.qq.com",
   r=["① 要登录二维码（get_bot_qrcode）", "② 手机扫码、确认登录", "③ 返回 bot_token，agent 存在本机", "④ getupdates 长轮询，约 35 秒一轮", "⑤ 你发的消息到达，带 context_token", "⑥ 调模型、跑工具", "⑦ sendmessage，必须带回 context_token", "⑧ 回复出现在你的微信里"],
   cron="定时任务主动推送：沿用最近一条消息的 context_token", cron2="用户 24 小时没说话 → 推送失败，对方再发一条才恢复", nopub="只有出站连接，不需要公网 IP 或回调地址"),
 "en": dict(t="Round trip of a personal WeChat channel (iLink)", cols=("Your WeChat (phone)", "Tencent iLink service", "Agent process"), host="ilinkai.weixin.qq.com",
   r=["1. Ask for a login QR code (get_bot_qrcode)", "2. Scan with the phone and confirm", "3. bot_token comes back, stored locally", "4. getupdates long poll, ~35 s per round", "5. Your message arrives with a context_token", "6. Call the model, run tools", "7. sendmessage must echo the context_token", "8. The reply shows up in your WeChat"],
   cron="Scheduled push reuses the context_token of the latest message", cron2="User silent for 24 h -> push fails until they send any message", nopub="Outbound connections only: no public IP or callback URL"),
 "ja": dict(t="個人 WeChat チャネル（iLink）のメッセージ往復", cols=("あなたの WeChat（スマホ）", "Tencent iLink サービス", "エージェントプロセス"), host="ilinkai.weixin.qq.com",
   r=["① ログイン用 QR コードを要求（get_bot_qrcode）", "② スマホでスキャンして承認", "③ bot_token が返り、ローカルに保存", "④ getupdates ロングポーリング（1 回約 35 秒）", "⑤ あなたのメッセージが context_token 付きで届く", "⑥ モデル呼び出し・ツール実行", "⑦ sendmessage に context_token を返す", "⑧ 返信が WeChat に表示される"],
   cron="定期タスクのプッシュは直近メッセージの context_token を使う", cron2="ユーザーが 24 時間無言 → 失敗。何か送れば復帰", nopub="外向き接続のみ。公開 IP もコールバック URL も不要"),
}

def ilink(l):
    t = S[l]; W, H = 800, 450; b = [T(W/2, 24, t["t"], 14, "middle", True, 1)]
    px, sx, ax = 130, 400, 670
    for x, name, c in zip((px, sx, ax), t["cols"], (GREEN, BLUE, PURPLE)):
        b += [R(x-110, 40, 220, 40, c, 0.18, stroke=c), T(x, 64, name, 12.5, "middle", True, 1), L(x, 80, x, 340, 0.3, dash=True)]
    b.append(T(sx, 94, t["host"], 10, "middle", op=0.7, mono=True))
    # (y, from, to, label index, color); self step has from==to
    rows = [(116, ax, sx, 0, PURPLE), (146, px, sx, 1, GREEN), (176, sx, ax, 2, BLUE), (206, ax, sx, 3, PURPLE), (236, sx, ax, 4, BLUE), (266, ax, ax, 5, AMBER), (296, ax, sx, 6, PURPLE), (326, sx, px, 7, BLUE)]
    for y, x1, x2, i, c in rows:
        lab = t["r"][i]
        if x1 == x2:
            b += [R(x1-95, y-12, 190, 22, c, 0.2, stroke=c), T(x1, y+3, lab, 10.5, "middle")]
            continue
        b.append(A(x1, y, x2, y, c, 0.85))
        b.append(T((x1+x2)/2, y-6, lab, 10.5, "middle"))
    b += [R(20, 362, 760, 70, AMBER, 0.1, dash=True), T(32, 384, t["cron"], 11.5, bold=True), T(32, 403, t["cron2"], 11.5, fill=RED, op=1), T(32, 422, t["nopub"], 10.5, op=0.8)]
    return svg(W, H, t["t"], b)

C = {
 "cn": dict(t="部署成本：常驻内存 vs 每轮固定输入", m="空闲 RSS（MB，微信通道等待扫码）", p="每轮固定输入（千字符 = system prompt + 工具 schema）",
            d="安装体积（MB）", q="+每个通道 worker 约 49", oc="参照：OpenClaw 2026.12.4 网关 1,383–1,749 MB", zc="ZeroClaw 为单个二进制", note="同一台 16 GB Linux 机器、同一个本地 mock 模型；数字越小越省"),
 "en": dict(t="Deployment cost: resident memory vs fixed input per turn", m="Idle RSS (MB, WeChat channel waiting for scan)", p="Fixed input per turn (k chars = system prompt + tool schema)",
            d="Install size (MB)", q="+~49 per channel worker", oc="Reference: OpenClaw 2026.12.4 gateway 1,383-1,749 MB", zc="ZeroClaw is a single binary", note="Same 16 GB Linux host, same local mock model; smaller is cheaper"),
 "ja": dict(t="デプロイコスト：常駐メモリと 1 ターンあたりの固定入力", m="アイドル時 RSS（MB、WeChat チャネルはスキャン待ち）", p="1 ターンの固定入力（千文字 = system prompt + ツール schema）",
            d="インストールサイズ（MB）", q="+チャネル worker ごとに約 49", oc="参考：OpenClaw 2026.12.4 ゲートウェイ 1,383〜1,749 MB", zc="ZeroClaw は単一バイナリ", note="同じ 16 GB Linux マシン、同じローカル mock モデル。小さいほど軽い"),
}
DATA = [("CowAgent 2.3.0", GREEN, 76, 30.6, 318), ("nanobot 0.5.0", BLUE, 166, 23.7, 395), ("QwenPaw 2.3.0.post1", PURPLE, 271, 52.5, 1009), ("ZeroClaw 0.9.0", AMBER, 53, 63.7, 75)]

def cost(l):
    t = C[l]; W, H = 800, 480; b = [T(W/2, 24, t["t"], 14, "middle", True, 1)]
    panels = [(t["m"], 2, 400, "{:.0f}"), (t["p"], 3, 70, "{:.1f}k"), (t["d"], 4, 1100, "{:.0f}")]
    y0 = 50
    for pi, (head, idx, mx, fmt) in enumerate(panels):
        y = y0 + pi * 144 + (0 if pi == 0 else 0)
        b.append(T(20, y + 4, head, 11.5, bold=True, op=1))
        for i, row in enumerate(DATA):
            yy = y + 14 + i * 20; v = row[idx]; w = 520 * v / mx
            b += [T(165, yy + 11, row[0], 10.5, "end"), R(172, yy, w, 14, row[1], 0.55, rx=3), T(178 + w, yy + 11, fmt.format(v), 10.5, mono=True)]
            if idx == 2 and i == 2: b.append(T(220 + w, yy + 11, t["q"], 9.5, op=0.7))
            if idx == 4 and i == 3: b.append(T(220 + w, yy + 11, t["zc"], 9.5, op=0.7))
    b.append(T(172, 50 + 14 + 80 + 14, t["oc"], 10, op=0.9, fill=RED))
    b.append(T(W/2, H - 10, t["note"], 10, "middle", op=0.7))
    return svg(W, H, t["t"], b)

for l in ("cn", "en", "ja"):
    open(f"ilink-{l}.svg", "w").write(ilink(l)); open(f"cost-{l}.svg", "w").write(cost(l))
print("ok")
