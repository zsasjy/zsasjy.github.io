---
title: "裁剪视频（时间）（VideoTemporalCrop）"
description: "对视频帧序列做组装、切分、插帧、编码，衔接图像链与视频输出。"
sidebar: false
---

<div class="node-meta"><code>VideoTemporalCrop</code><span>video/transform</span><span>角色：视频处理</span></div>

此节点从视频中裁剪出连续的帧范围。它完全以惰性方式工作，意味着仅在后续工作流需要时才处理视频的选定部分。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `video` | VIDEO · 视频 | —（连线输入） | 视频对象，含帧序列与音频轨。 |
| `start_frame` | INT | 0 ~ 99999 | 区间起始，可为负。 |
| `length` | INT | 1 ~ 99999 | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| video | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `video`、`start_frame`（0）、`length`（16） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VideoTemporalCrop 端口与连线示意](/svg/VideoTemporalCrop.svg)

## 同类节点

[裁剪视频（时间随机）](/nodes/07/VideoRandomTemporalCrop)

