> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP注意力相乘（CLIPAttentionMultiply）

<div class="node-meta"><code>CLIPAttentionMultiply</code><span>experimental/attention_experiments</span><span>角色：CLIP 处理</span></div>

CLIPAttentionMultiply节点允许您通过将乘法因子应用于自注意力层的不同组件来调整CLIP模型中的注意力机制。其工作原理是修改CLIP模型注意力机制中的查询、键、值和输出投影的权重与偏置。此实验性节点会创建输入CLIP模型的修改副本，并应用指定的缩放因子。

## 参数

| 参数     | 类型           | 默认 / 范围             | 说明                       |
| ------ | ------------ | ------------------- | ------------------------ |
| `clip` | CLIP · 文本编码器 | —（连线输入）             | 返回应用了指定注意力缩放因子的修改后CLIP模型 |
| `q`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 查询投影权重与偏置的乘法因子（默认值：1.0）  |
| `k`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 键投影权重与偏置的乘法因子（默认值：1.0）   |
| `v`    | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 值投影权重与偏置的乘法因子（默认值：1.0）   |
| `out`  | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                        |

## 输出

| 输出   | 类型   | 说明    |
| ---- | ---- | ----- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip`、`q`（1.0）、`k`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPAttentionMultiply 端口与连线示意](/svg/CLIPAttentionMultiply.svg)

## 同类节点

[UNet交叉注意力乘数](/nodes/12/UNetCrossAttentionMultiply.md) · [UNet自注意力乘数](/nodes/12/UNetSelfAttentionMultiply.md) · [UNet时间注意力乘数](/nodes/12/UNetTemporalAttentionMultiply.md)
