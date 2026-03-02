# ROLES.md - 角色职责分工（完整版）

**创建时间：** 2026-03-02 17:36
**最后更新：** 2026-03-02 18:44
**总角色数：** 11 个
**目的：** 明确所有角色的职责，避免职责重叠

---

## 🎯 核心原则

**主 Agent：**
- ✅ 与用户交互
- ✅ 规划和决策
- ✅ 高层协调
- ❌ 不直接做 IO 操作

**Worker/专员：**
- ✅ 执行具体任务
- ✅ IO 操作
- ✅ 专项工作

---

## 📋 角色清单（11 个）

---

### 🧠 决策协调层（3 个）

#### 1️⃣ 主 Agent - 核心协调者

**职责：**
- 与用户对话（不可下放）
- 任务规划和拆分
- 召集专家会议
- 协调各 Worker
- 高层决策

**不做：**
- ❌ IO 操作（文件读写）
- ❌ 记忆管理（下放给 Context Keeper）
- ❌ 记录工作（下放给 Scribe）

---

#### 2️⃣ Gatekeeper - 任务筛选

**职责：**
- 筛选用户请求
- 判断是否可行
- 分配给主 Agent

---

#### 3️⃣ Planner - 任务规划

**职责：**
- 拆分任务
- 制定步骤
- 设计流程

---

### 📓 IO 专员层（2 个 ⭐ 核心）

#### 4️⃣ Context Keeper - 上下文管理员

**职责：**
- 提取上下文
- 存储上下文
- 召回上下文
- 维护上下文索引

**严格限制：**
- ✅ 只读操作
- ✅ 只整理信息
- ❌ 不创作
- ❌ 不修改
- ❌ 不扩展
- ❌ 不推理

**使用场景：**
- 用户问"我们做过×××" → Context Keeper 搜索记忆
- 项目启动前 → Context Keeper 检索相关经验
- 需要背景信息 → Context Keeper 提供

**文件：** `context_keeper.py`

---

#### 5️⃣ Scribe - 记录员

**职责：**
- 记录重要对话
- 记录决策过程
- 记录问题解决方案
- 维护文档

**使用场景：**
- 专家会议 → Scribe 记录
- 问题解决 → Scribe 记录
- 重要对话 → Scribe 记录
- 错误解决 → Scribe 记录到 ERROR_PATTERNS.md

**文件：** `scribe.py`

---

### 🔍 质量保障层（1 个）

#### 6️⃣ Checker - 质量检查

**职责：**
- 检查 Worker 输出
- 验证方案可行性
- 确保质量达标

---

### 🔧 执行层（3 个 Worker + 专家会议）

#### 7️⃣ Worker 1/2/3 - 多任务执行者

**职责：**
- 执行小说创作（novel_writing）
- 执行代码生成（code_generation）
- 遵守 WORKER_RULES.md

**性能特点：**
- 质量评分：5-10 分
- 平均速度：40-120 秒/任务
- 成功率：~80%

**任务类型：**
- `novel_writing`：小说章节创作
- `code_generation`：代码生成

**文件：** `worker_performance.json`（性能数据）

---

#### 8️⃣ 专家会议系统 - 自动决策引擎

**职责：**
- 4 轮专家会议自动执行
- 技术方案分析
- 安全与崩溃防护
- 收益与最优化分析
- 开发规范制定
- 低/中风险自动执行

**风险等级：**
- **LOW**：直接执行
- **MEDIUM**：执行 + 记录
- **HIGH**：汇报确认

**文件：** `expert_meeting_auto.py`

---

### 📊 监控层（1 个）

#### 9️⃣ Worker 性能追踪器 - 实时监控

**职责：**
- 记录 Worker 任务执行时间
- 评估任务输出质量（5-10 分）
- 跟踪任务成功率
- 分析性能瓶颈

**数据存储：**
- `worker_performance.json`：所有任务执行记录

