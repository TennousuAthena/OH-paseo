# 应用名称与双版本品牌

2026-11-13 起维护两种构建版本，功能源码与上游适配补丁共用；云智工坊现已[搁置](appgallery.md)。商店版正式名称确定为 **云智工坊**，继续使用已批准的 B / LINK 图形，同时保留 Paseo 原名称移植版。2026-11-13 曾因沟通歧义短暂保存为“云创工坊”，2026-11-14 已恢复正式名称并刷新核实。集中配置见 [branding/editions.json](../branding/editions.json)。内部版本键 `yunzhi`、包名、通知 action、签名配置路径及构建文件前缀保持不变，名称调整沿用同一应用身份。

| 版本          | 显示名称 | 包名                      | 分发定位                                    |
| ------------- | -------- | ------------------------- | ------------------------------------------- |
| `paseo`，默认 | Paseo    | `moe.kiwi.ohpaseo`        | 原名称移植版，GitHub 公开分发，独立发布签名 |
| `yunzhi`      | 云智工坊 | `moe.kiwi.yunzhiworkshop` | 独立品牌的华为应用市场版本                  |

两种应用身份允许并装，应用本地数据分别保存。新商店身份不自动继承原版配对、草稿或设置；不要卸载原版或迁移其私密数据。云端身份、后台保存进度和提审缺口统一记录在 [华为上架交接](appgallery.md)。

鸿蒙电脑公开侧载版使用华为 Developer ID 证书及对应的发布 Profile，私钥与上架版隔离。公开版签名配置使用 `OHPASEO_PUBLIC_BUILD_PROFILE`，云智工坊上架配置继续使用 `OHPASEO_BUILD_PROFILE`。本机调试签名只用于开发和真机验证。首次公开签名发布前，单独验证侧载和旧版覆盖安装，保留既有用户数据。具体步骤见 [鸿蒙公开发布](../README.harmonyos.md#鸿蒙公开发布)。

## 可见品牌与归属

商店版的桌面、窗口、最近任务、启动界面、欢迎页、设置、错误提示、通知及应用内标志使用云智工坊。关于页保留“基于开源项目 Paseo 的独立 HarmonyOS 适配”说明，鸣谢 Mohamed Boudra 及 Paseo 贡献者，并提供源码与开源许可入口；不得暗示 Paseo 官方发布或背书。

原名称版保留 Paseo 名称与既有图标。内部协议、`paseo://app/` origin、存储键、上游命令及技术依赖标识不属于需要机械替换的可见品牌。安装主机服务的说明仍应准确提及 Paseo；上游版权和第三方许可在两版中都保留。许可证与品牌授权是不同事项，保留原版名称不构成新增品牌授权的证明。

两版从同一配置和补丁流程生成。构建隔离输出身份，并将版本、上游提交、补丁摘要和品牌信息写入 Web 元数据；不要复用另一版导出的 JS、图标或签名配置。默认构建继续指向原版，商店版需显式选择 `yunzhi`。

## 云智工坊图标

用户批准的 B / LINK 方向由左下白色与右上青绿色的两个错位开放矩形端点组成，中间横线相连，使用深绿色背景。成品由内置 image_gen 基于批准草图生成，源图、导出文件和完整提示词记录在 [branding/yunzhi/generation.json](../branding/yunzhi/generation.json)。

- 应用图标：[app-icon.png](../branding/yunzhi/app-icon.png)，1024 × 1024。
- 备用尺寸：[store-icon-216.png](../branding/yunzhi/store-icon-216.png)，216 × 216；商店素材实际上传尺寸与保存核验见[上架记录](appgallery.md)。
- 源图：[app-icon-source.png](../branding/yunzhi/app-icon-source.png)。

图标资源为完整正方形背景，不烘焙桌面圆角遮罩。Web 内部标志与原生、商店素材使用同一已批准图形；不要另画一套近似符号。当前图标文件不等于商店各设备素材均已保存，保存状态见上架记录。

## 原版图标来源

原名称版图标逐字节复制自 Paseo 官方仓库的固定提交，无重绘或图像修改：

- 来源：`https://github.com/getpaseo/paseo`。
- 提交：`3081b99b06aa29bf39b9a83aaed73cf854e4a89b`。
- 文件：`packages/app/assets/images/icon.png`（1024 × 1024），由上游 `expo.icon` 引用。
- SHA-256：`293acc7fa5530b6f48c94a2e16904269152352b5fe74031266579d0b6b2a6869`。
- 本地资源：AppScope 与 entry 的 `resources/base/media/paseo_icon.png`。

上游版权：Copyright (c) 2025-present Mohamed Boudra。许可文本保留在 [paseo-LICENSE.txt](licenses/paseo-LICENSE.txt)。
