> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 视频三角形CFG引导（VideoTriangleCFGGuidance）

<div class="node-meta"><code>VideoTriangleCFGGuidance</code><span>model/sampling/guiders</span><span>角色：模型补丁</span></div>

VideoTriangleCFGGuidance 节点将三角形无分类器引导 (CFG) 缩放模式应用于视频模型。它使用在 `min_cfg` 与模型原始条件缩放比例之间振荡的三角波来改变条件缩放比例。这会创建动态引导模式，有助于提升视频生成的一致性和质量。

## 参数

| 参数        | 类型           | 默认 / 范围             | 说明                   |
| --------- | ------------ | ------------------- | -------------------- |
| `model`   | MODEL · 扩散模型 | —（连线输入）             | 已应用三角形 CFG 引导的修改后模型。 |
| `min_cfg` | FLOAT        | 0.0 \~ 100.0，步长 0.5 | 随机/限制范围下界。           |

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

![VideoTriangleCFGGuidance 端口与连线示意](/svg/VideoTriangleCFGGuidance.svg)

## 同类节点

[基本引导器](/nodes/02/BasicGuider.md) · [CFG引导器](/nodes/02/CFGGuider.md) · [双CFG引导器](/nodes/02/DualCFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [双模型 CFG 指导器](/nodes/02/DualModelGuider.md) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md)
