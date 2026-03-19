# 经济周期和A股市场周期分析系统

## 项目简介

本系统用于每天自动分析经济周期阶段（康波周期、设备投资周期、库存周期等）和A股市场周期阶段（混沌期、启动期、主升期、高潮期等），并将分析报告发送到用户的微信或飞书。

## 系统功能

- 分析经济周期阶段：康波周期、设备投资周期、库存周期
- 分析A股市场周期阶段：混沌期、启动期、主升期、高潮期、调整期、过渡期
- 生成投资建议
- 自动发送分析报告到微信和飞书
- 每天定时运行

## 技术栈

- Python 3.7+
- 第三方库：
  - requests - 网络请求
  - pandas - 数据处理
  - numpy - 数值计算
  - akshare - A股数据获取
  - scipy - 信号处理和统计分析
  - wechatpy - 微信消息推送
  - feishu-sdk - 飞书消息推送
  - APScheduler - 定时任务
  - python-dotenv - 环境变量管理
  - loguru - 日志管理

## 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/economic_cycle_analyzer.git
cd economic_cycle_analyzer
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

复制 `.env.example` 文件为 `.env`，并填写相关配置：

```bash
cp .env.example .env
# 编辑 .env 文件，填写相关配置
```

### 4. 配置微信推送

1. 登录 [企业微信管理后台](https://work.weixin.qq.com/)
2. 创建应用，获取 `corpid`、`corpsecret` 和 `agentid`
3. 在 `.env` 文件中填写相关配置

### 5. 配置飞书推送

1. 登录 [飞书开放平台](https://open.feishu.cn/)
2. 创建应用，获取 `app_id` 和 `app_secret`
3. 获取聊天ID `chat_id`
4. 在 `.env` 文件中填写相关配置

## 使用方法

### 手动运行

```bash
python main.py
```

### 启动定时任务

```bash
python scheduler.py
```

定时任务会每天早上9点自动运行分析系统，并将报告发送到微信和飞书。

## 系统架构

```
economic_cycle_analyzer/
├── data_fetcher/          # 数据获取模块
│   ├── economic_data.py   # 经济数据获取
│   └── stock_data.py      # A股市场数据获取
├── cycle_analyzer/        # 周期分析模块
│   ├── economic_cycle.py  # 经济周期分析
│   └── stock_cycle.py     # A股市场周期分析
├── message_sender/        # 消息推送模块
│   ├── wechat_sender.py   # 微信消息推送
│   └── feishu_sender.py   # 飞书消息推送
├── utils/                 # 工具模块
│   └── logger.py          # 日志工具
├── config/                # 配置文件
├── logs/                  # 日志文件
├── main.py                # 主脚本
├── scheduler.py           # 定时任务
├── requirements.txt       # 依赖包
├── .env.example           # 环境变量示例
└── README.md              # 项目说明
```

## 注意事项

1. 本系统使用模拟数据作为备用，实际使用时需要替换为真实的API接口
2. 微信推送需要企业微信账号，个人微信无法使用
3. 飞书推送需要创建飞书应用并获取相关权限
4. 定时任务需要保持运行状态，可以使用系统服务或进程管理工具

## 许可证

本项目采用 MIT 许可证。