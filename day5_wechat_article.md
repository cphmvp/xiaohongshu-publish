# Day 5：OpenClaw + GitHub 自动化 🐙 程序员效率翻倍神器

昨天讲了 10 个神级技能，今天单拎一个出来深挖——**GitHub 自动化**。

这是程序员/开发者最实用的场景之一，没有之一。

用 OpenClaw 集成 GitHub 后，我从每天花 1 小时查 issues、看 PR、写 commit 汇总，变成**一句话搞定**。

不是理论，是我每天在用的真实工作流。

━━━━━━━━━━━━━━

## 🐙 为什么需要 GitHub 自动化？

先说痛点，看看你中了几条：

**❌ 以前的我：**

• 每天早上手动打开 GitHub，逐个检查 5 个仓库的 issues
• 漏掉高优先级 bug，被 PM 追着问
• PR review 拖到 deadline 前一天才看
• 文档更新了 README，忘了同步到 wiki
• 每周写汇报要翻 commit 历史，耗时 30 分钟+

**✅ 现在的我：**

• AI 每天早上 9 点自动推送：昨日 commit 汇总 + 今日待办 issues
• 高优先级 issue 出现时，微信秒通知
• PR 提交后自动提醒 review
• README 更新自动同步到 Notion 文档库
• 汇报时直接复制 AI 生成的周报

**每天节省至少 2 小时，还不算漏掉 bug 的风险成本。**

━━━━━━━━━━━━━━

## 🔧 核心能力：3 句话说明白

OpenClaw 操作 GitHub 能做什么？就三件事：

**1️⃣ 读** - 查看 issues、PRs、commits、releases
**2️⃣ 写** - 创建 issue、评论、PR、release
**3️⃣ 监控** - 定时检查、条件触发、自动通知

背后用的是 **GitHub CLI (gh)** + **OpenClaw 技能**，不用写代码。

━━━━━━━━━━━━━━

## 📝 真实场景 + 完整工作流

### 【场景 1】每日站会准备 ⏰

**问题**：每天早上站会要汇报昨天做了什么，今天要做什么，得翻 GitHub 找 commits 和 issues，耗时 15-20 分钟。

**解决方案**：

```bash
# 一句话设置定时任务
每天早上 9 点执行：
→ 汇总昨天我的所有 commits
→ 列出分配给我的未关闭 issues
→ 统计代码行数变化
→ 发送到我的微信
```

**实际效果**（每天早上自动收到）：

```
📊 昨日代码简报 - 2026-03-02

【Commits 汇总】
• openclaw/core: 3 commits
  - feat: 添加 browser-use 技能
  - fix: 修复 cron 解析时区问题
  - docs: 更新安装文档
• AlphaHunter: 2 commits
  - feat: 新增 MACD 指标计算
  - test: 添加回测单元测试

【代码变化】
+1,247 行  -328 行
主要改动：src/trading/indicators.py

【待办 Issues】(高优先级)
• #142 browser-use 在 M1 Mac 上启动失败 [Bug]
• #138 cron 定时任务时区错误 [Bug]
• #135 添加 GitHub 技能文档 [Enhancement]

【今日建议】
优先处理 #142 和 #138，影响用户使用
```

**配置方法**：

```bash
# 创建定时任务
openclaw cron add "每天早上 9 点生成 GitHub 日报"

# 任务内容（AI 会自动生成脚本）：
1. 获取昨天 00:00-24:00 的 commits
2. 查询 assignee 是我的未关闭 issues
3. 统计文件变化和代码行数
4. 格式化后发送微信消息
```

**节省时间**：每天 15 分钟 × 5 天 = **每周 75 分钟**

━━━━━━━━━━━━━━

### 【场景 2】高优先级 Issue 监控 🚨

**问题**：用户提交 bug 后，如果不能及时发现和响应，会影响口碑。但人不可能 24 小时盯着 GitHub。

**解决方案**：

```bash
# 一句话设置监控
每 30 分钟检查一次我的仓库：
→ 如果有新 issue 且标签是"bug"或"critical"
→ 立即微信通知我
→ 同时记录到 Notion 的 bug 追踪表
```

