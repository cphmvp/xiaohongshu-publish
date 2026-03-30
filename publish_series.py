#!/usr/bin/env python3
"""
OpenClaw 小红书系列文章自动发布脚本
用法: python3 publish_series.py [day_number]
示例: python3 publish_series.py 1  # 发布第1篇
"""

import json
import sys
import os

SERIES_DIR = os.path.dirname(os.path.abspath(__file__))

DAY_FILES = {
    1: "day1_install.json",
    2: "day2_models.json", 
    3: "day3_cron.json",
    4: "day4_skills.json",
    5: "day5_github.json",
    6: "day6_custom_skill.json",
    7: "day7_review.json"
}

def load_post(day_num):
    """加载指定天数的文章"""
    if day_num not in DAY_FILES:
        print(f"❌ 无效的天数: {day_num}")
        return None
    filepath = os.path.join(SERIES_DIR, DAY_FILES[day_num])
    if not os.path.exists(filepath):
        print(f"❌ 找不到文章: {filepath}")
        return None
    
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def show_post(day_num):
    """显示文章内容"""
    post = load_post(day_num)
    if not post:
        return
    
    print("\n" + "="*50)
    print(f"📱 第 {day_num} 篇")
    print("="*50)
    print(f"\n📝 标题:\n{post['title']}\n")
    print(f"📄 内容:\n{post['content']}\n")
    print(f"🏷️ 标签: {', '.join(post['tags'])}")
    print("="*50)
    return post

def publish_via_mcp(day_num):
    """通过 MCP 发布（需要 Claude Code）"""
    post = load_post(day_num)
    if not post:
        return False
    
    # 生成 Claude Code 命令
    cmd = f'''claude -p "帮我发布小红书，标题是：{post['title']}，内容是：{post['content']}，标签是：{' '.join(['#' + t for t in post['tags']])}"'''
    
    print("\n🚀 Claude Code 命令（复制执行）:")
    print(cmd)
    return True

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("\n📚 可用文章:")
        for i in range(1, 8):
            post = load_post(i)
            if post:
                print(f"  Day {i}: {post['title']}")
        print("\n💡 使用方法:")
        print("  python3 publish_series.py 1    # 显示第1篇")
        print("  python3 publish_series.py --mcp 1  # 生成 MCP 命令")
        return
    
    if sys.argv[1] == '--mcp' and len(sys.argv) >= 3:
        day_num = int(sys.argv[2])
        publish_via_mcp(day_num)
    else:
        day_num = int(sys.argv[1])
        show_post(day_num)
        
        print("\n💡 提示:")
        print("  1. 复制上方内容到小红书创作者平台")
        print("  2. 或使用: python3 publish_series.py --mcp", day_num)

if __name__ == "__main__":
    main()
