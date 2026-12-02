from Course import Course

class Participant(Course):
    enrollNo=None
    fullName=None
    gender=None
    contactNo=None
    
    def __init__(self,courseAbbr,courseName,courseTech,startDate,fees,venue,enrollNo,fullName,gender,contactNo):
        super().__init__(courseAbbr,courseName,courseTech,startDate,fees,venue)
        self.enrollNo=enrollNo
        self.fullName=fullName
        self.gender=gender
        self.contactNo=contactNo

    def show(self):
         res="Abbr:",self.courseAbbr+"\t Name:",self.courseName, "\t Tech:",self.courseTech
         res+="\t StartDate:",self.startDate,"\t fees:",str(self.fees),"\t Venue:",self.venue
         res+="\t enrollNo:",str(self.enrollNo),"\tfullName:",self.fullName,"\t gender:",self.gender,"\t contactNo:",str(self.contactNo)
         return res

partObj=Participant("JFSD","Java","Java devlopment","05 Jan 2026",50000,"Pune",102,"Xyz","Female",12345666)
print(partObj.show())

        
        
        

