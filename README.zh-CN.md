# Sinbo 工艺选型 Skill（中文说明）

> Agent Skill · 按数量、材料、公差选制造工艺
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：回答“这个零件该用什么工艺”
—— 在 CNC 加工、钣金、激光切割、冲压、冷镦、压铸、注塑、真空复模、快速模具、MIM、
粉末冶金、金属 3D 打印之间做比较。

技能里包含：**12 种工艺对比表**、**选型指南（含模具盈亏平衡算法）**、**Sinbo 服务地图**，
以及一个**零依赖选型脚本**：按数量 / 材料 / 公差筛选可用工艺并解释淘汰原因。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 12 种工艺 | CNC、钣金、激光切割、冲压、冷镦、压铸、注塑、真空复模、快速模具、MIM、粉末冶金、金属 3D 打印 |
| 数量区间 | 每种工艺的甜蜜区间；模具盈亏平衡 |
| 公差能力 | 每种工艺可达到的 ± 公差 |
| 模具 / 交期 | 无 / 低 / 中 / 高 及典型交期 |
| 材料 | 铝、钢、不锈钢、黄铜、铜、钛、锌、镁、塑料、Inconel、钴铬合金 |
| 盈亏平衡 | 模具费 ÷（无模具单价 − 有模具单价） |
| 典型场景 | 20 件支架、1000 件塑料壳、5000 件压铸、50 万件冲压、1 万件 MIM 等 |

## 目录结构

```
sinbo-process-selector-skill/
├── SKILL.md
├── references/
│   ├── process-comparison.md        # 全工艺对比表
│   ├── selection-guide.md           # 选型指南、盈亏平衡算法、案例
│   └── sinbo-services.md            # Sinbo 服务目录 + URL 映射
├── scripts/
│   └── sinbo_process_selector.py
├── tests/
│   └── test_sinbo_process_selector.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                          # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_process_selector.py select --qty 1000 --material al --tol 0.05
# ELIGIBLE: cnc（±0.02，无模具）、stamping（±0.05，高模具费）
# NOT ELIGIBLE: die-casting — 数量 1000 < 典型起订 3000；公差比 ±0.15 更严 ...

python3 scripts/sinbo_process_selector.py show --id die-casting
python3 scripts/sinbo_process_selector.py list
```

任何命令加 `--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "我需要 1000 件三维铝外壳，最严公差 ±0.05 mm，用哪种工艺？"

AI 会跑选型脚本、对比候选并解释取舍（示例见 `examples/sample-selection.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供 CNC 加工、钣金、压铸、注塑、MIM、金属 3D 打印、
真空复模等服务。本技能把收到询价时用的工艺选型逻辑打包成了 AI 可直接调用的格式。

> **注意：** 数量门槛、公差和交期是通用行业经验值，具体几何、复杂度和供应商能力会改变
> 结论。请与 Sinbo 确认。本技能是选型辅助工具，不是正式报价。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ·
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ·
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
