# 🧠 MemoryForge-CLI

**[简体中文](#-项目介绍) | [繁體中文](#-項目介紹-1) | [English](#-introduction)**

---

<a href="https://github.com/gitstq/MemoryForge-CLI"><img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python"></a>
<a href="https://github.com/gitstq/MemoryForge-CLI"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License"></a>
<a href="https://github.com/gitstq/MemoryForge-CLI"><img src="https://img.shields.io/badge/Zero_Dependencies-✓-success.svg" alt="Zero Dependencies"></a>
<a href="https://github.com/gitstq/MemoryForge-CLI"><img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-informational.svg" alt="Cross Platform"></a>

---

## 🎉 项目介绍

**MemoryForge-CLI** 是一款轻量级终端AI记忆锻造引擎，专为AI应用提供持久化记忆管理能力。

### 🔥 解决的核心痛点

- **AI对话记忆丢失**：对话结束后上下文完全消失，无法跨会话积累知识
- **记忆管理混乱**：缺乏结构化的记忆存储、检索和生命周期管理工具
- **现有方案笨重**：市面上的AI记忆方案依赖复杂框架、需要网络服务或大量外部依赖

### ✨ 自研差异化亮点

- **🫧 零外部依赖**：纯Python标准库 + SQLite3实现，无需安装任何第三方包
- **🔍 语义搜索引擎**：基于TF-IDF的智能相似度搜索，支持关键词匹配+语义相关性排序
- **⏳ 记忆生命周期管理**：支持TTL过期、重要性衰减、自动清理过期记忆
- **🎨 TUI可视化面板**：精美的终端仪表盘，直观展示记忆统计和详情
- **📦 多格式导入导出**：支持JSON/Markdown/CSV三种格式的数据导入导出
- **🏷️ 分类与标签系统**：灵活的分类和标签管理，支持多维度的记忆组织

### 💡 灵感来源

灵感来源于GitHub Trending热门项目 [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) 的AI记忆引擎概念，但采用完全不同的技术路线——从TypeScript/SaaS架构转向纯Python本地嵌入式引擎，更加轻量、隐私友好。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🧠 **记忆存储** | SQLite持久化存储，支持Key-Value结构化记忆管理 |
| 🔍 **语义搜索** | TF-IDF相似度评分 + 精确匹配增强 + 重要性/时效性加权 |
| ⏳ **生命周期** | TTL过期机制 + 时间衰减算法 + 自动清理 |
| 📊 **统计分析** | 记忆总量、分类分布、标签热度、访问频率等多维统计 |
| 🎨 **TUI面板** | 彩色终端仪表盘，直观展示记忆库状态 |
| 📦 **导入导出** | JSON / Markdown / CSV 三种格式自由转换 |
| 🏷️ **分类标签** | 多维度组织记忆，支持按分类和标签筛选 |
| 🚀 **零依赖** | 纯Python标准库，`pip install` 后即可使用 |
| 🖥️ **跨平台** | 支持 Windows / macOS / Linux 全平台运行 |

---

## 🚀 快速开始

### 📋 环境要求

- **Python 3.8+** （无需任何第三方依赖）

### 📥 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/MemoryForge-CLI.git
cd MemoryForge-CLI

# 无需安装依赖，直接使用
python memoryforge.py --help
```

### 🎮 基本使用

```bash
# 存储一条记忆
python memoryforge.py store --key "user_preference" --content "用户偏好深色主题" --category "preference" --tags "ui theme dark" --importance 0.8

# 获取记忆详情
python memoryforge.py get --key "user_preference"

# 语义搜索记忆
python memoryforge.py search "深色主题偏好"

# 列出所有记忆
python memoryforge.py list --limit 20

# 查看统计信息
python memoryforge.py stats

# 删除记忆
python memoryforge.py delete --key "user_preference"
```

### 📖 详细使用指南

#### 记忆存储（Store）

```bash
# 基础存储
python memoryforge.py store -k "meeting_notes" -c "周三会议讨论了Q3产品路线图" -g "work"

# 带标签和重要性的存储
python memoryforge.py store -k "api_key" -c "OpenAI API Key: sk-xxx" -g "credential" -t "api key secret" -i 1.0

# 带TTL的临时记忆（1小时后过期）
python memoryforge.py store -k "temp_session" -c "临时会话数据" --ttl 3600
```

#### 语义搜索（Search）

```bash
# 关键词搜索
python memoryforge.py search "产品路线图"

# 带分类过滤
python memoryforge.py search "API" --category "credential"

# 带标签过滤
python memoryforge.py search "会议" --tags "work meeting"

# JSON格式输出（便于程序处理）
python memoryforge.py search "preference" --json
```

#### 记忆管理（List/Update/Delete）

```bash
# 列出记忆（按重要性排序）
python memoryforge.py list --sort importance --limit 10

# 列出特定分类
python memoryforge.py list --category "work"

# 更新记忆
python memoryforge.py update --key "meeting_notes" --content "周三会议讨论了Q3产品路线图和预算分配" --importance 0.9

# 删除记忆
python memoryforge.py delete --key "old_memory"
```

#### 导入导出

```bash
# 导出为JSON
python memoryforge.py export --format json -o backup.json

# 导出为Markdown
python memoryforge.py export --format markdown -o memories.md

# 导出为CSV
python memoryforge.py export --format csv -o memories.csv

# 从JSON导入
python memoryforge.py import --file backup.json

# 导入并覆盖已有记忆
python memoryforge.py import --file backup.json --overwrite
```

#### 维护与清理

```bash
# 查看仪表盘
python memoryforge.py dashboard

# 清理过期记忆 + 衰减旧记忆重要性
python memoryforge.py cleanup --decay-factor 0.95 --decay-days 30

# 查看分类列表
python memoryforge.py categories
```

---

## 💡 设计思路与迭代规划

### 🏗️ 技术选型原因

| 选择 | 原因 |
|------|------|
| **Python标准库** | 零依赖，最大化兼容性，降低用户使用门槛 |
| **SQLite3** | 嵌入式数据库，无需服务端，数据完全本地化，支持事务和索引 |
| **TF-IDF搜索** | 轻量级语义搜索，无需NLP模型，响应速度快 |
| **TUI界面** | 终端原生体验，开发者友好，无需GUI依赖 |

### 🗺️ 后续迭代计划

- [ ] **v1.1**: 支持向量嵌入搜索（集成sentence-transformers）
- [ ] **v1.2**: 添加REST API服务模式，支持HTTP接口访问
- [ ] **v1.3**: 支持MCP Server协议，集成AI Agent工具链
- [ ] **v2.0**: 支持多用户隔离和权限管理

---

## 📦 打包与部署指南

### 作为Python包安装

```bash
cd MemoryForge-CLI
pip install .

# 安装后可直接使用 memoryforge 命令
memoryforge --help
```

### 作为模块导入

```python
from src.memory_store import MemoryStore
from src.semantic_search import SemanticSearchEngine

# 初始化存储
store = MemoryStore(db_path="~/.memoryforge/my_app.db")

# 存储记忆
store.store(
    key="user_context",
    content="用户正在开发一个AI聊天应用",
    category="context",
    tags=["ai", "chat", "development"],
    importance=0.8
)

# 搜索记忆
engine = SemanticSearchEngine()
memories = store.search("AI开发")
results = engine.search("聊天应用", memories)
for r in results:
    print(f"[{r['_score']:.2f}] {r['key']}: {r['content'][:50]}")
```

### 兼容环境

| 平台 | Python 3.8 | Python 3.9 | Python 3.10 | Python 3.11 | Python 3.12 |
|------|:---:|:---:|:---:|:---:|:---:|
| Windows | ✅ | ✅ | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linux | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🤝 贡献指南

欢迎社区贡献！请遵循以下规范：

### 📝 提交规范

采用 Angular 提交规范：

```
feat: 新增记忆批量操作功能
fix: 修复TTL过期判断的浮点精度问题
docs: 更新README使用指南
refactor: 重构语义搜索引擎的评分算法
test: 新增记忆生命周期管理测试用例
```

### 🐛 Issue反馈

提交Issue时请包含：
1. 操作系统及Python版本
2. 复现步骤
3. 期望行为与实际行为
4. 错误日志（如有）

### 🔀 PR流程

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

```
MIT License

Copyright (c) 2026 LobsterBot

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

<div align="center">

**Made with 🧠 by [LobsterBot](https://github.com/gitstq)**

⭐ 如果这个项目对你有帮助，请给一个Star！

</div>

---

## 🎉 項目介紹

**MemoryForge-CLI** 是一款輕量級終端AI記憶鍛造引擎，專為AI應用提供持久化記憶管理能力。

### 🔥 解決的核心痛點

- **AI對話記憶丟失**：對話結束後上下文完全消失，無法跨會話積累知識
- **記憶管理混亂**：缺乏結構化的記憶存儲、檢索和生命週期管理工具
- **現有方案笨重**：市面上的AI記憶方案依賴複雜框架、需要網路服務或大量外部依賴

### ✨ 自研差異化亮點

- **🫧 零外部依賴**：純Python標準庫 + SQLite3實現，無需安裝任何第三方包
- **🔍 語義搜索引擎**：基於TF-IDF的智能相似度搜索，支持關鍵詞匹配+語義相關性排序
- **⏳ 記憶生命週期管理**：支持TTL過期、重要性衰減、自動清理過期記憶
- **🎨 TUI可視化面板**：精美的終端儀表盤，直觀展示記憶統計和詳情
- **📦 多格式導入導出**：支持JSON/Markdown/CSV三種格式的數據導入導出
- **🏷️ 分類與標籤系統**：靈活的分類和標籤管理，支持多維度的記憶組織

### 💡 靈感來源

靈感來源於GitHub Trending熱門項目 [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) 的AI記憶引擎概念，但採用完全不同的技術路線——從TypeScript/SaaS架構轉向純Python本地嵌入式引擎，更加輕量、隱私友好。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🧠 **記憶存儲** | SQLite持久化存儲，支持Key-Value結構化記憶管理 |
| 🔍 **語義搜索** | TF-IDF相似度評分 + 精確匹配增強 + 重要性/時效性加權 |
| ⏳ **生命週期** | TTL過期機制 + 時間衰減算法 + 自動清理 |
| 📊 **統計分析** | 記憶總量、分類分佈、標籤熱度、訪問頻率等多維統計 |
| 🎨 **TUI面板** | 彩色終端儀表盤，直觀展示記憶庫狀態 |
| 📦 **導入導出** | JSON / Markdown / CSV 三種格式自由轉換 |
| 🏷️ **分類標籤** | 多維度組織記憶，支持按分類和標籤篩選 |
| 🚀 **零依賴** | 純Python標準庫，`pip install` 後即可使用 |
| 🖥️ **跨平台** | 支持 Windows / macOS / Linux 全平台運行 |

---

## 🚀 快速開始

### 📋 環境要求

- **Python 3.8+** （無需任何第三方依賴）

### 📥 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/MemoryForge-CLI.git
cd MemoryForge-CLI

# 無需安裝依賴，直接使用
python memoryforge.py --help
```

### 🎮 基本使用

```bash
# 存儲一條記憶
python memoryforge.py store --key "user_preference" --content "用戶偏好深色主題" --category "preference" --tags "ui theme dark" --importance 0.8

# 獲取記憶詳情
python memoryforge.py get --key "user_preference"

# 語義搜索記憶
python memoryforge.py search "深色主題偏好"

# 列出所有記憶
python memoryforge.py list --limit 20

# 查看統計信息
python memoryforge.py stats

# 刪除記憶
python memoryforge.py delete --key "user_preference"
```

### 📖 詳細使用指南

#### 記憶存儲（Store）

```bash
# 基礎存儲
python memoryforge.py store -k "meeting_notes" -c "週三會議討論了Q3產品路線圖" -g "work"

# 帶標籤和重要性的存儲
python memoryforge.py store -k "api_key" -c "OpenAI API Key: sk-xxx" -g "credential" -t "api key secret" -i 1.0

# 帶TTL的臨時記憶（1小時後過期）
python memoryforge.py store -k "temp_session" -c "臨時會話數據" --ttl 3600
```

#### 語義搜索（Search）

```bash
# 關鍵詞搜索
python memoryforge.py search "產品路線圖"

# 帶分類過濾
python memoryforge.py search "API" --category "credential"

# 帶標籤過濾
python memoryforge.py search "會議" --tags "work meeting"

# JSON格式輸出
python memoryforge.py search "preference" --json
```

#### 記憶管理（List/Update/Delete）

```bash
# 列出記憶（按重要性排序）
python memoryforge.py list --sort importance --limit 10

# 列出特定分類
python memoryforge.py list --category "work"

# 更新記憶
python memoryforge.py update --key "meeting_notes" --content "週三會議討論了Q3產品路線圖和預算分配" --importance 0.9

# 刪除記憶
python memoryforge.py delete --key "old_memory"
```

#### 導入導出

```bash
# 導出為JSON
python memoryforge.py export --format json -o backup.json

# 導出為Markdown
python memoryforge.py export --format markdown -o memories.md

# 導出為CSV
python memoryforge.py export --format csv -o memories.csv

# 從JSON導入
python memoryforge.py import --file backup.json

# 導入並覆蓋已有記憶
python memoryforge.py import --file backup.json --overwrite
```

#### 維護與清理

```bash
# 查看儀表盤
python memoryforge.py dashboard

# 清理過期記憶 + 衰減舊記憶重要性
python memoryforge.py cleanup --decay-factor 0.95 --decay-days 30

# 查看分類列表
python memoryforge.py categories
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 技術選型原因

| 選擇 | 原因 |
|------|------|
| **Python標準庫** | 零依賴，最大化兼容性，降低用戶使用門檻 |
| **SQLite3** | 嵌入式數據庫，無需服務端，數據完全本地化，支持事務和索引 |
| **TF-IDF搜索** | 輕量級語義搜索，無需NLP模型，響應速度快 |
| **TUI界面** | 終端原生體驗，開發者友好，無需GUI依賴 |

### 🗺️ 後續迭代計劃

- [ ] **v1.1**: 支持向量嵌入搜索（集成sentence-transformers）
- [ ] **v1.2**: 添加REST API服務模式，支持HTTP接口訪問
- [ ] **v1.3**: 支持MCP Server協議，集成AI Agent工具鏈
- [ ] **v2.0**: 支持多用戶隔離和權限管理

---

## 📦 打包與部署指南

### 作為Python包安裝

```bash
cd MemoryForge-CLI
pip install .

# 安裝後可直接使用 memoryforge 命令
memoryforge --help
```

### 作為模組導入

```python
from src.memory_store import MemoryStore
from src.semantic_search import SemanticSearchEngine

# 初始化存儲
store = MemoryStore(db_path="~/.memoryforge/my_app.db")

# 存儲記憶
store.store(
    key="user_context",
    content="用戶正在開發一個AI聊天應用",
    category="context",
    tags=["ai", "chat", "development"],
    importance=0.8
)

# 搜索記憶
engine = SemanticSearchEngine()
memories = store.search("AI開發")
results = engine.search("聊天應用", memories)
for r in results:
    print(f"[{r['_score']:.2f}] {r['key']}: {r['content'][:50]}")
```

### 兼容環境

| 平台 | Python 3.8 | Python 3.9 | Python 3.10 | Python 3.11 | Python 3.12 |
|------|:---:|:---:|:---:|:---:|:---:|
| Windows | ✅ | ✅ | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linux | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🤝 貢獻指南

歡迎社區貢獻！請遵循以下規範：

### 📝 提交規範

採用 Angular 提交規範：

```
feat: 新增記憶批量操作功能
fix: 修復TTL過期判斷的浮點精度問題
docs: 更新README使用指南
refactor: 重構語義搜索引擎的評分算法
test: 新增記憶生命週期管理測試用例
```

### 🐛 Issue反饋

提交Issue時請包含：
1. 操作系統及Python版本
2. 重現步驟
3. 期望行為與實際行為
4. 錯誤日誌（如有）

### 🔀 PR流程

1. Fork 本倉庫
2. 創建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 創建 Pull Request

---

## 📄 開源協議

本項目基於 [MIT License](LICENSE) 開源。

---

<div align="center">

**Made with 🧠 by [LobsterBot](https://github.com/gitstq)**

⭐ 如果這個項目對你有幫助，請給一個Star！

</div>

---

## 🎉 Introduction

**MemoryForge-CLI** is a lightweight terminal AI memory forging engine that provides persistent memory management capabilities for AI applications.

### 🔥 Core Pain Points Solved

- **Lost AI conversation context**: After a conversation ends, the context disappears completely — no cross-session knowledge accumulation
- **Chaotic memory management**: Lack of structured tools for memory storage, retrieval, and lifecycle management
- **Bulky existing solutions**: Current AI memory solutions rely on complex frameworks, network services, or heavy external dependencies

### ✨ Differentiated Highlights

- **🫧 Zero External Dependencies**: Built with pure Python standard library + SQLite3 — no third-party packages needed
- **🔍 Semantic Search Engine**: TF-IDF-based intelligent similarity search with keyword matching + semantic relevance ranking
- **⏳ Memory Lifecycle Management**: TTL expiration, importance decay, and automatic cleanup of expired memories
- **🎨 TUI Visual Dashboard**: Beautiful terminal dashboard for intuitive memory statistics and details
- **📦 Multi-format Import/Export**: Support for JSON / Markdown / CSV data import and export
- **🏷️ Category & Tag System**: Flexible categorization and tagging for multi-dimensional memory organization

### 💡 Inspiration

Inspired by the trending GitHub project [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory), but with a completely different technical approach — shifting from TypeScript/SaaS architecture to a pure Python local embedded engine that is lighter and more privacy-friendly.

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🧠 **Memory Storage** | SQLite persistent storage with Key-Value structured memory management |
| 🔍 **Semantic Search** | TF-IDF similarity scoring + exact match boosting + importance/recency weighting |
| ⏳ **Lifecycle** | TTL expiration + time-based decay algorithm + automatic cleanup |
| 📊 **Analytics** | Memory count, category distribution, tag popularity, access frequency |
| 🎨 **TUI Dashboard** | Colorful terminal dashboard for intuitive memory store visualization |
| 📦 **Import/Export** | JSON / Markdown / CSV format support for data portability |
| 🏷️ **Categories & Tags** | Multi-dimensional memory organization with filtering support |
| 🚀 **Zero Dependencies** | Pure Python standard library — works immediately after clone |
| 🖥️ **Cross-Platform** | Full support for Windows / macOS / Linux |

---

## 🚀 Quick Start

### 📋 Requirements

- **Python 3.8+** (no third-party dependencies required)

### 📥 Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/MemoryForge-CLI.git
cd MemoryForge-CLI

# No dependencies to install — just run it
python memoryforge.py --help
```

### 🎮 Basic Usage

```bash
# Store a memory
python memoryforge.py store --key "user_preference" --content "User prefers dark theme" --category "preference" --tags "ui theme dark" --importance 0.8

# Retrieve memory details
python memoryforge.py get --key "user_preference"

# Semantic search
python memoryforge.py search "dark theme preference"

# List all memories
python memoryforge.py list --limit 20

# View statistics
python memoryforge.py stats

# Delete a memory
python memoryforge.py delete --key "user_preference"
```

### 📖 Detailed Usage Guide

#### Memory Storage (Store)

```bash
# Basic storage
python memoryforge.py store -k "meeting_notes" -c "Wednesday meeting discussed Q3 product roadmap" -g "work"

# With tags and importance
python memoryforge.py store -k "api_key" -c "OpenAI API Key: sk-xxx" -g "credential" -t "api key secret" -i 1.0

# Temporary memory with TTL (expires in 1 hour)
python memoryforge.py store -k "temp_session" -c "Temporary session data" --ttl 3600
```

#### Semantic Search

```bash
# Keyword search
python memoryforge.py search "product roadmap"

# Filter by category
python memoryforge.py search "API" --category "credential"

# Filter by tags
python memoryforge.py search "meeting" --tags "work meeting"

# JSON output (for programmatic processing)
python memoryforge.py search "preference" --json
```

#### Memory Management (List/Update/Delete)

```bash
# List memories sorted by importance
python memoryforge.py list --sort importance --limit 10

# List specific category
python memoryforge.py list --category "work"

# Update a memory
python memoryforge.py update --key "meeting_notes" --content "Wednesday meeting discussed Q3 roadmap and budget allocation" --importance 0.9

# Delete a memory
python memoryforge.py delete --key "old_memory"
```

#### Import & Export

```bash
# Export as JSON
python memoryforge.py export --format json -o backup.json

# Export as Markdown
python memoryforge.py export --format markdown -o memories.md

# Export as CSV
python memoryforge.py export --format csv -o memories.csv

# Import from JSON
python memoryforge.py import --file backup.json

# Import and overwrite existing memories
python memoryforge.py import --file backup.json --overwrite
```

#### Maintenance & Cleanup

```bash
# View dashboard
python memoryforge.py dashboard

# Cleanup expired memories + decay old memory importance
python memoryforge.py cleanup --decay-factor 0.95 --decay-days 30

# View categories
python memoryforge.py categories
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Technical Choices

| Choice | Rationale |
|--------|-----------|
| **Python Standard Library** | Zero dependencies, maximum compatibility, lowest barrier to entry |
| **SQLite3** | Embedded database, no server needed, fully local data, transaction & index support |
| **TF-IDF Search** | Lightweight semantic search, no NLP models required, fast response |
| **TUI Interface** | Native terminal experience, developer-friendly, no GUI dependencies |

### 🗺️ Roadmap

- [ ] **v1.1**: Vector embedding search (sentence-transformers integration)
- [ ] **v1.2**: REST API server mode with HTTP interface
- [ ] **v1.3**: MCP Server protocol support for AI Agent toolchain integration
- [ ] **v2.0**: Multi-user isolation and permission management

---

## 📦 Packaging & Deployment

### Install as Python Package

```bash
cd MemoryForge-CLI
pip install .

# Use the memoryforge command directly after installation
memoryforge --help
```

### Use as a Module

```python
from src.memory_store import MemoryStore
from src.semantic_search import SemanticSearchEngine

# Initialize storage
store = MemoryStore(db_path="~/.memoryforge/my_app.db")

# Store a memory
store.store(
    key="user_context",
    content="User is building an AI chat application",
    category="context",
    tags=["ai", "chat", "development"],
    importance=0.8
)

# Search memories
engine = SemanticSearchEngine()
memories = store.search("AI development")
results = engine.search("chat application", memories)
for r in results:
    print(f"[{r['_score']:.2f}] {r['key']}: {r['content'][:50]}")
```

### Compatible Environments

| Platform | Python 3.8 | Python 3.9 | Python 3.10 | Python 3.11 | Python 3.12 |
|----------|:---:|:---:|:---:|:---:|:---:|
| Windows | ✅ | ✅ | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linux | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🤝 Contributing

Community contributions are welcome! Please follow these guidelines:

### 📝 Commit Convention

Using Angular commit convention:

```
feat: add batch memory operations
fix: resolve TTL expiration floating-point precision issue
docs: update README usage guide
refactor: restructure semantic search scoring algorithm
test: add memory lifecycle management test cases
```

### 🐛 Issue Reports

When submitting an issue, please include:
1. OS and Python version
2. Steps to reproduce
3. Expected vs. actual behavior
4. Error logs (if any)

### 🔀 PR Process

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Create a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**Made with 🧠 by [LobsterBot](https://github.com/gitstq)**

⭐ If you find this project helpful, please give it a Star!

</div>
