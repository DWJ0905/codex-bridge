# Codex Bridge

[English](README.md) · [MIT License](LICENSE)

一个运行在本机的 MCP 桥接服务，让 Antigravity 将执行任务委派给 Codex CLI，并通过浏览器查看任务状态、会话历史、原始执行事件及 Codex Token 用量。MCP 核心面向未来的其他客户端接入设计。

## 工作方式

```mermaid
flowchart LR
    A[Antigravity] -->|任务指令| B[Codex Bridge]
    B -->|执行或续接| C[Codex CLI]
    C -->|执行结果| B
    B -->|精简反馈| A
    B --> D[本地监控控制台]
```

## 多 Agent 接入架构

```mermaid
flowchart LR
    A[Antigravity · 已验证] --> M[Codex Bridge]
    B[Claude Code · 待接入] -.-> M
    C[Cursor · 待接入] -.-> M
    D[自定义 Agent · 待接入] -.-> M
    M <--> E[Codex CLI]
    M --> F[本地监控控制台]
```

**当前支持范围：** Antigravity 是唯一已接入并验证的客户端。目前会话标识、名称同步、归档同步以及前端客户端名称均针对 Antigravity。Claude Code、Cursor 和自定义 Agent 属于潜在扩展方向，尚未正式支持或验证。

上层客户端负责规划和审核，Codex 负责实际执行。桥接负责会话绑定、任务转发、结果整理和日志记录。通过稳定的 `owner` 会话标识可续接同一个 Codex 会话，无需每次传输完整历史。

## 安装前置条件

安装桥接之前，请先完成以下准备：

| 所需环境 | 安装与验证 |
| --- | --- |
| Antigravity 桌面版 | 从 [Google Antigravity](https://antigravity.google/) 安装，并登录 Google 账号。确认正常对话可用。 |
| Python 3.11+ | 安装 Python 并确保终端可运行 `python --version`。无需额外安装第三方 Python 库。 |
| Node.js 与 npm | 通过 npm 安装 Codex CLI 时需要。使用 `node --version`、`npm --version` 检查。 |
| Codex CLI | 尚未安装时执行 `npm install -g @openai/codex`，随后运行 `codex --version`。 |
| Codex 登录 | 执行 `codex login` 完成 ChatGPT 登录（或配置所用的 API 认证方式），然后使用 `codex login status` 确认登录状态。需要可用的 Codex 账号及额度。 |
| Git（可选） | 用于克隆仓库。也可以直接下载、解压源码 ZIP。 |

桥接使用 Codex CLI 已保存的登录状态，无需再把 API 密钥填入桥接配置。Antigravity 与 Codex 需要分别能够访问各自的模型服务。

## 快速开始

克隆仓库（也可以直接下载并解压源码），在项目目录执行：

```sh
git clone https://github.com/DWJ0905/codex-bridge.git
cd codex-bridge
python setup.py
python bridge.py --config config.json --daemon
```

将生成的 `mcp_config.json` 中的 `codex_bridge` 条目合并到 Antigravity 的 MCP 配置中，保留原有条目。保留后台服务运行，重新启动 Antigravity 以加载配置，并在浏览器打开 <http://127.0.0.1:8765/> 查看控制台。

首次测试可以在 Antigravity 中发送“使用 Codex Bridge 让 Codex 仅回复 bridge-ok”，检查控制台是否出现任务和返回结果。若无法连接，请确认桥接后台正在运行、两个客户端均已登录，以及生成配置中的可执行文件与脚本路径正确。

安装脚本支持 `--project` 指定默认工作目录、`--codex` 指定 Codex 可执行文件路径，以及 `--port` 指定监控端口。生成的本地配置默认采用只读权限和按需加载工具。

## Antigravity 接入

可以通过全局 MCP 配置或本地插件接入。将生成的 MCP 配置加入客户端，并根据需要使用 `rules/AGENTS.md` 中的委派规则。`session_hook.py` 是 SessionStart 钩子示例，用于将 Antigravity 的真实会话 ID 注入当前对话，供模型作为 `owner` 参数传递。需要在 Antigravity 中配置此钩子，并重新加载配置。

普通任务可以由客户端自行完成，复杂或多步骤执行任务可委派给 Codex。只有实际发起任务才会建立 Codex 会话。

## MCP 工具

| 工具 | 功能 |
| --- | --- |
| `codex_start` | 创建或续接任务；默认等待完成，`wait_seconds=0` 可立即返回 |
| `codex_status` | 查询精简结果或原始执行事件 |
| `codex_context` | 读取最新会话摘要（可用时） |
| `codex_list` | 查询历史任务 |
| `codex_cancel` | 取消正在执行的任务 |

## 本地数据与权限

- 默认使用只读权限；可按需选择工作区写入或完全访问。工作区写入需要配置允许写入的目录。
- 任务日志保存在本机，其中可能包含敏感信息。不要公开日志、配置或认证密钥。
- 控制台及内部通信接口仅供本机使用，请勿暴露至网络。`owner` 是会话路由标识，不是认证凭据。本项目目前是单用户原型。
- 独立摘要调用默认关闭。启用后可能消耗额外 Codex 额度。

## 测试与限制

```sh
python -m unittest -v
```

当前已在 Windows 环境验证；macOS 和 Linux 尚未进行实际运行验证。控制台在本机 Antigravity 会话索引可用时同步会话名称和归档状态。

## 许可证

采用 [MIT License](LICENSE)。
