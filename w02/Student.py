class Student:
    def __init__(self, sid, fullname):
        self._sid = sid
        self._fullname = fullname

    def __str__(self):
        return f"{self.sid} {self.fullname}"

    @property
    def sid(self):
        return self._sid

    @sid.setter
    def sid(self, value):
        self._sid = value

    @property
    def fullname(self):
        return self._fullname

    @fullname.setter
    def fullname(self, value):
        self._fullname = value
