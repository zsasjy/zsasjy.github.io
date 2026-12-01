---
title: "CFG 覆盖（CFGOverride）"
description: "串在模型链中间：接收上游 MODEL，打补丁后再交给采样器，可无限级联。"
sidebar: false
---

<div class="node-meta"><code>CFGOverride</code><span>model/sampling/guiders</span><span>角色：模型补丁</span></div>

CFG Override 节点可在采样过程的某个百分比（sigma）范围内，将 CFG（Classifier-Free Guidance，无分类器引导）缩放值覆盖为固定值。当使用多个 CFG Override 节点时，在范围重叠的部分，距离采样器最近的那个覆盖设置生效。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `model` | MODEL · 扩散模型 | —（连线输入） | 已应用 CFG 覆盖包装器的模型。 |
| `cfg` | FLOAT | 0.0 ~ 100.0，步长 0.1 | 在覆盖范围内使用的固定 CFG 缩放值。默认值：1.0。 |
| `start_percent` | FLOAT | 0.0 ~ 1.0，步长 0.001 | 从采样进度的该比例开始生效，0 为起点。 |
| `end_percent` | FLOAT | 0.0 ~ 1.0，步长 0.001 | 到该比例停止生效，1 为终点。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`cfg`（1.0）、`start_percent`（0.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 端口与连线示意

![CFGOverride 端口与连线示意](/svg/CFGOverride.svg)

## 实战提示

- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[基本引导器](/nodes/02/BasicGuider) · [CFG引导器](/nodes/02/CFGGuider) · [双CFG引导器](/nodes/02/DualCFGGuider) · [双模型 CFG 指导器](/nodes/02/DualModelGuider) · [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance)

