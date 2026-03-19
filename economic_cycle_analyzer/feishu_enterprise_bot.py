#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书企业应用机器人（自建应用）消息推送
解决：找不到机器人、发送消息失败等问题
"""
import os
import requests
import json
from dotenv import load_dotenv

# 加载.env配置文件（必须放在项目根目录）
load_dotenv()

class FeishuEnterpriseBot:
    def __init__(self):
        """初始化企业应用核心配置"""
        # 从.env文件读取凭证（替换成你开发者后台的真实值）
        self.app_id = os.getenv("FEISHU_APP_ID")
        self.app_secret = os.getenv("FEISHU_APP_SECRET")
        self.chat_id = os.getenv("FEISHU_CHAT_ID", "")  # 目标群Chat ID
        
        # 基础校验：缺少凭证直接报错，避免后续问题
        if not self.app_id or not self.app_secret:
            raise ValueError("❌ 请先在.env文件配置 FEISHU_APP_ID 和 FEISHU_APP_SECRET！")
        
        # 缓存Token（有效期2小时，避免频繁调用接口）
        self.token = None
        self.token_expire = 0

    def get_tenant_access_token(self):
        """获取企业应用的Tenant Access Token（核心认证步骤）"""
        import time
        # Token未过期，直接返回缓存值
        if self.token and time.time() < self.token_expire:
            return self.token
        
        # 调用飞书接口获取Token
        url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
        payload = {
            "app_id": self.app_id,
            "app_secret": self.app_secret
        }
        try:
            response = requests.post(url, json=payload, timeout=10)
            res = response.json()
            if res.get("code") == 0:
                self.token = res["tenant_access_token"]
                # 提前60秒过期，避免使用失效Token
                self.token_expire = time.time() + res["expire"] - 60
                print(f"✅ 获取Token成功！有效期剩余约{int(res['expire']/60)}分钟")
                return self.token
            else:
                raise Exception(f"❌ 获取Token失败：{res.get('msg')}")
        except Exception as e:
            raise Exception(f"❌ 请求Token异常：{str(e)}")

    def get_chat_list(self):
        """获取机器人加入的所有群列表（快速找到目标群的Chat ID）"""
        # 先获取Token
        token = self.get_tenant_access_token()
        url = "https://open.feishu.cn/open-apis/im/v1/chats"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        try:
            response = requests.get(url, headers=headers, timeout=10)
            res = response.json()
            if res.get("code") == 0:
                chats = res.get("data", {}).get("items", [])
                print("\n📢 机器人已加入的群列表（复制目标群的Chat ID到.env）：")
                for idx, chat in enumerate(chats):
                    print(f"{idx+1}. 群名：{chat['name']} → Chat ID：{chat['chat_id']}")
                return chats
            else:
                raise Exception(f"❌ 获取群列表失败：{res.get('msg')}")
        except Exception as e:
            raise Exception(f"❌ 请求群列表异常：{str(e)}")

    def send_message(self, content):
        """
        发送消息到指定群
        Args:
            content (str): 要推送的复盘消息内容
        Returns:
            bool: 是否发送成功
        """
        # 1. 先获取有效Token
        token = self.get_tenant_access_token()
        
        # 2. 未配置Chat ID时，先打印群列表提示用户配置
        if not self.chat_id:
            print("\n⚠️ 未配置Chat ID！请先运行get_chat_list()找到目标群ID，填到.env文件")
            self.get_chat_list()
            return False
        
        # 3. 构造飞书消息请求（严格按飞书API规范）
        url = f"https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        payload = {
            "receive_id": self.chat_id,  # 目标群Chat ID
            "msg_type": "text",          # 文本消息类型（最稳定）
            "content": json.dumps({
                "text": content          # 消息内容
            })
        }
        
        # 4. 发送请求并校验结果
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            res = response.json()
            if res.get("code") == 0:
                print(f"\n✅ 消息发送成功！消息ID：{res.get('data', {}).get('message_id')}")
                return True
            else:
                print(f"\n❌ 消息发送失败：{res.get('msg')}（常见原因：Chat ID错误/权限未审批）")
                return False
        except Exception as e:
            print(f"\n❌ 发送消息异常：{str(e)}（常见原因：网络问题/Token失效）")
            return False

# ------------------- 测试入口（直接运行即可） -------------------
if __name__ == "__main__":
    try:
        # 初始化机器人
        bot = FeishuEnterpriseBot()
        
        # 第一步：先获取群列表，找到目标群的Chat ID（复制到.env）
        print("🔍 正在获取机器人加入的群列表...")
        bot.get_chat_list()
        
        # 第二步：配置Chat ID后，取消注释下面一行发送测试消息
        # bot.send_message("📊 【每日经济周期复盘】\n- 库存周期：主动补库存\n- A股阶段：主升期\n- 推送时间：2026-03-17")
        
    except Exception as e:
        print(f"\n❌ 初始化失败：{str(e)}")