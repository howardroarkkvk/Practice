class Student:
    # def __init__(self, name):
    #     self.name = name
    name='AI '
    @classmethod
    def from_string(cls, data):
        name = data.split(",")[0]
        return name

if __name__=='__main__':
    # s1=Student("vamshi")
    # t=s1.from_string("Krishna,Vamshi")
    # k=Student.from_string("suresh,kalyadapu")
    # print(k.name)
    print(Student.name)
    k=Student.from_string("suresh,kalyadapu")
    print(k)