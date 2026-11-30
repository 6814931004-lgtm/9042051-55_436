class Room:
    def __init__(self, roomCode, building=None):
        self._roomCode = roomCode
        self._building = None
        if building is not None:
            self.building = building

    def __str__(self):
        if self._building is not None:
            return f"Room : {self.roomCode} (Building {self._building.buildingCode})"
        return f"Room : {self.roomCode}"

    @property
    def roomCode(self):
        return self._roomCode

    @roomCode.setter
    def roomCode(self, value):
        self._roomCode = value

    @property
    def building(self):
        return self._building

    @building.setter
    def building(self, value):
        # ย้ายห้องออกจากอาคารเดิม แล้วเพิ่มเข้าอาคารใหม่ (ความสัมพันธ์สองทาง)
        if self._building is value:
            return
        oldBuilding = self._building
        self._building = value
        if oldBuilding is not None:
            oldBuilding.removeRoom(self)
        if value is not None:
            value.addRoom(self)
