#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A股市场周期分析模块
用于分析A股市场周期阶段，包括混沌期、启动期、主升期、高潮期等
"""

import numpy as np
from datetime import datetime

class StockCycleAnalyzer:
    """A股市场周期分析器"""
    
    def __init__(self):
        """初始化A股市场周期分析器"""
        pass
    
    def analyze(self, stock_data):
        """分析A股市场周期
        
        Args:
            stock_data (dict): A股市场数据
            
        Returns:
            dict: A股市场周期分析结果
        """
        try:
            # 分析市场周期阶段
            market_cycle = self._analyze_market_cycle(stock_data)
            
            # 分析市场特征
            market_characteristics = self._analyze_market_characteristics(stock_data)
            
            # 生成投资建议
            investment_advice = self._generate_investment_advice(market_cycle, stock_data)
            
            return {
                'market_cycle': market_cycle,
                'market_characteristics': market_characteristics,
                'investment_advice': investment_advice
            }
        except Exception as e:
            print(f"A股市场周期分析失败: {str(e)}")
            # 返回默认值
            return {
                'market_cycle': '混沌期',
                'market_characteristics': '市场波动较大，趋势不明显',
                'investment_advice': '保持谨慎，控制仓位，观望为主'
            }
    
    def _analyze_market_cycle(self, stock_data):
        """分析市场周期阶段
        
        Args:
            stock_data (dict): A股市场数据
            
        Returns:
            str: 市场周期阶段
        """
        # 基于指数数据、成交量、市场宽度等判断市场周期阶段
        index_data = stock_data.get('index', {})
        volume_data = stock_data.get('volume', {})
        market_breadth = stock_data.get('market_breadth', {})
        
        # 获取指数数据
        index_current = index_data.get('current', 0)
        index_data_list = index_data.get('data', [])
        
        # 获取成交量数据
        volume_current = volume_data.get('current', 0)
        volume_average = volume_data.get('average', 0)
        
        # 获取市场宽度数据
        up_down_ratio = market_breadth.get('up_down_ratio', 0)
        up_count = market_breadth.get('up_count', 0)
        down_count = market_breadth.get('down_count', 0)
        
        # 计算指数趋势
        index_trend = self._calculate_trend(index_data_list)
        
        # 判断市场周期阶段
        if len(index_data_list) >= 30:
            # 计算30天涨幅
            index_change_30d = (index_current - index_data_list[0]) / index_data_list[0] * 100
            
            # 计算成交量放大倍数
            volume_ratio = volume_current / volume_average if volume_average > 0 else 0
            
            # 混沌期：指数波动较小，成交量低迷，市场宽度一般
            if abs(index_trend) < 0.1 and volume_ratio < 1.2 and up_down_ratio < 1.5:
                return '混沌期'
            
            # 启动期：指数开始上涨，成交量温和放大，市场宽度改善
            elif 0.1 <= index_trend < 0.5 and 1.2 <= volume_ratio < 1.5 and 1.5 <= up_down_ratio < 2.5:
                return '启动期'
            
            # 主升期：指数快速上涨，成交量明显放大，市场宽度良好
            elif index_trend >= 0.5 and volume_ratio >= 1.5 and up_down_ratio >= 2.5:
                return '主升期'
            
            # 高潮期：指数涨幅巨大，成交量极度放大，市场宽度极高
            elif index_change_30d > 20 and volume_ratio > 2.0 and up_down_ratio > 3.0:
                return '高潮期'
            
            # 调整期：指数开始下跌，成交量萎缩，市场宽度恶化
            elif index_trend < -0.1 and volume_ratio < 0.8 and up_down_ratio < 0.5:
                return '调整期'
            
            else:
                return '过渡期'
        else:
            return '混沌期'
    
    def _analyze_market_characteristics(self, stock_data):
        """分析市场特征
        
        Args:
            stock_data (dict): A股市场数据
            
        Returns:
            str: 市场特征描述
        """
        index_data = stock_data.get('index', {})
        volume_data = stock_data.get('volume', {})
        industry_data = stock_data.get('industry', {})
        market_breadth = stock_data.get('market_breadth', {})
        
        # 获取数据
        index_change_percent = index_data.get('change_percent', 0)
        volume_current = volume_data.get('current', 0)
        volume_average = volume_data.get('average', 0)
        top_industries = industry_data.get('top_industries', [])
        top_returns = industry_data.get('top_returns', [])
        up_down_ratio = market_breadth.get('up_down_ratio', 0)
        
        # 构建特征描述
        characteristics = []
        
        # 指数表现
        if abs(index_change_percent) < 0.5:
            characteristics.append('指数波动较小')
        elif index_change_percent > 2:
            characteristics.append('指数大幅上涨')
        elif index_change_percent < -2:
            characteristics.append('指数大幅下跌')
        else:
            characteristics.append('指数小幅波动')
        
        # 成交量
        volume_ratio = volume_current / volume_average if volume_average > 0 else 0
        if volume_ratio > 1.5:
            characteristics.append('成交量明显放大')
        elif volume_ratio < 0.8:
            characteristics.append('成交量明显萎缩')
        else:
            characteristics.append('成交量正常')
        
        # 行业表现
        if top_returns and top_returns[0] > 5:
            characteristics.append('行业板块轮动活跃')
        else:
            characteristics.append('行业表现较为平淡')
        
        # 市场宽度
        if up_down_ratio > 2:
            characteristics.append('市场普涨')
        elif up_down_ratio < 0.5:
            characteristics.append('市场普跌')
        else:
            characteristics.append('涨跌互现')
        
        return '，'.join(characteristics)
    
    def _generate_investment_advice(self, market_cycle, stock_data):
        """生成投资建议
        
        Args:
            market_cycle (str): 市场周期阶段
            stock_data (dict): A股市场数据
            
        Returns:
            str: 投资建议
        """
        advice_map = {
            '混沌期': '保持谨慎，控制仓位，观望为主，可以小仓位试探性布局业绩优良的蓝筹股',
            '启动期': '积极布局，逐步增加仓位，关注行业龙头和成长股，把握市场启动机会',
            '主升期': '坚定持有，适当加仓，关注热点板块轮动，享受主升浪收益',
            '高潮期': '谨慎操作，逐步减仓，避免追高，控制风险，落袋为安',
            '调整期': '减少仓位，避免抄底，耐心等待调整结束，为下一轮行情做准备',
            '过渡期': '保持观望，灵活应对，根据市场变化及时调整策略'
        }
        
        return advice_map.get(market_cycle, '保持谨慎，控制仓位，观望为主')
    
    def _calculate_trend(self, data):
        """计算数据趋势
        
        Args:
            data (list): 数据列表
            
        Returns:
            float: 趋势值，正数表示上升，负数表示下降
        """
        if len(data) < 2:
            return 0
        
        # 使用简单线性回归计算趋势
        x = np.arange(len(data))
        y = np.array(data)
        
        # 计算斜率
        slope = (len(data) * np.sum(x * y) - np.sum(x) * np.sum(y)) / (len(data) * np.sum(x**2) - np.sum(x)**2)
        
        return slope