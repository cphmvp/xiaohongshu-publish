# 📸 小红书图片管理规范

## 目录结构

```
~/.openclaw/workspace/
├── xiaohongshu-series/          # 内容目录
│   ├── day01_*.json            # 内容文件
│   ├── day02_*.json
│   ├── ...
│   └── images/                  # 图片目录（新建）
│       ├── day01_cover.png     # Day1 封面图
│       ├── day02_cover.png     # Day2 封面图
│       └── ...
├── xiaohongshu_cookies.json     # Cookies
└── publish_xiaohongshu.py       # 发布脚本
```

## 命名规范

### 内容文件
- **格式**: `day{N}_{topic}.json`
- **示例**: 
  - `day10_email_automation.json`
  - `day11_file_management.json`
  - `day12_notion_gcal.json`

### 图片文件
- **格式**: `day{N}_cover.png` 或 `day{N}_cover.jpg`
- **位置**: `xiaohongshu-series/images/`
- **示例**:
  - `day10_cover.png`
  - `day11_cover.png`
  - `day12_cover.png`

### 标题关联
- 标题中包含 `Day N` 或 `第 N 篇`
- 自动匹配对应的 `day{N}_cover.*` 图片

## 发布脚本逻辑

### 1. 自动检测图片
```python
# 从内容文件名提取 Day 编号
content_file = "day12_notion_gcal.json"
day_number = extract_day_number(content_file)  # → 12

# 查找对应图片
image_path = f"images/day{day_number}_cover.png"
if not exists(image_path):
    image_path = f"images/day{day_number}_cover.jpg"
```

### 2. 图片上传流程
```
1. 检查图片是否存在
2. 如果存在 → 上传到 GitHub 图床
3. 获取 GitHub URL
4. 在小红书页面上传（如果支持）
5. 或者提示手动上传
```

### 3. 无图模式
```
如果图片不存在：
- 正常发布（纯文字）
- 不报错
- 记录日志
```

## GitHub 图床规范

### Repo 结构
```
cphmvp/openclaw-assets/
└── assets/
    └── xiaohongshu/
        ├── day01_cover.png
        ├── day02_cover.png
        └── ...
```

### URL 格式
```
https://raw.githubusercontent.com/cphmvp/openclaw-assets/main/assets/xiaohongshu/day{N}_cover.png
```

### 上传脚本
```bash
# 自动上传
python3 publish_xiaohongshu.py --upload-image day12

# 或脚本自动检测并上传
```

## 工作流

### 完整流程
```
1. 创建内容：day12_notion_gcal.json
2. 准备图片：day12_cover.png → images/
3. 运行发布：python3 publish_xiaohongshu.py day12
4. 脚本自动：
   - 检测图片
   - 上传 GitHub
   - 打开小红书
   - 填写标题和正文
   - 上传图片（或提示手动）
   - 关联合集
   - 发布
```

### 无图流程
```
1. 创建内容：day13_topic.json
2. 无图片（跳过）
3. 运行发布：python3 publish_xiaohongshu.py day13
4. 脚本自动：
   - 检测无图片
   - 记录日志
   - 正常发布（纯文字）
```

## 元数据规范

### 内容文件结构
```json
{
  "day": 12,
  "title": "飞书限额？10 分钟迁移到 Notion+Google Calendar（小白版）",
  "content": "...",
  "tags": ["#Notion", "#GoogleCalendar", ...],
  "cover_image": "day12_cover.png",  // 可选
  "collection": "openclaw",
  "published": false,
  "published_url": ""
}
```

## 快速命令

```bash
# 发布（自动检测图片）
python3 publish_xiaohongshu.py day12

# 强制无图发布
python3 publish_xiaohongshu.py day13 --no-image

# 仅上传图片
python3 publish_xiaohongshu.py --upload-image day12

# 检查图片
python3 publish_xiaohongshu.py --check-images

# 批量上传所有图片
python3 publish_xiaohongshu.py --upload-all-images
```
