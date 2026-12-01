> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 双模型 CFG 指导器（DualModelGuider）

<div class="node-meta"><code>DualModelGuider</code><span>model/sampling/guiders</span><span>角色：引导器</span></div>

此节点允许您在引导式 CFG 采样过程中使用两个不同的模型：一个模型用于正向（条件）传递，另一个独立的模型用于负向（无条件）传递。当未提供负向模型时，其行为类似于使用单个模型的标准 CFG 引导器。

## 参数

| 参数                   | 类型                | 默认 / 范围             | 说明                                                       |
| -------------------- | ----------------- | ------------------- | -------------------------------------------------------- |
| `model`              | MODEL · 扩散模型      | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `positive`           | CONDITIONING · 条件 | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。                              |
| `cfg`                | FLOAT             | 0.0 \~ 100.0，步长 0.1 | CFG 缩放值（默认值：4.0）。                                        |
| `model_negative`（选填） | MODEL · 扩散模型      | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `negative`（选填）       | CONDITIONING · 条件 | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。                                    |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| GUIDER | GUIDER | 引导器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced
- **接线**：把模型与条件封装成 GUIDER：MODEL 接 `model`、条件接 `positive`/`negative`，输出接 SamplerCustomAdvanced 的 `guider`，用来实现双模型、跳过 CFG 等特殊引导。

## 使用案例

从 `model`、`positive`、`cfg`（4.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。注意：CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 端口与连线示意

![DualModelGuider 端口与连线示意](/svg/DualModelGuider.svg)

## 实战提示

- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[基本引导器](/nodes/02/BasicGuider.md) · [CFG引导器](/nodes/02/CFGGuider.md) · [双CFG引导器](/nodes/02/DualCFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)
