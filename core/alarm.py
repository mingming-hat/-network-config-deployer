from core.backup import H3cbackup
from core.connect import H3Cdevice
import os
import requests
from datetime import datetime


def wechat_push(wechat_devices):
    webhook_key = os.getenv("WECHAT_WEBHOOK_KEY")
    print("已读取环境变量：", bool(webhook_key))
    if not webhook_key:
        raise RuntimeError("未设置环境变量 WECHAT_WEBHOOK_KEY")

    url = f"https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key={webhook_key}"
    messages = []
    for device in wechat_devices:
        result = device["result"]

        if result["success"]:
            status = "成功"
            count_text = f"成功次数：{result['成功次数']}"
        else:
            status = "失败"
            count_text = f"失败次数：{result['失败次数']}"

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        messages.append(
            f"设备备份{status}\n"
            f"时间：{timestamp}\n"
            f"设备：{device['name']}\n"
            f"IP：{device['ip']}\n"
            f"结果：{result['message']}\n"
            f"{count_text}"
        )

    payload = {
        "msgtype": "text",
        "text": {
            "content": "\n\n".join(messages)
            or "设备备份状态正常：当前没有设备需要处理。"
        },
    }

    response = requests.post(url, json=payload, timeout=10)
    response.raise_for_status()

    result = response.json()
    if result.get("errcode") != 0:
        raise RuntimeError(f"企业微信发送失败：{result}")
    return result