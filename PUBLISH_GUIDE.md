# 📱 小红书发布系统 - 使用指南

## 🎯 快速开始

### 发布今天的文章
```bash
# 自动计算今天是第几天并发布
python3 xiaohongshu_daily_publish.py
```

### 发布指定 Day
```bash
# 发布 Day 12
python3 xiaohongshu_daily_publish.py --day 12

# 或指定内容文件
python3 publish_xiaohongshu_enhanced.py 12 --content day12_notion_gcal.json
```

### 检查状态
```bash
# 检查 Day 12 是否已发布
python3 xiaohongshu_daily_publish.py --check --day 12
```

### 强制重新发布
```bash
python3 xiaohongshu_daily_publish.py --day 12 --force
```

---

## 📸 图片管理

### 目录结构
```
~/.openclaw/workspace/
├── xiaohongshu-series/
│   ├── day12_notion_gcal.json      # 内容文件
│   └── images/
│       └── day12_cover.png         # 封面图
├── publish_xiaohongshu_enhanced.py  # 发布脚本
└── xiaohongshu_daily_publish.py     # 统一入口
```

### 命名规范
- **内容文件**: `day{N}_{topic}.json`
- **图片文件**: `day{N}_cover.png` 或 `day{N}_cover.jpg`
- **图片位置**: `xiaohongshu-series/images/`

### 准备图片
```bash
# 1. 把图片放到正确位置
cp ~/Desktop/xxx.png ~/.openclaw/workspace/xiaohongshu-series/images/day12_cover.png

# 2. 仅上传图片（不发布）
python3 publish_xiaohongshu_enhanced.py 12 --upload-only

# 3. 检查所有图片
python3 publish_xiaohongshu_enhanced.py --check-images
```

### 无图发布
```bash
# 无图模式
python3 xiaohongshu_daily_publish.py --day 13 --no-image

# 或
python3 publish_xiaohongshu_enhanced.py 13 --no-image
```

---

## 📝 内容文件格式

```json
{
  "day": 12,
  "title": "文章标题",
  "content": "正文内容...",
  "cover_image": "day12_cover.png",
  "tags": ["#标签 1", "#标签 2"],
  "collection": "openclaw",
  "published": false,
  "published_url": ""
}
```

---

## 🚀 发布流程

### 完整流程
```
1. 创建内容文件：day13_topic.json
2. 准备图片：day13_cover.png → images/
3. 运行发布：python3 xiaohongshu_daily_publish.py --day 13
4. 脚本自动：
   - ✅ 检测图片
   - ✅ 上传到 GitHub 图床
   - ✅ 打开小红书
   - ✅ 填写标题和正文
   - ✅ 上传图片（或提示手动）
   - ✅ 关联合集
   - ✅ 点击发布
5. 更新状态文件
```

### 手动辅助
如果脚本上传图片失败：
1. 浏览器会自动打开小红书
2. 标题和正文已自动填写
3. 手动拖拽图片到封面区域
4. 点击发布

---

## 🔧 高级用法

### 仅上传图片到 GitHub
```bash
python3 publish_xiaohongshu_enhanced.py 12 --upload-only
```

### 检查图片状态
```bash
python3 publish_xiaohongshu_enhanced.py --check-images
```

### 批量上传所有图片
```bash
python3 publish_xiaohongshu_enhanced.py --upload-all-images
```

### 自定义内容文件
```bash
python3 publish_xiaohongshu_enhanced.py --content my_custom_article.json
```

---

## 📊 状态管理

### 状态文件
`xiaohongshu-series/publish_state.json`

### 格式
```json
{
  "day12": {
    "published": true,
    "url": "https://www.xiaohongshu.com/...",
    "timestamp": "2026-02-25T18:00:00"
  },
  "day13": {
    "published": false,
    "url": "",
    "timestamp": ""
  }
}
```

---

## 🎯 定时任务

### 每天 9:00 自动发布
```bash
# crontab -e
0 9 * * * cd ~/.openclaw/workspace && python3 xiaohongshu_daily_publish.py
```

### OpenClaw 定时任务
在 OpenClaw 中配置：
- **时间**: 每天 9:00 AM (Asia/Shanghai)
- **触发词**: "执行小红书每日自动发布"
- **命令**: `python3 xiaohongshu_daily_publish.py`

---

## ❓ 常见问题

### Q1: 图片上传失败？
**A**: 
1. 检查图片是否在 `images/` 目录
2. 检查 GitHub Token: `~/.github_token`
3. 手动拖拽图片到小红书

### Q2: 找不到内容文件？
**A**: 
1. 确保文件名格式：`day{N}_*.json`
2. 确保在 `xiaohongshu-series/` 目录
3. 使用 `--content` 指定文件名

### Q3: 已发布但状态不对？
**A**: 
1. 编辑 `publish_state.json`
2. 修改 `published` 为 `true`
3. 或使用 `--force` 强制重新发布

### Q4: 想发布纯文字？
**A**: 
1. 使用 `--no-image` 参数
2. 或不放图片文件（自动检测为无图）

---

## 📚 相关文档

- `IMAGE_MANAGEMENT.md` - 图片管理规范
- `publish_xiaohongshu_enhanced.py` - 发布脚本源码
- `xiaohongshu_daily_publish.py` - 统一入口源码

---

## 🎉 成功案例

```bash
# Day 10 - 邮件自动化 ✅
python3 xiaohongshu_daily_publish.py --day 10

# Day 11 - 文件管理 ✅
python3 xiaohongshu_daily_publish.py --day 11

# Day 12 - Notion+GCal ✅
python3 xiaohongshu_daily_publish.py --day 12
```

---

**Happy Posting! 🚀**
