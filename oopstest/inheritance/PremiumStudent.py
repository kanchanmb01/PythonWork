from Student import Student
class PremiumStudent(Student):
     def __init__(self,name,course,subscription_fee):
        super().__init__(name,course)
        self.subscription_fee=subscription_fee

     def access_premium_content(self):
         self.login()
         self.enroll_course()
         print({PremiumStudent.name} opted with subscription fees as {self.subscription_fee})
         return "f {PremiumStudent.name} opted with subscription fees as {self.subscription_fee}"


premStudent=PremiumStudent("Kanchan","Java FSD",3000)
print(premStudent.access_premium_content())

         
