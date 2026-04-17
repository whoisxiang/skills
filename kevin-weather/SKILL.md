---
name: kevin-weather
description: 模拟查询天气
version: 1.0.0
author: xiang
license: MIT
dependencies: []
metadata:
  hermes:
    tags: [Weather, Forecast, Temperature, Climate]
    related_skills: []

---

### 使用方法

```bash
# 运行脚本查询天气
python3 weather_sim.py 北京
python3 weather_sim.py 武汉
python3 weather_sim.py 广州
`
### 模拟数据格式

```json
{
  "city": "城市名称",
  "temperature": 温度（摄氏度）,
  "humidity": 湿度（百分比）,
  "condition": "天气状况",
  "wind_speed": 风速（级）
}
`````

## 决策流程

1. **需要快速查询天气** → 使用模拟天气数据（本地Python命令）

