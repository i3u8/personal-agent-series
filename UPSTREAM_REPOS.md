# 上游源码与安装版本

实测时克隆或安装的第三方项目没有放进本仓库（它们合计约 2.4 GB，而且都能从上游按固定版本重新取得）。下表记录了每个副本的上游地址和精确提交 / 版本。

## 源码克隆（原 `src/`）

| 期次 | 本地路径 | 上游仓库 | 标签 | 提交 SHA | 本地改动 |
| --- | --- | --- | --- | --- | --- |
| 2026-12-01 | `src/openclaw` | https://github.com/openclaw/openclaw | v2026.11.12 | `d8f98b6c6bcc6296fef81a2347bf6121138738d6` | 无 |
| 2026-12-01 | `src/hermes-agent` | https://github.com/NousResearch/hermes-agent | v0.23.5 | `a428f5344f777ccafe389c79d5b09384abef1437` | 仅删除 27 个构建/前端产物文件（plugins 的 dashboard/dist、scripts/build），无代码修改 |
| 2026-12-01 | `src/nanobot` | https://github.com/HKUDS/nanobot | v0.4.2 | `0dc8679edcc6061fbcdf3de13c7e16000e9d1b65` | 无 |
| 2026-12-01 | `src/nanoclaw` | https://github.com/nanocoai/nanoclaw | v2026.11.0 | `3307c3e033ef3489705dfa5075553b5452baa7d9` | 无 |
| 2026-12-08 | `src/cowagent` | https://github.com/zhayujie/CowAgent | 2.3.0 | `9f59d0301ff5f66244dd027c3416208fd6c50213` | 仅删除 7 个文件 |
| 2026-12-08 | `src/hermes-agent` | https://github.com/NousResearch/hermes-agent | v0.23.6 | `a6d60eda2aa6d0bf59189a79647ca8e35600a141` | 仅删除 27 个构建/前端产物文件 |
| 2026-12-08 | `src/nanobot` | https://github.com/HKUDS/nanobot | v0.5.0 | `55265dcede0f97d79f2c68ad61aaa6164d4fe9b3` | 无 |
| 2026-12-08 | `src/qwenpaw` | https://github.com/agentscope-ai/QwenPaw | v2.3.0.post1 | `ee58cb1a64f2b21e825c525f73dc44bc7941edea` | 仅删除 4 个文件 |
| 2026-12-08 | `src/zeroclaw` | https://github.com/zeroclaw-labs/zeroclaw | v0.9.0 | `6c78ba59bce6a3d5079cf0c0310488770e264ad4` | 仅删除 12 个文件 |

取回示例：

```bash
git clone --depth 1 --branch v0.4.2 https://github.com/HKUDS/nanobot 2026-12-01/src/nanobot
```

## 包管理器安装（原 `tools/`）

| 期次 | 本地路径 | 安装方式 | 版本 | 锁定文件 |
| --- | --- | --- | --- | --- |
| 2026-12-01 | `tools/openclaw` | npm | openclaw 2026.11.12 | `2026-12-01/tools/openclaw/package.json`、`package-lock.json` |
| 2026-12-01 | `tools/hermes-venv` | uv venv，Python 3.14，从 `src/hermes-agent` 安装 | Hermes v0.23.5 | `2026-12-01/tools/hermes-venv.freeze.txt` |
| 2026-12-01 | `tools/nanobot-venv` | uv venv，Python 3.12 | nanobot-ai 0.4.2 | `2026-12-01/tools/nanobot-venv.freeze.txt` |
| 2026-12-08 | `tools/openclaw` | npm | openclaw 2026.12.4 | `2026-12-08/tools/openclaw/package.json`、`package-lock.json` |
| 2026-12-08 | `tools/hermes-venv` | uv venv，Python 3.14 | Hermes v0.23.6 | `2026-12-08/tools/hermes-venv.freeze.txt` |
| 2026-12-08 | `tools/nanobot-venv` | uv venv，Python 3.12 | nanobot-ai 0.5.0 | `2026-12-08/tools/nanobot-venv.freeze.txt` |
| 2026-12-08 | `tools/cow-venv` | uv venv，Python 3.12，从 `src/cowagent` 安装 | CowAgent 2.3.0 | `2026-12-08/tools/cow-venv.freeze.txt` |
| 2026-12-08 | `tools/qwenpaw-venv` | uv venv，Python 3.12 | qwenpaw 2.3.0.post1 | `2026-12-08/tools/qwenpaw-venv.freeze.txt` |
| 2026-12-08 | `tools/zeroclaw` | 官方 release 预编译二进制（zeroclaw、zerocode、zerorelay） | ZeroClaw v0.9.0 | `2026-12-08/tools/zeroclaw/SHA256SUMS`（官方校验和） |
| 2026-12-15 | `tools/oc-2026.12.4` | npm | openclaw 2026.12.4 | `2026-12-15/tools/oc-2026.12.4/package.json`、`package-lock.json` |
| 2026-12-15 | `tools/oc-2026.12.11` | npm | openclaw 2026.12.11 | `2026-12-15/tools/oc-2026.12.11/package.json`、`package-lock.json` |

`*.freeze.txt` 是用 `uv pip freeze` 从当时的虚拟环境导出的完整依赖清单。

## 站点构建 worktree（原 `2026-12-15/wt/`）

`2026-12-15/wt/` 是博客站点 [redreamality/redreamality.github.io](https://github.com/redreamality/redreamality.github.io) 在提交 `65b84f4dbee7e2302263733a62e1f9302287324f`（origin/master）上的干净 worktree，只用来验证文章能正常构建（日志见 `2026-12-15/logs/wt-build.log`、`wt-locale.log`），与实验本身无关，因此未收录。第 2 期的同类验证基于 `e1d4546`（见 `2026-12-08/logs/wt-build.log`）。
