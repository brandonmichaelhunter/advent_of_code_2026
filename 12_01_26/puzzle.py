import pandas as pd
import math
###########################################################
## Advent of Code 2026 - Day 1: Dusty Shed
## Puzzle 1 - Three Most Common IDs
## Date: 12/01/26
## Description: Find the three most common IDs in the list_of_ids.txt file and multiply them together.  
##########################################################
# read list_of_ids.txt file into a local list

list_of_ids = []
with open('list_of_ids.txt', 'r') as file:
     list_of_ids = [line.strip() for line in file.readlines()]
print('Find the three most common IDs in the list_of_ids.txt file.')
data_frame = pd.DataFrame(sorted(list_of_ids), columns=['ID'])
top_three_ids = data_frame['ID'].value_counts().head(3)     
# print to screen.
print('------------------------------------')
print('The three most common IDs are:')
print(top_three_ids.index[0], top_three_ids.iat[0])
print(top_three_ids.index[1], top_three_ids.iat[1])
print(top_three_ids.index[2], top_three_ids.iat[2])
answer = int(top_three_ids.index[0]) * int(top_three_ids.index[1]) * int(top_three_ids.index[2])
print('The product of the three most common IDs is:', answer)

top_three_least_common_ids = data_frame['ID'].value_counts().tail(3)     
# print to screen.
print('------------------------------------')
print('The three least common IDs are:')
print(top_three_least_common_ids.index[0], top_three_least_common_ids.iat[0])
print(top_three_least_common_ids.index[1], top_three_least_common_ids.iat[1])
print(top_three_least_common_ids.index[2], top_three_least_common_ids.iat[2])
answer = int(top_three_least_common_ids.index[0]) * int(top_three_least_common_ids.index[1]) * int(top_three_least_common_ids.index[2])
print('The product of the three least common IDs is:', answer)