from core.backup import H3cbackup
from core.connect import H3Cdevice


import os
import requests


def wechat_push(name, ip, result):
    webhook_key = os.getenv("WECHAT_WEBHOOK_KEY")
    print("已读取环境变量：", bool(webhook_key))
    if not webhook_key:
        raise RuntimeError("未设置环境变量 WECHAT_WEBHOOK_KEY")

    url = f"https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key={webhook_key}"
    if result["success"]:
        status = "备份成功"
        count_text = f"成功次数：{result['成功次数']}"
    else:
        status = "备份失败"
        count_text = f"失败次数：{result['失败次数']}"
    payload = {
        "msgtype": "text",
        "text": {
            "content": (
                f"设备备份{status}\n"
                f"设备：{name}\n"
                f"IP：{ip}\n"
                f"结果：{result['message']}\n"
                f"{count_text}"
            )
        },
    }
    response = requests.post(url, json=payload, timeout=10)
    response.raise_for_status()

    result = response.json()
    if result.get("errcode") != 0:
        raise RuntimeError(f"企业微信发送失败：{result}")
    return result