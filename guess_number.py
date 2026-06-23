# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    guess_number.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gerramir <gerramir@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/06/23 13:26:51 by gerramir          #+#    #+#              #
#    Updated: 2026/06/23 13:50:20 by gerramir         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import random
secret = random.randint(0,100)
count = 0

num = int(input("I picked a number from 0 to 100\nfind it!, if you can ;)\n"))

if num == secret:
	print("Wow 1st try!, Bravo!<3")
while (num != secret):
	if (num < secret):
		num = int(input("its more babes!\n"))
		count = count + 1
	elif (num > secret):
		num = int(input("its less darling dear!\n"))
		count = count + 1
print (f"yes, finally you got it at the {count} try!")
