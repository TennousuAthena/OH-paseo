# OH-Paseo 交接文档

## 当前交接（2026-12-06）

原版跟进到上游 [Paseo v0.19.2](https://github.com/getpaseo/paseo/releases/tag/v0.19.2)（`47f784aaa0b0fdb2fb3572d6c86b2c0727f2dbf9`），鸿蒙版本码 `1000016`。云智工坊仍为 `0.16.2 / 1000012`，未处理。

状态：

- 上游 `0.19.1` 到 `0.19.2` 共 8 个提交。和客户端有关的是桌面端图片附件在窗口、标签页切换和排队发送间保持有效（#12082），以及 Codex、OpenCode 的技能随附件或在执行中发送（#12142、#12143）；其余是发布流程。
- 16 个补丁无需修改。根目录的 5 个共享补丁不变，版本目录 `web/patches/0.19.2/` 的 11 个与 `0.19.1` 的文件逐字节相同。快照是 `runtime/verified-paseo-0.19.2`。
- 调试包 `artifacts/OH-Paseo-0.19.2-universal-debug.hap`，SHA-256 `c5871c242d70d0e49fda36a0a76fba0df4df7c55231c6084d1a4b7674fe7201b`。
- 发布包（未签名）`artifacts/OH-Paseo-0.19.2-universal-release-unsigned.hap`，SHA-256 `1fed3cd5d6c2639570698fdca8fb6897c08c13f8e56d8dc290396e272699965c`。
- 发布包（本机调试签名，没有 DevTools）`artifacts/OH-Paseo-0.19.2-universal-release.hap`，SHA-256 `db7d0578e7ccf021538d295d10139a89d388ba4c618e3f1f2f32419e816170d2`。
- 三个包的网页资源一致。

验证：

- protocol 和应用 typecheck、115 个补丁文件的 lint 与格式检查通过；补丁相关单元测试 33 个文件 492 项通过（应用 424、protocol 68）。没有跑浏览器测试。
- MatePad Pro 13 模拟器（API 26，横屏），隔离的开发 daemon 和 mock 模型提供方，直连，注入触摸：

| 范围         | 内容                                                                                                                                            |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| 升级         | 从 `0.19.1` 调试包原位覆盖，版本码 `1000015` 变为 `1000016`，原有主机和页面布局保留；设置“关于”显示 `v0.19.2`                                   |
| 连接与对话   | 表单直连、发送、执行中插话，daemon 日志收到两条                                                                                                 |
| 图片附件     | 向输入框粘贴生成的 PNG 后发送：daemon 的上传目录有这张图，时间线里能显示，回合结束和冷启动后仍显示                                              |
| 草稿         | 输入框的草稿状态为 `active`；强制停止后重启，页面、主机和草稿原样恢复                                                                           |
| 文件         | PNG 在应用内显示；`sample.pdf` 内嵌显示；下载后对话框给出“Files › Download › Paseo”，设备上的文件与原件 SHA-256 一致                            |
| 触屏控件抽查 | 文件标签 `×` 关闭标签、工作区行三点菜单打开、系统返回关闭菜单（补丁文件与 `0.19.1` 相同，没有重跑[整份清单](harmonyos-touch-controls.md#验证)） |
| 发布包       | 本机调试签名的发布包覆盖调试包后能安装（`debug` 为 `false`）并启动，只看了启动后的界面截图，没有 DevTools                                       |

- MateBook Pro 真机（HAD-W32，API 26，中文，无线 HDC，电池 64%，未接电源），`0.19.2` 调试包，隔离的开发 daemon 和 mock 模型提供方，直连，注入真实鼠标事件，触摸用 `uitest` 注入。从装着的 `0.19.1` 签名发布包原位覆盖，三个原有主机保留。以下全部通过：

| 范围       | 内容                                                                                                                                                                                                                                |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 升级与连接 | 原有三个主机和停留页面保留；表单直连；设置“关于”显示 `v0.19.2`                                                                                                                                                                      |
| 对话       | 发送、执行中插话，daemon 日志里都有                                                                                                                                                                                                 |
| 图片附件   | 粘贴生成的 PNG 后发送，daemon 的上传目录有这张图，时间线里能显示                                                                                                                                                                    |
| 草稿       | 输入框里的草稿，强制停止后重启原样恢复，对话里的图片仍显示                                                                                                                                                                          |
| 文件       | PNG 在应用内显示；`sample.pdf` 内嵌显示，滚轮能翻动；DOCX 显示“二进制预览不可用”，有预览和下载；下载后对话框给出“文件管理 › 下载 › Paseo”，设备上的文件与原件 SHA-256 一致；点“预览”打开系统预览窗口，显示 PDF 正文，关闭后回到应用 |
| 鼠标和手指 | 鼠标停着时标签页 `×` 隐藏，悬停出现，移走隐藏；注入的手指轻点后常驻，鼠标再移动恢复隐藏；手指点隐藏的 `×` 只切换标签，第二下才关闭                                                                                                  |
| 发布包     | 测试完用本机调试签名的 `0.19.2` 发布包覆盖安装，能启动，窗口在原位置；没有截图，页面内容属于用户，只看了窗口和进程                                                                                                                  |

未覆盖：

- 平板和手机真机。
- 真人手指和手写笔；点系统预览之外的“打开”按钮没有点，只验到“已保存”对话框。
- 带触摸屏的电脑上的完整悬停清单：只抽查了标签页 `×`。
- 图片附件在多个窗口间保持有效的场景：鸿蒙版只有一个窗口，只走了发送这一条路径，没有等到清理周期。
- Codex、OpenCode 的技能发送：测试 daemon 只有 mock 提供方。
- 中继、SSH、语音、扫码、推送送达。

接手时注意：

- MatePad Pro 13 模拟器已关闭，HDC 转发已清空。它装着 `0.19.2` 的签名发布包；本轮建的临时主机和它在应用存储里的条目已删，测试下载的文件也已删。早前测试留下的主机 `srv_ExdP0Drfvfvf`（端口 `6771`）还在。
- 测试 daemon 和端口桥接已停。
- MateBook Pro 真机用无线 HDC（`192.168.2.121:40679`）接手时电量 64%、没接电源，结束时 62%。没接电源，所以没有改息屏设置（超时 15 分钟没动），开始和结束时都是亮屏；测试结束后已断开。现在装着 `0.19.2` 签名发布包（应用数据保留）。临时主机和它在应用存储里的条目、草稿、下载的测试文件和 `Download/moe.kiwi.ohpaseo` 目录都已删，应用回到接手时的页面。DevTools 转发和端口转发已撤。
- 补丁按“一个补丁一个提交”维护在 `~/Library/Caches/ohpaseo-port-0.19.2/tree` 的 `chain` 分支，改动用 fixup 提交合入后以 `../tools/export.sh` 导出。缓存目录不在时按补丁文件重新建链。

## 当前交接（2026-12-05）

原版跟进到上游 [Paseo v0.19.1](https://github.com/getpaseo/paseo/releases/tag/v0.19.1)（`a9a803be528e84971cfd31ea960f9bd9c1ee2c6d`），鸿蒙版本码 `1000015`。云智工坊仍为 `0.16.2 / 1000012`，未处理。

状态：

- 改动在 `release` 分支，2026-12-05 以 [`harmonyos-v0.19.1`](https://github.com/TennousuAthena/OH-paseo/releases/tag/harmonyos-v0.19.1) 发布，附件是未签名包和 `SHA256SUMS.txt`。真机装过 MateBook Pro 和 MatePad Pro，见下。补丁在 `web/patches/0.19.1/`，快照 `runtime/verified-paseo-0.19.1` 应用 16 个补丁。下一节记录的 0.18.2 两项适配和原生壳改动一并带入。
- 调试包 `artifacts/OH-Paseo-0.19.1-universal-debug.hap`，SHA-256 `59f4d22f97ef0731329012f0fd0e18e7aee8d07cd6989b77bbf1e36da1ea848d`。
- 发布包（未签名）`artifacts/OH-Paseo-0.19.1-universal-release-unsigned.hap`，SHA-256 `840bbd67c5a06851a8311e8db114822b6f5bd701ce728b0a871694f024663090`。网页资源与调试包一致，没有单独安装验证。
- 发布包（本机调试签名，没有 DevTools）`artifacts/OH-Paseo-0.19.1-universal-release.hap`，SHA-256 `4997cb92a5e78d0a66e891cb4d226e41a15f0f60ff271d5157b5a6e2f26ff560`，网页资源与另两个包一致。

升级中修掉的问题：

- 带触摸屏的电脑上手指点不到悬停控件，工作区悬浮卡片点开后关不掉。修在 0015，见[带触摸屏的电脑](harmonyos-touch-controls.md#带触摸屏的电脑)。
- 鸿蒙上直连主机全部失败。ArkWeb 把 `tcp://` 这类未注册协议当作不透明地址，上游 0.19 新增的 `tcpTarget` 直接用 `new URL` 解析。Node 能正确解析，单元测试原先发现不了。修在 0003。以后升级要查新出现的、对非标准协议的 `new URL`。
- 手机上的底部面板整体上移到状态栏下面，直连、重命名等面板不弹键盘也会。进场时的聚焦滚动了面板容器。修在 0013，原因写在 `components/ui/isolated-bottom-sheet-modal/host-clip.web.tsx`。从代码看 0.18 就有这个问题，旧版没有实测。
- 删掉了 0005 里针对标签页面板关闭后残留透明遮罩的鸿蒙处理和它的测试，改用上游 0.19 重写后的关闭逻辑。Pura 90（原先能复现的机型）和 Mate 90 Pro 上，关闭按钮、返回、下拖、点背景、冷启动首次关闭、动画中快速返回都没有残留遮罩。打开动画中途很快的点击可能落在背景上被忽略，再点一次能关掉。

上游的破坏性变更：CLI 和 daemon 要求 Node.js 22.16.0 或更高版本；中继默认要求受保护的端到端加密，`0.13.0` 之前的客户端不能经中继连接。

验证：

- protocol 和应用 typecheck、108 个补丁文件的 lint 与格式检查通过；补丁相关单元测试 29 个文件 412 项通过；`overlay-root.browser.test.tsx` 12 项通过。
- API 26 模拟器，隔离的开发 daemon，直连：

| 模拟器                  | 范围                                                                                                                                               |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Mate 90 Pro             | URI 和表单两种直连、错误端口报错、冷启动重连、发送和执行中插话、计划审批卡、提问卡、外链交给系统浏览器、系统返回、推送开关提示插件不可用且保持关闭 |
| Mate 90 Pro，最终调试包 | 直连、重命名、配对链接面板的位置；文件面板用关闭按钮、返回、下拖、点背景关闭                                                                       |
| Pura 90                 | `0.18.1` 原位升级、URI 直连、标签页面板关闭                                                                                                        |
| MatePad Pro 13          | `0.18.2` 原位升级启动、侧栏行操作常驻、添加主机对话框（测试 daemon 已停，没有连上）                                                                |

“Mate 90 Pro”一行和 Pura 90 的结果来自加入面板裁剪修复之前的构建。

- MateBook Pro 真机（HAD-W32，API 26，中文，有线 HDC），调试包，隔离的开发 daemon 和 mock 模型提供方，直连，注入真实鼠标事件。以下全部通过：

| 范围               | 内容                                                                                               |
| ------------------ | -------------------------------------------------------------------------------------------------- |
| 升级与连接         | `0.18.2` 原位升级，原有主机和停留页面保留；URI 和表单直连、错误端口报错；冷启动恢复页面并重连      |
| 对话               | 发送、执行中插话、计划审批卡、提问卡                                                               |
| 鼠标悬停           | 项目和工作区行操作、消息复制和回退、代码复制、标签页关闭、工作区悬浮卡片按悬停出现和消失；拖动调宽 |
| 文件               | [内嵌 PDF、系统预览和下载](harmonyos-files.md#验证)                                                |
| 其他               | HTML 预览、外链交给系统浏览器、设置里显示 `v0.19.1`                                                |
| 窄窗口（紧凑布局） | 内嵌 PDF；重命名和直连面板位置正确、输入框聚焦、Escape 关闭                                        |

- 同一台机器随后覆盖安装发布包，只确认了能启动并回到原工作区。
- 上面的验证用的是加入手指操作修复之前的包。修复的验收见[触屏下的悬停控件](harmonyos-touch-controls.md#验证)。

- MatePad Pro 真机（WEB-W00，API 26，中文，深色，无线 HDC），`OH-Paseo-0.19.1-universal-debug.hap`，隔离的开发 daemon 和 mock 模型提供方，直连，注入触摸。没有发现需要改代码的问题。以下全部通过：

| 范围       | 内容                                                                                                                           |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------ |
| 连接与对话 | URI 和表单直连、错误端口报错、冷启动恢复页面并重连、发送与插话、计划审批卡、提问卡、系统返回关闭菜单和面板、系统返回取消确认框 |
| 触屏控件   | [横屏和竖屏清单](harmonyos-touch-controls.md#平板上的-0191)                                                                    |
| 文件       | [内嵌 PDF、系统预览、下载和链接](harmonyos-files.md#matepad-pro-上的-0191)                                                     |

接手时机上已经是 `0.19.1`，从 `0.18.2` 原位升级没有在平板上看到。系统确认框开着几分钟后，随后的删除标签报 `Transport closed (code 1006)`，重试成功；推断是确认框挂起了页面脚本。

未覆盖：

- 平板上的真人手指、从旧版原位升级、XLSX 和 PPTX 预览、打开中的 PDF 被删除或读取失败。
- 手机上的内嵌 PDF、系统预览和下载。
- MateBook Pro 之外的真机。
- 中继、SSH、语音、扫码、推送送达。
- 隐私政策链接的改动：该页面只在云智工坊显示。

接手时注意：

- 三台模拟器都已关闭，HDC 转发已清空，都装着 `0.19.1`，装回旧版要先卸载。Mate 90 Pro 是最终调试包，留着测试主机和测试对话。Pura 90 是裁剪修复之前的包，临时主机已删。MatePad Pro 13 留着测试主机。
- 测试时设的息屏时间覆盖都没有撤销成功：Mate 90 Pro 的模拟器被时限直接停止，另两台关闭前 `power-shell timeout -r` 返回失败。
- 测试 daemon、端口桥接和模拟器的后台任务到时限被停止，没有重启。
- 补丁按“一个补丁一个提交”维护在 `~/Library/Caches/ohpaseo-port-0.19.1/tree` 的 `chain` 分支，改动用 fixup 提交合入后以 `../tools/export.sh` 导出。缓存目录不在时按补丁文件重新建链。
- MateBook Pro 真机当时装的是上面的 `0.19.1` 签名发布包（2026-12-06 已换成 `0.19.2`）（应用数据保留，装回 `0.18.2` 要先卸载）。临时主机、它在应用存储里留下的条目、下载的测试文件和界面偏好已还原，唤醒锁和息屏超时回到原值（0、-1），HDC 转发和测试 daemon 已撤。本轮开启的 USB 调试仍开着。下一节记录的未收尾现场也已清掉。
- MatePad Pro 真机现在装的是上面的 `0.19.1` 签名发布包（应用数据保留）。临时主机、它在应用存储里留下的条目、下载的测试文件和界面偏好已还原，唤醒锁和息屏超时回到原值（0、600000 ms），HDC 已断开。剪贴板被复制测试覆盖过。

## 当前交接（2026-12-03）

完成两项鸿蒙适配，根因、方案、验证和未覆盖项分别见：

- [触屏下的悬停控件](harmonyos-touch-controls.md)：手机横屏和平板上只靠鼠标悬停才出现的控件点不到，侧栏调宽手柄盖住行尾按钮。
- [文件预览与下载](harmonyos-files.md)：PDF 在文件面板里直接显示，PDF 等文件接入系统预览；原先所有下载都被 ArkWeb 取消，现在保存到“下载 › Paseo”。

顺带修复：点击后挂载的 HTML 预览是空白，原因在原生壳的[导航拦截](navigation-validation.md#行为)。

状态：

- 改动在新补丁 `web/patches/0.18.2/0015-touch-hover-affordances.patch`、`0016-harmonyos-files.patch` 和原生壳里，已随 `0.19.1` 一起提交。
- 干净的上游 `7762ce06` 应用 16 个补丁后，`packages/app` 的 `src` 与 `e2e` 与 `runtime/verified-paseo-0.18.2` 逐字节一致。
- 含全部修复的包是 `artifacts/OH-Paseo-0.18.2-files-pdf-release.hap`（[构建](harmonyos-files.md#构建)）。`0.18.2` 的发布产物和标签没有覆盖。
- 云智工坊 `0.16.2` 未处理。
- 点击和文件功能已在 MatePad Pro 真机和平板模拟器上用测试包验收。待补：MateBook Pro 真机上的悬停控件；平板真机竖屏。

接手时注意：

- （2026-12-05 已收尾）MateBook Pro 真机（无线 HDC `192.168.2.121:40679`）当时的测试没收尾，设备中途锁屏。现场：装着 `files` 测试包（原为 `0.18.2` release 构建）；应用里有临时主机 `localhost:6791` 并停在测试工作区；本轮的下载测试文件已删除；保持唤醒脚本已到时限停止，唤醒锁和息屏超时已核实回到原值（0、-1）；HDC 转发和 Mac 上的测试 daemon 已撤。
- 模拟器上已有往次测试留下的应用数据。MateBook Pro、nova 16 和 MatePad Air 12 装的是 `0.18.1`，覆盖安装 `0.18.2` 后装不回去。
- Mate 90 Pro 模拟器已装回发布版 `0.18.2` 并关闭。里面留着临时主机 `localhost:6772`，上次路由和侧栏宽度也是测试值。在应用里删掉后重启又会回来：该模拟器在测试中途关闭过一次，之后 Paseo 的网页存储写入没有再保留下来，原因未查明。清应用数据能清掉它，往次测试数据会一起丢。关闭前 `power-shell timeout -r` 返回失败，测试时设的一小时息屏覆盖没有在运行中撤销。
- MatePad Pro 13 模拟器已装回 `universal-debug` 并关闭，里面留着指向测试 daemon 的主机。
- MatePad Pro 真机现在装的是 `files-pdf` release 包（应用数据保留），临时主机、下载的测试文件和界面偏好都已还原，HDC 已断开。测试时误在“笔记”里打开了 `sample.pdf`，笔记列表多了一条 `sample`，留给用户删除。

## 当前交接（2026-12-02）

修复了移动版**深色模式下竖屏转横屏瞬间闪白**的问题，并在 Mate 90 Pro API 26 模拟器完成验证。源码与重建产物已随 `harmonyos-v0.18.2` 标签就地更新（沿用覆盖发布的惯例），版本号保持 `0.18.2 / 1000014` 不变。云智工坊仍为 `0.16.2 / 1000012`，未变。

### 根因（三层叠加）

1. **ArkUI Web 组件默认背景为白色**。官方文档明确：旋转或尺寸变化时网页重排，过程中会露出 Web 组件背景色；未设置时默认白色。应用此前未设置 `.backgroundColor()`，根 Column 也写死 `#ffffff`。
2. **`runJavaScript` 返回值带 JSON 引号**。探针返回 `dark|24,27,26` 时实际拿到的是 `"dark|24,27,26"`（首尾引号），直接 `split` 后颜色串尾部带引号，解析结果非法，`.backgroundColor()` 静默不生效——即使补上设置也一直是白色。
3. **采样失败时兜底为纯白**。探针沿元素链找不到不透明背景时返回 `'light'`，深色模式下反而把白色写进窗口背景。现改为返回空串并保持上一次颜色，不做任何更新。

修复内容：`Web` 组件和根容器 `.backgroundColor` 绑定到跟随网页实色的 `@State webBackdrop`；`EntryAbility` 在 `loadContent` 后按系统深浅色设置窗口背景；新增 `resources/dark/element/color.json` 使**启动页在深色模式下为深色**（此前冷启动也有一帧全白启动页）；深浅色判断用 `context.config.colorMode`，不用已废弃的全局 `mediaquery.matchMediaSync`。

### 验证（Mate 90 Pro API 26 模拟器，系统深色模式）

逐帧截图统计白色像素占比（采样间隔约 150ms）：

| 场景             | 修复前                    | 修复后                         |
| ---------------- | ------------------------- | ------------------------------ |
| 竖屏转横屏       | 中间帧白色占比最高 45-53% | 全帧 ≤2.0%                     |
| 横屏转竖屏       | 同上                      | 全帧 ≤2.0%                     |
| 深色冷启动启动页 | 启动页帧白色占比 89.4%    | 同帧白色 1.6-1.7%、深色 91-93% |

证据截图：[深色启动页](evidence/paseo-0.18.2-dark-splash.jpeg)、[旋转中间帧（窗口外为黑色圆角而非白色）](evidence/paseo-0.18.2-rotation-frame.jpeg)。

### 发布产物（已覆盖更新）

- 发布 HAP（未签名）：`artifacts/OH-Paseo-0.18.2-universal-release-unsigned.hap`，SHA-256 `ccf67578d5954e9c258b7c308527913af88e5028a93062eaf408a80f6bc790f6`，`0.18.2 / 1000014`，无签名块。
- 浅色模式未逐帧回归（模拟器无法脚本化切换系统深浅色）；浅色下各层背景本来就是白色，行为与原实现一致。
- 遗留边界：用户手动把应用主题设为深色但系统为浅色时，启动前 1 秒内原生衬底仍为浅色，随后探针同步纠正；`SYNC_RENDER` 可作为异步 surface 仍有缝隙时的诊断手段，但官方标注性能开销更高且不支持动态切换，未采用。

## 当前交接（2026-12-01）

原版 `0.18.2 / 1000014` 已完成移植并在 Mate 90 Pro API 26 模拟器通过 **Claude 代理端到端复验**。上游基线 [Paseo v0.18.2](https://github.com/getpaseo/paseo/releases/tag/v0.18.2)，提交 `7762ce06398a365a31befd507da9319d0175b6b6`。云智工坊仍为 `0.16.2 / 1000012`，未变。

### 补丁迁移方法（本轮新增）

补丁链迁移改用 **git rebase 法**：把 0.18.1 基线与 14 个补丁逐个 commit 成链，rebase 到 0.18.2 基线，再重新导出补丁文件。上游 0.18.2 与补丁只在一处冲突（`composer/input/input.tsx`，上游新增 `showFocusBorder`/`inputWrapperFocused` 与 0014 补丁相邻插入，双方保留即可）。`web/patches/0.18.2/` 现有 8 个版本专属补丁（0009/0011/0012/0014 重新生成，0002/0005/0006/0008/0013 沿用），加 5 个共享补丁共 13 个。补丁链验证方式：干净 0.18.2 + 补丁链与 rebase 树逐字节比对一致。

**复杂度上限冲突（重要）**：上游 0.18.2 的 `MessageInput`/`AdaptiveModalSheet` 恰好达到 oxlint complexity 上限 20，鸿蒙补丁再加分枝必然超标。解法是把分支逻辑提取为纯函数（`resolveShowInputFocusBorder`、`resolveDictationStartErrorKey`、`computeFocusHintVisible`、`resolveModalLayerActive`、`resolveWebPortalEnabled`），修复已并入 0013/0014 补丁。注意参数名不能遮蔽模块级 `isWeb`/`isHarmonyApp`；oxlint 只计直接作用域的 `&&`/`||`/`??`/`?.`/三元/if，嵌套回调内不计。

迁移后 90 项定向 vitest + 27 项 daemon-endpoints 全过，app typecheck 零错误，72 个补丁文件 oxlint 0 错误 0 警告。补丁链不涉及新依赖与新的 EXPO_PUBLIC 变量。

### 端到端验证矩阵（全部通过）

| 验证场景                           | 结果                                                                                                                  |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| 直连主机                           | `localhost:6771` 一次进入 open-project，欢迎页显示 v0.18.2 与新蝴蝶图标                                               |
| 新模型选择器（0.18.2 重点）        | per-provider 分组列表渲染正常，跨供应商搜索「haiku」定位并选中 Haiku 4.5，权限模式选项完整                            |
| 中文会话往返                       | 两轮中文消息正常收发，Markdown/inline code/中文 diff 渲染正确                                                         |
| 权限审批                           | Bash/Write/Edit 审批卡逐张 Accept，代理继续执行                                                                       |
| 文件落盘                           | `hello-0182.txt` 与 `numbers.txt` 内容与指令逐字节一致（第二轮为 steering 改写结果）                                  |
| **流式 steering（0.18.2 新功能）** | 执行中按钮变为「Send and steer」，插话后 agent 放弃原方案、按新指令直接写数字列表                                     |
| Git Changes 面板                   | `hello-0182.txt` +1 行中文 diff 高亮正确                                                                              |
| Files 面板（0.18.2 重写）          | 文件树渲染、搜索过滤「hello」只留匹配项、行内图标正常                                                                 |
| 文件查看器与操作菜单               | bottom sheet 打开，行号/字节数正确；「…」菜单触屏可达，含 Reveal in Files / Download / Copy path / Copy relative path |
| Copy path（非安全上下文）          | 点击出现「Copied Relative path」toast——0.18.2 的剪贴板修复在 `paseo://` 自定义 scheme 下生效                          |
| Download                           | 点击出现「Download complete」toast，应用内流程无报错                                                                  |
| 冷启动恢复                         | force-stop 重启后自动恢复同一工作区会话与全部历史（IndexedDB v1→v2 迁移路径无异常）                                   |
| JS 控制台                          | 全程无异常、无 error 级日志                                                                                           |

证据截图：[会话与中文回复](evidence/paseo-0.18.2-session-done.jpeg)、[Changes 面板](evidence/paseo-0.18.2-explorer.jpeg)、[文件操作菜单](evidence/paseo-0.18.2-file-actions.jpeg)、[文件搜索](evidence/paseo-0.18.2-file-search.jpeg)。

### 「bottom-sheet 冻结」虚惊一场（调试要点）

测试中途曾观察到 Agent settings 弹层关闭动画以龟速渐近爬行、永不卸载、面板内点击全部失效。**根因不是代码**：模拟器自动锁屏后应用退到后台，ArkWeb 暂停整个 WebView 的 JS 计时器与 rAF，reanimated 弹簧动画被冻结在中途。`power-shell timeout -o 86400000` 覆盖模拟器熄屏时间后，弹层 1 秒内正常开关，全部点击响应恢复。教训：**模拟器 UI 测试前先 `power-shell wakeup` + 覆盖熄屏时间 + `uitest uiInput swipe` 解锁**；遇到界面「冻结」先查 `document.visibilityState` 和 rAF 是否在走，再怀疑代码。

### 发布产物

- 调试 HAP（已签名）：`artifacts/OH-Paseo-0.18.2-universal-debug.hap`（本轮模拟器验证所用）
- 发布 HAP（未签名）：`artifacts/OH-Paseo-0.18.2-universal-release-unsigned.hap`，SHA-256 `04fa50b358c1cead036d23249fffc85be44e981e9d027dc744d24989b55c95a7`，`0.18.2 / 1000014`，无签名块；43 个 rawfile web 资源与 `runtime/verified-paseo-0.18.2` 快照逐字节一致（`index.html` 差异仅为管线注入 `/__native/capabilities.js`，预期内）。

## 当前交接（2026-11-30）

原版 `0.18.1 / 1000013` 已在 Mate 90 Pro API 26 模拟器完成 **Claude 代理端到端验证**：真实 daemon 驱动 `claude` CLI，应用界面完成全部交互。本轮验证了 11 月 28 日遗留的「真实 AI 会话」空白。

| 验证场景         | 结果                                                                                              |
| ---------------- | ------------------------------------------------------------------------------------------------- |
| 直连主机         | 欢迎页 Direct connection 填入 `localhost:6771` 后进入 open-project，品牌为 Paseo for HarmonyOS    |
| 工作区与会话历史 | 侧栏展开 emulator-check，进入 main 后完整回读第一轮提问、命令与文件读取摘要、`node --test` 答案   |
| 界面发送消息     | 中文提示词经输入框发出，代理从 idle 转 running                                                    |
| 权限审批         | Write 工具弹出 Deny / Accept 审批卡，点 Accept 后代理继续，31 秒完成并回复「已创建」              |
| 文件落盘         | Mac 侧 `emulator-check/claude-e2e-proof.txt` 内容为「鸿蒙端到端验证通过 2026-11-30。」            |
| Git 差异面板     | Changes 列出 README.md +1、`claude-e2e-proof.txt` +1、`e2e-marker.txt` +1，中文 diff 高亮渲染正确 |
| 冷启动恢复       | force-stop 后重开应用，自动恢复同一工作区与全部对话历史                                           |

证据截图：[对话与审批](evidence/paseo-0.18.1-claude-chat.png)、[Git 差异面板](evidence/paseo-0.18.1-claude-changes.jpeg)。语音按钮与鸿蒙语音链路在 11 月 29 日专项中已验收，本轮未重复。

### 模拟器调试要点（本轮实测踩坑）

- **端口转发必须用 `hdc rport`，不是 `fport`**。`fport` 是把宿主流量转发进设备，`rport` 才是设备回连宿主。方向用反时规则显示 `[Forward]` 但 `/proc/net/tcp` 里没有监听，应用报「Transport closed (code 1006)」。
- **宿主 daemon 端口不要和设备转发端口相同**。`hdc` 服务自身会在宿主 `::1` 监听同名端口，与 daemon 的 IPv4 监听冲突形成黑洞。本轮组合：设备 `tcp:6771` → 宿主 `tcp:6785`。
- **daemon 监听地址要用 `[::]:端口`**。只绑 `127.0.0.1` 时 hdc 回连走 IPv6 `::1` 被拒。`[::]` 双栈后 IPv4/IPv6 均通。0.18.1 快照的 dev 入口：`PASEO_HOME=/tmp/<home> PASEO_LISTEN='[::]:6785' PASEO_CORS_ORIGINS='*' PASEO_SKIP_DEV_SERVER_BUILD=1 ./scripts/dev-daemon.sh`。
- 应用侧 Host 填 `localhost` + 转发端口；`10.0.2.2` 网关在这台 Mac 上被 VPN 劫持，不可用。
- 快照首次使用需 `npm ci`（本轮在线执行成功，此前的离线缓存只恢复了前端依赖，服务端构建缺 `pino`、`concurrently`）。`npm run build:server` 内的 `concurrently` 可替换为顺序执行 `build:client` → `build:highlight` → `build:plugin` → `build:relay` → server/cli 各自 build。
- daemon 若要驱动 claude，直接读宿主 `~/.claude` 凭据即可，无需额外配置。
- WebView 内 React Native Pressable 不吃 CDP `Runtime.evaluate` 派发的合成事件，`Input.dispatchMouseEvent` 有效。发送按钮等控件坐标用 `getBoundingClientRect` 现取，不要按截图比例推算（ArkWeb 视口 CSS 尺寸与物理像素比例不固定）。

### 发布状态

release 分支已提交 0.18.1 全部适配源码。本轮验证所用的应用与发布产物内容一致（voice-ui 修正版即最终补丁链）。云智工坊仍为 `0.16.2 / 1000012`，未变。

## 当前交接（2026-11-28）

原名称版的构建目标是官方 [Paseo v0.18.1](https://github.com/getpaseo/paseo/releases/tag/v0.18.1)，提交 `57bdc689cc2db3b310e3588cf535137114a317d4`，包名 `moe.kiwi.ohpaseo`，目标版本码 `1000013`。原版单独使用 `runtime/verified-paseo-0.18.1`。工坊继续使用原来的 0.16.2 快照。[构建入口](../README.harmonyos.md)

- 从 GitHub 官方发行页取得完整源码归档，核对提交和官方 Git 树的 8,014 个文件 SHA 后生成独立快照。12 个补丁顺序应用及重复检查通过，5 个使用 0.18.1 专属版本，涉及 45 个 TypeScript 文件。
- 使用本机已有的 Vitest 单独执行 4 份目标源码测试。连接地址解析 27 项、扫码状态 6 项、推送订阅 10 项、通知点击 3 项，均通过。用上游 lint 配置检查 45 个改动的 TS/TSX 文件，0 错误、0 警告。应用工作区完整类型检查通过。
- [已签名的调试 HAP](../artifacts/OH-Paseo-0.18.1-universal-debug.hap) 为 `0.18.1 / 1000013`，SHA-256 `c04d056e2575dadbb213d063e80ab409a35b45fc99bf2078393e0487d6a30d48`。完整离线 `npm ci` 缺少缓存，从锁文件及哈希恢复了前端构建依赖，执行上游 postinstall 后导出 ArkWeb 网页。编译并签包前先清理模块，消除早期 OpenHarmony 构建留下的 `rpcid.sc` 和 DevEco 的 `00401004` 错误。

### 共享模拟器

DevEco Studio 设备管理器使用默认实例目录 `~/.Huawei/Emulator/deployed` 和默认镜像目录 `~/Library/Huawei/Sdk`。各实例使用已安装的 HarmonyOS 7.0.0.107 SP8、API 26 arm64 系统镜像，可在其他项目中直接选择。华为镜像目录域名 `devecostudio-drcn.deveco.dbankcloud.com` 解析失败，官方安装流程在查询手机、平板和二合一镜像元数据时中止。本轮冷启动与应用测试使用已有默认镜像。

| 类型   | 实例名称                                                           | 本地系统冷启动 |
| ------ | ------------------------------------------------------------------ | -------------- |
| 手机   | Mate 90 Pro API 26、Pura 90 API 26、nova 16 API 26、Mate X7 API 26 | 4 台确认完成   |
| 平板   | MatePad Pro 13 API 26、MatePad Air 12 API 26                       | 2 台确认完成   |
| 二合一 | MateBook Pro API 26、MateBook Fold API 26                          | 2 台确认完成   |

逐台读取 `Log/qemu.log` 的 `guest os boot completed` 确认系统启动。应用部署使用 DevEco 的原版工程运行入口。

| 实例                  | Paseo 0.18.1 验证                                                         |
| --------------------- | ------------------------------------------------------------------------- |
| MatePad Air 12 API 26 | DevEco 确认安装并启动 `moe.kiwi.ohpaseo`                                  |
| Mate 90 Pro API 26    | DevEco 确认安装启动，ArkWeb 调试目标回读到 `paseo://app/welcome`          |
| Pura 90 API 26        | DevEco 确认安装启动并转发 ArkWeb 调试端口                                 |
| nova 16 API 26        | DevEco 确认安装启动并转发 ArkWeb 调试端口                                 |
| Mate X7 API 26        | DevEco 确认安装启动并转发 ArkWeb 调试端口                                 |
| MatePad Pro 13 API 26 | DevEco 确认安装启动并转发 ArkWeb 调试端口                                 |
| MateBook Pro API 26   | 首次启动返回 `00402027`，模拟器进入桌面后重试成功，并转发 ArkWeb 调试端口 |
| MateBook Fold API 26  | 首次启动返回 `00402027`，模拟器进入桌面后重试成功，并转发 ArkWeb 调试端口 |

### 端到端测试

本轮逐台运行。使用 HDC 为客户端转发本机隔离测试 daemon，客户端和 daemon 均为 0.18.1。测试在独立的 `emulator-check` 仓库与 `HarmonyOS E2E` 工作区完成。

| 实例                  | 直连和工作区                                     | 文件预览与 Git 差异                                                                                    | 重新加载                                                       |
| --------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- |
| Mate 90 Pro API 26    | 界面直连成功，打开测试工作区                     | README 预览显示 `PASEO-ARKWEB-1128`。Changes 渲染已修改的 README 与新增的 `e2e-marker.txt`，共 +3 / −0 | 重新加载 ArkWeb 后恢复同一工作区                               |
| MatePad Pro 13 API 26 | 界面直连成功，平板横屏显示宽屏工作区             | README 预览显示同一标记。Changes 列出两处变更，中央 diff 显示修改内容与新增文件正文                    | 重新加载后恢复工作区，重新打开侧栏后 Files 和 Changes 均可操作 |
| MateBook Pro API 26   | 桌面窗口直连成功，打开测试工作区                 | README 预览显示同一标记。Changes 中的两个文件及正文均已核对                                            | 重新加载后恢复同一工作区及侧栏                                 |
| Pura 90 API 26        | 界面直连成功，打开测试工作区                     | README 预览和两处 Git 变更均已核对。关闭预览后有透明遮罩挡住点击，重新加载后进入 Changes               | 恢复同一工作区                                                 |
| nova 16 API 26        | 界面直连成功，打开测试工作区                     | README 预览和两处 Git 变更均已核对。关闭预览时复现同一透明遮罩，重新加载后进入 Changes                 | 恢复同一工作区                                                 |
| Mate X7 API 26        | 展开屏直连成功，打开测试工作区                   | README 由工作区窗格显示，Changes 渲染两处变更                                                          | 恢复同一工作区                                                 |
| MatePad Air 12 API 26 | 界面直连成功，宽屏工作区可操作                   | README 预览显示同一标记，Changes 列出两处变更并渲染 diff                                               | 恢复同一工作区                                                 |
| MateBook Fold API 26  | 更新到修正包，模拟器进入桌面后重试启动并直连成功 | README 预览显示同一标记，Changes 列表与中央 diff 均通过                                                | 恢复同一工作区                                                 |

手机和平板首次出现系统键盘设置时，选用 Celia Keyboard 基础模式。MatePad Pro 13 在键盘设置覆盖应用期间曾出现侧栏标签未显示和文件持续加载，回到 Paseo 后恢复，重新加载界面后复测通过。已移除测试实例上的临时主机和 HDC 转发，确认模拟器窗口关闭且 HDC 离线后才切换设备。

关闭工作区文件预览的修复已加入 0.18.1 平台补丁。ArkWeb 的关闭按钮和系统返回直接走原有的未保存更改检查，关闭成功时由工作区移除弹层及遮罩。三个定向用例、应用类型检查、lint 及从干净上游重放全部补丁均通过。

[签名修正包](../artifacts/OH-Paseo-0.18.1-universal-sheets-qa-debug.hap) 使用本地缓存离线构建，版本为 `0.18.1 / 1000013`，SHA-256 `b02b4a72ee833b2d56d451e1287714e3be87047447fa7f44c6be9d69f14c0aac`。Pura 90 和 nova 16 原位安装修正包后，关闭 README 预览即可直接进入 Changes，两处 Git 变更正确显示。nova 16 另通过系统 Back 关闭预览。两机都通过重新加载与工作区恢复，临时测试主机和 HDC 转发已从设备清除。

八台模拟器均已关闭。隔离测试 daemon 已正常退出，临时仓库和服务状态已清除，端口已释放。测试范围覆盖直连、工作区打开、文件预览、Git 差异和页面重载。终端和真实 AI 会话仍待专项验证。

### PC UI 专项测试（2026-11-28）

逐台使用 MateBook Pro 和 MateBook Fold API 26，安装同一签名修正包并连接独立的 Paseo 0.18.1 测试主机。MateBook Pro 的原生应用窗口实际拖动至 1101、906、709 和 582 CSS 像素宽，窗口高度约 697 CSS 像素。MateBook Fold 的窗口实际在 1113 和 574 CSS 像素之间切换，高度约 705 CSS 像素。夹具包含长文件名、235 字符的代码行和三处 Git 变更。

| 优先级 | 问题                               | 复现步骤及结果                                                                                                                                                                                                                                                                                        |
| ------ | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 高     | 重命名界面显示的值与提交的值不一致 | 从命令中心打开 Rename workspace，输入新名称，在弹层仍打开时拖过 600 CSS 像素。MateBook Pro 的 709→582 与 582→709、MateBook Fold 的 1113→574 均重新显示旧名并丢失焦点。MateBook Pro 在 582→709 后点击 Rename，实际保存了界面已不显示的草稿。已将隔离工作区恢复到原名称。                               |
| 中     | 窄窗弹层的键盘焦点跑到遮罩后面     | MateBook Pro 582 CSS 像素、MateBook Fold 574 CSS 像素下，从重命名输入框开始按四次实体 Tab，焦点落在遮罩下的 Open menu。MateBook Fold 此时按 Enter 可打开背景侧栏，重命名弹层仍可见，两次 Esc 均未关闭弹层或侧栏，点击可见的 Cancel 后弹层关闭。MateBook Pro 未打开背景侧栏时，实体 Esc 可以关闭弹层。 |

重命名表单在宽窄布局间切换时重新挂载输入框。输入框从原始名称初始化，提交仍读取父组件中的草稿。相关实现为 `components/rename-modal.tsx` 与 `components/adaptive-modal-sheet.tsx`。

| 通过的检查      | 结果                                                                                                                                                                        |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 桌面直连弹窗    | 1101 CSS 像素下，Tab 遍历表单后回到 Close，按 Esc 关闭并恢复到 Direct connection 按钮。                                                                                     |
| 命令中心与设置  | Ctrl+K 打开命令中心，Rename workspace 执行后输入框立即获焦。709 CSS 像素下设置导航和详情均可点，582 CSS 像素下详情切为单页，返回两次恢复原工作区。                          |
| 文件与 Git 差异 | 长文件名可打开，709 CSS 像素下 README 的 diff 能在约 389 CSS 像素宽的区域独立横向滚动，开启换行后页面没有出现横向溢出。代码区域右键菜单列出 Copy、Copy line 和 Select all。 |
| 分栏与缩放      | 709 CSS 像素下 Split pane right 共用一个标题栏，两个窗格都有标签栏。将左窗格拖至 174 CSS 像素后标签栏仍存在。跨到 582 后再恢复 1101，两个窗格及文件、Diff 标签保留。        |

宿主系统授权提示拦住了系统最大化操作，最大化仍待验证。上述结果来自修复前的签名包。

#### PC UI 修复与验收

原版的 [0.18.1 平台补丁](../web/patches/0.18.1/0013-arkweb-modal-focus-and-rename.patch) 修复重命名草稿与焦点、ArkWeb 窄窗弹层的键盘隔离，以及切回窄窗后弹层被旧状态卡住的问题。保留平台补丁的连续重放校验。应用类型检查、改动文件 lint 和五份定向测试共 46 项通过。

| MateBook Pro API 26 验收                    | 实测结果                                                                                                       |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| 原生窗口 709→580→709 CSS 像素，重命名后保存 | 两次切换均保留草稿和输入焦点。保存结果与界面一致，测试工作区名称已恢复。                                       |
| 宽窗保存关闭，再缩到 580 后重开             | 同一窗口、同一应用会话中可正常重开，无需刷新。                                                                 |
| 窄窗弹层键盘                                | 9 次 Tab 与 6 次 Shift+Tab 都留在弹层内。Enter 未打开背景侧栏，Ctrl+K 未打开背景命令中心，Esc 关闭弹层。       |
| 快速跨断点与常规流程                        | 连续拖动窗口往返后，窄窗仍保留草稿和输入焦点，Esc 关闭后遮罩消失。README 预览及三处 Git 变更的 diff 渲染通过。 |

[签名 PC UI 修正版 HAP](../artifacts/OH-Paseo-0.18.1-universal-pc-ui-debug.hap) 为 `0.18.1 / 1000013`，SHA-256 `33dd715fb96332a1879945866ad6dbf35022f61e62cb7e85cc1ca0d3ceb8f286`。修正版已原位安装到 MateBook Pro 模拟器。

### 鸿蒙语音专项（2026-11-29）

Mate 90 Pro API 26 手机模拟器复现了两个问题。听写按下后直接报权限错误，系统没有弹窗。录音栏和实时语音栏只有图标、计时或波形，无法从界面读出两种转写提交动作及当前语音状态。

| 路径       | 修正包验收                                                                                                                                                                            |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 麦克风授权 | 实际系统授权窗口出现。拒绝后显示系统设置指引。允许后 ArkWeb 返回一条 live 音轨，测试立即结束该音轨。授权只允许内置原版页面申请麦克风，云智工坊 staging 检查确认剔除了该权限。         |
| 听写       | 合成音频经应用和隔离主机转写。取消后恢复输入框。插入后转写进入草稿，发送后聊天中出现新消息。隐藏的编辑器不再接收焦点，两种结束方式均释放音轨。                                        |
| 语音模式   | 320 和 366 CSS px 下，聆听、静音和取消静音均有明确反馈，结束后退出录音并恢复编辑。合成语音触发主机 VAD 和转写。固定测试播报进入“朗读中”再返回“聆听中”，主机收到 `audio_played` 回执。 |
| 窄屏与语言 | Mate 90 Pro 原始 366 CSS px，以及同一 ArkWeb 调试会话的 320 CSS px 模拟，两栏按钮命中正常。320 CSS px 下另切换简体中文检查了听写和静音后的操作标签。                                  |

[签名语音 UI 修正版 HAP](../artifacts/OH-Paseo-0.18.1-universal-voice-ui-debug.hap) 为 `0.18.1 / 1000013`，SHA-256 `079b812b7df20bfb0fec7779796dbebbdb424a31b7dc09611fcca0d04ec1ef4a`。HAP 签名及 Profile 验证通过。补丁链回放检查、应用类型检查、改动文件 lint 和 82 项定向测试通过。

[鸿蒙语音 API 调研](harmonyos-voice.md) 记录端侧普通话听写、消息朗读和实时模式的接入条件。模拟器转写和播报使用本机测试夹具，鸿蒙原生模型出声、识别准确率及真机双工打断仍待验证。

## 历史交接（2026-11-20）

两款鸿蒙客户端已跟进 Paseo 0.16.2 并原位安装到 Mate 80 Pro Max。构建使用独立快照，原有 0.15.4 快照完整保存在 `runtime/verified-paseo-0.15.4`。华为草稿当前选定 0.15.4。[本轮双版本验收](paseo-0.16-validation.md)

## 历史交接（2026-11-14）

当前工作是双品牌构建与华为应用市场草稿：商店版使用 **云智工坊** 和已批准的 B / LINK 图标，原名称版保留 Paseo。两版共用官方 **Paseo v0.15.4** 基线，固定提交 `1c00b365c9e0b74c1580eba33d905d693125ae21`；商店版使用独立包名、签名配置及通知身份，不改原版升级链。品牌规则见 [branding.md](branding.md)。

华为后台已创建独立应用身份，应用信息、三端图标、分类、AI 主标签、官网和反馈路径已确认保存。2026-11-13 曾因名称沟通歧义保存为“云创工坊”；用户在无人值守授权范围内确认按最初方案继续后，2026-11-14 已通过浏览器界面将应用名称恢复为 **云智工坊**，刷新后侧栏和基础信息均显示新名称，包名及各 ID 不变。年龄分级、隐私标签、AI 文本生成声明及审核备注此前已保存并刷新核实；审核操作说明已准备，未上传为自测证明。**只保存草稿，不提交审核、不发布**。准确后台状态、资料路径及缺口见 [appgallery.md](appgallery.md) 和对应 JSON，不得把本地准备或未确认编辑写成后台完成。

2026-11-14 已通过 AGC 浏览器界面签发 `Yunzhi-Workshop-Release-20261114` 发布证书和同包名 release Profile，未调用 Provisioning API。证书有效期为 2026-11-14 至 2029-11-14，证书链长度 3，Profile 类型为 release、分发类型为 `app_gallery`、包名为 `moe.kiwi.yunzhiworkshop`、状态生效。正式签名 APP 已通过 `verify-app` 与 `verify-profile`，上传 AGC 后解析成功并保存到 `0.15.4 / 1000010` 版本草稿，界面确认“保存成功。”且仍为“未提交 / 准备提交”。私钥仅保留在本机原密钥库，口令与密钥未写入仓库。产物摘要与验签路径以 [build-validation.json](../distribution/huawei/yunzhi/build-validation.json) 为准；设备上的商店版品牌与隐私流程仍需独立验收，历史 Paseo 测试不能替代。

推送插件已加入按版本隔离的注册、独立凭据选择与通知路由，类型、lint 和 5 项定向测试通过。改名后 Web 客户端 21 项品牌/隐私同意定向测试、类型检查与 lint 通过；实际原生源码的隔离生命周期测试通过，覆盖缺失/旧政策 hash 时不申请通知权限、不调用 Push Kit，当前政策同意后的启用和重启续用，以及 Paseo 行为保持。离线政策在关于页阅读，同意发生于首次开启通知及政策更新后；原生与 Web 的政策 hash 来源一致且在构建时核对。未重载运行中插件，未重启正式 `6767` daemon，华为云实际送达尚未验证，见 [推送状态](harmonyos-push.md)。

本次品牌改动之前，原名称版 `0.15.4 / 1000010` 已在平板和 MateBook Pro 原位升级并通过核心端到端测试，且已发布 [harmonyos-v0.15.4](https://github.com/TennousuAthena/OH-paseo/releases/tag/harmonyos-v0.15.4)。这些结果仅属于当时 8 个补丁的发布产物，不自动覆盖新增双版本变更。安装证据和测试边界见 [0.15 系列记录](paseo-0.15-validation.md)。电脑最近地址为 `192.168.2.120:40679`；手机最后确认安装的仍是 0.15.2。用户确认过的未改动扫码等功能不重复专项回归。

`runtime/verified-paseo` 是独立安装依赖的 0.15.4，旧快照保留。不覆盖 `upstream/paseo` 的已有修改，不通过卸载原版或读取私密配对数据解决商店版签名问题。

## 历史交接（2026-11-06）

鸿蒙适配已跟进官方 **Paseo v0.15.2**，固定提交 `e896c05b09707e711a2324fcab7da84a0ae57291`。MateBook Pro（HAD-W32）、MatePad Pro（WEB-W00）及用户随后要求更新的 Mate 80 Pro Max（SGT-AL10）均已原位升级至 `0.15.2 / 1000009`，沿用现有签名。电脑地址由用户纠正为 `192.168.2.120:42477`，平板继续使用 `192.168.2.220:43789`；手机地址为 `192.168.2.136:45965`，已核实安装版本并启动成功，未追加未改动功能测试。

电脑已核验关于页、新版主题预览网格、首次设置入口和冷启动恢复；平板已核验横屏、用户实际旋转后的竖屏、触屏 Return 换行与隔离主机消息往返。电脑和平板升级前后的主机配置、草稿和设置摘要一致。原工作区离线是用户内网未开启，按用户要求不处理其连接；用户确认扫码正常，后续只测本次变更影响的部分。具体产物与验证范围见 [0.15 电脑与平板验证](paseo-0.15-validation.md)。

8 个补丁已重新基于干净 0.15.2 生成并验证可重复应用，保留上游新版设置与布局变化。实际构建仍统一读取 `runtime/verified-paseo`，0.14.0 快照及依赖保留在 `runtime/verified-paseo-0.14.0`；不要复用其他版本的依赖或覆盖 `upstream/paseo` 原有改动。

用户随后授权上传本版 Release，发布标签为 `harmonyos-v0.15.2`，沿用预览版与未签名 release HAP 的惯例。公开产物、校验和及验证范围见 [0.15 发布产物](paseo-0.15-validation.md#公开发布产物)。

可选 `harmonyos-push` 插件已验证兼容 0.15 并热加载为 `running`，正式 6767 daemon 未重启。华为云实际送达仍受此前暂缓 AGC 签名迁移的决定限制，见 [推送配置状态](harmonyos-push.md)。本轮临时测试主机、反向端口和临时文件均已清理，平板保留开发调试连接与 24 小时亮屏超时覆盖。

## 历史更新（2026-10-31）

鸿蒙适配已跟进官方 **Paseo v0.14.0**，固定提交 `8c6de842a3157530c26a7a94c78a3d647fb96ce9`。按用户要求先在 MatePad Pro（WEB-W00）开发测试，已原位升级至调试版 `0.14.0 / 1000007`。手机与 PC 的完整回归仍待进行。

用户随后要求安装到 HUAWEI Mate 80 Pro Max（SGT-AL10）。已用相同通用调试包原位覆盖手机上的 0.13.0，Bundle Manager 确认 `0.14.0 / 1000007`。启动命令因手机锁屏返回 `10106102`，待用户解锁后验证启动；不应关闭开发者模式或改动锁屏设置。PC 尚未安装本轮版本。

用户已授权推送源码并发布 `harmonyos-v0.14.0`。沿用公开预览版及未签名 release HAP 的惯例，产物、校验和与验证范围统一见 [0.14 平板验证](paseo-0.14-tablet-validation.md#公开发布产物)。

构建、版本同步和默认安装产物统一使用 `runtime/verified-paseo`。旧快照保留在 `runtime/verified-paseo-0.13.0`；不要复用旧版本依赖或生成文件。`upstream/paseo` 原有改动保留。构建准备与安装命令见 [README.harmonyos.md](../README.harmonyos.md)，本轮结果、产物与待办见 [0.14 平板验证](paseo-0.14-tablet-validation.md)。

本轮补齐了旧补丁遗漏的鸿蒙宿主/扫码能力导出，修正输入框补丁以保留上游发送快捷键设置，并加入 Web 导出版本、提交及补丁摘要校验。后续升级必须从干净上游验证全部补丁；不能把旧快照中的手工修复当成补丁集的一部分。

## 历史更新（2026-10-22，以下版本和运行进程信息不代表当前状态）

平板新增外链系统浏览器打开和系统 Back 分层返回，已完成真机验证并安装 release 内部版本 1000003；手机按用户要求未动。用户随后在手机体验后确认发布，GitHub 公开包已覆盖为 1000003。见 [导航验证](navigation-validation.md)。用户要求插电平板保持常亮，当前保留常亮锁与 24 小时超时覆盖，后续不要默认恢复。

最新启动流程改为 HAP 内置 Paseo Web UI（`paseo://app/`），移除原生开发主机连接页；先进入 Paseo，再在应用内添加主机。手机已验证直接连接、项目列表、历史任务与冷启动恢复；见 [内置界面验证](bundled-startup-validation.md)。随后手机和平板已加入系统扫码入口，均通过真实二维码经 relay.paseo.sh 配对并加载项目，已升级到 release。见 [扫码验证](qr-scan-validation.md)。PC 尚未回归此启动改动。旧远程 origin 配置需重新添加，daemon 数据保留。

最新通用 release 已覆盖上传到 GitHub `harmonyos-v0.12.0`，内部版本 1000003，包含内置界面、扫码、外链浏览器打开与系统返回修复。新包 SHA256：`5aca46cdf1fef0f509f48b7fd4ac66922604fc4d563959b84a6f1290f9e7d3e2`；扫码轮设备实测安装为内部编号 1000001；其后平板已继续升级至导航修复 1000003。

版本跟随已落实：当前上游客户端 0.12.0 → 鸿蒙 versionName 0.12.0、versionCode 1000003。构建前 scripts/sync-app-version.py 自动同步，HAP 文件名也读取上游版本；重复构建不递增，版本变更递增内部编号。三台设备已升级并通过 bm dump 核实版本。最新产物 `artifacts/OH-Paseo-0.12.0-universal-release.hap`，SHA-256 `86cec16ed504e6f26b988277b91238b2cb6976080eace314ed117776714ae9ac`，包含此前主题和安全区修复。下文旧版本包哈希为历史证据。

应用显示名和窗口标题已按用户要求改为 **Paseo**，应用及启动图标使用上游固定提交中的官方 PNG。包标识保留 `moe.kiwi.ohpaseo`，升级后原工作区正常恢复；来源见 [branding.md](branding.md)。

用户明确项目仍在开发，核心流程验证不等于开发完成。按最新反馈已删除额外的“OH-Paseo / 连接设置 / 重新加载”顶部工具栏；正常页面直接显示 Paseo，当前已进一步移除地址配置入口，首次进入内置 Paseo 欢迎页。新包已安装到 MateBook Pro，原工作区恢复正常。

用户已明确确认本轮采用 **远程 daemon + 鸿蒙客户端**。MateBook Pro 的真实 Codex 修复任务、终端、Git diff、中文编辑、审批接受/拒绝、断线恢复、升级与冷启动恢复均已验证。当前设备安装的是 release 构建模式的 `0.1.0`，仍使用已登记设备的 debug 签名。

- 当前入口：`platform/harmonyos/entry/src/main/ets/pages/Paseo.ets`；内置 Web UI，主机由 Paseo 添加并持久化。P0 探针源码保留。
- 构建：`bash scripts/build-hap.sh debug` / `release`；使用 DevEco 自带 Node，系统 Node 26 不能直接用于当前 Hvigor release 构建。
- 已修复：Web.src 状态变化不导航，改为显式 `controller.loadUrl`；增加 `GET_NETWORK_INFO` 以修复恢复在线后审批停滞；排除约 245 MiB 的旧 Node 动态库。
- `upstream/paseo` 接手前已有 Claude provider 源码删除和依赖修改，原样保留。当前 6769 服务仍运行；需要重启时使用报告中的固定源码快照，不要重置工作树，也不要盲删 PID 文件。
- 临时 6770 启动验证服务已停止，过期 9226 WebView 转发已移除。用户正式 6767 daemon 未改动。
- PC、平板、手机核心流程已各完成一轮验证；两小时持续运行、长期睡眠、公网 TLS/鉴权、语音及文件附件尚未验证。最新统一包已覆盖 PC/平板并验证启动；本轮未重复 PC/平板的完整横竖屏流程。

## 以下为接手前历史记录

历史记录中的“原生路线全面不可行”“ArkWeb 探针全绿”“P1 尚未开始”等描述，不作为当前验收结论。当前事实以上述报告为准。

> 日期:2026-10-22。本文档面向接手此项目的 Agent/开发者,包含全部必要上下文。
> 阅读顺序:本文件 → `docs/development-plan.md`(原始计划)→ `docs/p0-progress.md`(实测记录)。

## 项目目标

把 Paseo(AI coding agent 环境,upstream: `upstream/paseo` @ `3081b99`)交付到 HarmonyOS 设备,顺序 PC(2in1)→ 平板 → 手机。

## 当前阶段结论(最重要)

**P0 可行性门槛已完成,核心结论:路线 A(在设备上原生跑 daemon)在 HarmonyOS NEXT API 26 上不可行。** 已切换 **路径 1:远程 Paseo daemon + ArkWeb 客户端**, daemon 跑在 Mac 上,设备端只做 ArkWeb UI。

三条 P0.3 实测否决证据(详见 `docs/p0-progress.md`):

1. `fork+execv` 独立二进制 → `EPERM`/`EACCES`,SELinux 全面禁止 app exec(包括 HAP 内 libs/、filesDir、shell domain 的 /data/local/tmp)
2. 嵌入式 `libnode.so` → 过了 dlopen/SIGSYS/io_uring 三关后,死在 V8 `CHECK(errno == ENOMEM)`(release build 无行号,系统性 errno 语义冲突)
3. HNP → `/system/bin/hnp` 存在但系统内部,第三方不可用

**P0.4 ArkWeb 探针全绿**:crypto/WebCrypto、IndexedDB、WebSocket、Worker、WASM、localStorage、fetch 全部 OK。UA = Chrome/144 (ArkWeb/7.0.0.109)。

## 环境(已配好,勿重配)

### Mac 侧

- 工作目录:`/Users/USER/Workspace/DevEco/OH-Paseo`
- SDK:`~/Library/OpenHarmony/Sdk/26.0.0/`(IDE 管理,优先)与 `~/OpenHarmony/sdk/26.0.0/`(备用)
  - **注意**:IDE SDK 的 `native/build-tools/cmake/bin/ninja` 原是 x86_64-only,已用 `~/OpenHarmony/sdk` 的 arm64 版本覆盖
- hdc:`/Applications/DevEco-Studio.app/Contents/sdk/default/openharmony/toolchains/hdc`
- 签名:`~/.ohos/config/default_harmonyos_zRv_rptXdDYmFhxchOhaGsjXdIZajeXXqEQ60qbFtTk=.{cer,p12,p7b}`,debug profile,UDID 白名单含测试 PC
- Node:系统 `/opt/homebrew/bin/node` v26.12.0(.tool-versions 要 22.20.0 但无 engines 约束,26 可跑)

### 设备侧

- 测试机:HUAWEI MateBook Pro,HarmonyOS NEXT API 26,arm64-v8a
- hdc TCP:`DEVICE_ADDRESS`(无线调试会掉线,掉了需用户在 **设置→无线调试** 重开,IP/端口可能变)
- Mac LAN IP:`DEVICE_ADDRESS`(同网段)
- 设备 UDID:`ECB6911177DC2447172FAF4CA40A0801B8643A877A0DE1F59BA85AA5E1A8BACF`

### App

- bundleName:`moe.kiwi.ohpaseo`(**不是** com.ohpaseo.dev,Index.ets 里有处旧文本未更新)
- deviceTypes:`["2in1","tablet"]`(API 26 无 "phone" syscap;IDE 有时会把 deviceTypes 重写为仅 tablet,需盯防)
- `module.json5` 里 EntryAbility 必须 `exported: true`(否则 `aa start` 报 10103001)
- `build-profile.json5` 的 `runtimeOS` 必须是 `"HarmonyOS"`(写 `"OpenHarmony"` 会走 os_integration 过期模板,9568257 安装失败)

## 标准操作流程

### 构建 + 安装 + 启动

```bash
cd /Users/USER/Workspace/DevEco/OH-Paseo/platform/harmonyos
./hvigorw assembleHap --mode module -p product=default -p buildMode=debug
# 产物:entry/build/default/outputs/default/entry-default-signed.hap

HDC=/Applications/DevEco-Studio.app/Contents/sdk/default/openharmony/toolchains/hdc
$HDC tconn DEVICE_ADDRESS
$HDC -t DEVICE_ADDRESS install -r entry/build/default/outputs/default/entry-default-signed.hap
$HDC -t DEVICE_ADDRESS shell aa start -a EntryAbility -b moe.kiwi.ohpaseo
```

### UI 自动化(无需用户点屏)

```bash
$HDC -t <dev> shell uitest dumpLayout          # → /data/local/tmp/layout_*.json
$HDC -t <dev> file recv /data/local/tmp/layout_XXX.json /tmp/L.json
# 解析 JSON 找 Button bounds,取中心点
$HDC -t <dev> shell uitest uiInput click <x> <y>
$HDC -t <dev> shell snapshot_display -f /data/local/tmp/s.jpeg   # 截图(必须 .jpeg)
```

### 日志

```bash
$HDC -t <dev> shell "hilog -r"                  # 清 buffer
$HDC -t <dev> shell "hilog" | grep " <PID> "    # 流式,按 PID 过滤
# 应用 tag:OHPaseoUI (domain 0x0004)、OHPaseoNodeProbe (0xD003)、OHPaseo (0x0001)
# 注意 `hilog -x` 在某些版本不会自动退出,用管道+head 或后台跑再 kill
```

### Paseo daemon(Mac 侧,已验证可用)

```bash
cd /Users/USER/Workspace/DevEco/OH-Paseo/upstream/paseo
PASEO_HOME=/tmp/paseo-ohpaseo \
PASEO_WEB_UI_ENABLED=true \
PASEO_LISTEN=0.0.0.0:6769 \
PASEO_CORS_ORIGINS='*' \
PASEO_SKIP_DEV_SERVER_BUILD=1 \
nohup ./scripts/dev-daemon.sh > /tmp/paseo_daemon.log 2>&1 &
```

- 验证:`curl -s http://127.0.0.1:6769/` 返回 200 + HTML
- Web UI bundle 已构建:`packages/server/dist/server/web-ui/`(如上游代码变了重跑 `npm run build:daemon-web-ui`)
- `dev:server` npm script 写死 `127.0.0.1:6768`,要绑 0.0.0.0 必须走 `dev-daemon.sh` + env
- 用户本机另有一个正式 daemon(PID ~465,`127.0.0.1:6767`,PASEO_HOME=~/.paseo)——**不要杀**。我们的实例用 `/tmp/paseo-ohpaseo` 隔离,但 `seed_worktree_paseo_home` 会从 `~/.paseo` 拷 config.json/agents/projects 的 JSON(共享 provider 配置,这是特性)
- daemon 单实例锁:`$PASEO_HOME/paseo.pid`,启动失败先删它 + `lsof -iTCP:6769`

## 当前待办(P1 起点)

**下一步(明确)**:改 `entry/src/main/ets/pages/WebProbe.ets` 的 Web 组件,把 `loadUrl` 从 `resource://rawfile/probe/index.html` 换成 `http://DEVICE_ADDRESS/`,验证 ArkWeb 对 Paseo SPA(Expo web,22MB JS bundle)的兼容性。需要 `INTERNET` 权限(已配)+ 明文 HTTP 可能需 `networkSecurityConfig` 允许 cleartext(API 26 默认拦 http://,如被拦,在 `module.json5` 或 network security config 放行,或换 https/自签)。

P1 剩余:

- `web/host-adapters/` 实现 ArkWeb host bridge(daemon URL 配置、断线重连提示、可能的文件选择器/剪贴板适配)
- P0.2 遗留:v0.12.0 vs 3081b99 差异审计(269 文件,server/app 集中)
- P0.5 路线 ADR 正式成文(P0.3 结论已有素材,在 `docs/p0-progress.md`)
- Paseo SPA 里 RN-web 专有 API 在 ArkWeb 的兼容性逐项踩(IndexedDB 已绿,重点:WebSocket 长连、xterm.js 渲染、IME 输入、剪贴板、wake lock)

## 代码结构现状

```
OH-Paseo/
├── docs/development-plan.md     # 原计划(路线 A 已被否)
├── docs/p0-progress.md          # ★ 全部实测细节/失败证据/裁定理由
├── docs/probes/p03-runtime-sources.md
├── upstream/paseo/              # git submodule-ish clone @ 3081b99,已 npm install
├── platform/harmonyos/          # hvigor 工程
│   ├── hvigorw                  # 包装脚本,自动选 SDK
│   ├── AppScope/app.json5       # bundleName=moe.kiwi.ohpaseo
│   ├── build-profile.json5      # 签名 + runtimeOS=HarmonyOS + "26.0.0" 字符串版本
│   └── entry/src/main/
│       ├── cpp/node_probe.cpp   # 现为 libnode 嵌入探针(SIGSYS handler+io_uring stub 在里面,有参考价值但路线已弃)
│       ├── cpp/napi_init.cpp    # NAPI 注册 startNode/stopNode/status
│       ├── ets/pages/Index.ets  # 按钮:ArkWeb probe / Start embedded Node / Refresh status
│       ├── ets/pages/WebProbe.ets # ← P1 改这里,loadUrl 指向 Mac daemon
│       └── resources/rawfile/probe/index.html  # Web 能力探针页
├── web/host-adapters/           # 空,P1 目标
├── entry/libs/arm64-v8a/        # libnode.so.137(126MB,可留可删;删了要同步清 CMake/ets 引用)
└── certs/                       # 本地 keypair(签名实际走 ~/.ohos/config/)
```

## 已知的坑(避免重踩)

0. **`npm install` 后务必确认 `patch-package` 跑起来。** 上游在 `patches/` 里放了一个
   `@gorhom+bottom-sheet+5.2.14.patch`，负责把 `BottomSheetModalInternalProvider` 从
   `contexts/modal/internal` re-export 到包根。`SheetHostScope`(`_layout.tsx` 手机布局
   必走)从包根 import 这个符号；补丁丢了时它等于 `undefined`,**整个 Paseo 直接白屏
   `Minified React error #130`**。补丁丢失的常见原因:
   - `runtime/verified-paseo` 快照直接复用 `upstream/paseo/node_modules`,跳过了
     `postinstall`;上游那边的 node_modules 也必须在打补丁后状态
   - patch 文件升级后旧 node_modules 应用失败,脚本会 `rm` 掉包让你重装——重装后
     必须再跑 `postinstall`,否则又是无补丁状态
     排查信号:`grep BottomSheetModalInternalProvider node_modules/@gorhom/bottom-sheet/lib/module/index.js`
     应该有结果。没有就先 `PATH="$PWD/node_modules/.bin:$PATH" node scripts/postinstall-patches.mjs`。

1. `compileSdkVersion` API 26 必须字符串 `"26.0.0"`
2. SDK 组件布局:`<sdk>/<26.0.0>/<ets|js|native|...>`,且目录要可写
3. ArkTS:不能匿名对象字面量当类型(需 `interface`),`router.pushUrl`/`getContext` 已 deprecated(仍可用,只告警)
4. `hdc file send` 到 `/data/local/tmp` 的文件 shell 都 exec 不了(SELinux)——别再试这条
5. uitest click 坐标 = dumpLayout bounds 中心点;截图必须 `.jpeg` 后缀
6. `npm run dev:server` 的 PASEO_LISTEN 被 script 内覆盖,自定义端口要走 `dev-daemon.sh`
7. daemon "Another Paseo daemon is already running":删 `$PASEO_HOME/paseo.pid` + 确认端口没占

## 联系人/账号

- 测试机无线调试需要用户手动开(会过期)
- 签名文件由用户通过 DevEco IDE + 华为账号生成,过期/换设备需用户重新生成
