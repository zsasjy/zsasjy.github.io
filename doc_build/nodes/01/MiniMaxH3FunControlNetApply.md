> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用 MiniMax H3 Fun ControlNet（MiniMaxH3FunControlNetApply）

<div class="node-meta"><code>MiniMaxH3FunControlNetApply</code><span>model/patch/minimax</span><span>角色：模型补丁</span></div>

此节点将 MiniMax H3 Fun ControlNet 作为模型补丁应用于文本到视频模型。它可以使用可选的 control video 和可选的 mask 来引导生成，并返回模型的修补副本以供进一步采样。当 `strength` 设为 0，或既未提供 control video 也未提供 mask 时，输入模型将原样返回。

## 参数

| 参数                  | 类型           | 默认 / 范围             | 说明                                                                                 |
| ------------------- | ------------ | ------------------- | ---------------------------------------------------------------------------------- |
| `model`             | MODEL · 扩散模型 | —（连线输入）             | 应用了 MiniMax H3 Fun ControlNet 的输入模型修补克隆。如果 `strength` 为 0，或未提供控制视频或遮罩，则原样返回原始模型。   |
| `model_patch`       | MODEL_PATCH  | —（连线输入）             | MiniMax H3 Fun ControlNet 补丁，其控制信号会被注入到模型中；它必须与给定的 `model` 兼容。                     |
| `vae`               | VAE · 自编码器   | —（连线输入）             | 用于将控制视频帧和源视频帧编码为模型所需潜在空间的 VAE。                                                     |
| `strength`          | FLOAT        | 0.0 \~ 10.0，步长 0.01 | ControlNet 效果的整体强度。设为 0 时，此节点不执行任何操作，并原样返回输入模型。（默认值：1.0）                           |
| `start_percent`     | FLOAT        | 0.0 \~ 1.0，步长 0.001 | 采样范围的起点，以采样调度计划的百分比表示，在该范围内 ControlNet 处于活动状态。它会在内部转换为等效的 sigma 值。这是高级设置。（默认值：0.0） |
| `end_percent`       | FLOAT        | 0.0 \~ 1.0，步长 0.001 | 采样范围的终点，以采样调度计划的百分比表示，在该范围内 ControlNet 处于活动状态。它会在内部转换为等效的 sigma 值。这是高级设置。（默认值：1.0） |
| `control_video`（选填） | IMAGE · 图像   | —（连线输入）             | 可选视频帧，用作 ControlNet 的视觉提示。这些帧会被调整大小以匹配生成的视频，并使用 `vae` 进行编码。                        |
| `mask`（选填）          | MASK · 遮罩    | —（连线输入）             | 1 标记要重新生成的区域。大于 0.5 的遮罩值会被视为标记区域。                                                  |
| `source_video`（选填）  | IMAGE · 图像   | —（连线输入）             | 遮罩后面的视频；仅在提供遮罩时读取。                                                                 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`vae` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![MiniMaxH3FunControlNetApply 端口与连线示意](/svg/MiniMaxH3FunControlNetApply.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。
- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[MiniMax H3 Sigma Shift](/nodes/01/MiniMaxH3SigmaShift.md)
