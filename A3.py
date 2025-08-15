import array as arr

array = arr.array('i',[1,2,4,3,3,3,5,6,3])
print("Original array: "+str(array))

print("The number of times that 3 appeared it the array is: " +str(array.count(3)))

array.reverse()
print("The array reversed is: ",array)