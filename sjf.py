# processes = [
#     ["P1", 0, 7],
#     ["P2", 1, 4],
#     ["P3", 2, 1]
# ]
processes = []

n = int(input("Enter number of processes: "))

for i in range(n):

    print("\nProcess", i + 1)

    pid = input("Enter Process ID: ")
    arrival = int(input("Enter Arrival Time: "))
    burst = int(input("Enter Burst Time: "))

    processes.append([pid, arrival, burst])






completed = []
current_time = 0

while len(completed) < len(processes):

    ready_queue = []

    # Find arrived processes
    for process in processes:

        pid, arrival, burst = process

        if arrival <= current_time and pid not in completed:
            ready_queue.append(process)

    # If no process available
    if len(ready_queue) == 0:
        current_time += 1
        continue

    # Select shortest burst time
    ready_queue.sort(key=lambda x: x[2])

    selected = ready_queue[0]

    pid, arrival, burst = selected

    start_time = current_time
    completion_time = start_time + burst

    waiting_time = start_time - arrival
    turnaround_time = completion_time - arrival

    print("Process:", pid)
    print("Start:", start_time)
    print("Completion:", completion_time)
    print("Waiting:", waiting_time)
    print("Turnaround:", turnaround_time)
    print()

    current_time = completion_time

    completed.append(pid)