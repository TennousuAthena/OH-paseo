# 云智工坊华为应用市场上架

**2026-12-10 起，云智工坊的开发和上架无限期搁置。** 不跟进上游版本，不整改驳回项，不构建和提交，等用户提出再恢复。版本停在 `0.16.2 / 1000012`，[首轮送审](#首轮送审驳回2026-12-01)被驳回后没有再次提交的记录。以下是搁置前的记录。

2026-11-13 在用户重新授权继续后台操作后，已补齐并确认保存应用信息：手机、平板与 PC/2in1 图标、工具分类、AI 主标签、官网及应用内反馈路径。应用介绍、简短描述和中国大陆发布范围此前已保存。继续完成年龄分级、隐私标签、AI 文本生成声明、负责人姓名与审核备注，版本草稿返回“保存成功。”；刷新后各项保留、保存按钮禁用。后台应用信息仍为“未提交”，版本仍为“准备提交”。

2026-11-13 曾在名称沟通歧义下短暂保存为“云创工坊”。2026-11-14 已通过浏览器界面恢复为正式名称 **云智工坊**；刷新后应用侧栏和基础信息均显示新名称，包名及下表各 ID 不变。核验证据：[云智工坊名称](evidence/appgallery-2026-11-14/yunzhi-name-saved.jpg)。更早截图中的名称仅作为历史证据，不代表当前后台值。

控制台逐项状态以 [submission-status.json](../distribution/huawei/yunzhi/submission-status.json) 为准。2026-11-14 已通过 AGC 浏览器界面签发该包名的发布证书和 release Profile，完成正式签名 APP 构建与验签，并将该包上传到版本草稿。AGC 解析成功后已选取该包并保存草稿，返回“保存成功。”；刷新及软件包管理页确认包名、版本、设备类型正确，版本仍为“未提交 / 准备提交”。独立 localhost 界面预览曾因浏览器 origin approval 被拒绝而停止，未换浏览器或 CDP 绕过。11 月 20 日已在 Mate 80 Pro Max 获取工坊界面截图，隐私流程的真机验收另行记录。此前 Paseo 0.15.4 的端到端测试不能代替新增商店版的验收。

2026-11-20 已将云智工坊 0.16.2 / 1000012 正式签名包选入华为草稿。页面返回「保存成功」。刷新后已确认版本号、四张手机竖图、四张平板横图及「未提交」状态。[手机与平板验收](paseo-0.16-validation.md)

2026-11-21 华为已保存四张 1920 × 1080 的 PC 介绍图。刷新后逐张核对 PC 栏缩略图，手机、平板、PC 各有四张。发布范围已按原定范围恢复为中国大陆，新增国家或地区未勾选。两页自测附件和审核备注也已保存并刷新核实。智能预检仅提示「请输入隐私政策网址」，版本仍为「未提交」。[PC 栏刷新结果](evidence/appgallery-2026-11-21/pc-gallery-saved.jpg)

## 首轮送审驳回（2026-12-01）

首轮提交被驳回，审核意见五条：

1. 缺少 AI 文本生成的资质证明文件。
2. 含 AI 生成文本，未提交人工智能生成合成内容标识相关材料。
3. 核心功能需连接特殊设备（用户自有主机）才能体验，需提供遍历使用的演示录屏。
4. 为用户提供合成生成内容服务前，未进行真实身份信息认证；测试步骤注明应用内无任何实名认证方式。
5. 接入 Claude Code、Codex 等境外大模型违规内容。

逐条法规依据、华为材料要求、可行路径与改造落点的完整调研见工作区三份报告：`../compliance-research.md`（法规与华为要求）、`../codebase-analysis.md`（代码改造落点）、`../domestic-agents.md`（国产已备案 Agent 清单）。要点：

- 实名认证的法规强依据是《互联网信息服务深度合成管理规定》第 9 条，移动电话号码是法定认可方式之一。华为审核指南 50104 明确接受注册/登录时使用手机号等可核实实名制信息。华为账号一键登录（Account Kit）可返回已验证手机号，但该能力仅企业开发者可申请；个人开发者需短信验证码兜底，且需要自建后端。
- 标识合规路径明确：会话界面**持续显示**「AI 生成」提示（GB 45438-2025 要求文字同时含「人工智能/AI」与「生成/合成」要素）、复制文本默认追加显式标识。若应用不提供 AI 生成内容文件的导出/下载，华为 FAQ（doc 50111-10）下只需提交显式标识截图，无需文件元数据隐式标识说明函。文件面板可下载主机工作区文件这一点需要在材料口径中处理。
- 资质证明是最大缺口。华为 doc 80301 对深度合成/生成式 AI 类目要求：标识材料、算法备案查询截图、《安全评估报告》及其在全国互联网安全服务管理平台的「通过」截图。安全评估可自评估但需平台审核通过；算法备案链条周期以月计。BYOK 远程工具架构（用户自备主机、自备 key、应用不向公众提供模型服务）是抗辩方向，但能否豁免需向华为审核互动中心书面问询确认。
- 境外大模型无公开明文黑名单，监管出处是《生成式人工智能服务管理暂行办法》第 20 条；审核实务中 UI 出现 Claude/Codex 名称即被按下。yunzhi 版计划以 `IS_YUNZHI_EDITION` 编译期开关过滤境外 provider 与 ACP 目录，默认仅展示国产已备案 Agent（Qwen Code、Kimi Code、DeepSeek Harness、CodeBuddy 国内站、Qoder CN CLI），改造落点见 `../codebase-analysis.md`。
- 演示录屏要求：版本信息 → 应用审核信息处上传，`.mp4` 或 `.docx`，最多 5 个文件共 500MB，无官方硬时长；需覆盖连接主机 → 发起任务 → AI 输出全链路。

## 应用身份

| 项目              | 已核实值                  |
| ----------------- | ------------------------- |
| 名称              | 云智工坊                  |
| 包名              | `moe.kiwi.yunzhiworkshop` |
| APP ID            | `6917621640634373050`     |
| 项目 ID           | `101653523865680259`      |
| 版本草稿 ID       | `2082367719977567360`     |
| 公开供应商/开发者 | 李卓远                    |
| 目标设备          | 手机、平板、PC/2in1       |

原名称版继续使用 `moe.kiwi.ohpaseo`，公开侧载 APP 使用华为 Developer ID 证书及对应的发布 Profile，见[鸿蒙公开发布](../README.harmonyos.md#鸿蒙公开发布)。两版共用功能源码，品牌与应用身份分开，规则见 [品牌与版本](branding.md)。不要为了商店版卸载原版、迁移其私密数据或替换原版签名。

继续处理时打开[华为控制台已保存的版本草稿](https://developer.huawei.com/consumer/cn/hdc-console/#/app/v2082367719977567360?appId=6917621640634373050&projectId=101653523865680259)或[应用信息草稿](https://developer.huawei.com/consumer/cn/hdc-console/#/app/9249519184596237673?appId=6917621640634373050&projectId=101653523865680259)。保存草稿不代表已审核或对外生效。

## 已准备资料与后台状态

| 内容                   | 本地材料                                                                                                                                                                     | 后台状态                                           |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| 应用介绍、简短描述     | [metadata.zh-CN.json](../distribution/huawei/yunzhi/metadata.zh-CN.json)                                                                                                     | 已确认保存                                         |
| 发布范围               | 中国大陆                                                                                                                                                                     | 2026-11-21 刷新后显示选中 1 个地区，新增地区未勾选 |
| 手机、平板与 PC 图标   | 共用 [1024px 应用图标](../branding/yunzhi/app-icon.png)                                                                                                                      | 已确认保存                                         |
| 分类“工具”、主标签“AI” | 同上架状态记录                                                                                                                                                               | 已确认保存                                         |
| 官网、应用内反馈路径   | 本地元数据及“设置 → 关于 → 问题反馈（GitHub Issues）”                                                                                                                        | 已确认保存                                         |
| 隐私政策正文           | [privacy-policy.html](../distribution/huawei/yunzhi/privacy-policy.html)                                                                                                     | 本地完成，在线托管 URL 未填                        |
| 隐私标签               | [源码分析](../distribution/huawei/yunzhi/privacy-labels.suggested.json)、[平台映射](../distribution/huawei/yunzhi/privacy-labels.portal.json)                                | 已保存并刷新核实，三种场景各 15 项                 |
| 年龄分级               | [问卷记录](../distribution/huawei/yunzhi/age-rating.json)                                                                                                                    | 中国 8+、巴西 10+、其他区域 7+，非儿童专用         |
| AI 功能声明            | 文本生成，其他类型未勾选                                                                                                                                                     | 已保存，标识材料及适用资质待补充                   |
| 审核信息               | 负责人李卓远，备注说明主机架构与自测附件                                                                                                                                     | 手机号与邮箱已填写，手机号验证结果未显示           |
| 自测文件               | [云智工坊 0.16.2 自测记录](../distribution/huawei/yunzhi/self-test-0.16.2.docx)                                                                                              | 两页，上传保存并刷新核实                           |
| 商店版正式软件包       | [云智工坊 0.16.2 / 1000012](../artifacts/Yunzhi-Workshop-0.16.2-universal-release.app)                                                                                       | 已上传、解析并保存到版本草稿；未提交审核           |
| 原名称移植版本地候选   | [OH-Paseo 0.16.2](../artifacts/OH-Paseo-0.16.2-universal-release-unsigned.app)                                                                                               | 本地未签名发行包，手机使用独立的已签名调试 HAP     |
| 商店介绍截图           | [手机](../distribution/huawei/yunzhi/screenshots/phone) · [平板](../distribution/huawei/yunzhi/screenshots/tablet) · [PC/2in1](../distribution/huawei/yunzhi/screenshots/pc) | 每类四张均已保存并刷新核验                         |

本次保存返回“保存成功。”；刷新页面后核对名称、三类设备、分类、主标签、官网和反馈路径均保留，逐个设备标签核对已上传图标加载为 1024 × 1024。后台提示“当前信息已修改，需要提交版本信息并审核通过才可以生效”，保存按钮禁用，状态为“未提交”。证据：[手机图标与分类](evidence/appgallery-2026-11-13/application-info-phone-saved.jpg)、[PC 图标](evidence/appgallery-2026-11-13/application-info-pc-saved.jpg)、[官网与反馈路径](evidence/appgallery-2026-11-13/developer-service-info-saved.jpg)。客服手机、邮箱和 QQ 留空，未使用未经核实的联系方式。

版本草稿新证据：[内容分级](evidence/appgallery-2026-11-13/age-rating-saved.jpg)、[隐私标签](evidence/appgallery-2026-11-13/privacy-labels-saved.jpg)、[AI 文本生成声明](evidence/appgallery-2026-11-13/ai-declaration-saved.jpg)。分级问卷中的“提交”仅保存问卷结果，未操作版本页面的“提交审核”。

华为要求商店信息与安装后的应用名称、图标一致。最终检查需要覆盖桌面、最近任务、启动页、欢迎页、设置、通知以及关于页，不能仅替换商店图标。参见 [华为名称与图标配置](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-nameicon-0000002306265009)。

## 签名与构建

商店版使用独立签名配置与该包名的 release Profile。2026-11-14 已在 AGC 浏览器界面签发 `Yunzhi-Workshop-Release-20261114` 发布证书及同名 release Profile；证书有效期为 2026-11-14 至 2029-11-14，Profile 状态为生效，包名为 `moe.kiwi.yunzhiworkshop`，分发类型为 `app_gallery`，APP ID 为 `6917621640634373050`。证书 MD5 为 `38:F8:0B:ED:A1:8F:7F:CA:38:59:1B:1E:9A:E9:54:B7`，SHA-256 为 `BB:C1:C1:91:5E:F8:D8:D8:D6:3A:33:5B:EB:6B:C9:A7:25:A8:28:01:9B:59:90:6B:95:07:19:4E:29:AF:8B:BC`。申请和公钥记录见 [signing-request.json](../distribution/huawei/yunzhi/signing-request.json)。私钥与口令仅保存在本机私密目录 `~/.ohos/config/yunzhi-release/` 及受忽略的签名配置中，不纳入仓库或公开附件。

双版本构建入口见 [README.harmonyos.md](../README.harmonyos.md#构建和安装客户端)。11 月 14 日归档的历史构建为 `0.15.4 / 1000010`，8,981,742 bytes，SHA-256 为 `94345d7043871f20fe0df7d32deb256aad81e66762b777c00ac286fdf54a9a42`；`verify-app`、`verify-profile`、Profile 包名/APP ID/发布与市场分发类型、证书链和包内品牌均核验通过。原名称版在修复最后一条原生硬编码商店名后完整重建，输出 `OH-Paseo-0.15.4-universal-release-unsigned.app`，包名保持 `moe.kiwi.ohpaseo`，7,809,041 bytes，SHA-256 为 `6df762c5bd0cfddad74c5ea19826160581aa1ee3a408f64ed76075c4ff8c5fe0`；包内无云智工坊名称，内嵌图标与商店版不同。

2026-11-13 改名前两版未签名构建和包结构核验记录继续作为历史证据保留。改名后的最终包在原生资源、Web/HTML/PWA 名称、通知文案及原生与 Web 隐私正文 hash 上保持一致；历史产物与原版既有发布文件均未覆盖。完整路径、大小、摘要和验签结果统一记录在 [build-validation.json](../distribution/huawei/yunzhi/build-validation.json)。编译图标的静态视觉检查保留有效；资源编译器输出为 512 × 512，源图、Web 及上传图为 1024 × 1024。

## 隐私与资料缺口

本地政策基于实际实现：应用本地保存配对配置、草稿和缓存；开发内容发送给用户选择的主机，模型调用由主机配置决定；中继、华为 Push Kit、Scan Kit、GitHub 反馈各有独立处理边界。用户主机上的数据不会因卸载客户端自动删除。

- 建立可直接访问的隐私政策 URL，并核对与应用离线正文一致。当前仍选择“自定义隐私政策”，URL 留空。已检查华为协议服务标准模板，并建立“云智工坊隐私政策”草稿入口，但未补齐、生成或绑定协议，未获得托管 URL。模板要求实际存储地区及联系方式；[华为隐私托管](https://developer.huawei.com/consumer/cn/doc/app/agc-help-privacy-policy-overview-0000002316881805)还涉及标准首启弹窗及应用接入，不能直接替换现有离线政策流程。
- 隐私标签已保存“应用功能、向第三方披露、跨境传输”，各 15 项，未选择分析、个性化或广告营销。第三方与跨境为用户选择主机、模型、中继及主动反馈时的条件性处理；平台宽泛类别不代表采集其说明列出的所有示例。实际接收方法律主体、部署地区、保留期限仍待核实。建议 JSON 中剩余 `null` 是未核实项。
- 关于页可离线阅读隐私政策；首次开启通知时需同意当前政策，政策更新后需重新同意。在此之前不得申请通知权限或调用 Push Kit；这不是应用首启弹窗流程。原生初始化和 Web 功能都要验证。华为专属说明见 [Push Kit](https://developer.huawei.com/consumer/cn/doc/harmonyOS-Guides/push-personal-data) 与 [Scan Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-personal-data)。
- 当前公开反馈渠道为 [项目 Issues](https://github.com/TennousuAthena/OH-paseo/issues)。审核联系手机号与邮箱已填写。后台未显示手机号验证结果。Issues 是公开渠道，不应提交密钥、完整配对信息、私密代码或身份证件。私密隐私请求渠道仍需核实。
- 2026-11-20 工信部通知主体备案通过，主体备案号为 `辽ICP备2026028201号`。阿里云已完成订单中的「云智工坊」显示管局审核通过。阿里云 App 服务列表已核实完整备案号为 `辽ICP备2026028201号-1A`。工坊关于页已在 Mate 80 Pro Max 显示该号，点击后系统浏览器打开工信部备案查询页。11 月 21 日在华为点击「校验证件号」，返回「验证通过」。华为该页没有单独回显完整 App 备案号。
- 根据后台实际要求准备版权凭证、软件著作权或其他真实材料。保留 Apache-2.0 许可及上游归属，不把开源许可证或 AI 生成图标说明替代后台要求的资质。
- 年龄分级及「AI 生成功能涉及文本」已保存。算法备案、安全评估等资质需按实际服务关系单独核验。[华为资质说明](https://developer.huawei.com/consumer/cn/doc/80301)

### AI 生成内容标识材料

用户可在鸿蒙客户端发起新的开发任务，用户配置的 Paseo 主机负责调用模型。客户端展示并可复制返回的文本和代码。据此建议 0.15.4 商店草稿保留「涉及 → 文本」。华为要求在「版权信息 → 授权书及其他材料」上传相应证据。[华为 AI 功能声明](https://developer.huawei.com/consumer/cn/doc/app/agc-help-release-app-ai-0000002485431261/)

华为 FAQ 第 5 问按生成内容文件的导出或下载功能区分材料。现有会话未找到将回复直接导出为文件的入口。文件面板可以下载用户主机上的工作区文件，包括助手写入的文件，应在审核备注中披露。按会话文本场景准备实机截图，展示助手回复及清晰、持续可见的「AI 生成」文字，同时核验复制结果的标识。若工作区下载被认定为生成内容文件下载，应使用华为模板，按实际文件提供显式标识与元数据隐式标识证据。[华为标识材料 FAQ 第 5、7、8 问](https://developer.huawei.com/consumer/cn/doc/app/50111-10/) · [《标识办法》第四、五、七条](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)

11 月 20 日核对已上传的正式签名包，尚未找到可用于证明会话显式标识的文案，实机标识截图和标识附件也待补充。审核备注草案已记入 [上架状态记录](../distribution/huawei/yunzhi/submission-status.json)。

发布前官方入口：[提交 HarmonyOS 应用](https://developer.huawei.com/consumer/cn/app/submit)、[应用审核 Checklist](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50170)。这些要求需以后续实际页面及审核意见核对，当前没有通过审核的结论。

## 审核演示与验收

已上传的 0.16.2 自测文件记录手机与平板连接隔离主机、查看两项变更及预览 README 的实测结果和图像。审核备注说明可用自备兼容主机和项目复核。真实模型调用和云端推送不在这次验收结论内。

2026-11-20 已通过无线 HDC 识别 Mate 80 Pro Max（SGT-AL10）。DevEco 在独立工程中关联现有云智工坊 APP ID，已签出并验签真机调试 HAP。该包与上架包的 40 个内置 Web 和原始资源文件逐一相同。调试包摘要见 [上架状态记录](../distribution/huawei/yunzhi/submission-status.json)。手机、平板和 PC/2in1 各需 3 至 10 张介绍图。本次拟用手机竖图 1080 × 1920、平板横图 1920 × 1280、PC 横图 1920 × 1080。PNG/JPG/JPEG 单张最大 5 MB。[华为素材规范](https://developer.huawei.com/consumer/cn/doc/app/agc-help-app-visual-asset-spec-0000002277607976)

各设备截图应来自实际云智工坊版本，展示可用功能与正确品牌，清除私人主机名、路径、任务和凭据。手机、平板与 PC 的素材分别检查；不要用旧 Paseo 界面截图或未实现功能图代替。11 月 20 日已将四张手机真机介绍图更新为最终 0.16.2 的添加连接、工作区、代码更改及文档预览，均为 1080 × 1920 PNG，已排版并逐张核对。四张平板图来自 MatePad Pro 的工坊横屏工作区，尺寸为 1920 × 1280，首图展示修订后的欢迎页。PC 首图取自正式包资源的 PC 欢迎页预览，其余三图用同一 0.16.2 系列的平板共用宽屏场景排版。四张均为 1920 × 1080 PNG，单张小于 0.4 MB，未进行本版 MateBook 升级或真机测试。

手机、平板的实际验证范围见[双版本验收](paseo-0.16-validation.md)。通知权限全流程及华为云实际送达仍待独立核验。

改名后推送插件的类型检查、lint 与 5 个定向 HTTP/签名测试通过；实际 0.15.4 Web 客户端类型检查、lint 和 21 项品牌/隐私同意定向测试通过。对实际原生源码的隔离生命周期测试验证了云智工坊首次使用、缺失或过期政策 hash 时不申请通知权限、不调用 Push Kit；同意当前政策后可启用并在重启后续用，Paseo 原版行为保持。原生与 Web 使用同一政策正文的 hash，并在构建时核对一致性。这些检查不替代真实设备界面操作或华为云实际送达验证。不要重复未改动的扫码、旋转等既有专项测试。

补齐公开隐私政策网址后重新运行智能预检，复核已勾选的 AI 文本声明及相应材料，再办理送审。
