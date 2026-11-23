class Subject:
    def __init__(self, SubjectCode, SubjectName, SubjectUnits):
        self._SubjectCode = SubjectCode
        self._SubjectName = SubjectName
        self._SubjectUnits = SubjectUnits

    def __str__(self):
        return f"Subject : {self.SubjectCode} - {self.SubjectName} ({self.SubjectUnits} units)"

    @property
    def SubjectCode(self):
        return self._SubjectCode

    @SubjectCode.setter
    def SubjectCode(self, value):
        self._SubjectCode = value

    @property
    def SubjectName(self):
        return self._SubjectName

    @SubjectName.setter
    def SubjectName(self, value):
        self._SubjectName = value

    @property
    def SubjectUnits(self):
        return self._SubjectUnits

    @SubjectUnits.setter
    def SubjectUnits(self, value):
        self._SubjectUnits = value
