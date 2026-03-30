#!/usr/bin/env python3
"""
小红书 MCP 发布器
通过 MCP 协议调用小红书官方 MCP 发布内容
"""

import json
import requests
from typing import Optional

MCP_URL = "http://localhost:18060/mcp"

def call_mcp_tool(tool_name: str, arguments: dict) -> dict:
    """调用 MCP 工具"""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }
    
    response = requests.post(MCP_URL, json=payload)
    return response.json()

def list_tools() -> list:
    """列出所有可用工具"""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list"
    }
    
    response = requests.post(MCP_URL, json=payload)
    return response.json()

def publish_note(title: str, content: str, tags: list = None) -> dict:
    """发布纯文字笔记"""
    args = {
        "title": title,
        "content": content
    }
    if tags:
        args["topics"] = tags
    
    return call_mcp_tool("publish_note", args)

def get_user_info() -> dict:
    """获取用户信息"""
    return call_mcp_tool("get_user_info", {})

def main():
    print("🧪 测试 MCP 连接...")
    
    # 先获取用户信息
    print("\n1️⃣ 获取用户信息...")
    result = get_user_info()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    # 列出所有工具
    print("\n2️⃣ 可用工具列表...")
    result = list_tools()
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()