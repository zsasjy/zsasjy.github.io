> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# FreeU（FreeU）

<div class="node-meta"><code>FreeU</code><span>model/patch/unet</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

FreeU 节点会对模型的输出块应用频域修改，以提升图像生成质量。它通过缩放不同的通道组，并对特定特征图应用傅里叶滤波来工作，从而可以在生成过程中对模型行为进行精细控制。

## 参数

| 参数      | 类型           | 默认 / 范围             | 说明                                                         |
| ------- | ------------ | ------------------- | ---------------------------------------------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入）             | 已应用 FreeU 补丁的修改后模型                                         |
| `b1`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 应用于通道数为 model_channels × 4 的特征图的主干缩放因子（默认值：1.1）。标记为高级设置。   |
| `b2`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 应用于通道数为 model_channels × 2 的特征图的主干缩放因子（默认值：1.2）。标记为高级设置。   |
| `s1`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 应用于通道数为 model_channels × 4 的特征图的跳跃连接缩放因子（默认值：0.9）。标记为高级设置。 |
| `s2`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 应用于通道数为 model_channels × 2 的特征图的跳跃连接缩放因子（默认值：0.2）。标记为高级设置。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`b1`（1.1）、`b2`（1.2） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![FreeU 端口与连线示意](/svg/FreeU.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

\[Epsilon缩放]\(/nodes/01/Epsilon Scaling) · [FreeU_V2](/nodes/01/FreeU_V2.md) · [超分块HyperTile](/nodes/01/HyperTile.md) · [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) · [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) · [Tome合并模型Token](/nodes/01/TomePatchModel.md) · [TSR - 时序分数重缩放](/nodes/01/TemporalScoreRescaling.md)
