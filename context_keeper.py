#!/usr/bin/env python3
"""
Context Keeper - 上下文管理员
功能：提取、存储、召回上下文（只读，不创作、不修改、不扩展）
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime

# 配置
MEMORY_DIR = Path(__file__).parent / "memory"
CONTEXT_INDEX = Path(__file__).parent / "context_index.json"


class ContextKeeper:
    """上下文管理员（只读）"""

    def __init__(self):
        """初始化上下文管理员"""
        self.index: Dict[str, Dict] = {}
        self._load_index()

    def _load_index(self):
        """加载上下文索引"""
        if not CONTEXT_INDEX.exists():
            return

        try:
            with open(CONTEXT_INDEX, 'r', encoding='utf-8') as f:
                self.index = json.load(f)
        except:
            self.index = {}

    def _save_index(self):
        """保存上下文索引"""
        with open(CONTEXT_INDEX, 'w', encoding='utf-8') as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)

    def search_context(
        self,
        query: str,
        max_results: int = 5,
        context_type: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """搜索上下文（只检索，不创作）

        参数:
            query: 搜索关键词
            max_results: 最大结果数
            context_type: 上下文类型（project/decision/error）

        返回:
            匹配的上下文列表
        """
        results = []

        # 搜索索引
        for key, value in self.index.items():
            # 过滤类型
            if context_type and value.get("type") != context_type:
                continue

            # 关键词匹配
            content = value.get("content", "")
            keywords = query.lower().split()

            match_count = sum(1 for kw in keywords if kw in content.lower())

            if match_count > 0:
                value["match_score"] = match_count
                results.append(value)

        # 按匹配度排序
        results.sort(key=lambda x: x["match_score"], reverse=True)

        # 限制结果数
        return results[:max_results]

    def extract_context(self, file_path: str) -> Optional[Dict[str, Any]]:
        """提取上下文（只读取，不修改）

        参数:
            file_path: 文件路径

        返回:
            上下文内容
        """
        path = Path(file_path)

        if not path.exists():
            return None

        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            return {
                "file_path": file_path,
                "content": content,
                "size": len(content),
                "last_modified": datetime.fromtimestamp(path.stat().st_mtime).isoformat(),
            }
        except Exception as e:
            return {
                "file_path": file_path,
                "error": str(e),
            }

    def get_memory(
        self,
        date: Optional[str] = None,
        max_lines: int = 100,
    ) -> Optional[str]:
        """获取记忆内容（只读取）

        参数:
            date: 日期（YYYY-MM-DD），None 则读最新的
            max_lines: 最大行数

        返回:
            记忆内容
        """
        if date:
            memory_file = MEMORY_DIR / f"{date}.md"
        else:
            # 读取最新的 daily note
            memory_files = sorted(
                MEMORY_DIR.glob("*.md"),
                key=lambda x: x.stat().st_mtime,
                reverse=True,
            )
            if not memory_files:
                return None
            memory_file = memory_files[0]

        return self.extract_context(str(memory_file))

    def get_project_context(self, project_name: str) -> List[Dict[str, Any]]:
        """获取项目上下文（只读取）

        参数:
            project_name: 项目名称

        返回:
            项目相关上下文
        """
        return self.search_context(
            query=project_name,
            context_type="project",
            max_results=10,
        )

    def get_decision_context(self, keyword: str) -> List[Dict[str, Any]]:
        """获取决策上下文（只读取）

        参数:
            keyword: 决策关键词

        返回:
            决策相关上下文
        """
        return self.search_context(
            query=keyword,
            context_type="decision",
            max_results=10,
        )

    def get_error_context(self, error_type: str) -> List[Dict[str, Any]]:
        """获取错误上下文（只读取）

        参数:
            error_type: 错误类型

        返回:
            错误相关上下文
        """
        return self.search_context(
            query=error_type,
            context_type="error",
            max_results=10,
        )

    def index_context(self, info: Dict[str, Any]):
        """索引上下文（只索引，不修改原有内容）

        参数:
            info: 上下文信息 {
                "key": 唯一键,
                "type": 类型,
                "content": 内容,
                "source": 来源,
                "timestamp": 时间戳,
            }
        """
        key = info["key"]
        self.index[key] = {
            "type": info.get("type", "general"),
            "content": info.get("content", ""),
            "source": info.get("source", ""),
            "timestamp": info.get("timestamp", datetime.now().isoformat()),
        }

        self._save_index()


# 全局实例
_global_keeper: Optional[ContextKeeper] = None


def get_global_keeper() -> ContextKeeper:
    """获取全局上下文管理员实例"""
    global _global_keeper

    if _global_keeper is None:
        _global_keeper = ContextKeeper()

    return _global_keeper


if __name__ == "__main__":
    # 测试
    keeper = ContextKeeper()

    # 索引测试数据
    keeper.index_context({
        "key": "project_arees_v2",
        "type": "project",
        "content": "ARES v2.0 自迭代优化系统",
        "source": "MEMORY.md",
    })

    keeper.index_context({
        "key": "decision_optimization",
        "type": "decision",
        "content": "选择方案A：规则引擎扩展",
        "source": "memory/2026-03-02_OPTIMIZER_V1.md",
    })

    # 搜索测试
    results = keeper.search_context("ARES 优化")
    for r in results:
        print(f"找到: {r['key']} - {r.get('source', '')}")
