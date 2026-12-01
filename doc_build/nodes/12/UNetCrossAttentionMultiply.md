> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# UNet交叉注意力乘数（UNetCrossAttentionMultiply）

<div class="node-meta"><code>UNetCrossAttentionMultiply</code><span>experimental/attention_experiments</span><span>角色：模型补丁</span></div>

UNetCrossAttentionMultiply 节点对 UNet 模型中的交叉注意力机制应用乘法因子。它允许您缩放交叉注意力层的查询、键、值和输出分量，以试验不同的注意力行为和效果。

## 参数

| 参数      | 类型           | 默认 / 范围             | 说明                                                       |
| ------- | ------------ | ------------------- | -------------------------------------------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `q`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 交叉注意力中查询分量的缩放因子（默认值：1.0）                                 |
| `k`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 交叉注意力中键分量的缩放因子（默认值：1.0）                                  |
| `v`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 交叉注意力中值分量的缩放因子（默认值：1.0）                                  |
| `out`   | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                                                        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`q`（1.0）、`k`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![UNetCrossAttentionMultiply 端口与连线示意](/svg/UNetCrossAttentionMultiply.svg)

## 同类节点

[CLIP注意力相乘](/nodes/12/CLIPAttentionMultiply.md) · [UNet自注意力乘数](/nodes/12/UNetSelfAttentionMultiply.md) · [UNet时间注意力乘数](/nodes/12/UNetTemporalAttentionMultiply.md)
