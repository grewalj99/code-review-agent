
import time
from dotenv import load_dotenv
load_dotenv()

from code_review_agent.graph import run_review
from code_review_agent.utils.nodes import executor_node, reviewer_node, teacher_node

SAMPLE_CODE = """
def find_duplicates(lst):
    duplicates = []
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in duplicates:
                duplicates.append(lst[i])
    return duplicates
"""

# parallel (actual pipeline) 
start = time.perf_counter()
result = run_review(code=SAMPLE_CODE, language="Python")
parallel_time = time.perf_counter() - start

# sequential (simulated) 
state = {
    "code": SAMPLE_CODE, "language": "Python",
    "executor_report": None, "reviewer_report": None,
    "teacher_report": None, "error": None
}

start = time.perf_counter()
state.update(executor_node(state))
state.update(reviewer_node(state))
state.update(teacher_node(state))
sequential_time = time.perf_counter() - start

reduction = ((sequential_time - parallel_time) / sequential_time) * 100

print(f"Parallel:   {parallel_time:.2f}s")
print(f"Sequential: {sequential_time:.2f}s")
print(f"Reduction:  {reduction:.0f}%")