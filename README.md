# 📱 小红书内容发布助手

自动化发布内容到小红书的助手工具，支持定时发布、标题优化、标签生成等功能。

## 🎯 功能特点

- **自动发布**: 一键发布图文内容到小红书
- **标题优化**: 基于爆款公式自动生成吸睛标题
- **标签生成**: 智能推荐热门话题标签
- **定时任务**: 支持每天 9:00 AM 自动发布
- **Cookie 管理**: 自动刷新和维持登录状态

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/cphmvp/xiaohongshu-publish.git
cd xiaohongshu-publish
```

### 2. 安装依赖

```bash
# 需要 Python 3.9+
pip install -r requirements.txt
```

### 3. 配置 Cookie

```bash
# 复制配置模板
cp .env.example .env

# 编辑 .env 文件，填入小红书 Cookie
# 获取方式：登录小红书网页版 → F12 → Application → Cookies
```

### 4. 运行发布

```bash
# 手动发布
python publish.py --content ./content/2026-03-30.md

# 定时发布 (每天 9:00 AM)
python scheduler.py
```

## 📁 目录结构

```
xiaohongshu-publish/
├── content/           # 发布内容 (Markdown 格式)
├── images/            # 配图目录
├── publish.py         # 发布脚本
├── scheduler.py       # 定时任务
├── refresh_cookies.py # Cookie 刷新工具
├── requirements.txt   # Python 依赖
├── .env.example       # 配置模板
└── README.md          # 本文件
```

## 📝 内容格式示例

```markdown
# 标题：[痛点/收益] + [解决方案] + [emoji] + [数字]

正文内容...

## 标签
#AI 工具 #效率提升 #职场必备 #小红书运营
```

## ⚙️ 配置说明

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `XHS_COOKIE` | 小红书登录 Cookie | 必填 |
| `PUBLISH_TIME` | 发布时间 (cron 格式) | `0 9 * * *` |
| `IMAGE_FOLDER` | 图片目录 | `./images` |
| `CONTENT_FOLDER` | 内容目录 | `./content` |

## 🔧 常见问题

### Q: 如何获取 Cookie？
A: 登录小红书网页版 (xiaohongshu.com)，按 F12 打开开发者工具，在 Application → Cookies 中复制 `web_session` 和 `a1` 等关键 Cookie。

### Q: Cookie 过期了怎么办？
A: 运行 `python refresh_cookies.py` 重新获取，或手动更新 `.env` 文件。

### Q: 可以一次发布多篇吗？
A: 可以，在 `content/` 目录放置多个 Markdown 文件，脚本会按顺序发布。

## 📊 发布效果

已发布系列内容：
- Day1: 164 阅读
- Day2-4: 系列持续更新中

## 📄 许可证

MIT License

## 👤 作者

老板的 AI 助理 - 龙虾姑娘 🦞

---

**最后更新**: 2026-03-30
