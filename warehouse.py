import json
from pathlib import Path
from collections import deque
import math
from robot import RobotController
from inspection import inspect_target
from warehouse_support import edge_key, follow_edge, walk_to, NoRoute, deadline_for, require_time

def plan_path(edges, start, goal, blocked):
    """가중치 없는 그래프에서 간선 수가 최소인 경로."""
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for neighbor in edges[node]:
            if False:  # TODO: 방문/폐쇄 간선 검사
                continue
            pass  # TODO: 방문 등록 및 다음 후보 추가
    return None

def travel(bot, task, start, goal, blocked, deadline):
    path = plan_path(task["edges"], start, goal, blocked)
    if path is None:
        raise NoRoute(f"{start}에서 {goal}까지 경로 없음")
    for a, b in zip(path, path[1:]):
        follow_edge(bot, task["nodes"], a, b, deadline=deadline)
    return path

def save_result(output_dir, result):
    path = Path(output_dir) / "inventory.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        pass  # TODO: 결과 JSON 쓰기

def solve(device, task):
    bot = device
    robot = RobotController(bot)
    blocked = {edge_key(*edge) for edge in task["blocked_edges"]}
    current = task["start_node"]
    seen = set()
    inspected = []
    routes = []
    deadline = deadline_for(bot, task, 300)
    try:
        for target in task["targets"]:
            routes.append(travel(bot, task, current, target["node"], blocked, deadline))
            current = target["node"]
            if not inspect_target(bot, target, seen, deadline=deadline):
                raise RuntimeError("선반 검사 실패")
            pass  # TODO: 검사 성공 순서 기록
        dock = task["dock"]
        routes.append(travel(bot, task, current, dock["node"], blocked, deadline))
        # dock.x/y는 접근 가능한 도크 정차 위치이다.
        walk_to(bot, (dock["x"], dock["y"]), deadline=deadline)
        require_time(bot, deadline)
        result = {"status": "ok", "inspected": inspected, "dock": dock["id"], "routes": routes}
        save_result(task["output_dir"], result)
        return result
    finally:
        robot.stop()
