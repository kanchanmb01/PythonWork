from User import User
class Student(User):
     def __init__(self,name,course):
        super().__init__(name)
        self.course=course

     def enroll_course(self):
         return "f{self.name}, opted for {self.course}"
         
