> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 基本引导器（BasicGuider）

<div class="node-meta"><code>BasicGuider</code><span>model/sampling/guiders</span><span>角色：引导器</span><span class="star">★ 常用节点</span></div>

BasicGuider 节点为采样过程创建了一种简单的引导机制。它接受 `model` 模型和 `conditioning` 条件数据作为输入，并生成一个引导器（guider）对象，该对象可在采样过程中用于引导生成。此节点提供了受控生成所需的基础引导功能。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明                                                       |
| -------------- | ----------------- | ------- | -------------------------------------------------------- |
| `model`        | MODEL · 扩散模型      | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `conditioning` | CONDITIONING · 条件 | —（连线输入） | 文本/图像编码后的条件张量。                                           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| GUIDER | GUIDER | 引导器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced
- **接线**：把模型与条件封装成 GUIDER：MODEL 接 `model`、条件接 `positive`/`negative`，输出接 SamplerCustomAdvanced 的 `guider`，用来实现双模型、跳过 CFG 等特殊引导。

## 使用案例

从 `model`、`conditioning` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。输出类型是 GUIDER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BasicGuider 端口与连线示意](/svg/BasicGuider.svg)

## 同类节点

[CFG引导器](/nodes/02/CFGGuider.md) · [双CFG引导器](/nodes/02/DualCFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [双模型 CFG 指导器](/nodes/02/DualModelGuider.md) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)
