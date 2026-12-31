<div align="center">

# OpenAISOC

### 🔓 Open-source AI Security Operations Center
**用 AI 运营你的网络安全平台 · Let AI run your SOC**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-alpha-orange.svg)](#roadmap)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**OpenAISOC** 是一个开放、可自托管、模型无关（LLM-agnostic）的 AI SOC 平台：把 SIEM、EDR、防火墙、威胁情报、工单和聊天工具接进来，让 AI Agent 完成**告警分诊 → 调查取证 → 响应处置 → 复盘报告**的全流程，人只需要在关键节点审批。

> ⚡ **Early stage — 正在搭骨架。** 关注 Watch / Star，欢迎一起共建。见 [Roadmap](#roadmap)。

[架构](#架构) · [快速开始](#快速开始) · [核心能力](#核心能力) · [Roadmap](#roadmap) · [参与贡献](#参与贡献)

</div>

---

## 为什么是 OpenAISOC？

安全团队每天被成百上千条告警淹没：误报多、工具割裂、人手不足、值班疲劳（alert fatigue）。
已经有很多优秀的商业 AI SOC 和开源项目验证了这条路——但大多数要么闭源、要么绑定单一模型/云厂商、要么只能做单点 Demo。

**OpenAISOC 想做的是那个「开放底座」：**

- 🧩 **模型无关** —— OpenAI / Anthropic / Gemini / 本地 Ollama / vLLM / 国产大模型，任意切换，数据不出内网也能跑
- 🔌 **工具无关** —— 通过 Connector 接入你的 SIEM、EDR、NDR、WAF、TI、ITSM，而不是替换它们
- 🧠 **Agent 驱动** —— 不是「AI 生成一句话总结」，而是真正会调用工具、取证、做判断、执行处置（带人工审批）的 Agent
- 🛡️ **安全内置** —— 人在环审批、审计日志、只读默认、可回滚、Prompt 注入防护
- 🏠 **可自托管** —— `docker compose up` 一条命令起，数据留在你自己的基础设施里
- 📖 **完全开源** —— MIT，欢迎任何人接入自己的工具与 Playbook

## 核心能力

| 模块 | 说明 | 状态 |
|------|------|------|
| **Alert Triage** | 告警去噪、去重、关联、定级、误报判定 | 🚧 进行中 |
| **Investigation Agent** | 自动拉取上下文：资产、身份、进程、网络、历史告警、威胁情报 | 🚧 进行中 |
| **Response Agent** | 隔离主机、封禁 IP、禁用账号、下发 Playbook（默认需人工审批） | 📋 规划中 |
| **Playbooks** | YAML 定义的可复用运营剧本，可被 Agent 调用 | 📋 规划中 |
| **Knowledge Base** | 结合内部 Runbook、历史工单、ATT&CK 知识库做 RAG | 📋 规划中 |
| **Connectors** | SIEM / EDR / Firewall / TI / ITSM / Chat Connector 框架 | 🚧 进行中 |
| **Case Management** | 事件聚合、时间线、协作、结案报告 | 📋 规划中 |
| **Web Console** | 告警队列、Agent 思维链、审批、报表 | 📋 规划中 |
| **API & CLI** | REST API + `openaisoc` 命令行 | 🚧 进行中 |
| **Audit & Guardrails** | 全链路审计、权限、Prompt 注入防护、工具白名单 | 📋 规划中 |

## 架构

```
                       ┌──────────────────────────────────────────────┐
                       │              OpenAISOC Console               │
                       │    Alerts · Cases · Approvals · Audit · KB   │
                       └──────────────────────┬───────────────────────┘
                                              │ REST / WS
                       ┌──────────────────────▼───────────────────────┐
                       │                 API / CLI                    │
                       └──────────────────────┬───────────────────────┘
                                              │
        ┌─────────────────────────────────────▼─────────────────────────────────────┐
        │                              Agent Orchestrator                           │
        │                                                                           │
        │   ┌────────────┐   ┌─────────────────┐   ┌────────────────┐   ┌─────────┐ │
        │   │ Triage     │──▶│ Investigation   │──▶│ Response       │──▶│ Report  │ │
        │   │ Agent      │   │ Agent           │   │ Agent (HITL)   │   │ Agent   │ │
        │   └────────────┘   └─────────────────┘   └────────────────┘   └─────────┘ │
        │          │                 │                    │                │        │
        │          └─────────────────┴─────────┬──────────┴────────────────┘        │
        │                                      │                                      │
        │            Tool Runtime · Policy Engine · Approval · Audit                 │
        └──────────────────────────────────────┬─────────────────────────────────────┘
                                               │
  ┌──────────┬──────────┬──────────┬──────────┼──────────┬──────────┬──────────┐
  │  SIEM    │  EDR     │ Firewall │   TI     │  Cloud   │  ITSM    │  Chat    │
  │ Splunk   │ Wazuh    │  iptables│ VirusTotal│ AWS/GCP  │ Jira     │ Feishu   │
  │ Elastic  │ CrowdStrike│  WAF   │ MISP     │ K8s      │ ServiceNow│ Slack   │
  │ OpenSearch│ SentinelOne│ CEF   │ AbuseIPDB│ Entra    │ Linear   │ WeCom    │
  └──────────┴──────────┴──────────┴──────────┼──────────┴──────────┴──────────┘
                                               │
                       ┌──────────────────────▼───────────────────────┐
                       │        LLM Providers (pluggable)             │
                       │  OpenAI · Anthropic · Gemini · Ollama · vLLM  │
                       └──────────────────────────────────────────────┘
```

**设计原则**

1. **Agent 不直接碰生产环境** —— 所有动作走 Tool Runtime，受 Policy Engine 约束
2. **默认只读 / 人工审批（Human-in-the-loop）** —— 高危动作必须审批，可配置自动执行范围
3. **一切可审计** —— 每个 Prompt、工具调用、模型输出、审批都落审计日志
4. **可降级、可 Mock** —— 没有真实 SIEM 也能用内置 Mock Connector 跑通 Demo
5. **模型无关** —— 统一 LLM Provider 接口，支持本地模型

## 快速开始

> 当前为骨架阶段：不需要任何外部依赖即可跑通内置 Mock Demo。

```bash
git clone https://github.com/Supradim/OpenAISOC.git
cd OpenAISOC

# 1) 运行内置 Demo（纯标准库，无需安装依赖）
python -m openaisoc.cli demo --provider mock

# 2) 运行测试
python -m pytest -q
```

接入真实 LLM 与工具：

```bash
cp .env.example .env
# 填写 OPENAI_API_KEY / ANTHROPIC_API_KEY / 或配置本地 OLLAMA_BASE_URL

pip install -e ".[dev]"
openaisoc doctor        # 检查配置
openaisoc demo          # 跑通 Mock → LLM 流程
openaisoc serve         # 启动 API / Console
```

Docker 自托管：

```bash
docker compose up -d
```

## 项目结构

```
OpenAISOC/
├── openaisoc/
│   ├── core/            # 数据模型、Agent 基类、编排器、策略引擎
│   ├── agents/          # Triage / Investigation / Response / Report Agents
│   ├── connectors/      # SIEM / EDR / TI / ITSM 等连接器（含 Mock）
│   ├── llm/             # LLM Provider 抽象（Mock / OpenAI / Ollama ...）
│   ├── api/             # REST API 服务
│   └── cli.py           # 命令行入口
├── playbooks/           # YAML 运营剧本
├── docs/                # 架构、路线图、设计文档
├── examples/            # 示例与 Demo 数据
├── tests/               # 测试
├── docker-compose.yml
└── pyproject.toml
```

## Roadmap

- [x] v0.0.1 — 项目骨架、README、Mock Connector、Agent 编排最小闭环
- [ ] v0.1.0 — 真实 LLM Provider（OpenAI / Anthropic / Ollama）+ Triage Agent 可用
- [ ] v0.2.0 — Investigation Agent + 资产/身份/威胁情报 Connector
- [ ] v0.3.0 — Playbook 引擎 + Response Agent + 人工审批流
- [ ] v0.4.0 — Case Management + 审计日志 + Web Console
- [ ] v0.5.0 — 首批生产连接器：Wazuh / Elastic / Splunk / MISP / VirusTotal / Jira / 飞书
- [ ] v1.0.0 — 生产可用：RBAC、多租户、指标看板、RAG 知识库、SOC2 合规基线

详见 [docs/ROADMAP.md](docs/ROADMAP.md)。

## 参与贡献

我们非常欢迎以下方向的贡献：

- 🔌 新的 **Connector**（你的 SIEM / EDR / TI / ITSM）
- 🧠 新的 **Agent / Prompt / Playbook**
- 🧪 测试用例、模拟攻击数据集、评测基准
- 📝 文档、部署脚本、翻译

请先读 [CONTRIBUTING.md](CONTRIBUTING.md)，提 Issue 或直接 PR。也欢迎 **Star ⭐** 支持这个项目，让更多人看到它。

## 安全声明

OpenAISOC 默认以**只读模式**运行，所有高危处置动作需显式开启并经过人工审批。
请不要把未经审计的自动执行能力直接接入生产环境。发现安全问题请走 [SECURITY.md](SECURITY.md)，不要公开提 Issue。

## License

[MIT](LICENSE) © OpenAISOC Contributors
