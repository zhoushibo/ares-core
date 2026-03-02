# ARES Core - ARES 核心角色系统

**ARES 项目核心角色系统：Context Keeper（上下文管理员）+ Scribe（记录员）**

---

## 📋 简介

**ARES 角色系统**的 IO 专员层，负责记忆管理和记录工作：

- **Context Keeper** - 上下文管理员（只读，不创作、不修改、不扩展）
- **Scribe** - 记录员（记录重要对话、决策过程、问题解决方案）

---

## 🚀 快速开始

### 安装依赖

```bash
# 无需额外依赖（标准库即可运行）
```

### 使用示例

```python
from context_keeper import ContextKeeper
from scribe import Scribe

# 创建上下文管理员
keeper = ContextKeeper()

# 索引上下文
keeper.index_context({
    "key": "project_arees_v2",
    "type": "project",
    "content": "ARES v2.0 自迭代优化系统",
    "source": "MEMORY.md",
})

# 搜索上下文
results = keeper.search_context("ARES 优化", max_results=5)
for item in results:
    print(f"[{item['key']}] {item['content']}")


# 创建记录员
scribe = Scribe()

# 记录决策
scribe.log_decision({
    "date": "2026-03-02",
    "context": "完善通知机制",
    "options": ["立即实施", "暂停评估"],
    "chosen": "立即实施",
    "rationale": "系统需要快速响应",
    "risk": "低",
})

# 记录错误
scribe.record_error(
    error_type="FileEncodingError",
    error_message="UnicodeEncodeError: 'gbk' codec can't encode",
    solution="移除 emoji，使用 ASCII",
    context={"file": "auto_writer.py"},
)
```

---

## 🎭 角色职责

### Context Keeper（上下文管理员）

**严格限制：**
- ✅ 只读（不创作、不修改、不扩展）
- ✅ 提取、存储、召回上下文
- ❌ 禁止使用 edit 工具

**核心方法：**

| 方法 | 说明 |
|------|------|
| `index_context(info)` | 索引上下文 |
| `search_context(query, max_results, context_type)` | 搜索上下文 |
| `extract_context(file_path)` | 提取文件上下文 |
| `get_memory(date, max_lines)` | 获取记忆内容 |
| `get_project_context(project_name)` | 获取项目上下文 |
| `get_decision_context(keyword)` | 获取决策上下文 |
| `get_error_context(error_type)` | 获取错误上下文 |

**上下文类型：**
- `project` - 项目相关
- `decision` - 决策相关
- `error` - 错误相关
- `general` - 通用

---

### Scribe（记录员）

**核心职责：**
- 记录重要对话
- 记录决策过程
- 记录问题解决方案

**核心方法：**

| 方法 | 说明 |
|------|------|
| `log_meeting(meeting)` | 记录会议 |
| `log_decision(decision)` | 记录决策 |
| `log_conversation(conversation)` | 记录对话 |
| `record_error(error_type, error_message, solution, context)` | 记录错误 |
| `record_lesson(lesson, scenario, solution, impact)` | 记录经验 |

**日志文件：**
- `logs/meetings.json` - 会议记录
- `logs/decisions.json` - 决策记录
- `logs/conversations.json` - 对话记录
- `ERROR_PATTERNS.md` - 错误模式（追加到文件）
- `LESSONS_LEARNED.md` - 经验总结（追加到文件）

---

## 🏗️ 架构设计

### 角色分层架构（11 角色）

```
┌──────────────────────────────────────────┐
│      决策协调层（3 个）                  │
│  1. 主 Agent    2. Gatekeeper  3. Planner│
├──────────────────────────────────────────┤
│      IO 专员层（2 个）⭐ 核心           │
│  4. Context Keeper     5. Scribe       │
├──────────────────────────────────────────┤
│      质量保障层（1 个）                  │
│  6. Checker                              │
├──────────────────────────────────────────┤
│      执行层（4 个）                       │
│  7-9. Worker 1/2/3    10. 专家会议系统  │
├──────────────────────────────────────────┤
│      监控层（1 个）                       │
│  11. Worker 性能追踪器                   │
└──────────────────────────────────────────┘
```

### Context Keeper 工作流

```
用户请求
   ↓
主 Agent
   ↓
Context Keeper（只读）
   ↓
Redis Memory Manager / Markdown
   ↓
返回上下文
```

### Scribe 工作流

```
重要事件（决策/错误/对话）
   ↓
主 Agent
   ↓
Scribe（记录）
   ↓
Redis Memory Manager（写入）
   ↓
Markdown（归档）
```

---

## 📊 使用场景

### Context Keeper 使用场景

1. **项目启动前检索**
   ```python
   keeper = get_global_keeper()
   context = keeper.get_project_context("V2 学习系统")
   ```

2. **错误上下文查询**
   ```python
   errors = keeper.get_error_context("FileEncodingError")
   ```

3. **决策上下文查询**
   ```python
   decisions = keeper.get_decision_context("Redis 架构")
   ```

### Scribe 使用场景

1. **记录专家会议**
   ```python
   scribe = get_global_scribe()
   scribe.log_meeting({
       "date": "2026-03-02",
       "type": "architecture",
       "participants": ["Technical Expert", "Security Expert"],
       "agenda": ["技术方案分析", "安全防护"],
       "decisions": ["选择方案 B"],
       "outcome": "架构设计完成",
   })
   ```

2. **记录错误及解决方案**
   ```python
   scribe.record_error(
       error_type="EditToolError",
       error_message="edit failed: Missing required parameter",
       solution="Use read+write instead of edit",
       context={"file": "AGENTS.md"},
   )
   ```

3. **记录经验教训**
   ```python
   scribe.record_lesson(
       lesson="永远不要使用 edit 工具",
       scenario="文件编辑场景",
       solution="使用 read+write 替代 edit",
       impact="避免重复错误",
   )
   ```

---

## 🔗 集成

### 与 Redis Memory Manager 集成

```python
from context_keeper import ContextKeeper
from redis_memory_manager import RedisMemoryManager

class ContextKeeperWithRedis(ContextKeeper):
    """集成 Redis 的上下文管理员"""
    
    def __init__(self):
        super().__init__()
        self.redis_manager = RedisMemoryManager()
    
    def search_memory(self, query, limit=5):
        """搜索记忆（从 Redis）"""
        return self.redis_manager.search_memory(query, limit=limit)
```

### 与 Hybrid Memory Manager 集成

```python
from scribe import Scribe
from hybrid_memory_manager import HybridMemoryManager

class ScribeWithHybrid(Scribe):
    """集成混合记忆的记录员"""
    
    def __init__(self):
        super().__init__()
        self.memory_manager = HybridMemoryManager()
    
    def log_decision(self, decision):
        """记录决策（写入混合记忆）"""
        decision["timestamp"] = datetime.now().isoformat()
        
        # 写入混合记忆
        self.memory_manager.add_memory(
            employee_name="scribe",
            memory_type="decision",
            content=f"{decision['context']} → {decision['chosen']}",
            important=True,
        )
        
        # 写入日志文件
        super().log_decision(decision)
```

---

## 📄 相关文档

- **角色系统完整说明：** `ROLES.md`

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License

---

**项目主页：** https://github.com/zhoushibo/ares-core
