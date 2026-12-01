> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# FreeU_V2（FreeU_V2）

<div class="node-meta"><code>FreeU_V2</code><span>model/patch/unet</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

FreeU_V2 通过对扩散模型的 U-Net 架构应用基于频率的修改来提升图像生成质量。它使用可配置的缩放系数来调整不同块中的特征通道，无需额外训练即可改善输出。该节点通过修补模型的输出块并过滤隐藏状态的高频分量来工作。

## 参数

| 参数      | 类型           | 默认 / 范围             | 说明                     |
| ------- | ------------ | ------------------- | ---------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入）             | 应用了 FreeU 修改后的增强扩散模型   |
| `b1`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 第一个块的主干特征缩放系数（默认值：1.3） |
| `b2`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 第二个块的主干特征缩放系数（默认值：1.4） |
| `s1`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 第一个块的跳跃特征缩放系数（默认值：0.9） |
| `s2`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 第二个块的跳跃特征缩放系数（默认值：0.2） |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`b1`（1.3）、`b2`（1.4） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![FreeU_V2 端口与连线示意](/svg/FreeU_V2.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

\[Epsilon缩放]\(/nodes/01/Epsilon Scaling) · [FreeU](/nodes/01/FreeU.md) · [超分块HyperTile](/nodes/01/HyperTile.md) · [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) · [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) · [Tome合并模型Token](/nodes/01/TomePatchModel.md) · [TSR - 时序分数重缩放](/nodes/01/TemporalScoreRescaling.md)
