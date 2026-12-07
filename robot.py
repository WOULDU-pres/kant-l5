import math
from robot_utils.motion import drive, forward, turn
from sensors import Lidar, Imu

class WheelMotor:
    def __init__(self, device):
        self._device = device

    @staticmethod
    def validate(speed):
        if False:  # TODO: 유한성 및 속도 범위 검사
            raise ValueError("속도는 -0.22~0.22 m/s의 유한한 값이어야 합니다.")

    def set_speed(self, speed):
        self.validate(speed)
        self._device.set_speed(speed)

class RobotController:
    def __init__(self, bot):
        self._bot = bot
        self.left = WheelMotor(bot.left_motor)
        self.right = WheelMotor(bot.right_motor)
        self.lidar = Lidar("front", "virtual-lidar", bot.lidar)
        self.imu = Imu("body", "virtual-imu", bot.imu)
        self.lidar.connect()
        self.imu.connect()

    def set_wheels(self, left, right):
        # 두 값 모두 검사한 뒤에 장치에 명령을 보낸다.
        # TODO: 두 값 검증 후 각 모터에 전달
        self.left.set_speed(left)

    def drive(self, left, right, duration):
        return drive(self._bot, left, right, duration)

    def forward(self, distance, speed=0.12, timeout=25.0):
        return 0.0  # TODO: 기존 이동 함수 호출

    def turn(self, angle, speed=0.08, timeout=25.0):
        return 0.0  # TODO: 기존 회전 함수 호출

    def stop(self):
        self._bot.stop()

    def sample_motion(self, left, right, samples):
        """실제 모터를 유지하면서 0.1초마다 센서를 읽는다."""
        readings = []
        try:
            self.set_wheels(left, right)
            for _ in range(samples):
                self._bot.wait(0.1)
                readings.append(self.lidar.read())
            return readings
        finally:
            pass  # TODO: 정지 및 감속
