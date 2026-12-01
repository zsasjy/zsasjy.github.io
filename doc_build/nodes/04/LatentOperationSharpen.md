> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent操作锐化（LatentOperationSharpen）

<div class="node-meta"><code>LatentOperationSharpen</code><span>model/latent/advanced/operations</span><span>角色：功能节点</span></div>

LatentOperationSharpen 节点使用基于高斯的内核为潜在表示创建锐化操作。它会对潜在数据进行归一化，通过卷积应用自定义锐化内核，然后恢复原始亮度，从而增强潜在空间表示中的细节和边缘。

## 参数

| 参数               | 类型    | 默认 / 范围            | 说明              |
| ---------------- | ----- | ------------------ | --------------- |
| `sharpen_radius` | INT   | 1 \~ 31            | —               |
| `sigma`          | FLOAT | 0.1 \~ 10.0，步长 0.1 | 高斯模糊的扩散范围，越大越糊。 |
| `alpha`          | FLOAT | 0.0 \~ 5.0，步长 0.01 | 透明度遮罩。          |

## 输出

| 输出               | 类型               | 说明               |
| ---------------- | ---------------- | ---------------- |
| LATENT_OPERATION | LATENT_OPERATION | LATENT_OPERATION |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `LATENT_OPERATION` 供下游使用。

## 使用案例

从 `sharpen_radius`（9）、`sigma`（1.0）、`alpha`（0.1） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 LATENT_OPERATION，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentOperationSharpen 端口与连线示意](/svg/LatentOperationSharpen.svg)

## 同类节点

[Latent应用操作](/nodes/04/LatentApplyOperation.md) · [Latent应用操作CFG](/nodes/04/LatentApplyOperationCFG.md) · [Latent Operation Blend](/nodes/04/LatentOperationBlend.md) · [Latent操作色调映射Reinhard](/nodes/04/LatentOperationTonemapReinhard.md)
