# Recommended `.cursorrules` / `CLAUDE.md` Snippet for AgentBridge Pro

Add the following instructions to your project's `.cursorrules`, `.windsurfrules`, or `CLAUDE.md` so your AI coding agent automatically collaborates with you via Feishu/DingTalk when you step away from your desk:

```markdown
## Mobile Collaboration Rules (AgentBridge Pro MCP)
1. Before executing destructive operations, architectural trade-offs, or ambiguous requirement branches, call `ask_phone_and_wait` with a concise numbered summary of options and wait for my mobile reply.
2. Periodically call `check_phone_inbox(unread_only=true)` between major milestones to incorporate any new instructions sent from my phone.
3. Upon completing a multi-step task or encountering an unrecoverable test/build blocker, call `notify_phone` with a clear summary of files changed and verification results.
```
