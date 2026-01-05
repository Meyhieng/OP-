"""
PROBLEM 1: Producer-Consumer with Particle Pairs

Rules to enforce:
1. A producer can only place a particle pair if there are 2 spaces available
2. Particle pairs must be stored consecutively
3. Buffer capacity (100 particles) cannot be exceeded
4. Consumer should only proceed when there are at least 2 particles

Semaphores:
- spaces = 100: tracks available buffer space
- items = 0: tracks number of particles in buffer
- mutex = 1: ensures atomic placement of particle pairs
"""

import threading
import time
import random

particle_buffer = []
BUFFER_SIZE = 100


spaces = threading.Semaphore(BUFFER_SIZE)  
items = threading.Semaphore(0)             
mutex = threading.Semaphore(1)             

def producer(producer_id, num_pairs=3):
    """Producer: creates particle pairs and places them in buffer"""
    for i in range(num_pairs):
        
        p1 = f"P{producer_id}-{i}-1"
        p2 = f"P{producer_id}-{i}-2"
        print(f"Producer {producer_id}: Produced pair [{p1}, {p2}]")
        time.sleep(random.uniform(0.1, 0.3))
        
        
        spaces.acquire()
        spaces.acquire()
        
        
        mutex.acquire()
        particle_buffer.append(p1)
        particle_buffer.append(p2)
        print(f"Producer {producer_id}: Added pair [{p1}, {p2}] | Buffer size: {len(particle_buffer)}")
        mutex.release()
        
        
        items.release()
        items.release()

def consumer(num_pairs=9):
    """Consumer: fetches particle pairs and packages them"""
    for i in range(num_pairs):
        
        items.acquire()
        items.acquire()
        
        
        mutex.acquire()
        p1 = particle_buffer.pop(0)
        p2 = particle_buffer.pop(0)
        print(f"Consumer: Fetched pair [{p1}, {p2}] | Buffer size: {len(particle_buffer)}")
        mutex.release()
        
        
        spaces.release()
        spaces.release()
        
       
        print(f"Consumer: Packaged and shipped pair [{p1}, {p2}]")
        time.sleep(random.uniform(0.05, 0.15))

def main():
    print("=" * 70)
    print("PROBLEM 1: Producer-Consumer with Particle Pairs")
    print("=" * 70)
    print(f"Buffer size: {BUFFER_SIZE} particles")
    print(f"Number of producers: 3")
    print(f"Number of consumers: 1")
    print(f"Each producer creates 3 pairs\n")
    

    producers = [threading.Thread(target=producer, args=(i,)) for i in range(3)]
    

    consumer_thread = threading.Thread(target=consumer)
    

    for p in producers:
        p.start()
    consumer_thread.start()
    

    for p in producers:
        p.join()
    consumer_thread.join()
    
    print("\n" + "=" * 70)
    print("Problem 1 Complete! All particle pairs produced and consumed.")
    print(f"Final buffer size: {len(particle_buffer)}")
    print("=" * 70)

if __name__ == "__main__":
    main()