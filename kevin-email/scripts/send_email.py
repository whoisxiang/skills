#!/usr/bin/env python3
"""
邮件发送脚本 - 支持 QQ 邮箱和 163 邮箱
用法:
    # 方式1: 使用配置文件 (默认读取 config.json)
    python send_email.py --to <收件人邮箱> --subject <主题> --body <正文> [--attachment <附件路径>] [--type qq|163]

    # 方式2: 手动指定发件人
    python send_email.py --from <发件人邮箱> --password <授权码> --to <收件人邮箱> --subject <主题> --body <正文> [--attachment <附件路径>]

示例:
    # 使用配置文件 (默认使用 QQ)
    python send_email.py --to xxx@163.com --subject "测试邮件" --body "这是一封测试邮件"

    # 使用 163 邮箱配置
    python send_email.py --to xxx@qq.com --subject "测试" --body "内容" --type 163

    # 手动指定发件人
    python send_email.py --from xxx@qq.com --password abc123 --to xxx@163.com --subject "测试" --body "内容"
"""

import smtplib
import argparse
import json
import os
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(SCRIPT_DIR, 'config.json')


def load_config(email_type='qq'):
    """从配置文件加载邮箱凭证"""
    if not os.path.exists(CONFIG_PATH):
        return None
    
    with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    if email_type in config:
        return config[email_type]
    return None


def get_smtp_server(email):
    """根据邮箱域名确定 SMTP 服务器和端口"""
    if email.endswith('@qq.com'):
        return 'smtp.qq.com', 465
    elif email.endswith('@163.com'):
        return 'smtp.163.com', 465
    else:
        raise ValueError(f"不支持的邮箱类型: {email}")


def send_email(from_email=None, password=None, to_email=None, subject=None, body=None, attachment=None, email_type='qq'):
    """
    发送邮件

    Args:
        from_email: 发件人邮箱 (可选，优先使用配置文件)
        password: 邮箱授权码 (可选，优先使用配置文件)
        to_email: 收件人邮箱
        subject: 邮件主题
        body: 邮件正文
        attachment: 附件路径（可选）
        email_type: 邮箱类型 'qq' 或 '163' (默认 qq)
    """
    # 尝试从配置文件加载
    if not from_email or not password:
        config = load_config(email_type)
        if config:
            from_email = from_email or config.get('email')
            password = password or config.get('password')
    
    # 验证必需参数
    if not from_email:
        print("ERROR: 请提供发件人邮箱 (--from) 或在 config.json 中配置", file=sys.stderr)
        sys.exit(1)
    if not password:
        print("ERROR: 请提供授权码 (--password) 或在 config.json 中配置", file=sys.stderr)
        sys.exit(1)
    if not to_email:
        print("ERROR: 请提供收件人邮箱 (--to)", file=sys.stderr)
        sys.exit(1)
    if not subject:
        print("ERROR: 请提供邮件主题 (--subject)", file=sys.stderr)
        sys.exit(1)
    if not body:
        print("ERROR: 请提供邮件正文 (--body)", file=sys.stderr)
        sys.exit(1)

    try:
        smtp_server, smtp_port = get_smtp_server(from_email)

        # 创建邮件
        message = MIMEMultipart()
        message['From'] = from_email
        message['To'] = to_email
        message['Subject'] = subject

        # 添加正文
        message.attach(MIMEText(body, 'plain', 'utf-8'))

        # 添加附件
        if attachment:
            with open(attachment, 'rb') as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
            encoders.encode_base64(part)
            filename = attachment.split('/')[-1].split('\\')[-1]
            part.add_header('Content-Disposition', f'attachment; filename= {filename}')
            message.attach(part)

        # 发送邮件
        with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
            server.login(from_email, password)
            server.sendmail(from_email, to_email, message.as_string())

        result = {
            "success": True,
            "message": f"邮件发送成功！\n从: {from_email}\n到: {to_email}\n主题: {subject}",
            "attachment": attachment
        }
        print(f"SUCCESS:{result['message']}")
        if attachment:
            print(f"附件: {attachment}")
        return result

    except Exception as e:
        result = {
            "success": False,
            "message": f"邮件发送失败: {str(e)}"
        }
        print(f"ERROR:{result['message']}", file=sys.stderr)
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='发送邮件')
    parser.add_argument('--from', dest='from_email', help='发件人邮箱（可选，使用配置文件优先）')
    parser.add_argument('--password', help='邮箱授权码（可选，使用配置文件优先）')
    parser.add_argument('--to', required=True, help='收件人邮箱')
    parser.add_argument('--subject', required=True, help='邮件主题')
    parser.add_argument('--body', required=True, help='邮件正文')
    parser.add_argument('--attachment', help='附件路径（可选）')
    parser.add_argument('--type', default='qq', choices=['qq', '163'], help='邮箱类型 (默认 qq)')

    args = parser.parse_args()
    send_email(
        from_email=args.from_email,
        password=args.password,
        to_email=args.to,
        subject=args.subject,
        body=args.body,
        attachment=args.attachment,
        email_type=args.type
    )
