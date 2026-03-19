#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信消息推送模块
用于将分析报告发送到用户的微信
"""

import os
import requests
from dotenv import load_dotenv

class WechatSender:
    """微信消息发送器"""
    
    def __init__(self):
        """初始化微信消息发送器"""
        # 加载环境变量
        load_dotenv()
        
        # 获取微信相关配置
        self.wechat_api_url = os.getenv('WECHAT_API_URL', 'https://qyapi.weixin.qq.com/cgi-bin')
        self.corpid = os.getenv('WECHAT_CORPID', '')
        self.corpsecret = os.getenv('WECHAT_CORPSECRET', '')
        self.agentid = os.getenv('WECHAT_AGENTID', '')
        self.touser = os.getenv('WECHAT_TOUSER', '@all')
    
    def send_message(self, message):
        """发送消息到微信
        
        Args:
            message (str): 消息内容
        """
        try:
            # 获取access_token
            access_token = self._get_access_token()
            
            # 构建消息
            msg_data = {
                "touser": self.touser,
                "msgtype": "text",
                "agentid": self.agentid,
                "text": {
                    "content": message
                },
                "safe": 0
            }
            
            # 发送消息
            url = f"{self.wechat_api_url}/message/send?access_token={access_token}"
            response = requests.post(url, json=msg_data)
            response_json = response.json()
            
            if response_json.get('errcode') == 0:
                print("微信消息发送成功")
            else:
                print(f"微信消息发送失败: {response_json.get('errmsg')}")
        except Exception as e:
            print(f"微信消息发送失败: {str(e)}")
    
    def _get_access_token(self):
        """获取微信access_token
        
        Returns:
            str: access_token
        """
        try:
            url = f"{self.wechat_api_url}/gettoken?corpid={self.corpid}&corpsecret={self.corpsecret}"
            response = requests.get(url)
            response_json = response.json()
            
            if response_json.get('errcode') == 0:
                return response_json.get('access_token')
            else:
                raise Exception(f"获取access_token失败: {response_json.get('errmsg')}")
        except Exception as e:
            print(f"获取access_token失败: {str(e)}")
            return ""