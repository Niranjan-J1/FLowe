import time 
import sys 


def main():
    try:
        while True:
            print("doing some work")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Time done")

