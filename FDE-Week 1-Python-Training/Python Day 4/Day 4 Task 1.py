#!/usr/bin/env python
# coding: utf-8

# In[6]:


# Week 1 - Day 4 | Second half, Task 1
# Compare two ways of creating a list of squares.
from timeit import timeit


def using_for_loop():
    squares = []
    for number in range(1000):
        squares.append(number ** 2)  # Set a breakpoint here in VS Code.
    return squares


def using_list_comprehension():
    return [number ** 2 for number in range(1000)]


# First, check whether both methods produce the same answer.
loop_result = using_for_loop()
short_result = using_list_comprehension()

print("First five square numbers:", loop_result[:5])
print("Both methods match:", loop_result == short_result)

# %timeit works inside a notebook. For a normal .py file, use timeit.
repetitions = 1000
loop_time = timeit(using_for_loop, number=repetitions)
short_time = timeit(using_list_comprehension, number=repetitions)

print("\nAverage time per run (milliseconds)")
print(f"For loop:            {loop_time / repetitions * 1000:.4f}")
print(f"List comprehension:  {short_time / repetitions * 1000:.4f}")

print("\nWhen I would use each file type:")
print("1. A notebook helps me explore data one step at a time.")
print("2. I use notebooks when I want to display charts beside explanations.")
print("3. I use Python scripts for repeatable tasks and automation.")
print("4. A .py file is easier to run again from the terminal.")


# In[7]:


def using_for_loop():
    squares = []

    for number in range(1000):
        squares.append(number ** 2)

    return squares


# In[8]:


#get_ipython().run_line_magic('timeit', 'using_for_loop()')


# In[9]:


#get_ipython().run_line_magic('timeit', 'using_list_comprehension()')


