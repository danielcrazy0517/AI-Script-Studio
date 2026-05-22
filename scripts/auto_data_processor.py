#!/usr/bin/env python3
"""
自动化数据处理器 - Excel/CSV 数据清洗、合并、格式转换
用途：帮客户处理混乱的Excel表格，自动清洗、合并、格式化
价格区间：¥50-300/单
"""

import pandas as pd
import os
import sys
from pathlib import Path


def clean_excel(file_path: str, output_path: str = None) -> str:
    """清洗Excel文件：去除空行、重复行、标准化格式"""
    if output_path is None:
        output_path = file_path.replace('.xlsx', '_cleaned.xlsx').replace('.csv', '_cleaned.csv')
    
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)
    
    original_rows = len(df)
    df = df.drop_duplicates()
    df = df.dropna(how='all')
    df = df.reset_index(drop=True)
    
    cleaned_rows = len(df)
    
    if output_path.endswith('.csv'):
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
    else:
        df.to_excel(output_path, index=False)
    
    return f"✅ 清洗完成！原始 {original_rows} 行 → 清洗后 {cleaned_rows} 行，删除 {original_rows - cleaned_rows} 行"


def merge_excel_files(file_list: list, output_path: str, key_column: str = None) -> str:
    """合并多个Excel文件"""
    dfs = []
    for f in file_list:
        if f.endswith('.csv'):
            dfs.append(pd.read_csv(f))
        else:
            dfs.append(pd.read_excel(f))
    
    if key_column and len(dfs) > 1:
        result = dfs[0]
        for df in dfs[1:]:
            result = pd.merge(result, df, on=key_column, how='outer')
    else:
        result = pd.concat(dfs, ignore_index=True)
    
    if output_path.endswith('.csv'):
        result.to_csv(output_path, index=False, encoding='utf-8-sig')
    else:
        result.to_excel(output_path, index=False)
    
    return f"✅ 合并完成！{len(file_list)} 个文件 → {len(result)} 行，保存至 {output_path}"


def convert_format(input_path: str, output_format: str) -> str:
    """转换文件格式：xlsx ↔ csv"""
    if output_format == 'csv':
        output_path = input_path.replace('.xlsx', '.csv').replace('.xls', '.csv')
        df = pd.read_excel(input_path)
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
    elif output_format == 'xlsx':
        output_path = input_path.replace('.csv', '.xlsx')
        df = pd.read_csv(input_path)
        df.to_excel(output_path, index=False)
    else:
        return f"❌ 不支持的格式: {output_format}"
    
    return f"✅ 转换完成！{input_path} → {output_path}"


def extract_columns(file_path: str, columns: list, output_path: str = None) -> str:
    """提取指定列"""
    if output_path is None:
        ext = '.csv' if file_path.endswith('.csv') else '.xlsx'
        output_path = file_path.replace(ext, f'_columns{ext}')
    
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)
    
    missing = [c for c in columns if c not in df.columns]
    if missing:
        return f"⚠️ 以下列不存在: {missing}，可用列: {list(df.columns)}"
    
    df = df[columns]
    
    if output_path.endswith('.csv'):
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
    else:
        df.to_excel(output_path, index=False)
    
    return f"✅ 提取完成！保留 {len(columns)} 列 → {output_path}"


def main():
    if len(sys.argv) < 2:
        print("=" * 50)
        print("📊 自动化数据处理工具 v1.0")
        print("=" * 50)
        print("\n用法示例：")
        print("  python auto_data_processor.py clean data.xlsx")
        print("  python auto_data_processor.py merge file1.xlsx file2.xlsx output.xlsx --key id")
        print("  python auto_data_processor.py convert data.xlsx csv")
        print("  python auto_data_processor.py extract data.xlsx 姓名,电话 output.xlsx")
        print("\n💰 服务价格：基础处理 ¥50 起，复杂需求面议")
        return
    
    action = sys.argv[1]
    
    if action == 'clean' and len(sys.argv) >= 3:
        print(clean_excel(sys.argv[2]))
    elif action == 'merge' and len(sys.argv) >= 4:
        key = None
        if '--key' in sys.argv:
            idx = sys.argv.index('--key')
            if idx + 1 < len(sys.argv):
                key = sys.argv[idx + 1]
        files = [f for f in sys.argv[2:] if f != '--key' and not f.startswith('--')]
        output = files[-1] if files else 'merged_output.xlsx'
        if output in files:
            files.remove(output)
        print(merge_excel_files(files, output, key))
    elif action == 'convert' and len(sys.argv) >= 4:
        print(convert_format(sys.argv[2], sys.argv[3]))
    elif action == 'extract' and len(sys.argv) >= 4:
        cols = sys.argv[3].split(',')
        output = sys.argv[4] if len(sys.argv) > 4 else None
        print(extract_columns(sys.argv[2], cols, output))
    else:
        print(f"❌ 未知命令或参数不足: {action}")
        print("运行不加参数查看用法")


if __name__ == '__main__':
    main()
