# Personal Agent 系列：实测工作区

这里是 redreamality.com 博客 **「Personal Agent 开源项目」** 系列前三期的实测工作区：安装记录、隔离的运行沙盒、本地 mock 模型、脚本、原始日志、请求记录、截图、配图和文章草稿。读者可以用这些材料复现文章里的每一项实测。

| 期次 | 文章 | 测了什么 |
| --- | --- | --- |
| #1 · 2026-12-01 | [开源 Personal Agent 横评：OpenClaw、Hermes Agent、nanobot、NanoClaw 的记忆和定时任务实测](https://redreamality.com/blog/openclaw-hermes-nanobot-nanoclaw-personal-agents-compared/) | 横向比较 OpenClaw 2026.11.12、Hermes Agent 0.23.5、nanobot 0.4.2、NanoClaw 2026.11.0 的记忆（存储、注入、上限）和定时任务（运行会话、投递），附默认 shell 权限与系统提示大小 |
| #2 · 2026-12-08 | [开源 Personal Agent 实测：CowAgent、QwenPaw、ZeroClaw、nanobot 接微信飞书要多少功夫，常驻要多少资源](https://redreamality.com/blog/cowagent-qwenpaw-zeroclaw-nanobot-wechat-feishu-deploy-cost/) | CowAgent 2.3.0、QwenPaw 2.3.0.post1、ZeroClaw 0.9.0、nanobot 0.5.0 的个人微信 / 飞书通道接入与部署成本（安装体积、空闲内存、单轮耗时、每轮固定输入），顺带 nanobot / Hermes / OpenClaw 新版本 |
| #3 · 2026-12-15 | [OpenClaw 2026.12.11 实测：压缩改成任务状态检查点，升级回不去，定时任务被拦终于算失败](https://redreamality.com/blog/openclaw-2026-12-11-compaction-checkpoint-cron-upgrade/) | OpenClaw 2026.12.4 与 2026.12.11 的单项目对比：会话压缩（五段摘要 vs 九段检查点）、升级与回退、doctor --fix、备份、deny-all 下的定时任务、新会话请求体大小 |

## 实验方法（三期共通）

- **不调用真实大模型。** 每个 agent 都接到本地的 OpenAI 兼容 mock 服务（`mock/mock.py`），它实现 `/v1/chat/completions`，把每个请求体原样写入 `logs/req-<agent>.jsonl`。在最后一条 user 消息里写 `TOOL:<name> <json>`，mock 就返回对应的工具调用，这样可以确定性地触发 shell、写文件等动作。第 3 期的 mock 另外识别「Write the context checkpoint」，返回九段检查点（`2026-12-15/mock/checkpoint.md`），并用 `MOCK_GOOD_SUMMARY=1` 控制是否给 12.4 返回合格的五段摘要。
- **隔离 HOME。** 每个 agent 使用独立的 HOME，指向 `sb/<agent>/home`，不接触任何真实账号或凭证。各期的 `env.sh` 定义了包装函数（如 `oc`、`hm`、`nb`、`oc4`、`oc11`）。
- **配置里的密钥是占位符。** 模型 API key 一律是 `sk-mock-local` / `sk-mock` 之类的假值。OpenClaw 自动生成的本地网关 token 在公开前已替换为 `REDACTED_LOCAL_GATEWAY_TOKEN`，复现时让 OpenClaw 重新生成即可。
- **系统提示与工具 schema 的大小**由 `2026-12-01/measure.py` 从请求日志中统计。

## 目录结构

```
.
├── README.md
├── UPSTREAM_REPOS.md        # 第三方源码克隆、npm/uv 安装的上游地址、版本与提交 SHA
├── 2026-12-01/              # 第 1 期
├── 2026-12-08/              # 第 2 期
└── 2026-12-15/              # 第 3 期
```

每期目录里大致有这些内容：

| 路径 | 内容 |
| --- | --- |
| `NOTES.md` | 当期工作目录索引：选题、安装方式、mock 端口、日志说明 |
| `env.sh`、`*.sh`、`*.py` | 运行脚本（第 3 期有 `gw.sh` 启停网关、`run_trip.sh` 五轮对话 + 压缩、`run_cron.sh` 测试 deny-all 下的定时任务；第 2 期有 `tree_rss.sh` 统计进程树内存、`oc_lean_sample.sh`） |
| `mock/` | 本地 OpenAI 兼容 mock 模型 |
| `sb/` | 各 agent 的隔离 HOME 与运行后状态：配置文件、记忆文件、会话、定时任务、内部日志 |
| `logs/` | 安装日志、网关日志、命令输出、mock 请求记录 `req-*.jsonl`、站点构建验证日志 |
| `refs/` | 选题原始数据（候选项目与星数、release 说明、changelog、HN / X 搜索结果）、抓取到的系统提示全文 |
| `mcp/` | 第 2 期用到的演示 MCP server |
| `shots/` | 终端原始记录（`raw/`、`t/`）和渲染出的截图（png / webp） |
| `svg/` | 文章配图及生成脚本 `gen.py` |
| `draft/` | 三语文章草稿（cn / en / ja），`build_post.py` 把草稿与 SVG 拼装成站点文章 |
| `tools/` | npm 安装的 `package.json` / `package-lock.json`、各 Python 虚拟环境的依赖清单 `*-venv.freeze.txt`、ZeroClaw 官方校验和 |
| `render_term.py`、`ansi2png.py` | 把终端文本渲染成截图 |

