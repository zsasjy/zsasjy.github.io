> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Tome合并模型Token（TomePatchModel）

<div class="node-meta"><code>TomePatchModel</code><span>model/patch/unet</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

TomePatchModel 会对扩散模型应用 Token Merging (ToMe)，以降低推理过程中的计算开销。其工作方式是在模型的注意力机制内部合并相似的 token，这样模型处理的 token 更少，同时基本保持输出质量不变。

## 参数

| 参数      | 类型           | 默认 / 范围            | 说明                 |
| ------- | ------------ | ------------------ | ------------------ |
| `model` | MODEL · 扩散模型 | —（连线输入）            | 应用了 token 合并后的修改模型 |
| `ratio` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                  |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`ratio`（0.3） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![TomePatchModel 端口与连线示意](/svg/TomePatchModel.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

\[Epsilon缩放]\(/nodes/01/Epsilon Scaling) · [FreeU](/nodes/01/FreeU.md) · [FreeU_V2](/nodes/01/FreeU_V2.md) · [超分块HyperTile](/nodes/01/HyperTile.md) · [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) · [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) · [TSR - 时序分数重缩放](/nodes/01/TemporalScoreRescaling.md)
