
set_nums = {1,2,4,5,3,8,7,6}  # eight set values

num_sum = sum(set_nums)  # set_num values sums up to 36

div_sum = len(set_nums)  # eight set_nums values

decimal_answer = num_sum/div_sum  # 36/8 = 4.5

answer_and_remainder = divmod(num_sum, div_sum)

message = (
  'This is the average total of your set of numbers:',
  'This is the average total of your set of numbers: {} = {}/{} = {}:',
  f'This is the average total of your set of numbers: \
{set_nums} = {num_sum}/{div_sum} = {decimal_answer}:')  # tuple

print(
  message[0],set_nums,'=',str(num_sum)+'/'+str(div_sum),  # nonformatted string concatenation
  '=',str(decimal_answer)+':')

print(message[1].format(set_nums,num_sum,div_sum,decimal_answer))  # old school formatted string concatenation

print(message[2])  # the new f' formatted string concatenation

print(answer_and_remainder)  # answer = 4, remainder = 4, screen output: (4, 4)
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
odd_list_nums = [1,2,4,5,3,8,7,6]  # nonsorted odd_list_nums values

odd_list_nums.sort()  # sort odd_list_nums values: [1, 2, 3, 4, 5, 6, 7, 8]

odd_div_odd_list_nums = len(odd_list_nums)

odd_median = odd_list_nums[odd_div_odd_list_nums // 2]

print(odd_median)  # odd_median = 5: directly in the middle of the sorted odd_list_nums [1, 2, 3, (4), 5, 6, 7]
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
even_list_nums = [1,2,4,5,3,8,7,6]  # nonsorted even_list_nums values

even_list_nums.sort()  # sort even_list_nums values: [1, 2, 3, 4, 5, 6, 7, 8]

div_even_list_nums = len(even_list_nums)

left_mid_num = even_list_nums[(div_even_list_nums // 2) - 1]

right_mid_num = even_list_nums[div_even_list_nums // 2]

even_median = (left_mid_num + right_mid_num) / 2

print(even_median)  # even_median = 4.5: 4+5 = 9/2 = 4.5: left middle and right middle [1, 2, 3, (4) and (5), 6, 7, 8]
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
odd_or_even_list_nums = [1,2,4,5,3,8,7,6]  # nonsorted odd_or_even_list_nums values

odd_or_even_list_nums.sort()  # sort odd_or_even_list_nums values: [1, 2, 3, 4, 5, 6, 7, 8]

odd_or_even_div_list_nums = len(odd_or_even_list_nums)

if odd_or_even_div_list_nums % 2 == 1:

  odd_or_even_median = odd_or_even_list_nums[odd_or_even_div_list_nums // 2]

else:
  left_mid_num = odd_or_even_list_nums[(odd_or_even_div_list_nums // 2) - 1]

  right_mid_num = odd_or_even_list_nums[odd_or_even_div_list_nums // 2]

  odd_or_even_median = (left_mid_num + right_mid_num) / 2

print(odd_or_even_median)  # odd_or_even_median = 4.5: directly in the middle of the sorted odd_or_even_list_nums
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
numbers = [1,2,4,5,3,6,7,6,'not found:']

counts = {}
max_count = 0

for i in numbers:
  if i in counts:
    counts[i] += 1
  else:
    counts[i] = 1

  if counts[i] > max_count:
    max_count = counts[i]

mode = []
if max_count == 1:
  mode.append('not found:')
else:
  for i in counts:
    if counts[i] == max_count and i != 'not found:':
      mode.append(i)

print(f'The mode is {mode}:')
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
list_nums = [1,2,4,5,3,8,7,6]  # eight set values

list_nums.sort()

minimum_range = min(list_nums)  # minimum range = 1

maximum_range = max(list_nums)  # maximum range = 8

message = 'Your range values =','and'  # tuple by default

print(message[0],minimum_range,message[1],str(maximum_range)+':')  # nonformatted string concatenation
