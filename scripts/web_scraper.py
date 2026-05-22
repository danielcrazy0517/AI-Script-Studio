#!/usr/bin/env python3
"""
网页数据抓取工具 - 从指定网页提取表格/列表数据
用途：帮客户从网站抓取公开数据到Excel
价格区间：¥100-500/单
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import sys
import time
from urllib.parse import urljoin


def fetch_page(url: str, headers: dict = None) -> str:
    """获取网页内容"""
    if headers is None:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        return f"❌ 请求失败: {e}"


def extract_tables(url: str, output_path: str = 'output.xlsx', headers: dict = None) -> str:
    """提取网页中的所有表格"""
    html = fetch_page(url, headers)
    if html.startswith('❌'):
        return html
    
    soup = BeautifulSoup(html, 'html.parser')
    tables = soup.find_all('table')
    
    if not tables:
        return "⚠️ 未找到表格元素"
    
    all_data = []
    for i, table in enumerate(tables):
        rows = table.find_all('tr')
        table_data = []
        for row in rows:
            cells = row.find_all(['th', 'td'])
            if cells:
                table_data.append([cell.get_text(strip=True) for cell in cells])
        if table_data:
            all_data.append(table_data)
    
    # 保存为多个sheet的Excel
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for i, data in enumerate(all_data):
            if data:
                df = pd.DataFrame(data[1:], columns=data[0] if len(data) > 1 else None)
                df.to_excel(writer, sheet_name=f'Table_{i+1}', index=False)
    
    return f"✅ 提取完成！找到 {len(all_data)} 个表格，保存至 {output_path}"


def extract_text_by_selector(url: str, css_selector: str, output_path: str = 'output.csv', headers: dict = None) -> str:
    """按CSS选择器提取文本数据"""
    html = fetch_page(url, headers)
    if html.startswith('❌'):
        return html
    
    soup = BeautifulSoup(html, 'html.parser')
    elements = soup.select(css_selector)
    
    if not elements:
        return f"⚠️ 未找到匹配元素: {css_selector}"
    
    data = []
    for el in elements:
        data.append(el.get_text(strip=True))
    
    df = pd.DataFrame({'内容': data})
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    
    return f"✅ 提取完成！找到 {len(data)} 条数据，保存至 {output_path}"


def crawl_list_pages(base_url: str, selector: str, pages: int = 3, output_path: str = 'output.csv', headers: dict = None) -> str:
    """爬取多页列表数据"""
    all_data = []
    
    for page in range(1, pages + 1):
        url = base_url.replace('{page}', str(page))
        html = fetch_page(url, headers)
        if html.startswith('❌'):
            print(f"⚠️ 第 {page} 页失败，跳过")
            continue
        
        soup = BeautifulSoup(html, 'html.parser')
        items = soup.select(selector)
        
        for item in items:
            all_data.append(item.get_text(strip=True))
        
        print(f"  第 {page} 页: 提取 {len(items)} 条")
        time.sleep(1)  # 礼貌爬取
    
    df = pd.DataFrame({'数据': all_data})
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    
    return f"✅ 爬取完成！共 {len(all_data)} 条数据，保存至 {output_path}"


if __name__ == '__main__':
    print("=" * 50)
    print("🕷️ 网页数据抓取工具 v1.0")
    print("=" * 50)
    print("\n用法示例：")
    print("  python web_scraper.py tables https://example.com output.xlsx")
    print("  python web_scraper.py selector https://example.com '.item-title' output.csv")
    print("  python web_scraper.py crawl https://example.com/page/{page} '.product' 5 output.csv")
    print("\n💰 服务价格：简单抓取 ¥100 起，复杂需求面议")
