> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 调整亮度（AdjustBrightness）

<div class="node-meta"><code>AdjustBrightness</code><span>image/adjustments</span><span>角色：图像处理</span></div>

Adjust Brightness 节点用于调整图像的亮度。它通过将图像的颜色值与 `factor` 相乘，并将结果限制在有效的 0.0 到 1.0 范围内来实现。当 `factor` 为 1.0 时，图像保持不变；小于 1.0 时图像变暗；大于 1.0 时图像变亮。

## 参数

| 参数       | 类型         | 默认 / 范围    | 说明                  |
| -------- | ---------- | ---------- | ------------------- |
| `images` | IMAGE · 图像 | —（连线输入）    | IMAGE 张量批次，可一次处理多张。 |
| `factor` | FLOAT      | 0.0 \~ 2.0 | 通用比例系数。             |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`factor`（1.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AdjustBrightness 端口与连线示意](/svg/AdjustBrightness.svg)

## 同类节点

[调整对比度](/nodes/05/AdjustContrast.md)
