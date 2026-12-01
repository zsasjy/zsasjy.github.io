> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 超分块HyperTile（HyperTile）

<div class="node-meta"><code>HyperTile</code><span>model/patch/unet</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

HyperTile 将分块（tiling）技术应用于扩散模型内部的注意力机制，以减少图像生成过程中的内存占用。它把潜空间切分为更小的图块，分别对每个图块进行注意力计算，然后重新组合结果。这样便能够在不耗尽内存的情况下处理更大的图像尺寸。

## 参数

| 参数            | 类型           | 默认 / 范围      | 说明                   |
| ------------- | ------------ | ------------ | -------------------- |
| `model`       | MODEL · 扩散模型 | —（连线输入）      | 已应用 HyperTile 优化后的模型 |
| `tile_size`   | INT          | 1 \~ 2048    | —                    |
| `swap_size`   | INT          | 1 \~ 128     | —                    |
| `max_depth`   | INT          | 0 \~ 10      | 随机/限制范围上界。           |
| `scale_depth` | BOOLEAN · 布尔 | true / false | 整体缩放比例。              |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`tile_size`（256）、`swap_size`（2） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![HyperTile 端口与连线示意](/svg/HyperTile.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

\[Epsilon缩放]\(/nodes/01/Epsilon Scaling) · [FreeU](/nodes/01/FreeU.md) · [FreeU_V2](/nodes/01/FreeU_V2.md) · [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) · [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) · [Tome合并模型Token](/nodes/01/TomePatchModel.md) · [TSR - 时序分数重缩放](/nodes/01/TemporalScoreRescaling.md)
