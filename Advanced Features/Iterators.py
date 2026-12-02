fruits=("apple","banana","grapes")
itr=iter(fruits) #created iterator from iterable fruits i.e tuple
print(next(itr)) # get next item using next method passing iterator object.
print(next(itr))
print(next(itr))

print("------------------------------------------------------------------------")

my_list=[100,200,300]
my_itr=iter(my_list)
while(True):
    try:
        print(next(my_itr))
    except StopIteration:
        print("End of Iteration")
        break

print("------------------------------------------------------------------------")

my_list1=[10,20,30]
itr1=iter(my_list1)

for i in range(len(my_list1)):
    print(next(itr1))

print("------------------------------------------------------------------------")