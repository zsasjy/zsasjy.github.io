> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent Operation Blend（LatentOperationBlend）

<div class="node-meta"><code>LatentOperationBlend</code><span>model/latent/advanced/operations</span><span>角色：功能节点</span></div>

此节点创建一个 latent 操作，用于将 latent 向参考 latent 混合，并返回该操作，以便将其接入 Latent Apply Operation 或 Latent Apply Operation CFG 等节点。当参考 latent 的空间尺寸不同时，会使用最近邻插值将其调整为目标 latent 的尺寸；如果参考 latent 的批次较小，则会重复以匹配目标批次大小。`strength` 为 0 时，latent 保持不变。此节点被标记为实验性节点。

## 参数

| 参数          | 类型           | 默认 / 范围              | 说明                                                                  |
| ----------- | ------------ | -------------------- | ------------------------------------------------------------------- |
| `reference` | LATENT · 潜空间 | —（连线输入）              | 要向其混合的目标 latent。其样本会被转换到正在处理的 latent 的设备与 dtype 上，然后调整尺寸并重复以与其匹配。   |
| `strength`  | FLOAT        | 0.0 \~ 1.0，步长 0.0001 | 向参考 latent 混合的程度：0 表示 latent 保持不变，1 表示与调整尺寸后的参考 latent 匹配（默认值：1.0）。 |

## 输出

| 输出               | 类型               | 说明               |
| ---------------- | ---------------- | ---------------- |
| LATENT_OPERATION | LATENT_OPERATION | LATENT_OPERATION |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：同类型下游
- **接线**：上游由 EmptyLatentImage / VAEEncode / KSampler 提供 `reference`，输出 `LATENT_OPERATION` 交给 同类型下游。

## 使用案例

从 `reference`、`strength`（1.0） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `同类型下游`。输出类型是 LATENT_OPERATION，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentOperationBlend 端口与连线示意](/svg/LatentOperationBlend.svg)

## 同类节点

[Latent应用操作](/nodes/04/LatentApplyOperation.md) · [Latent应用操作CFG](/nodes/04/LatentApplyOperationCFG.md) · [Latent操作锐化](/nodes/04/LatentOperationSharpen.md) · [Latent操作色调映射Reinhard](/nodes/04/LatentOperationTonemapReinhard.md)
