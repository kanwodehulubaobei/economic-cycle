print("✅ 脚本开始运行！")
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
经济周期和A股市场周期分析系统
每天自动分析经济周期阶段和A股市场周期阶段，并推送到微信或飞书
"""

import os
import sys
import logging
from datetime import datetime
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_fetcher.economic_data import EconomicDataFetcher
from data_fetcher.stock_data import StockDataFetcher
from cycle_analyzer.economic_cycle import EconomicCycleAnalyzer
from cycle_analyzer.stock_cycle import StockCycleAnalyzer
from message_sender.wechat_sender import WechatSender
from message_sender.feishu_sender import FeishuSender
from utils.logger import setup_logger

# 配置日志
logger = setup_logger()

class EconomicCycleAnalysisSystem:
    """经济周期分析系统"""
    
    def __init__(self):
        """初始化系统"""
        # 初始化数据获取器
        self.economic_data_fetcher = EconomicDataFetcher()
        self.stock_data_fetcher = StockDataFetcher()
        
        # 初始化周期分析器
        self.economic_cycle_analyzer = EconomicCycleAnalyzer()
        self.stock_cycle_analyzer = StockCycleAnalyzer()
        
        # 初始化消息发送器
        self.wechat_sender = WechatSender()
        self.feishu_sender = FeishuSender()
    
    def run(self):
        """运行分析系统"""
        try:
            logger.info("开始经济周期和A股市场周期分析...")
            
            # 获取经济数据
            logger.info("获取经济数据...")
            economic_data = self.economic_data_fetcher.fetch_data()
            
            # 获取A股市场数据
            logger.info("获取A股市场数据...")
            stock_data = self.stock_data_fetcher.fetch_data()
            
            # 分析经济周期
            logger.info("分析经济周期...")
            economic_cycle_result = self.economic_cycle_analyzer.analyze(economic_data)
            
            # 分析A股市场周期
            logger.info("分析A股市场周期...")
            stock_cycle_result = self.stock_cycle_analyzer.analyze(stock_data)
            
            # 生成分析报告
            report = self._generate_report(economic_cycle_result, stock_cycle_result)
            
            # 发送消息
            logger.info("发送分析报告...")
            self._send_message(report)
            
            logger.info("分析完成！")
            
        except Exception as e:
            logger.error(f"分析过程中出现错误: {str(e)}")
            # 发送错误消息
            error_message = f"分析过程中出现错误: {str(e)}"
            self._send_message(error_message)
    
    def _generate_report(self, economic_cycle_result, stock_cycle_result):
        """生成分析报告"""
        today = datetime.now().strftime("%Y-%m-%d")
        
        report = f"【经济周期与A股市场周期分析报告】\n日期：{today}\n\n"
        
        # 经济周期分析结果
        report += "一、经济周期分析\n"
        report += f"1. 康波周期：{economic_cycle_result['kondratiev']}\n"
        report += f"2. 设备投资周期：{economic_cycle_result['kuznets']}\n"
        report += f"3. 库存周期：{economic_cycle_result['inventory']}\n\n"
        
        # A股市场周期分析结果
        report += "二、A股市场周期分析\n"
        report += f"1. 市场周期阶段：{stock_cycle_result['market_cycle']}\n"
        report += f"2. 市场特征：{stock_cycle_result['market_characteristics']}\n\n"
        
        # 投资建议
        report += "三、投资建议\n"
        report += f"{stock_cycle_result['investment_advice']}\n"
        
        return report
    
    def _send_message(self, message):
        """发送消息到微信和飞书"""
        # 发送到微信
        try:
            self.wechat_sender.send_message(message)
            logger.info("微信消息发送成功")
        except Exception as e:
            logger.error(f"微信消息发送失败: {str(e)}")
        
        # 发送到飞书
        try:
            self.feishu_sender.send_message(message)
            logger.info("飞书消息发送成功")
        except Exception as e:
            logger.error(f"飞书消息发送失败: {str(e)}")

if __name__ == "__main__":
    system = EconomicCycleAnalysisSystem()
    system.run()