> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 双CFG引导器（DualCFGGuider）

<div class="node-meta"><code>DualCFGGuider</code><span>model/sampling/guiders</span><span>角色：引导器</span><span class="star">★ 常用节点</span></div>

Dual CFG Guider 节点创建了一个用于采样的引导系统，它同时使用两个条件输入和一个负面条件输入。它对两个条件分别应用独立的引导强度，以控制每个条件对生成结果的影响程度，并支持两种组合这些强度缩放的方式："regular" 和 "nested"。

## 参数

| 参数                   | 类型                | 默认 / 范围             | 说明                                                                   |
| -------------------- | ----------------- | ------------------- | -------------------------------------------------------------------- |
| `model`              | MODEL · 扩散模型      | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。             |
| `cond1`              | CONDITIONING · 条件 | —（连线输入）             | —                                                                    |
| `cond2`              | CONDITIONING · 条件 | —（连线输入）             | —                                                                    |
| `negative`           | CONDITIONING · 条件 | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。                                                |
| `cfg_conds`          | FLOAT             | 0.0 \~ 100.0，步长 0.1 | 越高越贴提示词、对比越强，过高会过饱和/崩坏。SD1.5 7-8，SDXL 5-7，Flux 用 1（配合 FluxGuidance）。 |
| `cfg_cond2_negative` | FLOAT             | 0.0 \~ 100.0，步长 0.1 | 越高越贴提示词、对比越强，过高会过饱和/崩坏。SD1.5 7-8，SDXL 5-7，Flux 用 1（配合 FluxGuidance）。 |
| `style`              | COMBO             | regular、nested      | —                                                                    |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| GUIDER | GUIDER | 引导器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced
- **接线**：把模型与条件封装成 GUIDER：MODEL 接 `model`、条件接 `positive`/`negative`，输出接 SamplerCustomAdvanced 的 `guider`，用来实现双模型、跳过 CFG 等特殊引导。

## 使用案例

从 `model`、`cond1`、`cond2` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。输出类型是 GUIDER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DualCFGGuider 端口与连线示意](/svg/DualCFGGuider.svg)

## 同类节点

[基本引导器](/nodes/02/BasicGuider.md) · [CFG引导器](/nodes/02/CFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [双模型 CFG 指导器](/nodes/02/DualModelGuider.md) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)
