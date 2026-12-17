# Personal Agent 系列 #3（2026-12-15）工作目录索引
slug：openclaw-2026-12-11-compaction-checkpoint-cron-upgrade
选题：OpenClaw 2026.12.4 → 12.11 单项目深测（其余项目本周均为补丁版或无新版）。
草稿 draft/{cn,en,ja}.md（占位符 {{SLUG}} / {{SVG_COMPACTION}} / {{SVG_UPGRADE}}）；python3 build_post.py [仓库路径] 拼装进仓库并复制 shots/*.webp（7 张）。
SVG：svg/gen.py → svg/{compaction,upgrade}-{cn,en,ja}.svg。截图：shots/t/*.txt（终端原文整理）→ render_term.py → shots/*.png → PIL 转 webp。
安装：tools/oc-2026.12.4、tools/oc-2026.12.11（npm，未批准 install scripts）；env.sh 里 oc4/oc11/upg 包装函数；独立 HOME：sb/oc4、sb/oc11、sb/upg（gateway 自动迁移）、sb/upg2（doctor --fix）；备份归档 sb/2026-12-15T09-28-16*.tar.gz。
mock：mock/mock.py（OpenAI 兼容，记录请求体；检测「Write the context checkpoint」回九段检查点 mock/checkpoint.md；MOCK_GOOD_SUMMARY=1 时给 12.4 合格五段摘要），端口 8815(12.4)/8816(12.11)。请求日志 logs/req-oc{4,11}.jsonl。
gw.sh start|stop oc4|oc11；run_trip.sh（五轮对话 + sessions compact）；run_cron.sh（deny-all 下 cron run）。
关键日志：logs/oc4-trip2.txt（不守格式→degraded）、oc4-trip3.txt（守格式）、oc11-trip2.txt（守格式）、oc11-compact-fail-format.txt（不守格式→拒绝）、upg.txt / upg-gw.txt / upg2-doctor.txt / rollback.txt / oc4-backup.txt、oc4-cron-deny.txt / oc11-cron-deny2.txt。
refs/：release 列表与 changelog（cl-12.*.md）、candidates-raw.tsv、hn.txt、x-search.txt、prompt-size.txt、compaction-stats.txt、检查点/摘要原文。
验证：wt/（origin/master 65b84f4 干净 worktree，仅放入本期 3 md + assets）build 2221 页，locale-links 0 死链；日志 logs/wt-build.log、logs/wt-locale.log。未 commit、未 push。
进程：所有 gateway 与 mock 已停止。
