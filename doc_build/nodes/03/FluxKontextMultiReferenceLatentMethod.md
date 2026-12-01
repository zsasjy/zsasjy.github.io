> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# FluxKontext多参考潜在方法（FluxKontextMultiReferenceLatentMethod）

<div class="node-meta"><code>FluxKontextMultiReferenceLatentMethod</code><span>model/conditioning/flux</span><span>角色：条件修饰</span></div>

FluxKontextMultiReferenceLatentMethod 节点通过在其中存储选定的参考潜变量方法来更新 `conditioning` 数据。存储的方法随后在后续生成步骤中处理参考潜变量时使用。此节点被标记为实验性，属于 Flux 条件系统。

## 参数

| 参数                         | 类型                | 默认 / 范围                                  | 说明                                 |
| -------------------------- | ----------------- | ---------------------------------------- | ---------------------------------- |
| `conditioning`             | CONDITIONING · 条件 | —（连线输入）                                  | 应用了参考潜变量方法后的修改后的 `conditioning` 数据 |
| `reference_latents_method` | COMBO             | offset、index、uxo/uno、index_timestep_zero | —                                  |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning`、`reference_latents_method`（offset、index、uxo/uno、index_timestep_zero） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FluxKontextMultiReferenceLatentMethod 端口与连线示意](/svg/FluxKontextMultiReferenceLatentMethod.svg)

## 同类节点

[ClipTextEncodeFlux](/nodes/03/CLIPTextEncodeFlux.md) · [Flux引导](/nodes/03/FluxGuidance.md) · [Flux 布局提示词](/nodes/03/Flux3LayoutPrompt.md) · [Flux禁用指导](/nodes/03/FluxDisableGuidance.md) · [图像缩放为FluxKontext](/nodes/03/FluxKontextImageScale.md)
