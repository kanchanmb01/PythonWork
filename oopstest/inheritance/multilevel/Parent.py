from GrandParent import GrandParent
class Parent(GrandParent):
    def __init__(self,grandparent_name,parent_name):
        super().__init__(grandparent_name)
        self.parent_name=parent_name

    def greet_parent(self):
        #print("Inside Greet parent class")
        print("Hello:", self.parent_name)
