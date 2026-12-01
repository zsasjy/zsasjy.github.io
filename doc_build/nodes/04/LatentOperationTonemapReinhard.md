> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent操作色调映射Reinhard（LatentOperationTonemapReinhard）

<div class="node-meta"><code>LatentOperationTonemapReinhard</code><span>model/latent/advanced/operations</span><span>角色：功能节点</span></div>

此节点会创建一个 latent 操作，用于对 latent 向量应用 Reinhard 色调映射。它会先对每个 latent 向量进行归一化，测量整体的幅度分布（均值与标准差），然后使用 Reinhard 曲线压缩极端幅度，整体强度由 `multiplier` 控制。该节点被标记为实验性（也可通过「hdr latent」搜索到）。

## 参数

| 参数           | 类型    | 默认 / 范围              | 说明         |
| ------------ | ----- | -------------------- | ---------- |
| `multiplier` | FLOAT | 0.0 \~ 100.0，步长 0.01 | 倍数放大/缩小系数。 |

## 输出

| 输出               | 类型               | 说明               |
| ---------------- | ---------------- | ---------------- |
| LATENT_OPERATION | LATENT_OPERATION | LATENT_OPERATION |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `LATENT_OPERATION` 供下游使用。

## 使用案例

从 `multiplier`（1.0） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 LATENT_OPERATION，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentOperationTonemapReinhard 端口与连线示意](/svg/LatentOperationTonemapReinhard.svg)

## 同类节点

[Latent应用操作](/nodes/04/LatentApplyOperation.md) · [Latent应用操作CFG](/nodes/04/LatentApplyOperationCFG.md) · [Latent Operation Blend](/nodes/04/LatentOperationBlend.md) · [Latent操作锐化](/nodes/04/LatentOperationSharpen.md)
