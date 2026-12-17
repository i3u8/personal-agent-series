# Personal Agent 系列 #1（2026-12-01）工作目录索引

成稿 slug：`openclaw-hermes-nanobot-nanoclaw-personal-agents-compared`
仓库文件：`/workspace/redreamality.github.io/src/content/blog-{cn,en,ja}/<slug>.md`，图片 `public/assets/<slug>/`（未提交）。
台账：`/workspace/blog-pipeline/series/personal-agent.md`。

## 选题
- 候选与星数：`refs/candidates-raw.tsv`（gh api，2026-12-01 ~09:05 CST），HN：`refs/hn.txt`，Reddit 被拦（`refs/reddit.txt`）。
- 选中：OpenClaw v2026.11.12、Hermes Agent v0.23.5、nanobot v0.4.2、NanoClaw v2026.11.0。
- 维度：记忆、定时任务；附默认 shell 权限、多 bot。

## 安装（全部隔离 HOME，未用任何真实凭证）
- `env.sh`：`oc` / `hm` / `nb` 三个包装函数，HOME 指向 `sb/<name>/home`。
- OpenClaw：`tools/openclaw`（npm，npm 11 跳过 4 个 install script，未批准，照常可用）。日志 `logs/install-openclaw.log`、`logs/openclaw-onboard.txt`、`logs/openclaw-gateway.log`。
- Hermes：`src/hermes-agent` + `tools/hermes-venv`（Python 3.14，`uv sync --frozen`；`uv pip install -e` 因 pillow 冲突失败）。
- nanobot：`tools/nanobot-venv`（Python 3.12，`nanobot-ai==0.4.2`），网关日志 `logs/nanobot-gateway.log`。
- NanoClaw：`src/nanoclaw`，pnpm install + 测试（`logs/nanoclaw-install.log`、`logs/nanoclaw-test.log`：5239 过 / 4 败，败因箱子根目录 /node_modules）。箱子无 Docker，没真跑。

## Mock 模型
- `mock/mock.py`：OpenAI 兼容 `/v1/chat/completions`，记录每个请求体到 `logs/req-<agent>.jsonl`；末尾 user 消息里写 `TOOL:<name> <json>` 时返回对应工具调用。
- 端口：hermes 8792、nanobot 8793、openclaw 8794（8791 被箱子上别的服务占用）。
- `measure.py`：从请求日志算 system prompt 字数、工具数、schema 大小。OpenClaw 系统提示全文 `refs/openclaw-system-prompt.txt`。

## 截图与图
- 原始终端记录 `shots/raw/`，整理后 `shots/t/`，渲染 `render_term.py` / `ansi2png.py` → `shots/*.png|webp`（6 张）。
- SVG：`svg/gen.py` → `svg/{arch,prompt,cron}-{cn,en,ja}.svg`。
- 草稿：`draft/{cn,en,ja}.md`（含占位符），`build_post.py` 拼装进仓库。
- 站点构建日志：`logs/site-build.log`、`logs/locale-check.log`。
