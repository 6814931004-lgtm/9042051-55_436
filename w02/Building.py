class Building:
    def __init__(self, BuildingCode):
        self._BuildingCode = BuildingCode
        self._Rooms = []

    def __str__(self):
        return f"Building : {self.BuildingCode} ({len(self._Rooms)} rooms)"

    @property
    def BuildingCode(self):
        return self._BuildingCode

    @BuildingCode.setter
    def BuildingCode(self, value):
        self._BuildingCode = value

    @property
    def Rooms(self):
        return list(self._Rooms)

    @Rooms.setter
    def Rooms(self, rooms):
        for room in list(self._Rooms):
            self.removeRoom(room)
        for room in rooms:
            self.addRoom(room)

    def addRoom(self, room):
        if room not in self._Rooms:
            self._Rooms.append(room)
            room.building = self   # ให้ห้องรู้ว่าอยู่อาคารไหน

    def removeRoom(self, room):
        if room in self._Rooms:
            self._Rooms.remove(room)
            room.building = None

    def listRooms(self):
        for room in self._Rooms:
            print(room)
