class student:
    def __init__(self , rollno , name ):
        self.rollno=rollno
        self.name=name
        self.__marks=0

    def display(self):
        print("Name:" , self.name )
        print("rollno:", self.rollno)

    def set_marks(self,marks):
        self.__marks=marks

    def get_marks(self):
        return self.__marks
s1= student(101 ,"Yash")
s2= student(102 ,"John")
s3= student(103 ,"Rohit")

s1.set_marks(85)
s2.set_marks(90)
s3.set_marks(95)

print("Yash marks:", s1.get_marks())
print("John marks:", s2.get_marks())
print("Rohit marks:", s3.get_marks())




