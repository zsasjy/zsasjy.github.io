> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ZImageFunControlnet（ZImageFunControlnet）

<div class="node-meta"><code>ZImageFunControlnet</code><span>model/patch</span><span>角色：模型补丁</span></div>

ZImageFunControlnet 将控制网络补丁应用于基础模型，使其能够引导图像生成或编辑过程。它组合模型、模型补丁和 VAE，并允许你控制控制效果对结果的影响强度。可选的 `image`、`inpaint_image` 和 `mask` 输入可实现更有针对性的编辑。该节点适用于 Z-Image ControlNet 补丁，以及通过 Load Model Patch 节点加载的 Qwen Image 2.1 Fun ControlNet 补丁。

## 参数

| 参数                  | 类型           | 默认 / 范围               | 说明                                                       |
| ------------------- | ------------ | --------------------- | -------------------------------------------------------- |
| `model`             | MODEL · 扩散模型 | —（连线输入）               | 已应用控制网络补丁的模型，可在采样流程中使用。                                  |
| `model_patch`       | MODEL_PATCH  | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `vae`               | VAE · 自编码器   | —（连线输入）               | 用于编码和解码图像的变分自编码器。                                        |
| `strength`          | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                              |
| `image`（选填）         | IMAGE · 图像   | —（连线输入）               | RGB 图像输入；尺寸不一致会被缩放或裁切。                                   |
| `inpaint_image`（选填） | IMAGE · 图像   | —（连线输入）               | —                                                        |
| `mask`（选填）          | MASK · 遮罩    | —（连线输入）               | 白色区域参与运算。                                                |
| `start_percent`（选填） | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 去噪过程中的一个点（占总采样步数的比例），控制网络从该点开始生效（默认值：0.0）。               |
| `end_percent`（选填）   | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 去噪过程中控制网络停止生效的点（默认值：1.0）。                                |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`vae` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![ZImageFunControlnet 端口与连线示意](/svg/ZImageFunControlnet.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。
- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md)
