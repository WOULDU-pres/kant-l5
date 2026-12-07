from sensors import Sensor, Lidar, Imu, Ultrasonic

def solve(device, task):
    bot = device
    sensors = [Lidar(task["names"][0], task["ports"][0], bot.lidar),
               Imu(task["names"][1], task["ports"][1], bot.imu),
               Ultrasonic(task["names"][2], task["ports"][2], task["ultrasonic_distance"])]
    readings = {}
    # 같은 호출을 3종에 적용한다. 종류별 if문은 필요 없다.
    for s in sensors:
        pass  # TODO: 연결 준비
        value = None  # TODO: 공통 read 호출
        readings[s.name] = value
        print(f"READ {s.name}")
    return {"readings": readings,
            "connected": [s.is_connected for s in sensors],
            "ports": [s.port for s in sensors]}
