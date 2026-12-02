class EvenNumber:
    def __iter__(self):
        self.num=2
        return self
    
    def __next__(self):
        if(self.num<10):
           x=self.num
           self.num+=2
        return x
    
even=EvenNumber()
even_itr=iter(even)
while(True):
    try:
        print(next(even_itr))
    except:
        print("End of iteration")
        break
