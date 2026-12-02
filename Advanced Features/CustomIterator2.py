class TenNumbers:
    def __iter__(self):
        self.num=1
        return self
    
    def __next__(self):
        if(self.num<=10):
            val=self.num
            self.num+=1
            return val
        else:
            raise StopIteration
         
        
ten_num=TenNumbers()
num_itr=iter(ten_num)
print(next(num_itr))
print(next(num_itr))

    