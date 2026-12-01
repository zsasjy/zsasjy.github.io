> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# UNet自注意力乘数（UNetSelfAttentionMultiply）

<div class="node-meta"><code>UNetSelfAttentionMultiply</code><span>experimental/attention_experiments</span><span>角色：模型补丁</span></div>

UNetSelfAttentionMultiply 节点对 UNet 模型中的自注意力机制的查询、键、值和输出分量应用乘法因子。它允许您缩放注意力计算的不同部分，以试验注意力权重如何影响模型的行为。

## 参数

| 参数      | 类型           | 默认 / 范围             | 说明                     |
| ------- | ------------ | ------------------- | ---------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入）             | 经过注意力分量缩放后的修改版 UNet 模型 |
| `q`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 查询分量的乘法因子（默认值：1.0）     |
| `k`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 键分量的乘法因子（默认值：1.0）      |
| `v`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 值分量的乘法因子（默认值：1.0）      |
| `out`   | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                      |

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

![UNetSelfAttentionMultiply 端口与连线示意](/svg/UNetSelfAttentionMultiply.svg)

## 同类节点

[CLIP注意力相乘](/nodes/12/CLIPAttentionMultiply.md) · [UNet交叉注意力乘数](/nodes/12/UNetCrossAttentionMultiply.md) · [UNet时间注意力乘数](/nodes/12/UNetTemporalAttentionMultiply.md)
