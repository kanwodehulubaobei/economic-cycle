#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
经济数据获取模块
用于获取宏观经济数据，包括GDP、CPI、PPI、工业增加值等
"""

import requests
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class EconomicDataFetcher:
    """经济数据获取器"""
    
    def __init__(self):
        """初始化经济数据获取器"""
        # 数据API配置
        self.api_config = {
            'gdp': 'https://api.example.com/gdp',  # 示例API，实际需要替换
            'cpi': 'https://api.example.com/cpi',
            'ppi': 'https://api.example.com/ppi',
            'industry': 'https://api.example.com/industry',
            'fixed_asset': 'https://api.example.com/fixed_asset',
            'retail': 'https://api.example.com/retail'
        }
    
    def fetch_data(self):
        """获取经济数据
        
        Returns:
            dict: 经济数据字典
        """
        try:
            # 这里使用模拟数据，实际项目中需要调用真实API
            economic_data = {
                'gdp': self._get_gdp_data(),
                'cpi': self._get_cpi_data(),
                'ppi': self._get_ppi_data(),
                'industry': self._get_industry_data(),
                'fixed_asset': self._get_fixed_asset_data(),
                'retail': self._get_retail_data(),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            return economic_data
        except Exception as e:
            print(f"获取经济数据失败: {str(e)}")
            # 返回模拟数据作为备用
            return self._get_mock_data()
    
    def _get_gdp_data(self):
        """获取GDP数据"""
        # 模拟数据
        return {
            'quarterly_growth': 5.2,  # 季度GDP增长率
            'annual_growth': 5.0,     # 年度GDP增长率
            'data': [5.0, 5.1, 5.2, 5.3, 5.2, 5.1, 5.0, 4.9, 5.0, 5.1, 5.2, 5.3]  # 过去12个季度数据
        }
    
    def _get_cpi_data(self):
        """获取CPI数据"""
        # 模拟数据
        return {
            'current': 2.1,  # 当前CPI
            'data': [1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.2, 2.1, 2.0, 1.9, 2.0, 2.1]  # 过去12个月数据
        }
    
    def _get_ppi_data(self):
        """获取PPI数据"""
        # 模拟数据
        return {
            'current': -0.5,  # 当前PPI
            'data': [-1.0, -0.8, -0.6, -0.5, -0.4, -0.3, -0.4, -0.5, -0.6, -0.7, -0.6, -0.5]  # 过去12个月数据
        }
    
    def _get_industry_data(self):
        """获取工业增加值数据"""
        # 模拟数据
        return {
            'current': 4.5,  # 当前工业增加值增长率
            'data': [3.8, 4.0, 4.2, 4.4, 4.5, 4.6, 4.5, 4.4, 4.3, 4.2, 4.3, 4.5]  # 过去12个月数据
        }
    
    def _get_fixed_asset_data(self):
        """获取固定资产投资数据"""
        # 模拟数据
        return {
            'current': 3.8,  # 当前固定资产投资增长率
            'data': [3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 3.9, 3.8, 3.7, 3.6, 3.7, 3.8]  # 过去12个月数据
        }
    
    def _get_retail_data(self):
        """获取社会消费品零售总额数据"""
        # 模拟数据
        return {
            'current': 5.0,  # 当前社会消费品零售总额增长率
            'data': [4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.0, 4.9, 4.8, 4.9, 5.0]  # 过去12个月数据
        }
    
    def _get_mock_data(self):
        """获取模拟数据"""
        return {
            'gdp': {
                'quarterly_growth': 5.2,
                'annual_growth': 5.0,
                'data': [5.0, 5.1, 5.2, 5.3, 5.2, 5.1, 5.0, 4.9, 5.0, 5.1, 5.2, 5.3]
            },
            'cpi': {
                'current': 2.1,
                'data': [1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.2, 2.1, 2.0, 1.9, 2.0, 2.1]
            },
            'ppi': {
                'current': -0.5,
                'data': [-1.0, -0.8, -0.6, -0.5, -0.4, -0.3, -0.4, -0.5, -0.6, -0.7, -0.6, -0.5]
            },
            'industry': {
                'current': 4.5,
                'data': [3.8, 4.0, 4.2, 4.4, 4.5, 4.6, 4.5, 4.4, 4.3, 4.2, 4.3, 4.5]
            },
            'fixed_asset': {
                'current': 3.8,
                'data': [3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 3.9, 3.8, 3.7, 3.6, 3.7, 3.8]
            },
            'retail': {
                'current': 5.0,
                'data': [4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.0, 4.9, 4.8, 4.9, 5.0]
            },
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }