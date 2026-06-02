# Aweson桌游助手

Aweson桌游助手 is a voice-first tabletop companion app. It combines a FastAPI
backend with a Flutter mobile client to listen to a live table, transcribe
speech, maintain table-scoped memory, answer rules or web questions through
tools, and speak back with low-latency TTS.

## Architecture

![Aweson architecture flow](docs/assets/architecture-flow.jpg)

- Backend: Python 3.11, FastAPI, realtime WebSocket audio bridge, table-scoped
  persistence, uploaded-file tools, and SkillAgent tool execution.
- Mobile: Flutter app for Android/HarmonyOS-style devices, live listening,
  streamed TTS playback, table history, file upload, and table shell UI.
- External services: Tencent Cloud ASR, MiniMax text/TTS, SiliconFlow preview
  models, Metaso web search, and Arkham rules/card local data.

## Model Routing

Preview and formal replies are intentionally routed differently.

- Preview should use the fastest small model that is good enough for a short,
  natural spoken first response. It exists to keep the conversation alive and
  reduce perceived latency.
- Formal replies may use the main, stronger model. Formal handles the actual
  answer, lookup commitment markers such as `<lookup>`, and longer continuation
  text after the preview.

In practice, keep the preview context small and cheap, and spend quality budget
on formal replies and SkillAgent results.

## Configuration

Copy `.env.example` to `.env` and fill only the providers you use. Real `.env`
files, account-bound voice IDs, runtime data, uploaded files, generated TTS
audio, APKs, and deployment archives must not be committed.

Public code does not include real voice IDs or voice preview audio. The default
mobile voice option is "server default voice"; deployments should set
`MINIMAX_TTS_VOICE_ID` privately if they need a specific account-bound voice.

## Development

Backend:

```bash
cd backend
python -m pytest
```

Mobile:

```bash
cd mobile
flutter test
```

See `SPEC.md` and `tools/README.md` for detailed design notes and local testing
commands.

## License

MIT. See `LICENSE`.

---

# Aweson桌游助手 中文说明

Aweson桌游助手 是一个语音优先的桌游陪玩助手。它由 FastAPI 后端和 Flutter
移动端组成，可以旁听现场桌面、实时转写语音、维护每桌独立记忆、通过工具回答规则或网页问题，并用低延迟 TTS 说回去。

## 架构

- 后端：Python 3.11、FastAPI、实时 WebSocket 音频桥、按桌持久化、上传文件工具和 SkillAgent 工具调用。
- 移动端：Flutter Android/HarmonyOS 风格客户端，支持实时聆听、流式 TTS 播放、历史桌、文件上传和 Table Shell 界面。
- 外部服务：腾讯云 ASR、MiniMax 文本/TTS、SiliconFlow preview 模型、秘塔联网搜索，以及 Arkham 规则/卡牌本地数据。

## 模型分工

Preview 和 formal 回复故意走不同模型路线。

- Preview 应接尽可能快的小模型，只负责生成一句很短、自然、能立刻播报的第一反应，用来降低体感延迟、接住场子。
- Formal 可以接主力模型，负责真正的回答、`<lookup>` 这类查询承诺标记，以及 preview 之后更完整的 continuation 文本。

实际使用时，preview 的上下文要小、便宜、快；质量预算应该主要花在 formal 回复和 SkillAgent 查询结果上。

## 配置

复制 `.env.example` 为 `.env`，只填写实际要用的供应商配置。真实 `.env`、账号绑定 voice id、运行数据、上传文件、生成的 TTS 音频、APK 和部署包都不要提交。

公开代码不包含真实 voice id 或试听音频。移动端默认音色选项是“服务器默认音色”；部署时如需指定账号音色，应在私有环境变量 `MINIMAX_TTS_VOICE_ID` 里配置。

## 开发

后端：

```bash
cd backend
python -m pytest
```

移动端：

```bash
cd mobile
flutter test
```

详细设计和本地测试命令见 `SPEC.md` 和 `tools/README.md`。

## 许可证

MIT，见 `LICENSE`。
