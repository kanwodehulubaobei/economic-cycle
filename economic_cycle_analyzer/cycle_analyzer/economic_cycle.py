#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
经济周期分析模块
用于分析经济周期阶段，包括康波周期、设备投资周期、库存周期等
"""

import numpy as np
from datetime import datetime

class EconomicCycleAnalyzer:
    """经济周期分析器"""
    
    def __init__(self):
        """初始化经济周期分析器"""
        pass
    
    def analyze(self, economic_data):
        """分析经济周期
        
        Args:
            economic_data (dict): 经济数据
            
        Returns:
            dict: 经济周期分析结果
        """
        try:
            # 分析康波周期
            kondratiev_cycle = self._analyze_kondratiev_cycle()
            
            # 分析设备投资周期（库兹涅茨周期）
            kuznets_cycle = self._analyze_kuznets_cycle(economic_data)
            
            # 分析库存周期（基钦周期）
            inventory_cycle = self._analyze_inventory_cycle(economic_data)
            
            return {
                'kondratiev': kondratiev_cycle,
                'kuznets': kuznets_cycle,
                'inventory': inventory_cycle
            }
        except Exception as e:
            print(f"经济周期分析失败: {str(e)}")
            # 返回默认值
            return {
                'kondratiev': '衰退期',
                'kuznets': '下行期',
                'inventory': '被动去库存'
            }
    
    def _analyze_kondratiev_cycle(self):
        """分析康波周期
        
        Returns:
            str: 康波周期阶段
        """
        # 康波周期长度约为50-60年，分为四个阶段：繁荣期、衰退期、萧条期、复苏期
        # 这里使用简化的判断方法，基于当前时间和历史周期
        
        # 假设当前处于第五轮康波周期的衰退期（2019-2030年）
        current_year = datetime.now().year
        
        if 2019 <= current_year <= 2030:
            return '衰退期'
        elif 2031 <= current_year <= 2040:
            return '萧条期'
        elif 2041 <= current_year <= 2050:
            return '复苏期'
        elif 2051 <= current_year <= 2060:
            return '繁荣期'
        else:
            return '衰退期'
    
    def _analyze_kuznets_cycle(self, economic_data):
        """分析设备投资周期（库兹涅茨周期）
        
        Args:
            economic_data (dict): 经济数据
            
        Returns:
            str: 设备投资周期阶段
        """
        # 库兹涅茨周期长度约为10年，分为上行期和下行期
        # 基于固定资产投资和工业增加值数据判断
        
        fixed_asset_data = economic_data.get('fixed_asset', {})
        industry_data = economic_data.get('industry', {})
        
        # 获取固定资产投资增长率
        fixed_asset_growth = fixed_asset_data.get('current', 0)
        # 获取工业增加值增长率
        industry_growth = industry_data.get('current', 0)
        
        # 计算趋势
        fixed_asset_trend = self._calculate_trend(fixed_asset_data.get('data', []))
        industry_trend = self._calculate_trend(industry_data.get('data', []))
        
        # 判断周期阶段
        if fixed_asset_growth > 5 and industry_growth > 5 and fixed_asset_trend > 0 and industry_trend > 0:
            return '上行期'
        elif fixed_asset_growth < 3 or industry_growth < 3 or fixed_asset_trend < 0 or industry_trend < 0:
            return '下行期'
        else:
            return '过渡期'
    
    def _analyze_inventory_cycle(self, economic_data):
        """分析库存周期（基钦周期）
        
        Args:
            economic_data (dict): 经济数据
            
        Returns:
            str: 库存周期阶段
        """
        # 库存周期长度约为3-4年，分为四个阶段：被动去库存、主动补库存、被动补库存、主动去库存
        # 基于PPI、工业增加值和GDP数据判断
        
        ppi_data = economic_data.get('ppi', {})
        industry_data = economic_data.get('industry', {})
        gdp_data = economic_data.get('gdp', {})
        
        # 获取当前值
        ppi = ppi_data.get('current', 0)
        industry_growth = industry_data.get('current', 0)
        gdp_growth = gdp_data.get('quarterly_growth', 0)
        
        # 计算趋势
        ppi_trend = self._calculate_trend(ppi_data.get('data', []))
        industry_trend = self._calculate_trend(industry_data.get('data', []))
        gdp_trend = self._calculate_trend(gdp_data.get('data', []))
        
        # 判断周期阶段
        if ppi < 0 and ppi_trend > 0 and industry_growth > 0 and gdp_growth > 0:
            return '被动去库存'
        elif ppi > 0 and ppi_trend > 0 and industry_growth > 0 and gdp_growth > 0:
            return '主动补库存'
        elif ppi > 0 and ppi_trend < 0 and industry_growth > 0 and gdp_growth > 0:
            return '被动补库存'
        elif ppi < 0 and ppi_trend < 0 and industry_growth < 0 and gdp_growth < 0:
            return '主动去库存'
        else:
            return '过渡期'
    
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