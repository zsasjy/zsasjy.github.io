---
title: "包含（StringContains）"
description: "做布尔判断与开关，控制流程分支或参数是否生效。"
sidebar: false
---

<div class="node-meta"><code>StringContains</code><span>text</span><span>角色：逻辑</span></div>

StringContains 节点用于检查给定字符串是否包含指定的子字符串。它可以通过区分大小写或不区分大小写的匹配方式执行此检查，并返回一个布尔值结果，指示在主字符串中是否找到了该子字符串。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `string` | STRING | 多行文本 | 文本输入。 |
| `substring` | STRING | 多行文本 | — |
| `case_sensitive` | BOOLEAN · 布尔 | true / false | — |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| contains | BOOLEAN | 布尔 |

## 怎么接

- **上游**：ComfySwitchNode / 比较结果
- **下游**：ComfyAndNode / 开关类节点的布尔口
- **接线**：输出布尔值，接到开关类节点或 ComfySwitchNode 的条件口，用来做分支与开关。

## 使用案例

从 `string`（多行文本）、`substring`（多行文本）、`case_sensitive`（True） 开始填就能跑起来。典型接法：`ComfySwitchNode` → 本节点 → `ComfyAndNode`。输出类型是 BOOLEAN，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StringContains 端口与连线示意](/svg/StringContains.svg)

## 同类节点

[保存文本](/nodes/09/SaveText) · [文本前添加](/nodes/09/AddTextPrefix) · [文本后添加](/nodes/09/AddTextSuffix) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram) · [大小写转换器](/nodes/09/CaseConverter) · [数组转字符串](/nodes/09/ConvertArrayToString) · [字典转字符串](/nodes/09/ConvertDictionaryToString) · [从JSON提取字符串](/nodes/09/JsonExtractString) · [融合文本序列](/nodes/09/MergeTextLists) · [正则表达式提取](/nodes/09/RegexExtract) · [正则表达式匹配](/nodes/09/RegexMatch) · [正则表达式替换](/nodes/09/RegexReplace)

