#Single inherirance

class dad():
    def d_phone(self):
        print ("Dad's phone")

class son(dad):
    def s_phone(self):
        print ("son's phone")

v = son()
v.d_phone()
v.s_phone()