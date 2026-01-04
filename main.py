from classes import Task, OrderBook

def print_commands():
    """Print available commands with explanations."""
    print("commands: 0 exit, 1 add order, 2 list finished tasks, 3 list unfinished tasks, 4 mark task as finished, 5 programmers, 6 status of programmer")

def main():
    orders = OrderBook()
    
    while True:
        try:
            print_commands()
            print()
            command_input = input().strip()
            if not command_input:
                print("erroneous input")
                continue
            
            parts = command_input.split()
            if not parts:
                print("erroneous input")
                continue
            
            command = parts[0]
            
            if command == "0":
                break
            elif command == "1":
                # add order
                print(f"command: {command}")
                try:
                    description = input("description: ").strip()
                    if not description:
                        print("erroneous input")
                        continue
                    programmer_workload = input("programmer and workload estimate: ").strip()
                    if not programmer_workload:
                        print("erroneous input")
                        continue
                    workload_parts = programmer_workload.split()
                    if len(workload_parts) != 2:
                        print("erroneous input")
                        continue
                    programmer = workload_parts[0]
                    hours = int(workload_parts[1])
                    orders.add_order(description, programmer, hours)
                    print("added!")
                except (ValueError, IndexError):
                    print("erroneous input")
            elif command == "2":
                # list finished tasks
                print(f"command: {command}")
                finished = orders.finished_orders()
                if not finished:
                    print("no finished tasks")
                else:
                    for task in finished:
                        print(task)
            elif command == "3":
                # list unfinished tasks
                print(f"command: {command}")
                unfinished = orders.unfinished_orders()
                if not unfinished:
                    print("no unfinished tasks")
                else:
                    for task in unfinished:
                        print(task)
            elif command == "4":
                # mark task as finished
                print(f"command: {command}")
                try:
                    task_id_input = input("id: ").strip()
                    if not task_id_input:
                        print("erroneous input")
                        continue
                    task_id = int(task_id_input)
                    orders.mark_finished(task_id)
                    print("marked as finished")
                except (ValueError, IndexError):
                    print("erroneous input")
            elif command == "5":
                # programmers
                print(f"command: {command}")
                programmers = orders.programmers()
                if not programmers:
                    print("no programmers")
                else:
                    for programmer in programmers:
                        print(programmer)
            elif command == "6":
                # status of programmer
                print(f"command: {command}")
                try:
                    programmer_name = input("programmer: ").strip()
                    if not programmer_name:
                        print("erroneous input")
                        continue
                    status = orders.status_of_programmer(programmer_name)
                    finished_count, unfinished_count, finished_hours, unfinished_hours = status
                    print(f"tasks: finished {finished_count} not finished {unfinished_count}, hours: done {finished_hours} scheduled {unfinished_hours}")
                except ValueError:
                    print("erroneous input")
            else:
                print("erroneous input")
        except EOFError:
            break
        except Exception:
            print("erroneous input")

if __name__ == "__main__":
    print("Example from Part 1:--------------------------------")
    t1 = Task("program hello world", "Eric", 3)
    print(t1.id, t1.description, t1.programmer, t1.workload)
    print(t1)
    print(t1.is_finished())
    t1.mark_finished()
    print(t1)
    print(t1.is_finished())

    t2 = Task("program webstore", "Adele", 10)
    t3 = Task("program mobile app for workload accounting", "Eric", 25)
    print(t2)
    print(t3)

    print("Example from Part 2:--------------------------------")
    Task._id_counter = 0
    orders = OrderBook()
    orders.add_order("program webstore", "Adele", 10)
    orders.add_order("program mobile app for workload accounting", "Eric", 25)
    orders.add_order("program app for practising mathematics", "Adele", 100)
    
    for order in orders.all_orders():
        print(order)
    
    print()
    
    for programmer in orders.programmers():
        print(programmer)
    
    print("Example from Part 4:--------------------------------")
    Task._id_counter = 0
    orders2 = OrderBook()
    orders2.add_order("program webstore", "Adele", 10)
    orders2.add_order("program mobile app for workload accounting", "Eric", 25)
    orders2.add_order("program app for practising mathematics", "Adele", 100)
    
    orders2.mark_finished(1)
    orders2.mark_finished(2)
    
    for order in orders2.all_orders():
        print(order)

    print("Example from Part 5:--------------------------------")
    Task._id_counter = 0
    orders3 = OrderBook()
    orders3.add_order("program webstore", "Adele", 10)
    orders3.add_order("program mobile app for workload accounting", "Adele", 25)
    orders3.add_order("program app for practising mathematics", "Adele", 100)
    orders3.add_order("program the next facebook", "Eric", 1000)
    
    orders3.mark_finished(1)
    orders3.mark_finished(2)
    
    status = orders3.status_of_programmer("Adele")
    print(status)
    
    Task._id_counter = 0
    print("--------------------------------")
    print("Starting interactive program:")
    print("--------------------------------")
    main()
    