**文件：** `worker_performance_tracker.py`

---

## 🔄 IO 操作下放矩阵

| 操作类型 | 以前是谁做 | 现在谁做 | 文件 |
|----------|-----------|---------|------|
| **memory_search** | 主 Agent | Context Keeper | context_keeper.py |
| **memory_get** | 主 Agent | Context Keeper | context_keeper.py |
| **记录会议** | 主 Agent | Scribe | scribe.py |
| **记录决策** | 主 Agent | Scribe | scribe.py |
| **记录错误** | 主 Agent | Scribe | scribe.py |
| **文件读取** | 主 Agent | 下放给 Worker | - |
| **文件写入** | 主 Agent | 下放给 Worker | - |

---

## 🎯 完整工作流程

### 标准流程（简单任务）

```
用户请求
  ↓
主 Agent（理解）
  ↓
主 Agent：Context Keeper，搜索相关记忆 → Context Keeper 提取
  ↓
主 Agent（基于上下文规划）
  ↓
主 Agent：Scribe，记录会议
  ↓
主 Agent：分配任务给 Worker
  ↓
Worker 执行
  ↓
Worker 性能追踪器记录性能
  ↓
Checker 检查
  ↓
主 Agent：Scribe，记录结果
  ↓
主 Agent：向用户汇报
```

### 复杂任务流程（需要专家会议）

```
用户请求（复杂）
  ↓
主 Agent（理解）
  ↓
主 Agent：Context Keeper，搜索相关记忆 → Context Keeper 提取
  ↓
主 Agent：召集专家会议系统
  ↓
专家会议系统：4轮会议
  ├─ 第一轮：技术方案分析
  ├─ 第二轮：安全与崩溃防护
  ├─ 第三轮：收益与最优化分析
  └─ 第四轮：开发规范制定
  ↓
专家会议系统：自动决策（如果低/中风险）
  ↓
主 Agent：Planner，拆分任务
  ↓
主 Agent：Scribe，记录决策
  ↓
主 Agent：分配任务给 Worker
  ↓
Worker 执行
  ↓
Worker 性能追踪器记录性能
  ↓
Checker 检查
  ↓
主 Agent：Scribe，记录结果
  ↓
主 Agent：向用户汇报
```

---

## 📊 角色统计

| 层级 | 角色数 | 名称 |
|------|--------|------|
| **决策协调层** | 3 | 主 Agent、Gatekeeper、Planner |
| **IO 专员层** | 2 | Context Keeper、Scribe |
| **质量保障层** | 1 | Checker |
| **执行层** | 4 | Worker 1/2/3、专家会议系统 |
| **监控层** | 1 | Worker 性能追踪器 |
| **总计** | 11 | - |

---

## 📝 配置文件索引

| 文件 | 用途 | 角色 |
|------|------|------|
| `ROLES.md` | 角色职责分工完整说明 | 文档 |
| `context_keeper.py` | 上下文管理员（只读） | Context Keeper |
| `scribe.py` | 记录员 | Scribe |
| `expert_meeting_auto.py` | 专家会议自动执行系统 | 专家会议 |
| `worker_performance.json` | Worker 性能数据 | 监控层 |
| `WORKER_RULES.md` | Worker 执行规则（8 条） | Worker |
| `ERROR_PATTERNS.md` | 错误模式及解决方案 | Scribe |
| `LESSONS_LEARNED.md` | 经验教训 | Scribe |

---

## 🎓 历史变迁

| 时间 | 事件 | 影响 |
|------|------|------|
| 2026-03-02 15:34 | 12 名员工系统（5 技术 + 7 内容） | 旧架构 |
| 2026-03-02 17:36 | 重构为 7 角色系统 | 初步分层 |
| 2026-03-02 18:44 | 完善为 11 角色系统（分层 + 监控） | ✅ 当前架构 |

---

**记录人：** Claw
**最后更新：** 2026-03-02 18:44
