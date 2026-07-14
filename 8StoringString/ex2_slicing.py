# Create a variable my_str that stores We are learning Python and it's fun! and

my_str = "We are learning Python and it's fun!"
# Find and display the first character.
first_char = my_str[0]
print(first_char)

# Find and display the character at index 8.
dis_char = my_str[8]
print(dis_char)

# Find and display the last character (using negative indexing).
las_char = my_str[-1]
print(las_char)

# Find word Python using slicing and display it.
sli_txt = my_str[16:22]
print(sli_txt)

# Find word fun using negative slicing and display it.
sli_txt = my_str[-4:-1]
print(sli_txt)

# Find text lrn (i.e. only some part of text learning) and display it.
sli_txt = my_str[7:15:3]
print(sli_txt)

# Reverse the string and display it.
rev_str = my_str[::-1]
print(rev_str)

# Find sub-string that lies from 5th index till end and display it.
sub_string = my_str[5:]
print(sub_string)

# Find sub-string that lies from start till 10th index and display it.
sub_string = my_str[:11]
print(sub_string)