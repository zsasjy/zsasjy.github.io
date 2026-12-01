> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Flux引导（FluxGuidance）

<div class="node-meta"><code>FluxGuidance</code><span>model/conditioning/flux</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

在已编码的条件上叠加区域、遮罩、强度、时间区间等约束，插在编码器与采样器之间。

## 参数

| 参数             | 类型                | 默认 / 范围             | 说明                              |
| -------------- | ----------------- | ------------------- | ------------------------------- |
| `conditioning` | CONDITIONING · 条件 | —（连线输入）             | 更新后的条件数据，包含新的引导值                |
| `guidance`     | FLOAT             | 0.0 \~ 100.0，步长 0.1 | Flux 专用，dev 模型 2.5-4.0，越高越贴提示词。 |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning`、`guidance`（3.5） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FluxGuidance 端口与连线示意](/svg/FluxGuidance.svg)

## 同类节点

[ClipTextEncodeFlux](/nodes/03/CLIPTextEncodeFlux.md) · [Flux 布局提示词](/nodes/03/Flux3LayoutPrompt.md) · [Flux禁用指导](/nodes/03/FluxDisableGuidance.md) · [图像缩放为FluxKontext](/nodes/03/FluxKontextImageScale.md) · [FluxKontext多参考潜在方法](/nodes/03/FluxKontextMultiReferenceLatentMethod.md)
