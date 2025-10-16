import array as arr
num = arr.array('i',[1,3,5,3,7,9,3])
print("original array:"+str(num))
print("count:"+str(num.count(3)))
num.reverse()
print("reverse:",str(num))