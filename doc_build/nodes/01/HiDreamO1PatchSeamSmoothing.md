> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# HiDream-O1 补丁缝隙平滑（HiDreamO1PatchSeamSmoothing）

<div class="node-meta"><code>HiDreamO1PatchSeamSmoothing</code><span>model/patch/hidream</span><span>角色：模型补丁</span></div>

此节点通过在采样过程的后段，对模型在多个偏移后的 patch 网格位置上的输出进行平均，来减少 HiDream-O1 模型生成图像中的可见接缝。它会在图像对齐方式略有差异的情况下多次运行模型，并将结果混合在一起，从而有助于抵消可能出现在 patch 边界处的网格状伪影。

## 参数

| 参数              | 类型           | 默认 / 范围                 | 说明                          |
| --------------- | ------------ | ----------------------- | --------------------------- |
| `model`         | MODEL · 扩散模型 | —（连线输入）                 | 应用了接缝平滑包装器的修改后模型。           |
| `start_percent` | FLOAT        | 0.0 \~ 1.0，步长 0.01      | 从采样进度的该比例开始生效，0 为起点。        |
| `end_percent`   | FLOAT        | 0.0 \~ 1.0，步长 0.01      | 到该比例停止生效，1 为终点。             |
| `pattern`       | COMBO        | single_shift、symmetric  | 正则或通配表达式。                   |
| `passes`        | COMBO        | 2、4、ramp_2_4、ramp_2_4_8 | —                           |
| `blend`         | COMBO        | average、window、median   | —                           |
| `strength`      | FLOAT        | 0.0 \~ 1.0，步长 0.01      | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`start_percent`（0.8）、`end_percent`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![HiDreamO1PatchSeamSmoothing 端口与连线示意](/svg/HiDreamO1PatchSeamSmoothing.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
