# Sinbo 金属 3D 打印 DFM Skill（中文说明）

> Agent Skill · 金属增材制造（DMLS / SLM / LPBF）可制造性设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在打印之前，把金属
激光粉末床熔融（DMLS/SLM/LPBF）件的可制造性问题先查出来——壁厚、45° 悬垂规则、支撑、
打印方向、排粉孔、翘曲、公差、螺纹与后处理。

技能里包含：**12 项快速筛查**、**18 条 DFM 规则**（AM-01 … AM-18）、**合金 / 后处理表**，
以及一个**零依赖 Python 计算器**：悬垂、最小壁厚、孔径、打印公差和排粉孔检查。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 几何 | 最小壁厚（0.4–0.5 mm，建议 1 mm）· 45° 悬垂规则 · 支撑可达性 · 打印方向 |
| 粉体 | 排粉孔 ≥ 3 mm · 空心/点阵壁厚 ≥ 1 mm · 内流道可排粉 |
| 公差 | 打印态 ±0.1 / 0.2 / 0.3 mm（按尺寸）· 配合面留加工余量 |
| 孔与螺纹 | 孔 Ø ≥ 1 mm · 不直接打印 < M6 螺纹 → 后攻丝 / 镶套 |
| 变形 | 残余应力、去应力、锚固、HIP |
| 材料 | Ti-6Al-4V、AlSi10Mg、316L/17-4PH、Inconel 625/718、CoCr、铜、模具钢 |
| 后处理 | 去应力 → 切板 → 去支撑 → HIP → 热处理 → 表面 → CNC → 检验 |
| 质量 | CT 扫描、致密度、拉伸试样 |

## 目录结构

```
sinbo-metal-3d-printing-dfm-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                      # AM-01 … AM-18 规则库
│   ├── materials-and-postprocessing.md   # 合金、性能、后处理、公差
│   └── rfq-checklist.md                  # 金属打印询价清单
├── scripts/
│   └── sinbo_metal_3dprinting_dfm.py
├── tests/
│   └── test_sinbo_metal_3dprinting_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                               # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_metal_3dprinting_dfm.py overhang --angle 30
# 悬垂 30° → NEEDS SUPPORT（目标 ≥ 45°）

python3 scripts/sinbo_metal_3dprinting_dfm.py tolerance --dim 80 --tol 0.05
# 80 mm ±0.05 → POST-MACHINING（打印态能力 ±0.2）

python3 scripts/sinbo_metal_3dprinting_dfm.py escape --dia 4
# 排粉孔 Ø4 → OK
```

命令：`overhang` · `wall` · `hole` · `tolerance` · `escape` · `checklist` · `list`。
任何命令加 `--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个 Ti-6Al-4V 支架的 LPBF 打印：底面 30° 悬垂、一个封闭空腔没有排粉孔、
> Ø10 H7 孔 ±0.02、Ø0.6 mm 冷却孔、壁厚 0.5 mm，20 件。"

AI 跑完计算器后按 AM 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供 CNC 加工、金属 3D 打印、压铸、注塑、钣金与表面处理
等服务。本技能把金属打印前评审常用的 DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是激光粉末床熔融的通用经验值，结果和机器、合金、参数与打印方向有关，
> 请与打印厂及成形模拟确认。本技能是设计审查辅助工具，不是正式检验报告。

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
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
