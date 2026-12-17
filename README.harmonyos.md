# OH-Paseo

将 Paseo 适配到 HarmonyOS PC、平板和手机，采用 **远程 Paseo daemon + HarmonyOS ArkWeb 客户端**。同一功能源码维护两种品牌：默认 `paseo` 为原名称移植版，`yunzhi` 为独立商店版 **云智工坊**。两版应用身份和本地数据分开，公开版和上架版分别管理签名，详见 [品牌规则](docs/branding.md)。

当前阶段：**持续开发中**。MateBook Pro、MatePad Pro 和 Mate 80 Pro Max 的远程开发核心流程已于 2026-10-22 完成一轮真机验证。平板软键盘换行误发送、摄像头旁白边，以及手机安装和旋转问题已修复；界面和产品功能仍在迭代，尚未完成整体验收。代理、终端和项目文件运行在 Mac，鸿蒙设备运行客户端。

原名称移植版（`moe.kiwi.ohpaseo`）的目标版本是 [Paseo v0.21.5](https://github.com/getpaseo/paseo/releases/tag/v0.21.5)，固定提交 `64cadf189b75995e11d61016ea9b2ec940967a97`，鸿蒙版本码为 `1000018`。云智工坊停在 `0.16.2 / 1000012`，开发和上架[无限期搁置](docs/appgallery.md)。已完成的两版真机验收见 [0.16.2 记录](docs/paseo-0.16-validation.md)。

- [路线决策 ADR 001](docs/adr-001-remote-arkweb-client.md)
- [交接状态](docs/handoff.md)
- [双版本品牌与图标](docs/branding.md)
- [华为应用市场草稿与资料缺口](docs/appgallery.md)
- [Paseo 0.15 系列适配与验证](docs/paseo-0.15-validation.md)
- [Paseo 0.14 平板验证](docs/paseo-0.14-tablet-validation.md)
- [历史开发计划](docs/development-plan.md)
- [资料阅读与验证记录](docs/research-notes.md)
- [测试机连接与设备基线](docs/device-baseline.md)
- [P0 进度](docs/p0-progress.md)
- [可视化审阅页](docs/plan-review.html)

## 目录

```
docs/                计划、调研、ADR、验收记录
upstream/paseo/      上游 Git 引用（保留已有本地改动，不入库）
web/patches/         针对固定上游的触控、安全区及 URI 兼容补丁
platform/harmonyos/  鸿蒙 Stage 工程（bundleName: moe.kiwi.ohpaseo）
branding/            两版身份配置与云智工坊独立图标
distribution/huawei/ 商店文案、隐私正文、标签建议与草稿状态
web/host-adapters/   Web 业务层的宿主能力适配
runtime/             运行时探针与本地验证用上游源码快照（忽略入库）
scripts/             构建、签名、安装、日志采集
tests/               本项目集成与设备测试
certs/               本地签名材料（不入库）
```

## 构建和安装客户端

本仓库保留 Paseo monorepo；鸿蒙构建使用官方稳定版的独立源码快照。首次准备基线（`0.19` 起要求 Node.js 22.16.0 或更高版本，Mac 上的 daemon 升级到该版本时也一样）：

```sh
mkdir -p upstream
git clone https://github.com/getpaseo/paseo.git upstream/paseo
git -C upstream/paseo fetch https://github.com/getpaseo/paseo.git refs/tags/v0.21.5:refs/tags/v0.21.5
bash scripts/prepare-paseo-snapshot.sh paseo
npm --prefix runtime/verified-paseo-0.21.5 ci
test -f platform/harmonyos/build-profile.json5 || cp platform/harmonyos/build-profile.example.json5 platform/harmonyos/build-profile.json5
```

已有 `upstream/paseo` 时跳过克隆，直接获取标签。原版使用 `runtime/verified-paseo-0.21.5`；云智工坊仍从 `runtime/verified-paseo` 构建。首次构建工坊时，用相同方式获取 `v0.16.2`，执行 `bash scripts/prepare-paseo-snapshot.sh yunzhi` 和 `npm --prefix runtime/verified-paseo ci`。每个快照的 `npm ci` 按自己的锁文件安装依赖，并执行上游的安装后补丁。

```sh
bash scripts/build-hap.sh debug
bash scripts/build-hap.sh release
HDC_TARGET=平板调试地址 HDC_EXPECTED_MODEL=WEB-W00 bash scripts/matebook-device.sh install artifacts/OH-Paseo-0.21.5-universal-debug.hap
HDC_TARGET=平板调试地址 HDC_EXPECTED_MODEL=WEB-W00 bash scripts/matebook-device.sh launch
```

产物位于 `artifacts/`，默认命名为 `universal`；可用 `bash scripts/build-hap.sh debug phone` 输出独立手机产物。清单支持 2in1/tablet/phone。默认输出使用本机设备调试签名，供已登记设备安装；release 构建模式不等于市场发布签名。Hvigor 默认使用 DevEco 自带 Node，避免系统 Node 26 的文件 API 兼容问题。

如果 DevEco 报 `00401004`，先检查 HAP 中是否残留旧 OpenHarmony 构建的 `rpcid.sc`。若有，在 `platform/harmonyos` 执行 `./hvigorw clean --mode module -p module=entry@default -p product=default --no-daemon` 后重建。本工作区的项目级清理曾保留这个中间产物。

第四个参数选择版本，省略时为 `paseo`。云智工坊在隔离原生工程中构建，不改原版包名或签名；先生成未签名产物检查内容：

```sh
bash scripts/build-hap.sh release universal unsigned yunzhi
OHPASEO_PACKAGE_FORMAT=app bash scripts/build-hap.sh release universal unsigned yunzhi
```

对应输出名以 `Yunzhi-Workshop-` 开头，HAP 用于包内容检查，APP 为市场分发格式。本机已为 `moe.kiwi.yunzhiworkshop` 签发独立发布证书和 release Profile，0.15.4 的正式签名 APP 已通过包与 Profile 验签并作为 `0.15.4 / 1000010` 软件包保存到 AGC 版本草稿。配置使用本机 `certs/build-profile.yunzhi.json` 或 `OHPASEO_BUILD_PROFILE` 指定文件，不能用旧 Paseo 或调试 Profile 替代该包名的 release Profile。私钥和口令不在仓库中；不要复用或上传本机签名材料。

### 鸿蒙公开发布

0.21.5 分两次发布。先只上传未签名的通用 release HAP，将 SHA-256 写入发布说明。鸿蒙电脑 APP 的签名方案确认后，再按下方流程校验两个包，向同一个 Release 补传 APP 并更新摘要。

OH-Paseo 的 GitHub Release 只上传以下两个附件。两个包使用相同版本、版本码、上游提交和鸿蒙补丁。

| 附件                                             | 用途                                   |
| ------------------------------------------------ | -------------------------------------- |
| `OH-Paseo-<版本>-universal-release-unsigned.hap` | 供需要自行签名的用户使用               |
| `OH-Paseo-<版本>-universal-release.app`          | 供鸿蒙电脑侧载，使用 Developer ID 签名 |

为 `moe.kiwi.ohpaseo` 核实原 APP ID、PC 设备支持及上架历史。按华为文档申请[Developer ID 证书](https://developer.huawei.com/consumer/cn/doc/App/hdc-developerid-cert-0000002794640291/)和[Developer ID 发布 Profile](https://developer.huawei.com/consumer/cn/doc/App/hdc-developerid-profile-0000002765044148/)，在控制台核对类型为 `Developer ID`。普通应用市场发布证书无法用于此流程。首次发布前，在鸿蒙电脑上验证本地安装。

公开版签名配置默认读取仓库外的 `~/.ohos/config/ohpaseo-public-release/build-profile.json5`，也可通过 `OHPASEO_PUBLIC_BUILD_PROFILE` 指定配置文件路径。配置采用 DevEco 的 JSON 格式，默认产品选择公开版的签名配置。云智工坊继续使用独立的上架签名。两者各自保管和备份密钥，不共用证书或私钥。不要提交或分发密钥库、口令、Profile 文件或签名配置。

```sh
bash scripts/build-hap.sh release universal unsigned paseo
bash scripts/build-app.sh release universal signed paseo
python3 scripts/verify-harmonyos-release.py
```

校验脚本只在本地检查 `artifacts/` 中的两个文件。它核对独立 HAP 未签名、外层 APP 签名和 Profile、包名、版本、内置网页及补丁摘要，拒绝已知的应用市场和企业分发类型，并检查签名公钥与已登记的上架公钥不同。仍需在控制台核对 Developer ID 类型。缺少正式签名或任一检查失败时暂停发布。不能用本机调试签名的 release HAP 或未签名 APP 补位。

发布时将 GitHub Release 标签指向 `release` 分支上对应的提交。将校验输出的两行 SHA-256 放入发布说明，只上传这两行所列的文件。上传后核对附件数量、文件名和摘要。

### 客户端运行与调试

应用界面随 HAP 内置，显示所选版本的品牌；云智工坊另提供隐私政策与独立适配鸣谢。手机和平板可在欢迎页或“添加主机”中选择“扫描二维码”，调用鸿蒙系统扫码（含图库入口）添加加密中继主机；也可通过“直接连接”或“粘贴配对链接”添加主机。局域网验证填写 Host `DEVICE_ADDRESS`、端口 `6769`；主机配置在当前应用内持久化。界面从 `paseo://app/` 加载，不依赖 daemon 提供网页。旧版远程网页 origin 的本地配置不会自动迁移，升级后需重新添加主机；远程任务数据仍在 daemon。公网、TLS、语音尚未验证。

构建脚本先应用 `web/patches/`、构建固定上游 Web UI，再将导出内容打入 rawfile。生成目录不入库。导出附带 `ohpaseo-build.json`，记录版本、上游提交、补丁摘要和品牌身份；`OHPASEO_SKIP_WEB_BUILD=1` 只接受与当前基线、补丁及所选版本一致的已验证导出。同名补丁优先使用 `web/patches/<上游版本>/` 下的版本。两版构建仍应顺序执行。

鸿蒙系统返回优先关闭弹层和侧栏，再返回上一页，主页不直接退出。用户点击外部网页链接会交给系统浏览器；本次导航修复先在平板完成验证，详见 [导航验证](docs/navigation-validation.md)。

当前 `upstream/paseo` 有接手前遗留的删除及依赖修改，不要直接重置，也不要按旧交接命令重启它。已验证的固定源码快照启动方式见验收报告。

## 设备连接

```sh
HDC=/Applications/DevEco-Studio.app/Contents/sdk/default/openharmony/toolchains/hdc
$HDC tconn DEVICE_ADDRESS
$HDC -t DEVICE_ADDRESS shell "param get const.product.name"
```

两版各自的源码提交、快照名、公开版本和鸿蒙版本码记在 `branding/editions.json`。用 `scripts/build-hap.sh` 构建时，脚本检查所选快照、同步原生清单并打包该版 Web 导出。

首次克隆后，将 `platform/harmonyos/build-profile.example.json5` 复制为同目录 `build-profile.json5`，再通过 DevEco 配置本机签名。签名配置、证书、旧原生探针动态库和 IDE 数据库不纳入 Git；当前远程 daemon 客户端不依赖旧 Node 动态库。
