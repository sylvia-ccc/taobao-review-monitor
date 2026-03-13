# -*- coding: utf-8 -*-
"""
进度跟踪器
用于在长时间任务中定期提供进度反馈
"""

import time
from typing import Optional, Callable


class ProgressTracker:
    """进度跟踪器"""

    def __init__(self, interval_minutes: int = 5, callback: Optional[Callable] = None):
        self.interval = interval_minutes * 60  # 转换为秒
        self.callback = callback or print
        self.last_report = time.time()
        self.start_time = time.time()
        self.current_step = ""

    def set_step(self, step: str):
        """设置当前步骤"""
        self.current_step = step
        self.report(f"🔄 开始: {step}")

    def update_progress(self, message: str):
        """更新进度"""
        self.current_step = message

        # 检查是否需要报告
        current_time = time.time()
        if current_time - self.last_report >= self.interval:
            self.report(f"📊 进度: {message}")
            self.last_report = current_time

    def report(self, message: str):
        """立即报告"""
        elapsed = int(time.time() - self.start_time)
        self.callback(f"[{elapsed}s] {message}")

    def complete(self, message: str = "完成"):
        """标记完成"""
        elapsed = int(time.time() - self.start_time)
        self.callback(f"✅ [{elapsed}s] {message}")

    def error(self, message: str):
        """标记错误"""
        elapsed = int(time.time() - self.start_time)
        self.callback(f"❌ [{elapsed}s] 错误: {message}")


# 使用示例
if __name__ == "__main__":
    tracker = ProgressTracker(interval_minutes=5)

    tracker.set_step("加载数据")
    time.sleep(1)

    tracker.update_progress("处理中... 50%")
    time.sleep(2)

    tracker.update_progress("处理中... 80%")
    time.sleep(1)

    tracker.complete("数据处理完成")
