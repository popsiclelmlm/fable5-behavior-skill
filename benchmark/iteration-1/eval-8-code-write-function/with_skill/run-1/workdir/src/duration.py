import re

def parse_duration(duration_str):
    """
    解析持续时间字符串，返回总秒数。

    支持的格式: '1h30m'、'90s'、'2h'、'45m' 等

    参数:
        duration_str: 持续时间字符串，例如 '1h30m3s'

    返回:
        总秒数 (int)

    抛出:
        ValueError: 如果输入格式无效
    """
    if not duration_str:
        raise ValueError("Duration string cannot be empty")

    # 使用正则表达式找出所有的数字+单位组合
    pattern = r'(\d+)([hms])'
    matches = re.findall(pattern, duration_str)

    if not matches:
        raise ValueError(f"Invalid duration format: {duration_str}")

    total_seconds = 0
    units = {'h': 3600, 'm': 60, 's': 1}

    for value, unit in matches:
        total_seconds += int(value) * units[unit]

    return total_seconds
