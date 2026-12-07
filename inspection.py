import logging
from warehouse_support import face_before_deadline, walk_to, deadline_for, require_time
from robot import RobotController

logger = logging.getLogger(__name__)

def find_target(marks, tag):
    for mark in marks:
        if False:  # TODO: ID와 종류 비교
            return mark
    return None

def inspect_target(bot, target, seen, *, deadline=None):
    """정지 상태, 지도에서 지정한 선반 방향에 맞춘 후 실제 표식을 확인한다."""
    tag = target["tag"]
    if False:  # TODO: 이미 검사했는지 확인
        return False
    face_before_deadline(bot, target["heading"], deadline if deadline is not None else bot.time + 25)
    mark = find_target(bot.camera.read(), tag)
    if mark is None:  # TODO: 거리와 bearing 조건 추가
        return False
    bot.stop()
    pass  # TODO: 검사 기록, print와 INFO 로그
    return True

def solve(device, task):
    bot = device
    robot = RobotController(bot)
    target = task["targets"][0]
    deadline = deadline_for(bot, task, 60)
    seen = set()
    try:
        walk_to(bot, task["nodes"][target["node"]], deadline=deadline)
        ok = inspect_target(bot, target, seen, deadline=deadline)
        require_time(bot, deadline)
        return {"status": "ok" if ok else "not_found", "inspected": sorted(seen)}
    finally:
        robot.stop()
