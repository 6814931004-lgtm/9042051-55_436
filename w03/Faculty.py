class Faculty:
    def __init__(self, facultyName):
        self._facultyName = facultyName

    def __str__(self):
        return f"Faculty : {self.facultyName}"

    @property
    def facultyName(self):
        return self._facultyName

    @facultyName.setter
    def facultyName(self, value):
        self._facultyName = value
