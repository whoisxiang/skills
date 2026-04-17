---
name: kevin-email
description: >
  This skill should be used when the user needs to send emails or attachments via
  QQ邮箱 (QQ Mail) or 163邮箱 (163 Mail). Triggers include: "发邮件", "发送邮件",
  "发个邮件", "发送附件", "发邮件到", "send email", "send attachment",
  "QQ邮箱", "163邮箱", "邮件服务".
---

# Email Sender - 邮件发送工具

支持通过 QQ 邮箱和 163 邮箱发送邮件和附件。敏感信息（邮箱账号、授权码）存储在配置文件中。

## 配置文件

首次使用前，编辑 `scripts/config.json` 填入你的邮箱信息：

```json
{
  "qq": {
    "email": "your_qq_email@qq.com",
    "password": "your_qq_auth_code"
  },
  "163": {
    "email": "your_163_email@163.com",
    "password": "your_163_auth_code"
  }
}
```

### 获取授权码

**QQ 邮箱：**
1. 登录 QQ 邮箱网页版
2. 设置 → 账户 → POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV服务
3. 开启 "SMTP 服务"
4. 生成授权码（16位）

**163 邮箱：**
1. 登录 163 邮箱网页版
2. 设置 → POP3/SMTP/IMAP
3. 开启 "SMTP 服务"
4. 生成授权码

## 使用方法

### 方式1: 使用配置文件（推荐）

```bash
# 使用 QQ 邮箱 (默认)
python "scripts/send_email.py" --to <收件人邮箱> --subject "<主题>" --body "<正文>"

# 使用 163 邮箱
python "scripts/send_email.py" --to <收件人邮箱> --subject "<主题>" --body "<正文>" --type 163

# 带附件
python "scripts/send_email.py" --to <收件人邮箱> --subject "<主题>" --body "<正文>" --attachment "<附件路径>"
```

### 方式2: 手动指定发件人

```bash
python "scripts/send_email.py" \
  --from <发件人邮箱> \
  --password <授权码> \
  --to <收件人邮箱> \
  --subject "<主题>" \
  --body "<正文>"
```

## 执行流程

1. **确认配置**：检查 config.json 中是否已配置发件人信息
2. **收集信息**：获取收件人邮箱、主题、正文（附件路径可选）
3. **构建命令**：使用 `execute_command` 工具执行脚本
4. **处理结果**：检查输出，判断发送是否成功

## 注意事项

- 授权码 ≠ 邮箱登录密码，必须在邮箱设置中单独获取
- 配置文件路径：`scripts/config.json`（与脚本同目录）
- 附件路径建议使用绝对路径
- 手动指定参数会覆盖配置文件中的设置

## 常见错误

| 错误信息 | 原因 | 解决方案 |
|---------|------|---------|
| SMTPAuthenticationError | 授权码错误 | 检查授权码是否正确 |
| SMTPAuthenticationError 535 | 授权码被拒 | SMTP 服务未开启或授权码过期 |
| ConnectionTimeout | 网络超时 | 检查网络连接 |
| FileNotFoundError | 附件不存在 | 检查附件路径是否正确 |
| 请提供发件人邮箱 | config.json 未配置 | 编辑配置文件或使用 --from 参数 |