**实际效果**（用户提交 bug 后 30 分钟内收到通知）：

```
🚨 紧急 Issue 通知

仓库：openclaw/openclaw
Issue #142: browser-use 在 M1 Mac 上启动失败
优先级：Critical
标签：bug, macos, m1

描述：
用户在 M1 Mac 上运行 browser-use 技能时报错：
"Chrome extension relay is running but no tab connected"

提交者：@zhangsan
提交时间：2026-03-02 14:23

🔗 链接：https://github.com/openclaw/openclaw/issues/142
```

**配置方法**：

```bash
# 创建监控任务
openclaw cron add "每 30 分钟检查 GitHub 紧急 issue"

# 任务内容：
1. 查询我名下仓库的新 issues（过去 1 小时）
2. 筛选标签包含"bug"或"critical"
3. 如果找到，发送微信通知 + 记录 Notion
```

**价值**：避免漏掉关键 bug，提升用户满意度

━━━━━━━━━━━━━━

### 【场景 3】PR Review 自动化 👀

**问题**：团队提交的 PR 多了，容易漏看。有时候等到 merge 前才发现有问题。

**解决方案**：

```bash
# 一句话设置
有人提交 PR 到我的仓库时：
→ 立即通知我
→ 自动检查 CI 状态
→ 如果 CI 失败，标记"需要修复"
→ 如果 CI 通过，添加到 review 队列
```

**实际效果**：

```
📝 新 PR 通知

仓库：openclaw/openclaw
PR #89: 添加文件管理技能
作者：@lisi
提交时间：2026-03-02 16:45

【CI 状态】✅ 通过
- build: passed
- test: passed (127/127)
- lint: passed

【变更概览】
+842 行  -23 行
主要文件：skills/file-manager/

【建议】
CI 全部通过，可以安排 review
预计 review 时间：15 分钟
```

**配置方法**：

```bash
# 创建 PR 监控
openclaw cron add "监控新 PR 并检查 CI"

# 任务内容：
1. 查询我名下仓库的新 PRs（过去 1 小时）
2. 调用 GitHub API 检查 CI 状态
3. 格式化通知并发送
```

━━━━━━━━━━━━━━

### 【场景 4】周报自动生成 📊

**问题**：每周要写工作汇报，得手动统计这周做了什么，写了多少代码，解决了多少 issues。

**解决方案**：

```bash
# 一句话设置
每周五下午 5 点自动生成周报：
→ 统计本周 commits 数量和代码变化
→ 列出关闭的 issues
→ 列出 merge 的 PRs
→ 生成 Markdown 格式报告
→ 发送到我的邮箱 + 保存 Notion
```

**实际效果**（每周五自动收到）：

```
📈 周报 - 2026-02-24 至 2026-03-02

【核心指标】
• Commits: 27 个
• 代码变化：+3,842 行  -1,204 行
• 关闭 Issues: 8 个
• Merge PRs: 5 个

【主要成果】
1. 完成 browser-use 技能开发（#134）
2. 修复 cron 时区问题（#138）
3. 发布 Day 4 微信公众号文章
4. AlphaHunter 新增 MACD 指标

【待办事项】
• #142 browser-use M1 兼容性（高优先级）
• #145 添加单元测试覆盖（中优先级）

【下周计划】
1. 修复 M1 兼容性问题
2. 发布 Day 5 技术文章
3. 准备 OpenClaw 社区分享
```

**配置方法**：

```bash
# 创建周报任务
openclaw cron add "每周五下午 5 点生成 GitHub 周报"

# 任务内容：
1. 查询本周一 00:00 至今的 commits
2. 统计代码行数变化（git diff --stat）
3. 查询本周关闭的 issues
4. 查询本周 merge 的 PRs
5. 生成 Markdown 报告并发送
```

**节省时间**：每周 30 分钟 × 4 周 = **每月 2 小时**

━━━━━━━━━━━━━━

## 🎯 安装配置（5 分钟搞定）

### 第 1 步：安装 GitHub CLI

```bash
# macOS
brew install gh

# 验证安装
gh --version
# 输出：gh version 2.45.0
```

### 第 2 步：登录 GitHub

```bash
gh auth login
```

