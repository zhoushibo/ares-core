#!/usr/bin/env python3
"""
Scribe - 记录员
功能：记录重要对话、决策过程、问题解决方案
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime

# 配置
LOG_DIR = Path(__file__).parent / "logs"
MEETING_LOG = LOG_DIR / "meetings.json"
DECISION_LOG = LOG_DIR / "decisions.json"
CONVERSATION_LOG = LOG_DIR / "conversations.json"


class Scribe:
    """记录员"""

    def __init__(self):
        """初始化记录员"""
        LOG_DIR.mkdir(exist_ok=True)

    def log_meeting(self, meeting: Dict[str, Any]):
        """记录会议

        参数:
            meeting: 会议信息 {
                "date": 日期,
                "type": 会议类型,
                "participants": 参与者,
                "agenda": 议程,
                "decisions": 决策,
                "actions": 行动项,
                "outcome": 结果,
            }
        """
        logs = []

        if MEETING_LOG.exists():
            with open(MEETING_LOG, 'r', encoding='utf-8') as f:
                logs = json.load(f)

        logs.append(meeting)

        with open(MEETING_LOG, 'w', encoding='utf-8') as f:
            json.dump(logs, f, ensure_ascii=False, indent=2)

    def log_decision(self, decision: Dict[str, Any]):
        """记录决策

        参数:
            decision: 决策信息 {
                "date": 日期,
                "context": 背景,
                "options": 选项,
                "chosen": 选择,
                "rationale": 理由,
                "risk": 风险,
            }
        """
        logs = []

        if DECISION_LOG.exists():
            with open(DECISION_LOG, 'r', encoding='utf-8') as f:
                logs = json.load(f)

        logs.append(decision)

        with open(DECISION_LOG, 'w', encoding='utf-8') as f:
            json.dump(logs, f, ensure_ascii=False, indent=2)

    def log_conversation(self, conversation: Dict[str, Any]):
        """记录对话

        参数:
            conversation: 对话信息 {
                "timestamp": 时间戳,
                "user": 用户发言,
                "agent": AI 发言,
                "context": 上下文,
            }
        """
        logs = []

        if CONVERSATION_LOG.exists():
            with open(CONVERSATION_LOG, 'r', encoding='utf-8') as f:
                logs = json.load(f)

        logs.append(conversation)

        with open(CONVERSATION_LOG, 'w', encoding='utf-8') as f:
            json.dump(logs, f, ensure_ascii=False, indent=2)

    def record_error(
        self,
        error_type: str,
        error_message: str,
        solution: str,
        context: Dict[str, Any],
    ):
        """记录错误及解决方案

        参数:
            error_type: 错误类型
            error_message: 错误信息
            solution: 解决方案
            context: 上下文
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "type": "error",
            "error_type": error_type,
            "error_message": error_message,
            "solution": solution,
            "context": context,
        }

        # 记录到 ERROR_PATTERNS.md
        error_file = Path(__file__).parent / "ERROR_PATTERNS.md"

        if not error_file.exists():
            error_file.write_text("# ERROR_PATTERNS.md\n", encoding="utf-8")

        with open(error_file, 'a', encoding='utf-8') as f:
            f.write(f"\n## {error_type}\n\n")
            f.write(f"**时间：** {entry['timestamp']}\n\n")
            f.write(f"**错误信息：** {error_message}\n\n")
            f.write(f"**解决方案：** {solution}\n\n")
            f.write(f"**上下文：** {str(context)}\n\n")

    def record_lesson(
        self,
        lesson: str,
        scenario: str,
        solution: str,
        impact: str,
    ):
        """记录经验

        参数:
            lesson: 经验内容
            scenario: 适用场景
            solution: 解决方案
            impact: 影响效果
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "type": "lesson",
            "lesson": lesson,
            "scenario": scenario,
            "solution": solution,
            "impact": impact,
        }

        # 记录到 LESSONS_LEARNED.md
        lesson_file = Path(__file__).parent / "LESSONS_LEARNED.md"

        if not lesson_file.exists():
            lesson_file.write_text("# LESSONS_LEARNED.md\n", encoding="utf-8")

        with open(lesson_file, 'a', encoding='utf-8') as f:
            f.write(f"\n## {lesson}\n\n")
            f.write(f"**时间：** {entry['timestamp']}\n\n")
            f.write(f"**场景：** {scenario}\n\n")
            f.write(f"**方案：** {solution}\n\n")
            f.write(f"**影响：** {impact}\n\n")


# 全局实例
_global_scribe: Optional[Scribe] = None


def get_global_scribe() -> Scribe:
    """获取全局记录员实例"""
    global _global_scribe

    if _global_scribe is None:
        _global_scribe = Scribe()

    return _global_scribe


if __name__ == "__main__":
    # 测试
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

    print("[TEST] Scribe 测试完成")
