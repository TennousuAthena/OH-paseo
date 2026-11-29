# 鸿蒙语音接入

先接入普通话听写和单条消息朗读。听写结果回到输入框，用户可继续编辑并发送。朗读复用系统播放器，提供停止操作。实时语音继续使用 Paseo 的会话链路，待录播并行、回声和打断通过真机验收后，再评估替换其中的识别或合成引擎。

## 系统接口

本机 DevEco SDK 为 HarmonyOS API 26 `26.0.0.105 Release`。`@kit.CoreSpeechKit` 提供公开的 `speechRecognizer` 和 `textToSpeech`。`@kit.SpeechKit` 提供文章朗读控件 `TextReader` 和 AI 字幕组件 `AICaption`。低层听写和消息朗读用 Core Speech Kit。[Core Speech Kit](https://developer.huawei.com/consumer/cn/sdk/core-speech-kit/) · [场景化语音服务](https://developer.huawei.com/consumer/cn/doc/harmonyos-releases/os-new-feature-500/)

| 功能 | 系统能力 | 调用约定 |
| --- | --- | --- |
| 听写 | `SystemCapability.AI.SpeechRecognizer` | 端侧使用 `language: 'zh-CN'`、`online: 1`。短语音最多 60 秒，长语音最多 8 小时。用 Audio Kit 采集 16 kHz、16 位、单声道 PCM。`startListening` 后等 `onStart`，再用 `writeAudio` 每 20 ms 写入 640 字节，或每 40 ms 写入 1280 字节。按 `onResult` 的 `isFinal`、`isLast` 处理临时、句末和整段结果。正常停止用 `finish`，取消用 `cancel`，结束后释放引擎。录音声明并按需申请 `ohos.permission.MICROPHONE`，识别会话串行执行。 [识别开发指南](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/speechrecognizer-guide) · [识别 API](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/hms-ai-speechrecognizer/) |
| 朗读 | `SystemCapability.AI.TextToSpeech` | `online: 1` 端侧合成，每次最多 10,000 字符。`speak` 的 `playType: 1` 由系统直接合成和播报，使用 `stop` 中断。需要自播时设为 `0`，通过 `onData` 获取 PCM 并按序号重排。每台设备跨应用最多三个引擎实例。 [合成 API](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/hms-ai-texttospeech/) · [英文 API 的实例限制](https://developer.huawei.com/consumer/en/doc/harmonyos-references/hms-ai-texttospeech/) |

当前合成 API 的语种和音色如下。简体、繁体和中文语境下的英文都可使用中文音色。用 `textToSpeech.listVoices` 检查音色状态，向用户提供 `GA` 音色的下载入口。有 `INSTALLED` 状态时使用已下载音色。[合成开发指南](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/texttospeech-guide/) · [音色查询及下载 API](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/hms-ai-texttospeech/)

| 语种 | `person` | 音色 |
| --- | --- | --- |
| `zh-CN` | `13`（兼容 `0`） | 聆小珊女声 |
| `zh-CN` | `21` | 凌飞哲男声，需下载 |
| `en-US` | `8` | 美式英文劳拉女声，需下载 |

本机 SDK 的 `device-define/api-version/CoreSpeechKit.json` 将两个基础引擎标为手机/平板 API 12 起、二合一 API 13 起。设备上先用 `canIUse` 查能力，再以引擎初始化和实际录播判断就绪。音色下载从 API 19 起，官方列出的设备为手机、平板、二合一。模拟器引擎与音频路由可用性以镜像实测为准。[系统能力 API](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/js-apis-syscap/) · [音色下载 API](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/hms-ai-texttospeech/)

## 接入及数据流

1. 保持 ArkWeb 的麦克风通路可用。只对内置 `paseo://app` 的 `TYPE_AUDIO_CAPTURE` 请求申请系统权限，并按授权结果允许或拒绝。这样原有主机听写和实时语音可共用录音入口。[ArkWeb 权限说明](https://developer.huawei.com/consumer/cn/doc/harmonyOS-faqs/faqs-arkweb-171/)
2. 原生听写由设备采集和识别，返回到输入框。只有用户发送时，识别出的文本才进入现有主机消息链路。单条消息朗读在设备合成文本，音色首次下载需要联网。两项功能都在收到用户操作后创建会话，并在取消、切换会话或离开页面时释放资源。
3. 将主机听写作为用户可选路径。设备缺少识别引擎或用户需要非普通话时，可选择使用主机听写。授权被拒绝时保留键盘输入，并让用户自行恢复麦克风权限。朗读音色未就绪时提供已可用的对应语种音色或下载入口，有主机朗读配置时由用户选择。切换到主机语音时注明录音或文本的处理位置。
4. Paseo 的 `local` provider 在配对主机的 daemon 上运行。主机听写和实时语音会把设备录音流传给该主机。该主机配置 `openai` 时再把语音或合成文本发往配置的服务。上游默认本地 STT 模型 `parakeet-tdt-0.6b-v2-int8` 只支持英文，普通话可选支持该语言的主机模型。[Paseo 语音配置](../public-docs/voice.md)

实时语音要在助手播报时继续收音，并在 VAD 确认用户开口时打断播报和 Agent。Core Speech Kit 的两个引擎各自提供识别、合成和回调。双工需要单独验证采集与播放并行、扬声器回声、耳机路由以及实时会话时序。若引入原生录播，可评估 Audio Kit 的 `SOURCE_TYPE_VOICE_COMMUNICATION`，该音源会启用系统音频处理算法。[Audio Kit 音源和音频会话](https://developer.huawei.com/consumer/en/doc/harmonyos-references/arkts-apis-audio-e/) · [Paseo 语音会话](../packages/server/src/server/session/voice/voice-session.ts)

## 验收矩阵

| 环境 | 验收项 |
| --- | --- |
| 手机、平板、二合一模拟器，依次运行 | 记录镜像、`canIUse` 和引擎初始化结果。用本地 PCM 测试 ASR，再独立验证麦克风采集、权限拒绝和再次授权。验证 TTS 播放和停止。回退状态继续允许输入。 |
| 手机、平板、二合一真机 | 实际说普通话并编辑后发送，取消后重新开始。离线验证系统听写和已安装音色的朗读，联网验证额外音色下载。切换会话、退到后台、重进页面后核对录音和播放状态。 |
| 真机实时语音 | 用扬声器和耳机分别验证播报时收音、开口打断、继续对话、系统音频中断后恢复和主机断线处理。记录录音路由、播报是否产生回声及打断时延。 |
