import re


def parse_duration(duration_str):
    """
    解析形如 '1h30m' 或 '90s' 的时间字符串，返回总秒数。

    支持的单位：
    - h: 小时
    - m: 分钟
    - s: 秒

    Args:
        duration_str: 时间字符串，如 '1h30m', '90s', '1h2m3s'

    Returns:
        int: 总秒数

    Raises:
        ValueError: 如果输入格式无效
    """
    # 检查输入是否为有效格式
    if not duration_str or not re.match(r'^(\d+[hms])+$', duration_str):
        raise ValueError(f"Invalid duration format: {duration_str}")

    # 查找所有的数字+单位组合
    matches = re.findall(r'(\d+)([hms])', duration_str)

    if not matches:
        raise ValueError(f"Invalid duration format: {duration_str}")

    total_seconds = 0

    for value_str, unit in matches:
        value = int(value_str)
        if unit == 'h':
            total_seconds += value * 3600
        elif unit == 'm':
            total_seconds += value * 60
        elif unit == 's':
            total_seconds += value

    return total_seconds
