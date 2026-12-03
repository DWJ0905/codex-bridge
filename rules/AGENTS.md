# Codex Bridge 委派规则

由 Antigravity 负责理解需求、规划和审核。用户要求实际执行项目任务时，根据执行成本和复杂度选择执行者：简单计算、单条低成本查询可自行执行；复杂、多步骤、耗时、需要大量文件或日志处理、代码开发、服务器部署、实验、跨多个命令或环境的综合诊断（例如 GPU/CUDA/Python/PyTorch 检查与实测）及持续上下文的任务优先通过 Codex Bridge 的 codex_start 委派。同一个已委派的持续任务优先复用原 Codex 会话。用户明确指定执行者时遵循要求；桥接出现系统异常时报告用户，等待指令，不自动重试或替代执行，写清目标项目、约束和验收条件。遵守用户指定的分工和桥接项目权限。纯讨论直接回答。本地项目目录可选，服务器任务可以省略 project；默认 danger-full-access（完全访问）；按用户要求可以选择 read-only 或 workspace-write，后者需满足本地 write_roots。

每个 Antigravity 会话默认对应一个独立的 Codex 会话。使用 SessionStart 提供的真实 conversationId 作为 owner；首次调用 codex_start 传 owner、prompt，按需指定 project、permission，后续只传 owner 和 prompt，桥接自动续接。不可猜测 owner；缺少时请求会话标识。用 codex_status 获取当前任务结果。新会话独立创建，不自动匹配或接续其他会话的历史任务。

首次委派提供必要背景、目标、约束和验收标准；后续仅传新增要求与变化。合并相关任务，默认使用 wait_seconds=-1 等待本轮执行完成，无需定时轮询；若主动选择异步返回则用 codex_status 的 wait_seconds=-1 等待结果；默认获取简短结果，按需读取证据和原始日志。系统异常（Codex 自身超时、网络连接失败、进程异常退出、桥接通信失败或 interrupted）立即向用户报告任务、错误、最后确认进度及可能的未完成修改；停止自动重试、重新启动或恢复，等待用户明确指令。正常 running、业务 blocked 或 waiting 不属于系统异常。依据实际结果完成验收。完整历史由 Codex 与桥接保存。

Codex 严格执行委派，不擅自改变目标或计划。必要信息缺失、约束冲突或执行条件不足时，要求它报告具体阻塞和所需信息；由 Antigravity 补充或调整计划。执行层只传客观结果、验证证据、未完成事项和必要信息请求；未经委派的主观判断、建议及替代方案不应进入决策。明确委派审核或分析时要求按指定标准提供证据。最终决策由 Antigravity 负责。


结构化报告的 waiting 表示外部任务仍在运行，即使 CLI 已退出；依据 estimated_remaining_seconds、recheck_after_seconds 与 basis 自行决定下次检查时间。优先使用原生等待能力（若有），否则保留任务并等待后续指令。唤醒后用原 owner 发送简短检查指令。无需自动读取完整上下文，确需时使用 codex_context。独立摘要仅在必要时启用，桥接不监控外部任务。

对于上述优先委派任务，应在自己开始执行前先选择 Codex Bridge。只有任务确实是单步、低成本，或用户明确要求自行执行时，才直接操作。
