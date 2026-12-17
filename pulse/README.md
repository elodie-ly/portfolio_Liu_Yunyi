# Pulse · 5G 经营决策台

[English demo](https://elodie-ly.github.io/elodie-portfolio-main/pulse/) · [English documentation & source](https://github.com/elodie-ly/elodie-portfolio-main/tree/main/pulse) · [中文演示](https://elodie-ly.github.io/portfolio_Liu_Yunyi/pulse/) ｜ [作品集](https://elodie-ly.github.io/portfolio_Liu_Yunyi/n1/)

刘韫祎 · AI 辅助开发的个人原型。所有业务数据均为模拟，不涉及运营商内部资料。

## 业务问题

全省营收环比仅下降约 0.06%，是否值得召开区域复盘会？选择 2025 年 12 月，查看异常分排序，进入岳阳并切换 ARPU 与流失率。岳阳收入下降约 143.68 万元，其中约 138.74 万元对应平均单价变化。先请区域团队补充套餐迁移及折扣明细，再检查到期用户流失。现有数据无法证明因果关系。

把挽回比例设为 15%，估算下月对应收入约 5.93 万元。此情景未考虑干预成本及自然回流，不能作为实际收益承诺。导出报告可在浏览器打印对话框选择保存为 PDF。

## 复现

下载 index.html，直接用现代浏览器打开，无需账号、密钥或网络。将 build.py 放在同一目录，运行 python3 build.py 可用标准库重新生成 raw.csv、clean.csv 并更新页面内嵌数据。运行 node verify.js 可离线检查指标与异常排序。

原始字段依次为月份、地区、期初户数、新增户数、流失户数、营收（元）。SQLite 清理 339 条输入中的两条重复和一条无效记录。每市州连续 24 个月，共 336 条。2025 年 12 月全省营收应为 150275252 元，期末用户 2640718 户。

## 模型与边界

使用过往月份的市州流失率、ARPU 环比、净增率进行标准化，以最近五个邻居的平均距离识别偏离历史的样本。阈值取历史留一距离的第 95 百分位。测试数据中预设了异常，不能用来证明生产精度。问答为本地关键词查询，未接入大语言模型。营收拆解采用先规模后单价的顺序，两项单独四舍五入后可能相差 0.01 万元。
