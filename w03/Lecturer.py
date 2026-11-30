class Lecturer:
    def __init__(self, LecturerFullname):
        self._LecturerFullname = LecturerFullname

    def __str__(self):
        return f"Lecturer : {self.LecturerFullname}"

    @property
    def LecturerFullname(self):
        return self._LecturerFullname

    @LecturerFullname.setter
    def LecturerFullname(self, value):
        self._LecturerFullname = value
