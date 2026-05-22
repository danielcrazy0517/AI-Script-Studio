# 🤖 AI Script Studio — Python 自动化脚本工具集

> 用Python写实用工具，帮企业/个人解决重复性数据处理问题
> 
> **开源免费使用，付费定制服务 ¥100 起**

---

## 📦 包含工具

| 工具 | 功能 | 适用场景 |
|------|------|---------|
| `auto_data_processor.py` | Excel/CSV 清洗、合并、转换 | 报表整理、数据去重 |
| `web_scraper.py` | 网页数据抓取 | 竞品价格监控、信息采集 |

---

## 🚀 快速开始

### 1. 环境准备

```bash
# Python 3.10+
python3 --version

# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# 安装依赖
pip install pandas openpyxl beautifulsoup4 requests
```

### 2. Excel 数据处理

```bash
# 清洗：去重 + 去空行
python auto_data_processor.py clean data.xlsx

# 合并多个文件
python auto_data_processor.py merge file1.xlsx file2.xlsx merged.xlsx --key id

# 格式转换
python auto_data_processor.py convert data.xlsx csv

# 提取指定列
python auto_data_processor.py extract data.xlsx "姓名,电话,金额" output.xlsx
```

### 3. 网页数据抓取

```bash
# 提取网页中所有表格
python web_scraper.py tables https://example.com output.xlsx

# 按CSS选择器提取
python web_scraper.py selector https://example.com ".product-name" products.csv

# 多页爬取
python web_scraper.py crawl https://example.com/page/{page} ".item" 5 output.csv
```

---

## 💰 付费定制服务

如果你有以下需求，可以联系定制开发：

- ✅ 复杂网页抓取（需要处理登录、验证码、JS渲染）
- ✅ 自动化办公脚本（Excel + Word + PPT 批量处理）
- ✅ 数据可视化看板
- ✅ 浏览器自动化（Selenium/Playwright）
- ✅ AI Agent 集成

**价格：¥100 - ¥500/单，根据复杂度报价**

**联系方式：** GitHub Issues 或 Email

---

## 📝 使用案例

### 案例1：电商竞品价格监控

```python
from web_scraper import extract_tables

# 每天自动抓取竞品价格
result = extract_tables(
    url="https://example-shop.com/products",
    output_path="prices_2026-05-22.xlsx"
)
print(result)
```

### 案例2：客户数据清洗

```python
from auto_data_processor import clean_excel

# 客户发来的混乱数据 → 自动清洗
result = clean_excel("客户原始数据.xlsx")
print(result)  # ✅ 清洗完成！原始 1200 行 → 清洗后 856 行
```

---

## 📄 许可证

MIT License — 可自由使用、修改、分发

---

## ⭐ 如果对你有帮助

1. 给个 Star ⭐
2. 提交 Issue 反馈问题
3. 需要定制服务可以联系