会打开浏览器，按提示操作：
1. 选择 GitHub.com
2. 选择 HTTPS
3. 登录你的 GitHub 账号
4. 授权 CLI 访问

### 第 3 步：测试连接

```bash
# 查看你的用户名
gh api user | jq .login

# 查看你的仓库
gh repo list

# 查看你的 issues
gh issue list
```

### 第 4 步：开始使用

```bash
# 查看我的高优先级 issues
gh issue list --label "critical" --state open

# 查看待 review 的 PRs
gh pr list --state open --author "@me"

# 查看昨天的 commits
git log --since="yesterday" --oneline
```

**在 OpenClaw 里，直接说人话就行：**

```
"查看我名下高优先级的 issues"
"列出待 review 的 PR"
"总结昨天提交的代码"
```

━━━━━━━━━━━━━━

## 🔥 进阶玩法：技能组合

### 【组合 1】晨间代码简报

```
每天早上 9 点自动执行：
→ GitHub: 获取昨天 commits + issues
→ 天气：查询今日天气
→ 日历：读取今日会议
→ 微信：发送整合后的晨间简报
```

**一句话设置**：
```
"每天早上 9 点给我发晨间简报，包含 GitHub 动态、天气和日程"
```

### 【组合 2】Bug 追踪闭环

```
当 GitHub 出现新 bug 时：
→ 微信通知开发者
→ Notion: 创建 bug 记录
→ 日历：如果 24 小时未处理，创建提醒
→ 周报：自动汇总到本周 bug 统计
```

**一句话设置**：
```
"监控 GitHub bug，有新 issue 时通知我并记录到 Notion"
```

### 【组合 3】Release 自动化

```
当准备发新版本时：
→ GitHub: 创建 release draft
→ 读取 CHANGELOG.md 生成 release notes
→ 微信通知团队 review
→ 确认后自动发布
```

━━━━━━━━━━━━━━

## 💡 真实收益计算

**时间节省**：
- 每日站会准备：15 分钟/天 × 22 天 = **5.5 小时/月**
- Issue 监控：手动检查 30 分钟/天 × 22 天 = **11 小时/月**
- 周报生成：30 分钟/周 × 4 周 = **2 小时/月**
- PR Review 提醒：避免漏看，间接节省 **2 小时/月**

**合计：每月节省约 20 小时，相当于 2.5 个工作日**

**风险降低**：
- 不再漏掉高优先级 bug
- PR review 更及时，代码质量提升
- 汇报数据准确，不用临时抱佛脚

━━━━━━━━━━━━━━

## 📦 相关技能推荐

想实现上面的功能，需要这些技能：

**必装**：
1. `github` - GitHub CLI 集成
2. `cron` - 定时任务
3. `notion` - 笔记管理（记录 bug/周报）
4. `message` - 消息推送（微信通知）

**选装**：
- `weather` - 天气查询（晨间简报）
- `calendar` - 日历管理（会议提醒）

**安装方法**：
```bash
openclaw skill install github
openclaw skill install cron
openclaw skill install notion
```

━━━━━━━━━━━━━━

## 📱 互动话题

**评论区聊聊**：

1. 你目前在 GitHub 上最耗时的操作是什么？
2. 你最想用 AI 自动化哪个 GitHub 工作流？
3. 你的团队有在用 GitHub 自动化吗？效果如何？

我会挑 3 个问题，在评论区给出具体配置方案。

━━━━━━━━━━━━━━

## 🔗 系列回顾

**Day 1**: 3 分钟安装 OpenClaw
**Day 2**: AI 模型随心切换
**Day 3**: 定时任务自动执行
**Day 4**: 10 个神级技能实测

**Day 5**: GitHub 自动化（本文）

━━━━━━━━━━━━━━

## 📅 下期预告

**Day 6**: 自定义技能开发 - 教你从零开发一个技能，发布到 ClawHub 技能市场。

想学什么主题？评论区告诉我！

━━━━━━━━━━━━━━

**🔗 官网**：docs.openclaw.ai
**🌟 GitHub**：github.com/openclaw/openclaw
**💬 社区**：discord.gg/clawd

**👇 点赞 + 在看，让更多开发者看到！**
