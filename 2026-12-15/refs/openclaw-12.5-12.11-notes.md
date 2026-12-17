=================== v2026.12.5
## 2026.12.5

### Highlights

- **Gateway certificate renewals keep clients connected.** The Gateway keeps serving its last usable certificate while a replacement chain is not yet valid, has expired, or is not suitable for server authentication. (#212733, #212837, #212941, #213287, #213851, #213953; #212714, #212828, #212927, #213279, #213840, #213906) Thanks @daniel-lxs.
- **Tool permissions follow the session.** Direct Gateway requests, MCP Apps, ACP agents, and phone-call tools respect the policies of the sessions and agents that use them, and sandbox-required sessions stay off paired devices. (#213861, #214112, #214165, #212731, #212786, #214157, #214245) Thanks @joshavant and @obviyus.
- **WhatsApp honors conversation and sender limits.** Queued messages respect sender removal, message actions and group media honor conversation rules, and agent reactions cannot approve requests. (#214090, #213411, #213703, #212589) Thanks @joshavant and @eleqtrizit.
- **Resetting a session ends public sharing.** Existing public links stop sharing the reset session. (#212899) Thanks @joshavant.
- **Claude CLI timeouts no longer repeat tool work.** A timed-out turn that already started a tool does not fall back to another model and run the command again. (#206538) Thanks @stealthybear, @LiuwqGit, and @obviyus.
- **macOS Gateway restarts can recover from a stalled exit.** The service can restart when the old Gateway process gets stuck shutting down. (#213744) Thanks @daniel-lxs.
- **Linux reinstalls keep the Gateway running.** Rerunning the installer from a second npm prefix no longer leaves an active Gateway stopped. (#213976; #213949) Thanks @daniel-lxs.

- **Long-running sessions manage their context more reliably.** Context engines keep the active turn in view and can request compaction between tool calls. (#213850, #214743; #181640) Thanks @obviyus and @Yolo521-bot.

### Changes

### Fixes

- **Logs, support bundles, and backup checks.** Log text displays safely in the terminal, diagnostic archives redact credential arguments, and Git verification stays inside the backup restore target. (#212590, #213063, #212797) Thanks @eleqtrizit and @joshavant.
- **Child sessions stay closed to messages after their requester finishes.** A late message cannot reopen a child’s closed message wait. (#213880) Thanks @daniel-lxs.
- **Workboard cleans up workspaces after workers finish.** Cleanup waits for the Gateway run to settle and still retains workspaces with uncommitted changes. (#214703) Thanks @daniel-lxs.
- **Workspace and MCP App isolation.** Worker results stay inside their assigned staging area, and disconnected MCP Apps stay disconnected. (#212834, #212994) Thanks @joshavant.
- **Gateway startup and in-flight work.** HTTP and WebSocket tool calls return a retryable response until the Gateway is ready; finished child replies can reach their parent while new work is paused, and plugin reloads no longer interrupt chat turns that already started. (#212870, #212871, #209831, #213470; #212753) Thanks @daniel-lxs, @beenhero, @obviyus, @freeqaz-openai, @freeqaz, and @hannesrudolph.
- **Discord and Slack routing.** Discord thread actions respect destination rules, slash commands honor channel tool policy, and Slack events and commands stay with the agent bound to the conversation. (#213048, #213417, #213954) Thanks @joshavant.
- **Feishu routing and permissions.** Comment commands stay tied to their sender, and group messages reach their assigned agent. (#214100, #213632) Thanks @joshavant.
- **Scheduled messages, approvals, and busy channels.** Telegram cron sends no longer fail on an inherited reply target, Google Chat approval cards appear in the requesting space, Matrix rooms keep delivering readable messages after an unreadable event, and Buzz can keep replying when the message queue fills. (#213619, #214329, #213771, #213839; #213592) Thanks @SunnyShu0925, @etzelm, @obviyus, @alexph-dev, and @joshavant.
- **Model tool calls and replay.** Quantized DeepSeek V4.1 Flash retains reasoning across tool calls, Responses replay keeps tool results paired with their original calls, and Google Code Mode works from the first turn. (#213683, #213146, #212672; #213113) Thanks @etzelm, @daniel-lxs, @hkfires, and @obviyus.
- **Agent session reliability.** Compaction leaves room for its summary on tight context windows, embedded context engines get the runtime context they need before a turn, and Codex shutdown on Linux cleans up detached commands even when the launcher is slow to pause. (#214560, #214725, #213224; #213214) Thanks @obviyus and @daniel-lxs.
- **Container workers use Linux system certificates.** Workers can use the host CA bundle that OpenClaw detects automatically. (#213425; #206820) Authored by @steipete. Thanks @barnaby-coder.
- **Gateway updates and restarts.** Updates accept single-file settings that can be migrated, continue when the audit archive is full, and clean up retired plugin files. Restart checks use the installed service port. (#213939, #214133, #213967, #212809; #213844, #214053, #213950, #212802) Thanks @daniel-lxs, @shanselman, and @woodsender.

### Complete contribution record

This audited record covers the complete v2026.12.4..4dddb0518457b603d5466549a3bd87883b279d93 history: 58 in-range PRs + 0 retained seed-only PRs = 58 unique PRs. The grouped notes above prioritize user impact.

Shipped baseline exclusions: v2026.12.4 (1 PRs: #200801).

Canonical main history: a7bc2684ad06a502a482726ed02a16dbe5503574.

Validation only: #211351 stabilizes the Telegram test. The compaction (accd8f0cb418), Slack (ab1afa115ec8), and Google Chat (dd74aaa03d84) commits update tests or fixtures; the Feishu repair (e4ab52ff9eb6) updates the release-validation harness and its test. The Doctor updater test (68f8431602e9) isolates CLI database role selection from the shared test worker. The Dreaming Doctor baseline change (04791653a671) updates the upgrade-validation harness and its rollback test. #212250 changes only the SQLite member-role rollback test. None changes the shipped runtime.

#### Pull requests

- **PR #212552** Thanks @daniel-lxs.
- **PR #212146** Thanks @daniel-lxs.
- **PR #214090** Thanks @joshavant.
- **PR #213411** Thanks @joshavant.
- **PR #213703** Thanks @joshavant.
- **PR #212786** Thanks @obviyus.
- **PR #214157** Thanks @joshavant.
- **PR #212994** Thanks @joshavant.
- **PR #214165** Thanks @joshavant.
- **PR #212731** Thanks @obviyus.
- **PR #212834** Thanks @joshavant.
- **PR #214112** Thanks @obviyus.
- **PR #213048** Thanks @joshavant.
- **PR #213417** Thanks @joshavant.
- **PR #214100** Thanks @joshavant.
- **PR #213632** Thanks @joshavant.
- **PR #214133** Related #214053. Thanks @daniel-lxs and @woodsender.
- **PR #213976** Related #213949. Thanks @daniel-lxs.
- **PR #209831** Thanks @freeqaz-openai and @freeqaz.
- **PR #212871** Thanks @obviyus.
- **PR #212870** Related #212753. Thanks @daniel-lxs and @beenhero.
- **PR #213861** Thanks @joshavant.
- **PR #213839** Thanks @joshavant.
- **PR #212899** Thanks @joshavant.
- **PR #212589** Thanks @eleqtrizit.
- **PR #213954** Thanks @joshavant.
- **PR #214329** Thanks @obviyus.
- **PR #213619** Related #213592. Thanks @SunnyShu0925, @etzelm, @obviyus, and @alexph-dev.
- **PR #213771** Thanks @joshavant.
- **PR #212672** Thanks @obviyus.
- **PR #214245** Thanks @obviyus.
- **PR #213967** Related #213950. Thanks @daniel-lxs.
- **PR #213744** Thanks @daniel-lxs.
- **PR #212590** Thanks @eleqtrizit.
- **PR #213063** Thanks @joshavant.
- **PR #212797** Thanks @joshavant.
- **PR #213683** Thanks @etzelm.
- **PR #213146** Related #213113. Thanks @daniel-lxs and @hkfires.
- **PR #213470** Thanks @hannesrudolph.
- **PR #206538** Thanks @stealthybear, @LiuwqGit, and @obviyus.
- **PR #212733** Related #212714. Thanks @daniel-lxs.
- **PR #212837** Related #212828. Thanks @daniel-lxs.
- **PR #212941** Related #212927. Thanks @daniel-lxs.
- **PR #213287** Related #213279. Thanks @daniel-lxs.
- **PR #213851** Related #213840. Thanks @daniel-lxs.
- **PR #213953** Related #213906. Thanks @daniel-lxs.
- **PR #213224** Related #213214. Thanks @daniel-lxs.
- **PR #213425** Related #206820. Authored by @steipete. Thanks @barnaby-coder.
- **PR #212809** Related #212802. Thanks @daniel-lxs.
- **PR #213850** Related #181640. Thanks @obviyus and @Yolo521-bot.
- **PR #214725** Thanks @obviyus.
- **PR #214560** Thanks @obviyus.
- **PR #214743** Thanks @obviyus.
- **PR #213939** Related #213844. Thanks @daniel-lxs and @shanselman.
- **PR #211351** Thanks @daniel-lxs.
- **PR #214703** Thanks @daniel-lxs.
- **PR #213880** Thanks @daniel-lxs.
- **PR #212250** Thanks @daniel-lxs.

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.5
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.5.tgz
- integrity: `sha512-r6rvwp671JYaM61j1x00OnFmsrEVTCJHnMKD73QP6ysyTKAQ/o5wpY3gqyqlUxtgYtv0pbbTE7CwIwjzTQGZXw==`
- release SHA: `7dea2a3e6a26f18ffb892546843155b42ca26fb5`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.5/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/48026779321
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/47963265557
- full release validation: https://github.com/openclaw/openclaw/actions/runs/47989183545
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/48028793841
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/48031680436
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
=================== v2026.12.6
<!-- openclaw-release-publication:docs-v1 -->

## OpenClaw v2026.12.6

5,134 commits · 3,422 pull requests · 217 contributors

### Changes included in this release

The release notes and changelog contain the same content, presented in two formats:

- [Release notes](https://docs.openclaw.ai/releases/2026.12.6) — formatted for people.
- [Changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.6.md) — plain Markdown for AI agents and tools.

### Thanks

[@1052326311](https://github.com/1052326311) [@4140leal-cw](https://github.com/4140leal-cw) [@609NFT](https://github.com/609NFT) [@8294](https://github.com/8294) [@8bitsforge](https://github.com/8bitsforge) [@adembektas](https://github.com/adembektas) [@Aestheticdigitalstudio](https://github.com/Aestheticdigitalstudio) [@akishaha](https://github.com/akishaha) [@aleps001](https://github.com/aleps001) [@alex-babkin-architect](https://github.com/alex-babkin-architect) [@alexhgreen07](https://github.com/alexhgreen07) [@alexph-dev](https://github.com/alexph-dev) [@Alix-007](https://github.com/Alix-007) [@amolghate11-sketch](https://github.com/amolghate11-sketch) [@andris9](https://github.com/andris9) [@anmol0b](https://github.com/anmol0b) [@apps3000](https://github.com/apps3000) [@AS76](https://github.com/AS76) [@AXEG0](https://github.com/AXEG0) [@Bars92](https://github.com/Bars92) [@Baumus](https://github.com/Baumus) [@bek91](https://github.com/bek91) [@beru-ant-king](https://github.com/beru-ant-king) [@BLVCK971](https://github.com/BLVCK971) [@bodapatisaikrishna](https://github.com/bodapatisaikrishna) [@boeingchoco](https://github.com/boeingchoco) [@boycez](https://github.com/boycez) [@brainmonger](https://github.com/brainmonger) [@brandon-julio-t](https://github.com/brandon-julio-t) [@brandonulrich](https://github.com/brandonulrich) [@Canvinus](https://github.com/Canvinus) [@CassieMei](https://github.com/CassieMei) [@ccclucky](https://github.com/ccclucky) [@chelsealong](https://github.com/chelsealong) [@chessing234](https://github.com/chessing234) [@chrislro](https://github.com/chrislro) [@colinhacks](https://github.com/colinhacks) [@coygeek](https://github.com/coygeek) [@crwvrosenblum](https://github.com/crwvrosenblum) [@daniel-lxs](https://github.com/daniel-lxs) [@dankarization](https://github.com/dankarization) [@davidchyi-beep](https://github.com/davidchyi-beep) [@davidcittadini](https://github.com/davidcittadini) [@Davidnovarro](https://github.com/Davidnovarro) [@Dazlarus](https://github.com/Dazlarus) [@digitalfrost84](https://github.com/digitalfrost84) [@DonnieFi](https://github.com/DonnieFi) [@DougButdorf](https://github.com/DougButdorf) [@ederign](https://github.com/ederign) [@ekinnee](https://github.com/ekinnee) [@eleqtrizit](https://github.com/eleqtrizit) [@EnesKartal](https://github.com/EnesKartal) [@ensignwesley](https://github.com/ensignwesley) [@ericcaiwx-star](https://github.com/ericcaiwx-star) [@ericcurtin](https://github.com/ericcurtin) [@erusev](https://github.com/erusev) [@etzelm](https://github.com/etzelm) [@fangerya](https://github.com/fangerya) [@fonchaves](https://github.com/fonchaves) [@fray-ai](https://github.com/fray-ai) [@freeqaz](https://github.com/freeqaz) [@freeqaz-openai](https://github.com/freeqaz-openai) [@fubarfu](https://github.com/fubarfu) [@fuller-stack-dev](https://github.com/fuller-stack-dev) [@Fuma2013](https://github.com/Fuma2013) [@galiniliev](https://github.com/galiniliev) [@garrytan](https://github.com/garrytan) [@Geokec](https://github.com/Geokec) [@gimyeongha](https://github.com/gimyeongha) [@gisk0](https://github.com/gisk0) [@Glucksberg](https://github.com/Glucksberg) [@hannesrudolph](https://github.com/hannesrudolph) [@hannnnn-l](https://github.com/hannnnn-l) [@Heetisk](https://github.com/Heetisk) [@hehuang139](https://github.com/hehuang139) [@HeMiaolin](https://github.com/HeMiaolin) [@holgergruenhagen](https://github.com/holgergruenhagen) [@honki12345](https://github.com/honki12345) [@howlback-daemon](https://github.com/howlback-daemon) [@hsajags-sudo](https://github.com/hsajags-sudo) [@huangpufan](https://github.com/huangpufan) [@hubofvalley](https://github.com/hubofvalley) [@hummusonrails](https://github.com/hummusonrails) [@huwei-xydt](https://github.com/huwei-xydt) [@IsaiahStapleton](https://github.com/IsaiahStapleton) [@JacksonWong](https://github.com/JacksonWong) [@jacobtomlinson](https://github.com/jacobtomlinson) [@jalehman](https://github.com/jalehman) [@JamieJ5926](https://github.com/JamieJ5926) [@jarvis-mns1](https://github.com/jarvis-mns1) [@jason-allen-oneal](https://github.com/jason-allen-oneal) [@jaxonparrott](https://github.com/jaxonparrott) [@jaywillingham](https://github.com/jaywillingham) [@jayzhou2309](https://github.com/jayzhou2309) [@jb510](https://github.com/jb510) [@JGSphaela](https://github.com/JGSphaela) [@jhjaggars](https://github.com/jhjaggars) [@JIRBOY](https://github.com/JIRBOY) [@jjjhenriksen](https://github.com/jjjhenriksen) [@joeykrug](https://github.com/joeykrug) [@jonathanlindsay](https://github.com/jonathanlindsay) [@joncursi](https://github.com/joncursi) [@joshavant](https://github.com/joshavant) [@joshawol](https://github.com/joshawol) [@JoshSalomon](https://github.com/JoshSalomon) [@jzmudzinski](https://github.com/jzmudzinski) [@KarleeTDM](https://github.com/KarleeTDM) [@KhanCold](https://github.com/KhanCold) [@kimbotai1337](https://github.com/kimbotai1337) [@Kimiyu-186](https://github.com/Kimiyu-186) [@kitiyeung](https://github.com/kitiyeung) [@knight-666](https://github.com/knight-666) [@lakemike](https://github.com/lakemike) [@Lammmmmm1987](https://github.com/Lammmmmm1987) [@lanesawyer](https://github.com/lanesawyer) [@lastguru-net](https://github.com/lastguru-net) [@LetMeSleep8h](https://github.com/LetMeSleep8h) [@lhw0292](https://github.com/lhw0292) [@LinzeShi](https://github.com/LinzeShi) [@liu-657667](https://github.com/liu-657667) [@LiuwqGit](https://github.com/LiuwqGit) [@llbohacll](https://github.com/llbohacll) [@lodekeeper](https://github.com/lodekeeper) [@Long-Arc-Joe](https://github.com/Long-Arc-Joe) [@m0920611771](https://github.com/m0920611771) [@marcosav](https://github.com/marcosav) [@marcosavini](https://github.com/marcosavini) [@marcospgp](https://github.com/marcospgp) [@Marvinthebored](https://github.com/Marvinthebored) [@masatohoshino](https://github.com/masatohoshino) [@mateu](https://github.com/mateu) [@mcdax](https://github.com/mcdax) [@meircohen](https://github.com/meircohen) [@MertBasar0](https://github.com/MertBasar0) [@michaeljgood71](https://github.com/michaeljgood71) [@MonkeyLeeT](https://github.com/MonkeyLeeT) [@mushuiyu886](https://github.com/mushuiyu886) [@NaturalMatchaKing](https://github.com/NaturalMatchaKing) [@neon-horizon](https://github.com/neon-horizon) [@noelillinger](https://github.com/noelillinger) [@obviyus](https://github.com/obviyus) [@okbilinmeyen7komut-alt](https://github.com/okbilinmeyen7komut-alt) [@omarshahine](https://github.com/omarshahine) [@omrihaviv](https://github.com/omrihaviv) [@ooiuuii](https://github.com/ooiuuii) [@oshaughnessy-junior](https://github.com/oshaughnessy-junior) [@PalmPalm7](https://github.com/PalmPalm7) [@Patrick-Erichsen](https://github.com/Patrick-Erichsen) [@pavonis-martian](https://github.com/pavonis-martian) [@Peetiegonzalez](https://github.com/Peetiegonzalez) [@pgesek](https://github.com/pgesek) [@PollyBot13](https://github.com/PollyBot13) [@prakash-oai](https://github.com/prakash-oai) [@qinyao-he](https://github.com/qinyao-he) [@renatodtm](https://github.com/renatodtm) [@Ricardodpalmeida](https://github.com/Ricardodpalmeida) [@rickrvo](https://github.com/rickrvo) [@RileyJJY](https://github.com/RileyJJY) [@robburke](https://github.com/robburke) [@RobPokorny](https://github.com/RobPokorny) [@RomneyDa](https://github.com/RomneyDa) [@saariuslystoned](https://github.com/saariuslystoned) [@saladinyao-cyber](https://github.com/saladinyao-cyber) [@sallyom](https://github.com/sallyom) [@samiralibabic](https://github.com/samiralibabic) [@Satoshi-Kusumoto](https://github.com/Satoshi-Kusumoto) [@ScientificProgrammer](https://github.com/ScientificProgrammer) [@seanbenhur](https://github.com/seanbenhur) [@SebTardif](https://github.com/SebTardif) [@seriouslysean](https://github.com/seriouslysean) [@SeveHo](https://github.com/SeveHo) [@shadow-enthusiast](https://github.com/shadow-enthusiast) [@shivadityasingh](https://github.com/shivadityasingh) [@shu-chen-dot-ca](https://github.com/shu-chen-dot-ca) [@Solvely-Colin](https://github.com/Solvely-Colin) [@spacenet-Pop-OS](https://github.com/spacenet-Pop-OS) [@srb11e](https://github.com/srb11e) [@starkinteractive](https://github.com/starkinteractive) [@stealthybear](https://github.com/stealthybear) [@steipete](https://github.com/steipete) [@stevenlee-oai](https://github.com/stevenlee-oai) [@SunnyShu0925](https://github.com/SunnyShu0925) [@synapse-homeroot](https://github.com/synapse-homeroot) [@TechDeviceRepair](https://github.com/TechDeviceRepair) [@tguggenberger-lab](https://github.com/tguggenberger-lab) [@TheAngryPit](https://github.com/TheAngryPit) [@theglove44](https://github.com/theglove44) [@tommyjoseph](https://github.com/tommyjoseph) [@tre1d](https://github.com/tre1d) [@treez-admin](https://github.com/treez-admin) [@VACInc](https://github.com/VACInc) [@VictorSesma](https://github.com/VictorSesma) [@vincentkoc](https://github.com/vincentkoc) [@vkang-us](https://github.com/vkang-us) [@vyctorbrzezowski](https://github.com/vyctorbrzezowski) [@waynegault](https://github.com/waynegault) [@westlife219](https://github.com/westlife219) [@wongwk0825](https://github.com/wongwk0825) [@woodmanlegion](https://github.com/woodmanlegion) [@woohahahaaa](https://github.com/woohahahaaa) [@wr-web](https://github.com/wr-web) [@X-Omni](https://github.com/X-Omni) [@xiaopan-xydt](https://github.com/xiaopan-xydt) [@xienixhier](https://github.com/xienixhier) [@xLab97](https://github.com/xLab97) [@xyrolle](https://github.com/xyrolle) [@Yalewei](https://github.com/Yalewei) [@ydawei](https://github.com/ydawei) [@yetval](https://github.com/yetval) [@Yigtwxx](https://github.com/Yigtwxx) [@YiWang24](https://github.com/YiWang24) [@Yolo521-bot](https://github.com/Yolo521-bot) [@yxshee](https://github.com/yxshee) [@yy19971996](https://github.com/yy19971996) [@zaktrue](https://github.com/zaktrue) [@zanehu-ai](https://github.com/zanehu-ai) [@zhangkom](https://github.com/zhangkom)

### Complete contribution record

The full contribution record is available in the tag-pinned [CHANGELOG.md](https://github.com/openclaw/openclaw/blob/v2026.12.6/CHANGELOG/records/2026.12.6.md#complete-contribution-record).

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.6
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.6.tgz
- integrity: `sha512-z9BVdPyh2PfPE8NeE3G7PVHn5cxh15SL0Zf+H2t/H1pi4dkosA3LrKhOj/iMUYSF3qX0TNbAcBYPqlvi/t4bSw==`
- release SHA: `d2bdde99bd3e4ff2907e70c001901982f83492ce`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.6/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/48227830857
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/48159134044
- full release validation: https://github.com/openclaw/openclaw/actions/runs/48205669109
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/48229336750
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/48231305296
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
=================== v2026.12.7
<!-- openclaw-release-publication:docs-v1 -->

## OpenClaw v2026.12.7

209 commits · 178 pull requests · 50 contributors

### Changes included in this release

The release notes and changelog contain the same content, presented in two formats:

- [Release notes](https://docs.openclaw.ai/releases/2026.12.7) — formatted for people.
- [Changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.7.md) — plain Markdown for AI agents and tools.

### Thanks

[@5wdcsv75py-sys](https://github.com/5wdcsv75py-sys) [@abacha](https://github.com/abacha) [@ace50740-sketch](https://github.com/ace50740-sketch) [@alexph-dev](https://github.com/alexph-dev) [@Alix-007](https://github.com/Alix-007) [@anmol0b](https://github.com/anmol0b) [@BObereder](https://github.com/BObereder) [@brandon-julio-t](https://github.com/brandon-julio-t) [@ccboteful](https://github.com/ccboteful) [@ceckert](https://github.com/ceckert) [@dabase](https://github.com/dabase) [@daniel-lxs](https://github.com/daniel-lxs) [@davidcittadini](https://github.com/davidcittadini) [@EmilienM](https://github.com/EmilienM) [@etzelm](https://github.com/etzelm) [@freeqaz](https://github.com/freeqaz) [@freeqaz-openai](https://github.com/freeqaz-openai) [@griswomw2](https://github.com/griswomw2) [@hannesrudolph](https://github.com/hannesrudolph) [@hkfires](https://github.com/hkfires) [@huwei-xydt](https://github.com/huwei-xydt) [@jacobtomlinson](https://github.com/jacobtomlinson) [@jalehman](https://github.com/jalehman) [@JGSphaela](https://github.com/JGSphaela) [@joeykrug](https://github.com/joeykrug) [@joshavant](https://github.com/joshavant) [@jupiterkatz1989-coder](https://github.com/jupiterkatz1989-coder) [@KelTech-Services](https://github.com/KelTech-Services) [@mcdax](https://github.com/mcdax) [@MertBasar0](https://github.com/MertBasar0) [@moguangyu5-design](https://github.com/moguangyu5-design) [@mushuiyu886](https://github.com/mushuiyu886) [@obviyus](https://github.com/obviyus) [@ReidTait](https://github.com/ReidTait) [@RomneyDa](https://github.com/RomneyDa) [@sallyom](https://github.com/sallyom) [@slyckmb](https://github.com/slyckmb) [@steipete](https://github.com/steipete) [@sukhdeepjohar](https://github.com/sukhdeepjohar) [@SunnyShu0925](https://github.com/SunnyShu0925) [@VACInc](https://github.com/VACInc) [@vincentkoc](https://github.com/vincentkoc) [@vinny4820](https://github.com/vinny4820) [@vyctorbrzezowski](https://github.com/vyctorbrzezowski) [@woodsender](https://github.com/woodsender) [@wr-web](https://github.com/wr-web) [@xinxuxin](https://github.com/xinxuxin) [@yjhannis](https://github.com/yjhannis) [@yoyo837](https://github.com/yoyo837) [@zhangguiping-xydt](https://github.com/zhangguiping-xydt)

### Complete contribution record

The full contribution record is available in the tag-pinned [CHANGELOG.md](https://github.com/openclaw/openclaw/blob/v2026.12.7/CHANGELOG/records/2026.12.7.md#complete-contribution-record).

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.7
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.7.tgz
- integrity: `sha512-2PIeN4XoEa9xzHh+mg2XX54uxaLUzpnbSysDePqxVC1Cipr+T3/lRWMNNlmlQDjZEhKHbHtrU7l3NBMo4i6CVQ==`
- release SHA: `717efdcffbbea0a66b5c6113889e1d0562550e3c`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.7/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/48425155397
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/48410896824
- full release validation: https://github.com/openclaw/openclaw/actions/runs/48409754313
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/48426334709
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/48428734817
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
=================== v2026.12.8
<!-- openclaw-release-publication:docs-v1 -->

## OpenClaw v2026.12.8

150 commits · 115 pull requests · 37 contributors

### Changes included in this release

The release notes and changelog contain the same content, presented in two formats:

- [Release notes](https://docs.openclaw.ai/releases/2026.12.8) — formatted for people.
- [Changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.8.md) — plain Markdown for AI agents and tools.

### Thanks

[@8000cabbage](https://github.com/8000cabbage) [@alhuwaymil84110-ux](https://github.com/alhuwaymil84110-ux) [@Alix-007](https://github.com/Alix-007) [@AmelioMansour](https://github.com/AmelioMansour) [@anmol0b](https://github.com/anmol0b) [@brandon-julio-t](https://github.com/brandon-julio-t) [@daniel-lxs](https://github.com/daniel-lxs) [@etzelm](https://github.com/etzelm) [@FtlC-ian](https://github.com/FtlC-ian) [@goutamadwant](https://github.com/goutamadwant) [@hannesrudolph](https://github.com/hannesrudolph) [@hundredhandsio](https://github.com/hundredhandsio) [@ivankuznetsov](https://github.com/ivankuznetsov) [@jacobtomlinson](https://github.com/jacobtomlinson) [@jalehman](https://github.com/jalehman) [@jaxonparrott](https://github.com/jaxonparrott) [@jesse-merhi](https://github.com/jesse-merhi) [@jmissig](https://github.com/jmissig) [@joshavant](https://github.com/joshavant) [@liuwqgit](https://github.com/liuwqgit) [@llbohacll](https://github.com/llbohacll) [@masatohoshino](https://github.com/masatohoshino) [@mushuiyu886](https://github.com/mushuiyu886) [@obviyus](https://github.com/obviyus) [@RomneyDa](https://github.com/RomneyDa) [@RuiCatalao7](https://github.com/RuiCatalao7) [@sallyom](https://github.com/sallyom) [@Satoshi-Kusumoto](https://github.com/Satoshi-Kusumoto) [@stealthybear](https://github.com/stealthybear) [@steipete](https://github.com/steipete) [@vilehtol](https://github.com/vilehtol) [@vincentkoc](https://github.com/vincentkoc) [@vinny4820](https://github.com/vinny4820) [@vyctorbrzezowski](https://github.com/vyctorbrzezowski) [@withlightsg](https://github.com/withlightsg) [@xilopaint](https://github.com/xilopaint) [@zhangguiping-xydt](https://github.com/zhangguiping-xydt)

### Complete contribution record

The full contribution record is available in the tag-pinned [CHANGELOG.md](https://github.com/openclaw/openclaw/blob/v2026.12.8/CHANGELOG/records/2026.12.8.md#complete-contribution-record).

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.8
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.8.tgz
- integrity: `sha512-2UpieT7ZfK0gd+hOV25iZeLU1m2+UN0DR0CZyZx28GfTdMK0Wel8326LGniwFp7bao5O+y1xQDCf6570oEB6EA==`
- release SHA: `d62c5728597f6dd708ac856b25befb3f62b1fca1`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.8/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/48650050643
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/48612291976
- full release validation: https://github.com/openclaw/openclaw/actions/runs/48611094805
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/48652219820
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/48640014518/attempts/1
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
=================== v2026.12.9
<!-- openclaw-release-publication:docs-v1 -->

## OpenClaw v2026.12.9

2,752 commits · 1,745 pull requests in the contribution record · 201 credited accounts

### Changes included in this release

The release notes and changelog contain the same content, presented in two formats:

- [Release notes](https://docs.openclaw.ai/releases/2026.12.9) — formatted for people.
- [Changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.9.md) — plain Markdown for AI agents and tools.

### Thanks

[@651juan](https://github.com/651juan) [@8000cabbage](https://github.com/8000cabbage) [@a-yeyang](https://github.com/a-yeyang) [@abacha](https://github.com/abacha) [@ace50740-sketch](https://github.com/ace50740-sketch) [@ada-syntaxsugar](https://github.com/ada-syntaxsugar) [@alexph-dev](https://github.com/alexph-dev) [@Alix-007](https://github.com/Alix-007) [@AmelioMansour](https://github.com/AmelioMansour) [@amolghate11-sketch](https://github.com/amolghate11-sketch) [@angristan](https://github.com/angristan) [@anmol0b](https://github.com/anmol0b) [@Anurag-5ingh](https://github.com/Anurag-5ingh) [@apolojokas](https://github.com/apolojokas) [@Avi974](https://github.com/Avi974) [@beenhero](https://github.com/beenhero) [@beru-ant-king](https://github.com/beru-ant-king) [@BeyonceBot](https://github.com/BeyonceBot) [@bg4drl](https://github.com/bg4drl) [@bjsowa](https://github.com/bjsowa) [@BObereder](https://github.com/BObereder) [@boycez](https://github.com/boycez) [@brandon-julio-t](https://github.com/brandon-julio-t) [@brokemac79](https://github.com/brokemac79) [@CdeNxt](https://github.com/CdeNxt) [@ceckert](https://github.com/ceckert) [@CheekyHobson](https://github.com/CheekyHobson) [@colasonic](https://github.com/colasonic) [@crwvrosenblum](https://github.com/crwvrosenblum) [@cuinh](https://github.com/cuinh) [@dabase](https://github.com/dabase) [@daniel-lxs](https://github.com/daniel-lxs) [@dankarization](https://github.com/dankarization) [@davidcittadini](https://github.com/davidcittadini) [@Davidnovarro](https://github.com/Davidnovarro) [@deepujain](https://github.com/deepujain) [@dh-js](https://github.com/dh-js) [@digitalfrost84](https://github.com/digitalfrost84) [@dmsrg399](https://github.com/dmsrg399) [@dmwtech](https://github.com/dmwtech) [@DonnieFi](https://github.com/DonnieFi) [@ederign](https://github.com/ederign) [@eilon-onyx](https://github.com/eilon-onyx) [@eleqtrizit](https://github.com/eleqtrizit) [@EmilienM](https://github.com/EmilienM) [@emmanuelashefon60-eng](https://github.com/emmanuelashefon60-eng) [@enki](https://github.com/enki) [@ensignwesley](https://github.com/ensignwesley) [@ericcurtin](https://github.com/ericcurtin) [@etzelm](https://github.com/etzelm) [@fangerya](https://github.com/fangerya) [@fengwhang](https://github.com/fengwhang) [@fjcubillos-lab](https://github.com/fjcubillos-lab) [@freeqaz](https://github.com/freeqaz) [@freeqaz-openai](https://github.com/freeqaz-openai) [@fuller-stack-dev](https://github.com/fuller-stack-dev) [@Gandalf888](https://github.com/Gandalf888) [@garrytan](https://github.com/garrytan) [@garyholmgren](https://github.com/garyholmgren) [@gky051224](https://github.com/gky051224) [@GoatInAHat](https://github.com/GoatInAHat) [@goslingmanagment](https://github.com/goslingmanagment) [@goutamadwant](https://github.com/goutamadwant) [@griswomw2](https://github.com/griswomw2) [@Guardiola31337](https://github.com/Guardiola31337) [@hannesrudolph](https://github.com/hannesrudolph) [@hannnnn-l](https://github.com/hannnnn-l) [@harjothkhara](https://github.com/harjothkhara) [@HeatonZ](https://github.com/HeatonZ) [@hedgehog-millenium](https://github.com/hedgehog-millenium) [@hkfires](https://github.com/hkfires) [@holgergruenhagen](https://github.com/holgergruenhagen) [@honki12345](https://github.com/honki12345) [@huwei-xydt](https://github.com/huwei-xydt) [@IAMSamuelRodda](https://github.com/IAMSamuelRodda) [@IsaiahStapleton](https://github.com/IsaiahStapleton) [@IWhatsskill](https://github.com/IWhatsskill) [@jacobtomlinson](https://github.com/jacobtomlinson) [@jalehman](https://github.com/jalehman) [@JamieJ5926](https://github.com/JamieJ5926) [@jerame20](https://github.com/jerame20) [@jesse-merhi](https://github.com/jesse-merhi) [@JGSphaela](https://github.com/JGSphaela) [@jhjaggars](https://github.com/jhjaggars) [@jjjhenriksen](https://github.com/jjjhenriksen) [@jlapenna](https://github.com/jlapenna) [@jmissig](https://github.com/jmissig) [@joeldfarrington](https://github.com/joeldfarrington) [@joeykrug](https://github.com/joeykrug) [@jonathanlindsay](https://github.com/jonathanlindsay) [@joncursi](https://github.com/joncursi) [@joshavant](https://github.com/joshavant) [@jtnxa](https://github.com/jtnxa) [@jucajuca](https://github.com/jucajuca) [@JulienZolli](https://github.com/JulienZolli) [@jzmudzinski](https://github.com/jzmudzinski) [@KarleeTDM](https://github.com/KarleeTDM) [@Kaspnov](https://github.com/Kaspnov) [@kazuyuki-eguchi](https://github.com/kazuyuki-eguchi) [@KelTech-Services](https://github.com/KelTech-Services) [@kitiyeung](https://github.com/kitiyeung) [@Ku-machine365](https://github.com/Ku-machine365) [@lakemike](https://github.com/lakemike) [@lara-konnected](https://github.com/lara-konnected) [@LinzeShi](https://github.com/LinzeShi) [@liu-657667](https://github.com/liu-657667) [@LiuwqGit](https://github.com/LiuwqGit) [@llbohacll](https://github.com/llbohacll) [@lonexreb](https://github.com/lonexreb) [@looksawful](https://github.com/looksawful) [@madmada](https://github.com/madmada) [@marcospgp](https://github.com/marcospgp) [@Marvinthebored](https://github.com/Marvinthebored) [@masatohoshino](https://github.com/masatohoshino) [@maxmiru](https://github.com/maxmiru) [@mcdax](https://github.com/mcdax) [@MertBasar0](https://github.com/MertBasar0) [@migelizaga-rgb](https://github.com/migelizaga-rgb) [@mightyx](https://github.com/mightyx) [@miguelbranco80](https://github.com/miguelbranco80) [@mikasa0818](https://github.com/mikasa0818) [@miniworldcnmm](https://github.com/miniworldcnmm) [@modulareverything](https://github.com/modulareverything) [@moguangyu5-design](https://github.com/moguangyu5-design) [@Mohl](https://github.com/Mohl) [@mushuiyu886](https://github.com/mushuiyu886) [@myeviltwin](https://github.com/myeviltwin) [@ngutman](https://github.com/ngutman) [@nickfast2025](https://github.com/nickfast2025) [@obviyus](https://github.com/obviyus) [@ongocompany](https://github.com/ongocompany) [@ooiuuii](https://github.com/ooiuuii) [@Patrick-Erichsen](https://github.com/Patrick-Erichsen) [@paulcam206](https://github.com/paulcam206) [@Peetiegonzalez](https://github.com/Peetiegonzalez) [@pgondhi987](https://github.com/pgondhi987) [@pheidon](https://github.com/pheidon) [@PollyBot13](https://github.com/PollyBot13) [@potterdigital](https://github.com/potterdigital) [@Pr0tEct0](https://github.com/Pr0tEct0) [@ReidTait](https://github.com/ReidTait) [@reply2future](https://github.com/reply2future) [@rhuss](https://github.com/rhuss) [@rogerallen1](https://github.com/rogerallen1) [@RomneyDa](https://github.com/RomneyDa) [@RweSmarter](https://github.com/RweSmarter) [@saariuslystoned](https://github.com/saariuslystoned) [@sallyom](https://github.com/sallyom) [@salmanwnl44](https://github.com/salmanwnl44) [@Satoshi-Kusumoto](https://github.com/Satoshi-Kusumoto) [@SawyerLancer](https://github.com/SawyerLancer) [@scribe-dandelion-cult](https://github.com/scribe-dandelion-cult) [@sercada](https://github.com/sercada) [@serg0x](https://github.com/serg0x) [@SeveHo](https://github.com/SeveHo) [@shanselman](https://github.com/shanselman) [@shu-chen-dot-ca](https://github.com/shu-chen-dot-ca) [@shuisadev](https://github.com/shuisadev) [@sjug](https://github.com/sjug) [@slyckmb](https://github.com/slyckmb) [@Solvely-Colin](https://github.com/Solvely-Colin) [@spydercs](https://github.com/spydercs) [@stealthybear](https://github.com/stealthybear) [@steipete](https://github.com/steipete) [@sukhdeepjohar](https://github.com/sukhdeepjohar) [@sunlit-deng](https://github.com/sunlit-deng) [@SunnyShu0925](https://github.com/SunnyShu0925) [@svenmy76](https://github.com/svenmy76) [@tequilapuzh](https://github.com/tequilapuzh) [@TheAngryPit](https://github.com/TheAngryPit) [@thomsjack](https://github.com/thomsjack) [@tommyjoseph](https://github.com/tommyjoseph) [@tomy-shen](https://github.com/tomy-shen) [@uilig](https://github.com/uilig) [@VACInc](https://github.com/VACInc) [@vilehtol](https://github.com/vilehtol) [@vincentkoc](https://github.com/vincentkoc) [@vinny4820](https://github.com/vinny4820) [@vkang-us](https://github.com/vkang-us) [@vyctorbrzezowski](https://github.com/vyctorbrzezowski) [@WalwynPhang518](https://github.com/WalwynPhang518) [@wangmiao0668000666](https://github.com/wangmiao0668000666) [@WG-Mojo](https://github.com/WG-Mojo) [@withlightsg](https://github.com/withlightsg) [@WlnJBrn09](https://github.com/WlnJBrn09) [@woodmanlegion](https://github.com/woodmanlegion) [@woodsender](https://github.com/woodsender) [@wr-web](https://github.com/wr-web) [@wusanjay](https://github.com/wusanjay) [@xienixhier](https://github.com/xienixhier) [@xilopaint](https://github.com/xilopaint) [@xinxuxin](https://github.com/xinxuxin) [@xiyu-test](https://github.com/xiyu-test) [@xtimor](https://github.com/xtimor) [@ydawei](https://github.com/ydawei) [@yjhannis](https://github.com/yjhannis) [@yushuosun](https://github.com/yushuosun) [@yy19971996](https://github.com/yy19971996) [@zacharyhofbauer](https://github.com/zacharyhofbauer) [@zhangguiping-xydt](https://github.com/zhangguiping-xydt) [@zhangkom](https://github.com/zhangkom)

### Complete contribution record

The full contribution record is available in the tag-pinned [CHANGELOG.md](https://github.com/openclaw/openclaw/blob/v2026.12.9/CHANGELOG/records/2026.12.9.md#complete-contribution-record).

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.9
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.9.tgz
- integrity: `sha512-ThFIudZz8Br7H8ZG4gXlN0oft2yU/ltVXom3O1zEBnFlI8i+L1TkZrCCDMviwm7UNMzmnkRvJJHW9fCbipj/Rg==`
- release SHA: `1ffc7c24dd1d7def70742d88cb6137c91f8f2d39`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.9/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/48758358964
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/48745452259
- full release validation: https://github.com/openclaw/openclaw/actions/runs/48744493577
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/48870920746
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/48872585924
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
=================== v2026.12.10
<!-- openclaw-release-publication:docs-v1 -->

## OpenClaw v2026.12.10

12 commits · 9 pull requests · 6 contributors

### Changes included in this release

The release notes and changelog contain the same content, presented in two formats:

- [Release notes](https://docs.openclaw.ai/releases/2026.12.10) — formatted for people.
- [Changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.10.md) — plain Markdown for AI agents and tools.

### Thanks

[@daniel-lxs](https://github.com/daniel-lxs) [@obviyus](https://github.com/obviyus) [@RomneyDa](https://github.com/RomneyDa) [@VACInc](https://github.com/VACInc) [@VictorSesma](https://github.com/VictorSesma) [@vyctorbrzezowski](https://github.com/vyctorbrzezowski)

### Complete contribution record

[Tagged contribution record](https://github.com/openclaw/openclaw/blob/v2026.12.10/CHANGELOG/records/2026.12.10.md#complete-contribution-record) · [Persistent reasoning for GPT-6.3 Astra (#218671)](https://github.com/openclaw/openclaw/pull/218671)

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.10
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.10.tgz
- integrity: `sha512-oERunOShJYs4NPndCVGsui/QwZAKuDCgTC8UprOh4tC6Ifk9ZutMIqHVVHlEb8zyBKUyI+MZiyZdmE0V4WEliQ==`
- release SHA: `0f68edcaed4adacaf1ce2df4d887bf603949b664`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.10/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/48920530964
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/48917267611
- full release validation: https://github.com/openclaw/openclaw/actions/runs/48917046212
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/48921495288
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/48922935379
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
=================== v2026.12.11
<!-- openclaw-release-publication:docs-v1 -->

## OpenClaw v2026.12.11

226 commits · 164 pull requests · 67 contributors

### Changes included in this release

The release notes and changelog contain the same content, presented in two formats:

- [Release notes](https://docs.openclaw.ai/releases/2026.12.11) — formatted for people.
- [Changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.11.md) — plain Markdown for AI agents and tools.

### Thanks

[@615Works](https://github.com/615Works) [@Ade-hale](https://github.com/Ade-hale) [@ajmtrz](https://github.com/ajmtrz) [@alexph-dev](https://github.com/alexph-dev) [@Alix-007](https://github.com/Alix-007) [@anmol0b](https://github.com/anmol0b) [@ArthurNie](https://github.com/ArthurNie) [@barbarhan](https://github.com/barbarhan) [@BKF-Gitty](https://github.com/BKF-Gitty) [@blankjw](https://github.com/blankjw) [@brandon-julio-t](https://github.com/brandon-julio-t) [@ceo633](https://github.com/ceo633) [@coygeek](https://github.com/coygeek) [@crabanagent](https://github.com/crabanagent) [@daniel-lxs](https://github.com/daniel-lxs) [@davidcittadini](https://github.com/davidcittadini) [@ericcaiwx-star](https://github.com/ericcaiwx-star) [@etzelm](https://github.com/etzelm) [@eulrich101618](https://github.com/eulrich101618) [@exGeni](https://github.com/exGeni) [@fuller-stack-dev](https://github.com/fuller-stack-dev) [@gabrielexito-stack](https://github.com/gabrielexito-stack) [@giangthb](https://github.com/giangthb) [@hannesrudolph](https://github.com/hannesrudolph) [@HeZ2z](https://github.com/HeZ2z) [@hvhoon](https://github.com/hvhoon) [@iamsiddhesh-dev](https://github.com/iamsiddhesh-dev) [@ianstrom-davinci](https://github.com/ianstrom-davinci) [@jalehman](https://github.com/jalehman) [@jesse-merhi](https://github.com/jesse-merhi) [@jorden2895](https://github.com/jorden2895) [@joshavant](https://github.com/joshavant) [@JSMandrik](https://github.com/JSMandrik) [@klaasisbaas](https://github.com/klaasisbaas) [@LiuwqGit](https://github.com/LiuwqGit) [@masatohoshino](https://github.com/masatohoshino) [@mcaxtr](https://github.com/mcaxtr) [@MertBasar0](https://github.com/MertBasar0) [@miniworldcnmm](https://github.com/miniworldcnmm) [@mushuiyu886](https://github.com/mushuiyu886) [@n1hility](https://github.com/n1hility) [@noelillinger](https://github.com/noelillinger) [@oajm79](https://github.com/oajm79) [@obviyus](https://github.com/obviyus) [@ooiuuii](https://github.com/ooiuuii) [@printbyme](https://github.com/printbyme) [@RomneyDa](https://github.com/RomneyDa) [@saariuslystoned](https://github.com/saariuslystoned) [@saftall](https://github.com/saftall) [@sallyom](https://github.com/sallyom) [@samueltardieu](https://github.com/samueltardieu) [@Satoshi-Kusumoto](https://github.com/Satoshi-Kusumoto) [@srb11e](https://github.com/srb11e) [@stealthybear](https://github.com/stealthybear) [@steipete](https://github.com/steipete) [@sukhdeepjohar](https://github.com/sukhdeepjohar) [@SunnyShu0925](https://github.com/SunnyShu0925) [@VACInc](https://github.com/VACInc) [@vincentkoc](https://github.com/vincentkoc) [@vinny4820](https://github.com/vinny4820) [@VIOLETee0](https://github.com/VIOLETee0) [@vyctorbrzezowski](https://github.com/vyctorbrzezowski) [@wangmiao0668000666](https://github.com/wangmiao0668000666) [@xydt-juyaohui](https://github.com/xydt-juyaohui) [@Yigtwxx](https://github.com/Yigtwxx) [@YusenZhang0601](https://github.com/YusenZhang0601) [@zhangguiping-xydt](https://github.com/zhangguiping-xydt)

### Complete contribution record

[Tagged contribution record](https://github.com/openclaw/openclaw/blob/v2026.12.11/CHANGELOG/records/2026.12.11.md#complete-contribution-record)

### Release verification

- npm package: https://www.npmjs.com/package/openclaw/v/2026.12.11
- registry tarball: https://registry.npmjs.org/openclaw/-/openclaw-2026.12.11.tgz
- integrity: `sha512-YXjP6GQIrZ+P1uQixDLxyEdpmGZxaozN/wB6R66v/cLBuajKjdoMkXVJxyfXon+nFl07XJVH4PfR3YxQh/mG6g==`
- release SHA: `15f856ab7c63f5817ca790b51c387292725127cb`
- full release CI report: https://github.com/openclaw/releases/blob/main/evidence/2026.12.11/release-evidence.md
- release publish: https://github.com/openclaw/openclaw/actions/runs/49263083150
- npm preflight: https://github.com/openclaw/openclaw/actions/runs/49225633881
- full release validation: https://github.com/openclaw/openclaw/actions/runs/49238057837
- plugin npm publish: https://github.com/openclaw/openclaw/actions/runs/49265642778
- ClawHub registry update: independent publication; see the release publish run summary for its status.
- OpenClaw npm publish: https://github.com/openclaw/openclaw/actions/runs/49252241452/attempts/1
- npm Telegram beta E2E: not supplied
- Android APK: skipped — Android releases are independent of Gateway releases.
