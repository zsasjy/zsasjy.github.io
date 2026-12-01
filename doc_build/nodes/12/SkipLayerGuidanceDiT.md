> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 跳过层引导（DiT）（SkipLayerGuidanceDiT）

<div class="node-meta"><code>SkipLayerGuidanceDiT</code><span>advanced/guidance</span><span>角色：模型补丁</span></div>

通过使用另一组带有跳过层的 CFG 负向引导，增强对详细结构的引导。此通用版本的 SkipLayerGuidance 可用于所有 DiT 模型，其灵感来源于扰动注意力引导（Perturbed Attention Guidance）。最初的实验性实现是为 SD3 创建的。

## 参数

| 参数                | 类型           | 默认 / 范围             | 说明                                                       |
| ----------------- | ------------ | ------------------- | -------------------------------------------------------- |
| `model`           | MODEL · 扩散模型 | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `double_layers`   | STRING       | 文本                  | —                                                        |
| `single_layers`   | STRING       | 文本                  | —                                                        |
| `scale`           | FLOAT        | 0.0 \~ 10.0，步长 0.1  | 整体缩放比例。                                                  |
| `start_percent`   | FLOAT        | 0.0 \~ 1.0，步长 0.001 | 从采样进度的该比例开始生效，0 为起点。                                     |
| `end_percent`     | FLOAT        | 0.0 \~ 1.0，步长 0.001 | 到该比例停止生效，1 为终点。                                          |
| `rescaling_scale` | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                                                        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`double_layers`（7, 8, 9）、`single_layers`（7, 8, 9） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SkipLayerGuidanceDiT 端口与连线示意](/svg/SkipLayerGuidanceDiT.svg)

## 同类节点

[CFG归一化](/nodes/12/CFGNorm.md) · [CFGZeroStar](/nodes/12/CFGZeroStar.md) · [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md) · [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md) · [归一化注意力引导](/nodes/12/NAGuidance.md) · [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md) · [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md) · [切向阻尼CFG](/nodes/12/TCFG.md)
