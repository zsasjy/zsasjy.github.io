> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 视频线性CFG引导（VideoLinearCFGGuidance）

<div class="node-meta"><code>VideoLinearCFGGuidance</code><span>model/sampling/guiders</span><span>角色：模型补丁</span></div>

VideoLinearCFGGuidance 节点对视频模型应用线性条件引导缩放，在指定范围内调整条件与非条件成分的影响程度。这实现了对生成过程的动态控制，允许根据所需条件水平对模型输出进行精细调节。

## 参数

| 参数        | 类型           | 默认 / 范围             | 说明                                                       |
| --------- | ------------ | ------------------- | -------------------------------------------------------- |
| `model`   | MODEL · 扩散模型 | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `min_cfg` | FLOAT        | 0.0 \~ 100.0，步长 0.5 | 随机/限制范围下界。                                               |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`min_cfg`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VideoLinearCFGGuidance 端口与连线示意](/svg/VideoLinearCFGGuidance.svg)

## 同类节点

[基本引导器](/nodes/02/BasicGuider.md) · [CFG引导器](/nodes/02/CFGGuider.md) · [双CFG引导器](/nodes/02/DualCFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [双模型 CFG 指导器](/nodes/02/DualModelGuider.md) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)
