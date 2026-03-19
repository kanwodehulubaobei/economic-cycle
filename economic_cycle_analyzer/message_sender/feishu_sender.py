#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书消息推送模块
用于将分析报告发送到用户的飞书
"""

import os
import requests
from dotenv import load_dotenv

class FeishuSender:
    """飞书消息发送器"""
    
    def __init__(self):
        """初始化飞书消息发送器"""
        # 加载环境变量
        load_dotenv()
        
        # 获取飞书相关配置
        self.feishu_api_url = os.getenv('FEISHU_API_URL', 'https://open.feishu.cn/open-apis')
        self.app_id = os.getenv('FEISHU_APP_ID', '')
        self.app_secret = os.getenv('FEISHU_APP_SECRET', '')
        self.tenant_access_token = ''
    
    def send_message(self, message):
        """发送消息到飞书
        
        Args:
            message (str): 消息内容
        """
        try:
            # 获取tenant_access_token
            if not self.tenant_access_token:
                self.tenant_access_token = self._get_tenant_access_token()
            
            # 构建消息
            msg_data = {
                "receive_id_type": "chat_id",
                "receive_id": os.getenv('FEISHU_CHAT_ID', ''),
                "content": f'{"text": "{message}"}',
                "msg_type": "text"
            }
            
            # 发送消息
            url = f"{self.feishu_api_url}/im/v1/messages"
            headers = {
                "Authorization": f"Bearer {self.tenant_access_token}",
                "Content-Type": "application/json"
            }
            response = requests.post(url, json=msg_data, headers=headers)
            response_json = response.json()
            
            if response_json.get('code') == 0:
                print("飞书消息发送成功")
            else:
                print(f"飞书消息发送失败: {response_json.get('msg')}")
        except Exception as e:
            print(f"飞书消息发送失败: {str(e)}")
    
    def _get_tenant_access_token(self):
        """获取飞书tenant_access_token
        
        Returns:
            str: tenant_access_token
        """
        try:
            url = f"{self.feishu_api_url}/auth/v3/tenant_access_token/internal/"
            data = {
                "app_id": self.app_id,
                "app_secret": self.app_secret
            }
            response = requests.post(url, json=data)
            response_json = response.json()
            
            if response_json.get('code') == 0:
                return response_json.get('tenant_access_token')
            else:
                raise Exception(f"获取tenant_access_token失败: {response_json.get('msg')}")
        except Exception as e:
            print(f"获取tenant_access_token失败: {str(e)}")
            return ""