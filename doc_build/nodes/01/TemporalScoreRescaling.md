> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TSR - 时序分数重缩放（TemporalScoreRescaling）

<div class="node-meta"><code>TemporalScoreRescaling</code><span>model/patch/unet</span><span>角色：模型补丁</span></div>

此节点将 Temporal Score Rescaling（TSR，时间分数重缩放）应用于扩散模型。它会对模型打补丁，使得在采样期间，预测的分数或噪声会被重缩放，从而引导生成结果的多样性。该功能作为后 CFG（Classifier-Free Guidance，无分类器引导）函数实现。

## 参数

| 参数          | 类型           | 默认 / 范围                | 说明                                                                       |
| ----------- | ------------ | ---------------------- | ------------------------------------------------------------------------ |
| `model`     | MODEL · 扩散模型 | —（连线输入）                | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。                 |
| `tsr_k`     | FLOAT        | 0.01 \~ 100.0，步长 0.001 | 控制重缩放强度。较低的 k 会产生更精细的结果；较高的 k 会在图像生成中产生更平滑的结果。设置 k = 1 会禁用重缩放。（默认值：0.95） |
| `tsr_sigma` | FLOAT        | 0.01 \~ 100.0，步长 0.001 | 控制重缩放生效的早晚。较大的值会更早生效。（默认值：1.0）                                           |

## 输出

| 输出            | 类型    | 说明   |
| ------------- | ----- | ---- |
| patched_model | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`tsr_k`（0.95）、`tsr_sigma`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![TemporalScoreRescaling 端口与连线示意](/svg/TemporalScoreRescaling.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

\[Epsilon缩放]\(/nodes/01/Epsilon Scaling) · [FreeU](/nodes/01/FreeU.md) · [FreeU_V2](/nodes/01/FreeU_V2.md) · [超分块HyperTile](/nodes/01/HyperTile.md) · [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) · [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) · [Tome合并模型Token](/nodes/01/TomePatchModel.md)
