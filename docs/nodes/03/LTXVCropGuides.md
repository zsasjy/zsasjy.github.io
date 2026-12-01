---
title: "LTXV裁剪指导（LTXVCropGuides）"
description: "在已编码的条件上叠加区域、遮罩、强度、时间区间等约束，插在编码器与采样器之间。"
sidebar: false
---

<div class="node-meta"><code>LTXVCropGuides</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

LTXVCropGuides 节点用于从视频生成工作流中移除关键帧引导数据。它会统计正向条件中记录的关键帧数量，从潜空间样本和噪声遮罩的末尾裁剪掉相应数量的帧，并清除两个条件输入中的关键帧索引和引导注意力条目。当未找到关键帧时，条件输入将原样返回，潜空间则通过克隆的样本张量及其噪声遮罩直接传递。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `positive` | CONDITIONING · 条件 | —（连线输入） | 已处理的正向条件，其中的关键帧索引和引导注意力条目已被清除 |
| `negative` | CONDITIONING · 条件 | —（连线输入） | 已处理的负向条件，其中的关键帧索引和引导注意力条目已被清除 |
| `latent` | LATENT · 潜空间 | —（连线输入） | 已裁剪的潜空间表示，其样本和噪声遮罩已调整，关键帧部分已被移除 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |
| latent | LATENT | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`latent` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVCropGuides 端口与连线示意](/svg/LTXVCropGuides.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes) · [LTXV添加指导](/nodes/03/LTXVAddGuide) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide) · [LTXV条件](/nodes/03/LTXVConditioning) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes)

