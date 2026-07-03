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

#multi level

class dad():
    def d_phone(self):
        print ("Dad's phone")

class mom():
    def m_phone(self):
        print ("Mom's phone")

class son(dad,mom):
    def s_phone(self):
        print ("son's phone")

v = son()
v.d_phone()
v.s_phone()
v.m_phone()

#Hierarchical level

class granpa():
    def g_phone(self):
        print ("Granpa's phone")

class dad(granpa):
    def d_phone(self):
        print ("Dad's phone")

class son(dad):
    def s_phone(self):
        print ("son's phone")

v = son()
v.d_phone()
v.s_phone()
v.g_phone()

#multiple level inheritance

class dad():
    def d_phone(self):
        print ("Dad's phone")
class new_property():
    def new_phone(self):
        print ("New phone")
class s1(dad,new_property):
    def s1_phone(self):
        print ("S1's phone")
class s2(dad):
    def s2_phone(self):
        print ("S2's phone")

class s3(dad):
    def s3_phone(self):
        print ("S3's phone")

v = s1()
v.d_phone()
v.s1_phone()
v.new_phone()
v = s2()
v.d_phone()
v.s2_phone()
v = s3()
v.d_phone()
v.s3_phone()

#hybrid inheritance

class dad():
    def d_phone(self):
        print ("Dad's phone")
class mom():
    def m_phone(self):
        print ("Mom's phone")
class s1(dad,mom):
    def s1_phone(self):
        print ("S1's phone")
class s2(dad):
    def s2_phone(self):
        print ("S2's phone")
class s3(dad):
    def s3_phone(self):
        print ("S3's phone")
class s4(s1):
    def s4_phone(self):
        print ("S4's phone")
v = s4()
v.d_phone()
v.s1_phone()
v.m_phone()
v.s4_phone()