## 没有收录的内容

为了让仓库保持精简、并且不公开任何凭证，以下内容没有放进来：

- **第三方源码克隆 `src/`**（约 2.4 GB）：上游地址、标签和提交 SHA 见 [UPSTREAM_REPOS.md](UPSTREAM_REPOS.md)。克隆里没有任何代码修改，只有少量被删除的构建产物文件。
- **Python 虚拟环境 `tools/*-venv`、npm 的 `node_modules/`**：可用锁定文件和依赖清单重建。
- **ZeroClaw 预编译二进制和下载包**（`tools/zeroclaw/`）：可从 [ZeroClaw v0.9.0 release](https://github.com/zeroclaw-labs/zeroclaw/releases/tag/v0.9.0) 重新下载，官方校验和保留在 `2026-12-08/tools/zeroclaw/SHA256SUMS`。
- **Hermes 在沙盒里下载的运行时、缓存与安装目录**（`sb/hermes/home/.hermes/{tools,cache,installs}`，约 570 MB）。
- **嵌套的 `.git` 目录**、`__pycache__`。
- **站点构建 worktree `2026-12-15/wt/`**：博客站点源码的一份检出，只用于验证构建。
- **凭证类文件**：OpenClaw 的 `credentials.sqlite`、`config-journal-fingerprint.key`、`*.seal`，ZeroClaw 的 `gateway-admin.token` 与 `.secret_key`，QwenPaw 的 `.qwenpaw.secret/`（含 master key），NSS 证书库，以及第 3 期的 OpenClaw 备份压缩包（内含上述凭证文件）。

## 复现步骤

以下命令假设仓库克隆在 `/workspace/personal-agent-series`，脚本里写死了这个路径；放在别处时先改 `env.sh` 和脚本中的路径。需要 Node.js（npm）、Python 3.12 / 3.14、[uv](https://docs.astral.sh/uv/) 和 git。

### 1. 取得代码

```bash
git clone https://github.com/redreamality/personal-agent-series
cd personal-agent-series
```

按 [UPSTREAM_REPOS.md](UPSTREAM_REPOS.md) 的表格，把对应版本的上游源码克隆到各期的 `src/`，或安装到 `tools/`。例如第 3 期：

```bash
cd 2026-12-15
mkdir -p tools/oc-2026.12.4 tools/oc-2026.12.11
(cd tools/oc-2026.12.4  && npm install)                   # openclaw 2026.12.4
(cd tools/oc-2026.12.11 && npm install)                   # openclaw 2026.12.11
```

Python 项目示例（第 1 期 nanobot）：

```bash
cd 2026-12-01
uv venv --python 3.12 tools/nanobot-venv
uv pip install --python tools/nanobot-venv/bin/python -r tools/nanobot-venv.freeze.txt
```

Hermes 从源码安装：

```bash
git clone --depth 1 --branch v0.23.5 https://github.com/NousResearch/hermes-agent src/hermes-agent
uv venv --python 3.14 tools/hermes-venv
(cd src/hermes-agent && uv sync --frozen)   # 或按 freeze 清单安装到 tools/hermes-venv
```

### 2. 启动 mock 模型

```bash
cd 2026-12-01
MOCK_PORT=8794 MOCK_LOG=logs/req-openclaw.jsonl python3 mock/mock.py &
```

各 agent 使用的端口：第 1 期 hermes 8792、nanobot 8793、openclaw 8794；第 3 期 12.4 用 8815、12.11 用 8816。

### 3. 配置并运行 agent

`sb/<agent>/home` 里保留了当时的配置（模型指向 mock，本地网关 token 已脱敏）。用 `source env.sh` 加载包装函数后，即可按 `logs/` 中记录的命令顺序重跑。例如第 3 期：

```bash
cd 2026-12-15
source env.sh
./gw.sh start oc4
./run_trip.sh oc4 trip2        # 五轮对话后执行 sessions compact
./run_cron.sh oc4              # deny-all 下运行 isolated 定时任务
./gw.sh stop oc4
```

对照 `logs/oc4-trip2.txt`、`logs/oc4-cron-deny.txt` 等原始输出，以及 `logs/req-oc4.jsonl` 里的请求体，就能核对文章中的调用次数、字符数与结果。

### 4. 重新生成截图与配图

```bash
python3 render_term.py ...     # 终端文本 -> png（参数见脚本）
python3 svg/gen.py             # 生成三语 SVG 配图
python3 build_post.py <站点仓库路径>   # 把 draft/ 与 svg/ 拼装成站点文章
```

## 许可

本仓库中的实验脚本、日志、截图与草稿由 redreamality 发布，供读者复现文章实验。第三方项目的源码与二进制未包含在内，其许可以各自上游仓库为准。
