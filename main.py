import sys

def round_robin():
    print("")
    print("""██████╗ ██████╗       █████╗ ██╗       ██████╗  ██████╗      ██╗  ██╗███╗   ██╗██╗   ██╗
██╔══██╗██╔══██╗     ██╔══██╗██║      ██╔════╝ ██╔═══██╗      ██║  ██║████╗  ██║██║   ██║
██████╔╝██████╔╝     ███████║██║      ██║  ███╗██║   ██║      ███████║██╔██╗ ██║██║   ██║
██╔══██╗██╔══██╗     ██╔══██║██║      ██║  ██║██║   ██║      ██╔══██║██║╚██╗██║██║   ██║
██║  ██║██║  ██║     ██║  ██║███████╗╚██████╔╝╚██████╔╝      ██║  ██║██║ ╚████║╚██████╔╝
╚═╝  ╚═╝╚═╝  ╚═╝     ╚═╝  ╚═╝╚══════╝ ╚═════╝  ╚═════╝       ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝""")

    state = True
    while state:

        print("'Round Robin' Algorithm Implementation using Python-3")

        while True:
            try:
                firstInp = input("$ Enter Number of Processes: (Press q to quit): ")
                if firstInp.lower() == "q":
                    sys.exit()
                else:
                    n = int(firstInp)

                if n < 0:
                    print("Number of Processes must be a positive integer")
                    continue
                break

            except ValueError:
                print("Number of Processes can only be integer")
        
        while True:
            try:
                quantum_input = input("$ Enter Time Quantum: ")
                quantum = int(quantum_input)
                if quantum <= 0:
                    print("Time quantum must be positive!")
                    continue
                break
            except ValueError:
                print("Please enter a valid integer for quantum!")

        arrival = []
        burst = []
        comp = [0] * n
        waiting = [0] * n
        turn = [0] * n
        response = [-1] * n
        
        prcs = []
        time = 0
        
        for i in range(n):
            while True:
                try:
                    arrivalInput = input(f"$ Enter arrival time for process {i+1}: ")
                    arrivalTime = int(arrivalInput)
                    if arrivalTime < 0:
                        print("Arrival time must be a positive integer")
                        continue
                    break
                except ValueError:
                    print("You have to enter a valid value for arrival time")

            while True:
                try:
                    burstInput = input(f"$ Enter burst time for process {i+1}: ")
                    burstTime = int(burstInput)
                    if burstTime <= 0:
                        print("Burst time must be a positive integer")
                        continue
                    break
                except ValueError:
                    print("You have to enter a valid value for burst time")

            arrival.append(arrivalTime)
            burst.append(burstTime)
            prcs.append([i, arrivalTime, burstTime, burstTime])
            
        remainTime = [p[3] for p in prcs]
        
        finished = 0
        queue = []
        
        while finished < n:
            for i in range(n):
                if arrival[i] <= time and remainTime[i] > 0 and i not in queue:
                    queue.append(i)

            if not queue:
                time += 1
                continue

            curr = queue.pop(0)
            
            if response[curr] == -1:
                response[curr] = time - arrival[curr]
            
            exec_time = min(quantum, remainTime[curr])
            
            remainTime[curr] -= exec_time
            time += exec_time
            
            for i in range(n):
                if arrival[i] <= time and remainTime[i] > 0 and i not in queue and i != curr:
                    queue.append(i)

            if remainTime[curr] == 0:
                comp[curr] = time
                turn[curr] = comp[curr] - arrival[curr]
                waiting[curr] = turn[curr] - burst[curr]
                finished += 1
            else:
                queue.append(curr)

        avgWaiting = sum(waiting) / n
        avgTurn = sum(turn) / n
        avgResp = sum(response) / n

        print("")
        for i in range(n):
            print(f"Waiting Time for Process {i+1}     : {waiting[i]}")
            print("═" * 40)
            print(f"Turnaround time for Process {i+1} : {turn[i]}")
            print("═" * 40)
            print(f"Response Time for Process {i+1}   : {response[i]}") 
            print("═" * 40)
            
        print(f"Average Waiting time : {avgWaiting}")
        print("_" * 40)
        print(f"Average Turnaround time: {avgTurn}")
        print("_" * 40)
        print(f"Average Response time: {avgResp}")
        print("_" * 40)
        
        break


if __name__ == "__main__":
    round_robin()