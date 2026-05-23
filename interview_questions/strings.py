from timeit import default_timer as timer

my_string = 'How,are,you,doing'
my_list = my_string.split(',')
print(my_list)
new_string = ''.join(my_list)
print(new_string)

start = timer()
my_string = ''.join(my_list)
stop = timer()
print(stop-start)

# format
var = 3.1234567
var2 = 6
my_string = "the variable is {:.2f} and {}".format(var,var2)
print(my_string)

# f string
var = 3.1234567
var2 = 6
my_string = f"the variable is {var*2} and {var2}"
print(my_string)