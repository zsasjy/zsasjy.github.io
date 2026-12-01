> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# UNet时间注意力乘数（UNetTemporalAttentionMultiply）

<div class="node-meta"><code>UNetTemporalAttentionMultiply</code><span>experimental/attention_experiments</span><span>角色：模型补丁</span></div>

UNetTemporalAttentionMultiply 节点对时序 UNet 模型中的不同注意力机制应用乘法因子。它通过调整自注意力和交叉注意力层的权重来修改模型，并区分结构组件和时序组件。这使得可以精细调整每种注意力类型对模型输出的影响程度。

## 参数

| 参数                 | 类型           | 默认 / 范围             | 说明                                                       |
| ------------------ | ------------ | ------------------- | -------------------------------------------------------- |
| `model`            | MODEL · 扩散模型 | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `self_structural`  | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                                                        |
| `self_temporal`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                                                        |
| `cross_structural` | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                                                        |
| `cross_temporal`   | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                                                        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`self_structural`（1.0）、`self_temporal`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![UNetTemporalAttentionMultiply 端口与连线示意](/svg/UNetTemporalAttentionMultiply.svg)

## 同类节点

[CLIP注意力相乘](/nodes/12/CLIPAttentionMultiply.md) · [UNet交叉注意力乘数](/nodes/12/UNetCrossAttentionMultiply.md) · [UNet自注意力乘数](/nodes/12/UNetSelfAttentionMultiply.md)
