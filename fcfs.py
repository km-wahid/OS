# processes = [
#     ["P1", 0, 5],
#     ["P2", 1, 3],
#     ["P3", 2, 2]
# ]

processes = []

n = int(input("Enter number of processes: "))

for i in range(n):

    print("\nProcess", i + 1)

    pid = input("Enter Process ID: ")
    arrival = int(input("Enter Arrival Time: "))
    burst = int(input("Enter Burst Time: "))

    processes.append([pid, arrival, burst])


# Sort by arrival time
processes.sort(key=lambda x: x[1])

current_time = 0

for process in processes:

    pid = process[0]
    arrival = process[1]
    burst = process[2]

    # CPU waits if process arrives later
    if current_time < arrival:
        current_time = arrival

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