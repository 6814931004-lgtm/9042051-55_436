class Building:
    def __init__(self, buildingCode):
        self._buildingCode = buildingCode
        self._rooms = []

    def __str__(self):
        return f"Building : {self.buildingCode} ({len(self._rooms)} rooms)"

    @property
    def buildingCode(self):
        return self._buildingCode

    @buildingCode.setter
    def buildingCode(self, value):
        self._buildingCode = value

    @property
    def rooms(self):
        return list(self._rooms)

    def addRoom(self, room):
        if room not in self._rooms:
            self._rooms.append(room)
            room.building = self   # ให้ห้องรู้ว่าอยู่อาคารไหน

    def removeRoom(self, room):
        if room in self._rooms:
            self._rooms.remove(room)
            room.building = None

    def listRooms(self):
        for room in self._rooms:
            print(room)
