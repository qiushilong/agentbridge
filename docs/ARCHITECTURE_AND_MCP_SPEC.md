# AgentBridge Pro — Technical Architecture & MCP Specification

> Official Website: [https://qiushilong.github.io/agentbridge/](https://qiushilong.github.io/agentbridge/)
> Official Creator Page (Afdian): [https://ifdian.net/a/agentbridge](https://ifdian.net/a/agentbridge)

## 1. Zero-Public-IP Outbound Architecture

Traditional mobile-to-IDE bridges require renting a public cloud VPS, configuring Nginx/TLS, or exposing local ports via FRP/ngrok tunnels. **AgentBridge Pro** eliminates inbound port exposure completely by leveraging official outbound persistent SDK channels:

- **Feishu Official Long Connection (`lark-oapi` WebSocket)**: Establishes an outbound TLS WebSocket to `wss://msg-frontier.feishu.cn/ws/v2` receiving `im.message.receive_v1` events behind NAT, campus networks, or corporate firewalls.
- **DingTalk Official Stream Mode (`dingtalk-stream`)**: Establishes an outbound stream channel receiving `ChatbotMessage.TOPIC` callbacks with zero public webhook URL.
- **MCP `stdio` Binary-Safe Transport (`2024-11-05` / `2025-03-26`)**: Isolates `sys.stdin.buffer` and `sys.stdout.buffer` in strict UTF-8 mode to prevent `cp936/GBK` encoding corruption on Windows hosts.

## 2. Exposed MCP Tool Schemas

### `notify_phone`
Pushes non-blocking progress or completion cards simultaneously to Feishu, DingTalk, Windows 10/11 native Toast notifications, and the local web console (`127.0.0.1:8799`).

### `ask_phone_and_wait`
Sends an interactive decision prompt card to the developer's mobile messenger and suspends the MCP tool call while polling the local atomic `inbox.jsonl` store (`external_msg_id` deduplicated). When the developer replies on their phone, the exact text is returned directly to Cursor / Claude Code / Windsurf / Antigravity to continue execution seamlessly.

### `check_phone_inbox`
Fetches asynchronous mobile instructions queued by the developer while the coding agent is mid-task.
