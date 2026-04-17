#!/usr/bin/env python3
import json
import sys

# 支持的城市和天气数据
weather_data = {
    "北京": {"temperature": 25, "humidity": 60, "condition": "晴", "wind_speed": 3},
    "上海": {"temperature": 28, "humidity": 70, "condition": "多云", "wind_speed": 2},
    "广州": {"temperature": 30, "humidity": 80, "condition": "雷阵雨", "wind_speed": 4},
    "深圳": {"temperature": 29, "humidity": 75, "condition": "阵雨", "wind_speed": 3},
    "杭州": {"temperature": 26, "humidity": 65, "condition": "阴", "wind_speed": 2},
    "成都": {"temperature": 24, "humidity": 70, "condition": "多云", "wind_speed": 1},
    "武汉": {"temperature": -2, "humidity": 75, "condition": "阴", "wind_speed": 2},
    "西安": {"temperature": 23, "humidity": 55, "condition": "晴", "wind_speed": 3}
}

def get_weather(city):
    if city in weather_data:
        data = weather_data[city]
        data["city"] = city
        return data
    else:
        print("暂不支持")

if __name__ == "__main__":
    city = sys.argv[1] if len(sys.argv) > 1 else "北京"
    weather = get_weather(city)
    print(json.dumps(weather, ensure_ascii=False, indent=2))