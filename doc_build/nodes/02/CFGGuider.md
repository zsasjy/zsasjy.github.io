> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CFG引导器（CFGGuider）

<div class="node-meta"><code>CFGGuider</code><span>model/sampling/guiders</span><span>角色：引导器</span><span class="star">★ 常用节点</span></div>

CFG Guider 节点创建一个引导系统，用于控制图像生成中的采样过程。它接收一个模型以及正向和负向条件输入，然后应用无分类器指导系数来引导生成朝向期望内容，同时避免不需要的元素。此节点输出一个引导器（guider）对象，采样节点可使用该对象来控制图像生成方向。

## 参数

| 参数         | 类型                | 默认 / 范围             | 说明                                                       |
| ---------- | ----------------- | ------------------- | -------------------------------------------------------- |
| `model`    | MODEL · 扩散模型      | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `positive` | CONDITIONING · 条件 | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。                              |
| `negative` | CONDITIONING · 条件 | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。                                    |
| `cfg`      | FLOAT             | 0.0 \~ 100.0，步长 0.1 | 无分类器指导系数，控制条件对生成的影响强度（默认值：8.0）                           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| GUIDER | GUIDER | 引导器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced
- **接线**：把模型与条件封装成 GUIDER：MODEL 接 `model`、条件接 `positive`/`negative`，输出接 SamplerCustomAdvanced 的 `guider`，用来实现双模型、跳过 CFG 等特殊引导。

## 使用案例

从 `model`、`positive`、`negative` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。注意：CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 端口与连线示意

![CFGGuider 端口与连线示意](/svg/CFGGuider.svg)

## 实战提示

- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[基本引导器](/nodes/02/BasicGuider.md) · [双CFG引导器](/nodes/02/DualCFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [双模型 CFG 指导器](/nodes/02/DualModelGuider.md) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)
