import math

def front_min(scan):
    """전방 ±30도에서 유효한 최단 거리(m). 없으면 None."""
    valid = []  # TODO 1: enumerate와 조건으로 전방 유효 거리 모으기
    if not valid:
        return None
    return min(valid)

def membership_results(size, queries):
    """list와 set에서 같은 포함 검사 결과를 반환한다."""
    ids_list = list(range(size))
    ids_set = set()  # TODO 2: 목록을 집합으로 변환
    return {"list": [q in ids_list for q in queries],
            "set": [q in ids_set for q in queries]}

def solve(device, task):
    bot = device
    home = ()  # TODO 3: 시작 위치 tuple
    recent = []
    latest = {}
    seen_ids = set()
    for step in range(task["sample_count"]):
        scan = bot.lidar.read()
        imu = bot.imu.read()
        marks = bot.camera.read()
        distance = front_min(scan)
        # TODO 4: 최근 측정값 추가
        pass
        if len(recent) > 10:
            pass  # TODO 4: 오래된 값 제거
        pass  # TODO 5: 최신 센서값 3개 저장
        for mark in marks:
            pass  # TODO 6: 표식 ID 추가
        # 마지막 측정 후에는 움직이지 않는다.
        if step + 1 < task["sample_count"]:
            v = task["turn_speed"]
            bot.drive_wheels(v, -v, duration=task["sample_period_s"])
    bot.stop()
    return {"home": home, "recent": recent, "latest": latest,
            "seen_ids": seen_ids,
            "membership": membership_results(task["membership_size"], task["queries"])}
