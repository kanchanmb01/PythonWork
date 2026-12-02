#Define a class that course details
class Course:
    courseAbbr=None
    courseName=None
    courseTech=None
    startDate=None
    fees=None
    venue=None

    def __init__(self,courseAbbr,courseName,courseTech,startDate,fees,venue):
        self.courseAbbr=courseAbbr
        self.courseName=courseName
        self.courseTech=courseTech
        self.startDate=startDate
        self.fees=fees
        self.venue=venue

    def __str__(self):
        res="Abbr:",self.courseAbbr+"\t Name:",self.courseName, "\t Tech:",self.courseTech
        res+="\t StartDate:",self.startDate,"\t fees:",self.fees,"\t Venue:",self.venue
        return res
        

