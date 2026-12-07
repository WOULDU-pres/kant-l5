class Sensor:
    """학생 제어 코드의 센서 공통 인터페이스."""
    def __init__(self, name, port):
        self.name = name
        self.port = port
        self.is_connected = False

    def connect(self):
        # 여기서 실제 장치를 연결하지 않는다. 이미 만들어진 장치를 읽을 준비 상태로 바꾼다.
        self.is_connected = True

    def _require_connected(self):
        if not self.is_connected:
            raise RuntimeError("connect()를 먼저 호출하세요.")

    def read(self):
        raise NotImplementedError("자식 클래스가 read를 구현해야 합니다.")

class Lidar(Sensor):
    def __init__(self, name, port, device):
        super().__init__(name, port)
        self.device = device

    def read(self):
        self._require_connected()
        return None  # TODO: 이 장치의 read() 결과 반환

class Imu(Sensor):
    def __init__(self, name, port, device):
        super().__init__(name, port)
        self.device = device

    def read(self):
        self._require_connected()
        return None  # TODO: 이 장치의 read() 결과 반환

class Ultrasonic(Sensor):
    # TODO: 생성자, super(), distance 속성, read() 구현
    pass
