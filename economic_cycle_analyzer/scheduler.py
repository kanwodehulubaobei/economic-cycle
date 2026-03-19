#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定时任务模块
用于每天自动运行经济周期和A股市场周期分析系统
"""

import os
import sys
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import EconomicCycleAnalysisSystem
from utils.logger import setup_logger

# 配置日志
logger = setup_logger()

def run_analysis():
    """运行经济周期和A股市场周期分析"""
    try:
        logger.info("定时任务开始运行分析系统...")
        system = EconomicCycleAnalysisSystem()
        system.run()
        logger.info("定时任务分析完成")
    except Exception as e:
        logger.error(f"定时任务执行失败: {str(e)}")

def main():
    """主函数"""
    # 创建调度器
    scheduler = BlockingScheduler()
    
    # 添加定时任务，每天早上9点运行
    # 注意：根据实际情况调整时间
    scheduler.add_job(
        func=run_analysis,
        trigger=CronTrigger(hour=9, minute=0),  # 每天早上9点执行
        id='economic_cycle_analysis',
        name='经济周期和A股市场周期分析',
        replace_existing=True
    )
    
    logger.info("定时任务已启动，每天早上9点运行分析系统")
    
    try:
        # 启动调度器
        scheduler.start()
    except KeyboardInterrupt:
        logger.info("定时任务已停止")
        scheduler.shutdown()

if __name__ == "__main__":
    main()