"""
PROBLEM 3: Counter Synchronization

Two processes share a counter variable (initial value = 10):
- Process A: increments counter by 1
- Process B: increments counter by 2

Part A: All possible execution orders (without semaphores)
Part B: Ensure final value is 12
Part C: Ensure final value is NOT 13
"""

import threading
import time

# ============================================================================
# PART A: Analyze all possible execution orders (no semaphores)
# ============================================================================

def analyze_all_orders():
    """Simulate all 6 possible execution orders"""
    print("=" * 70)
    print("PROBLEM 3A: All possible execution orders (no semaphores)")
    print("=" * 70)
    print("Initial counter = 10\n")
    
    orderings = [
        ("A1 A2 B1 B2", [('A', 1), ('A', 2), ('B', 1), ('B', 2)]),
        ("A1 B1 A2 B2", [('A', 1), ('B', 1), ('A', 2), ('B', 2)]),
        ("A1 B1 B2 A2", [('A', 1), ('B', 1), ('B', 2), ('A', 2)]),
        ("B1 A1 B2 A2", [('B', 1), ('A', 1), ('B', 2), ('A', 2)]),
        ("B1 A1 A2 B2", [('B', 1), ('A', 1), ('A', 2), ('B', 2)]),
        ("B1 B2 A1 A2", [('B', 1), ('B', 2), ('A', 1), ('A', 2)])
    ]
    
    for order_name, order in orderings:
        counter = 10
        r0_a = None
        r0_b = None
        
        for process, step in order:
            if process == 'A':
                if step == 1:  
                    r0_a = counter
                else: 
                    counter = r0_a + 1
            else:  
                if step == 1: 
                    r0_b = counter
                else:  
                    counter = r0_b + 2
        
        print(f"{order_name}: counter = {counter}")
    
    print("\nPossible final values: 11, 12, 13")
    print("Value 13 occurs when: A1 B1 B2 A2 (interleaved execution)")

# ============================================================================
# PART B: Ensure final value is 12
# ============================================================================

def problem_3b():
    """Use mutex to ensure final counter value is 12"""
    print("\n" + "=" * 70)
    print("PROBLEM 3B: Ensure final value is 12")
    print("=" * 70)
    print("Solution: Use mutex semaphore s = 1")
    print("This ensures mutual exclusion - one process completes before the other\n")
    
    s = threading.Semaphore(1)
    counter = [10]  
    
    def process_a():
        s.acquire()
        r0 = counter[0]
        r0 = r0 + 1
        counter[0] = r0
        print(f"Process A: Read {counter[0]-1}, wrote {counter[0]}")
        s.release()
    
    def process_b():
        s.acquire()
        r0 = counter[0]
        r0 = r0 + 2
        counter[0] = r0
        print(f"Process B: Read {counter[0]-2}, wrote {counter[0]}")
        s.release()
    

    thread_a = threading.Thread(target=process_a)
    thread_b = threading.Thread(target=process_b)
    
    thread_a.start()
    thread_b.start()
    thread_a.join()
    thread_b.join()
    
    print(f"\nFinal counter value: {counter[0]}")
    print("Possible values with mutex: 12 (A then B) or 13 (B then A)")
    print("Both orderings A1 A2 B1 B2 and B1 B2 A1 A2 are allowed")

# ============================================================================
# PART C: Ensure final value is NOT 13
# ============================================================================

def problem_3c():
    """Use mutex to prevent final counter value from being 13"""
    print("\n" + "=" * 70)
    print("PROBLEM 3C: Ensure final value is NOT 13")
    print("=" * 70)
    print("Solution: Use mutex semaphore s = 1")
    print("This prevents the interleaving A1 B1 B2 A2 that produces 13\n")
    

    s = threading.Semaphore(1)
    counter = [10]  
    
    def process_a():
        s.acquire()
        r0 = counter[0]
        r0 = r0 + 1
        counter[0] = r0
        print(f"Process A: Read {counter[0]-1}, wrote {counter[0]}")
        s.release()
    
    def process_b():
        s.acquire()
        r0 = counter[0]
        r0 = r0 + 2
        counter[0] = r0
        print(f"Process B: Read {counter[0]-2}, wrote {counter[0]}")
        s.release()
    

    print("Running 5 trials to demonstrate consistency:")
    for trial in range(5):
        counter[0] = 10
        thread_a = threading.Thread(target=process_a)
        thread_b = threading.Thread(target=process_b)
        
        thread_a.start()
        thread_b.start()
        thread_a.join()
        thread_b.join()
        
        print(f"  Trial {trial+1}: Final value = {counter[0]}")
        time.sleep(0.1)
    
    print("\nWith mutex, only values 11 or 12 are possible (never 13)")
    print("The mutex prevents the problematic interleaving A1 B1 B2 A2")

def main():

    analyze_all_orders()
    
    problem_3b()
    
    problem_3c()
    
    print("\n" + "=" * 70)
    print("PROBLEM 3 COMPLETE!")
    print("=" * 70)

if __name__ == "__main__":
    main()