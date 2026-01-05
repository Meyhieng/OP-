"""
PROBLEM 2: Print HELLO exactly once

Three processes must coordinate to print "HELLO" exactly once:
- Process 1: prints "HE"
- Process 2: prints "LL"
- Process 3: prints "O"

Solution:
Semaphores create a chain of dependencies: P1 → P2 → P3

Semaphores:
- a = 1: Process 1 can start immediately
- b = 0: Process 2 waits for Process 1 to signal
- c = 0: Process 3 waits for Process 2 to signal
"""

import threading
import time


a = threading.Semaphore(1)  
b = threading.Semaphore(0)  
c = threading.Semaphore(0) 

output = []

def process1():
    """Process 1: Prints 'H' and 'E'"""
    a.acquire()
    output.append("H")
    output.append("E")
    print("Process 1: Printed 'HE'")
    b.release()  

def process2():
    """Process 2: Prints 'L' and 'L'"""
    b.acquire()
    output.append("L")
    output.append("L")
    print("Process 2: Printed 'LL'")
    c.release()  

def process3():
    """Process 3: Prints 'O'"""
    c.acquire()
    output.append("O")
    print("Process 3: Printed 'O'")

def main():
    print("=" * 70)
    print("PROBLEM 2: Print HELLO exactly once")
    print("=" * 70)
    print("Three processes coordinate to print 'HELLO'\n")
    

    threads = [
        threading.Thread(target=process1),
        threading.Thread(target=process2),
        threading.Thread(target=process3)
    ]
    
    for t in threads:
        t.start()

    for t in threads:
        t.join()
    
    print("\n" + "=" * 70)
    print(f"Final output: {''.join(output)}")
    print("=" * 70)
    
    print("\n--- Part A: Possible outputs without semaphores ---")
    print("LEHO: YES (if execution order is P2, P3, P1)")
    print("HLOE: YES (if execution order is P1(H), P2(L), P3(O), P1(E))")
    print("LOL:  YES (if only partial execution: P2(L), P3(O), P2(L))")

if __name__ == "__main__":
    main()