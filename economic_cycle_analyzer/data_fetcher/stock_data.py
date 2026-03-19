#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A股市场数据获取模块
用于获取A股市场数据，包括指数数据、成交量、行业表现等
"""

import akshare as ak
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class StockDataFetcher:
    """A股市场数据获取器"""
    
    def __init__(self):
        """初始化A股市场数据获取器"""
        pass
    
    def fetch_data(self):
        """获取A股市场数据
        
        Returns:
            dict: A股市场数据字典
        """
        try:
            stock_data = {
                'index': self._get_index_data(),
                'volume': self._get_volume_data(),
                'industry': self._get_industry_data(),
                'market_breadth': self._get_market_breadth(),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            return stock_data
        except Exception as e:
            print(f"获取A股市场数据失败: {str(e)}")
            # 返回模拟数据作为备用
            return self._get_mock_data()
    
    def _get_index_data(self):
        """获取指数数据"""
        try:
            # 使用akshare获取上证指数数据
            sh_index = ak.stock_zh_index_daily(symbol="sh000001")
            # 获取最近30天数据
            sh_index_recent = sh_index.tail(30)
            
            return {
                'current': float(sh_index_recent.iloc[-1]['close']),
                'change': float(sh_index_recent.iloc[-1]['close']) - float(sh_index_recent.iloc[-2]['close']),
                'change_percent': ((float(sh_index_recent.iloc[-1]['close']) - float(sh_index_recent.iloc[-2]['close'])) / float(sh_index_recent.iloc[-2]['close'])) * 100,
                'data': list(sh_index_recent['close'])
            }
        except Exception as e:
            print(f"获取指数数据失败: {str(e)}")
            # 返回模拟数据
            return {
                'current': 3500.0,
                'change': 35.0,
                'change_percent': 1.0,
                'data': [3200, 3250, 3300, 3350, 3400, 3450, 3500, 3480, 3490, 3500, 3520, 3540, 3560, 3580, 3600, 3580, 3560, 3540, 3520, 3500, 3510, 3520, 3530, 3540, 3550, 3560, 3570, 3580, 3590, 3600]
            }
    
    def _get_volume_data(self):
        """获取成交量数据"""
        try:
            # 使用akshare获取上证指数成交量数据
            sh_index = ak.stock_zh_index_daily(symbol="sh000001")
            # 获取最近30天数据
            sh_index_recent = sh_index.tail(30)
            
            return {
                'current': float(sh_index_recent.iloc[-1]['volume']),
                'average': float(sh_index_recent['volume'].mean()),
                'data': list(sh_index_recent['volume'])
            }
        except Exception as e:
            print(f"获取成交量数据失败: {str(e)}")
            # 返回模拟数据
            return {
                'current': 400000000000,
                'average': 350000000000,
                'data': [300000000000, 310000000000, 320000000000, 330000000000, 340000000000, 350000000000, 360000000000, 370000000000, 380000000000, 390000000000, 400000000000, 390000000000, 380000000000, 370000000000, 360000000000, 350000000000, 360000000000, 370000000000, 380000000000, 390000000000, 400000000000, 410000000000, 420000000000, 430000000000, 440000000000, 450000000000, 440000000000, 430000000000, 420000000000, 410000000000]
            }
    
    def _get_industry_data(self):
        """获取行业数据"""
        try:
            # 使用akshare获取行业数据
            industry_data = ak.stock_board_industry_name_ths()
            # 获取涨幅前10的行业
            top_industries = industry_data.head(10)
            
            return {
                'top_industries': top_industries['name'].tolist(),
                'top_returns': top_industries['changepercent'].tolist()
            }
        except Exception as e:
            print(f"获取行业数据失败: {str(e)}")
            # 返回模拟数据
            return {
                'top_industries': ['半导体', '新能源', '人工智能', '医药', '消费', '金融', '地产', '化工', '钢铁', '煤炭'],
                'top_returns': [5.2, 4.8, 4.5, 3.2, 2.8, 2.5, 2.0, 1.8, 1.5, 1.2]
            }
    
    def _get_market_breadth(self):
        """获取市场宽度数据"""
        try:
            # 使用akshare获取市场宽度数据
            market_breadth = ak.stock_market_breadth_ths()
            
            return {
                'up_count': int(market_breadth['上涨家数'].iloc[0]),
                'down_count': int(market_breadth['下跌家数'].iloc[0]),
                'up_down_ratio': float(market_breadth['上涨家数'].iloc[0]) / float(market_breadth['下跌家数'].iloc[0]) if float(market_breadth['下跌家数'].iloc[0]) > 0 else 0
            }
        except Exception as e:
            print(f"获取市场宽度数据失败: {str(e)}")
            # 返回模拟数据
            return {
                'up_count': 3000,
                'down_count': 1500,
                'up_down_ratio': 2.0
            }
    
    def _get_mock_data(self):
        """获取模拟数据"""
        return {
            'index': {
                'current': 3500.0,
                'change': 35.0,
                'change_percent': 1.0,
                'data': [3200, 3250, 3300, 3350, 3400, 3450, 3500, 3480, 3490, 3500, 3520, 3540, 3560, 3580, 3600, 3580, 3560, 3540, 3520, 3500, 3510, 3520, 3530, 3540, 3550, 3560, 3570, 3580, 3590, 3600]
            },
            'volume': {
                'current': 400000000000,
                'average': 350000000000,
                'data': [300000000000, 310000000000, 320000000000, 330000000000, 340000000000, 350000000000, 360000000000, 370000000000, 380000000000, 390000000000, 400000000000, 390000000000, 380000000000, 370000000000, 360000000000, 350000000000, 360000000000, 370000000000, 380000000000, 390000000000, 400000000000, 410000000000, 420000000000, 430000000000, 440000000000, 450000000000, 440000000000, 430000000000, 420000000000, 410000000000]
            },
            'industry': {
                'top_industries': ['半导体', '新能源', '人工智能', '医药', '消费', '金融', '地产', '化工', '钢铁', '煤炭'],
                'top_returns': [5.2, 4.8, 4.5, 3.2, 2.8, 2.5, 2.0, 1.8, 1.5, 1.2]
            },
            'market_breadth': {
                'up_count': 3000,
                'down_count': 1500,
                'up_down_ratio': 2.0
            },
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }