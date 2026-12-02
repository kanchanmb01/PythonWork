from Parent import Parent
from GrandParent import GrandParent

class Child(Parent):
    def __init__(self,grandparent_name, parent_name,child_name):
        super().__init__(grandparent_name,parent_name)
        self.child_name=child_name

    def greet_child(self):
       # print("Inside Greet child class")
        print("Hello:", self.child_name)
    
    def full_greeting(self):
      #  return "f{self.greet_granparent()} {self.greet_parent()} {self.greet_child()}"
        self.greet_granparent()
        self.greet_parent()
        self.greet_child()
    
child=Child("GrandPa","papa","child")
child.full_greeting()
child.greet_child()
child.greet_granparent()
print("test",child.grandparent_name)
