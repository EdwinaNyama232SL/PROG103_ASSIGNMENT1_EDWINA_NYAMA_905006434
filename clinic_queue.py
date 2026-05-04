# ============================================================
# PROG103 - PRINCIPLES OF STRUCTURED PROGRAMMING
# Assignment: Clinic Queue Management System (CQMS)
# Faculty of Information and Communication Technology
# Limkokwing University of Creative Technology - Sierra Leone
# SDG Alignment: SDG 3 - Good Health and Well-Being
# ============================================================

# ── Constants ──────────────────────────────────────────────
PRIORITY_HIGH      = 1   # int constant – Emergency
PRIORITY_MEDIUM    = 2   # int constant – Urgent
PRIORITY_NORMAL    = 3   # int constant – Regular
MAX_QUEUE_SIZE     = 50  # int constant – maximum patients allowed

PRIORITY_LABELS = {      # dict constant – maps int to label
    PRIORITY_HIGH   : "EMERGENCY",
    PRIORITY_MEDIUM : "URGENT",
    PRIORITY_NORMAL : "REGULAR"
}

# ── Global data stores ─────────────────────────────────────
queue        = []   # list – active waiting patients (dicts)
served       = []   # list – patients already attended to
ticket_count = 0    # int  – auto-incrementing ticket number


# ================================================================
# FUNCTION 1: Generate a unique ticket number
# ================================================================
def generate_ticket():
    """
    Increments the global ticket counter and returns a
    formatted ticket string e.g. 'TK-001'.
    Demonstrates: global variable, string formatting, data types
    """
    global ticket_count          # global int variable
    ticket_count += 1
    return f"TK-{ticket_count:03d}"   # str: zero-padded ticket


# ================================================================
# FUNCTION 2: Determine priority level from user input
# ================================================================
def get_priority_level(condition):
    """
    Receives a patient condition description (str) and returns
    an int priority level using keyword matching.
    Demonstrates: if/elif/else, string methods, decision structures
    """
    condition = condition.lower().strip()   # str method

    # Emergency keywords
    emergency_keywords = ["chest pain", "unconscious", "bleeding",
                          "accident", "stroke", "heart", "seizure",
                          "difficulty breathing", "fracture"]

    # Urgent keywords
    urgent_keywords    = ["fever", "vomiting", "infection", "injury",
                          "pain", "burn", "wound", "dizziness", "rash"]

    # Check emergency first (highest priority)
    for keyword in emergency_keywords:     # iteration
        if keyword in condition:           # decision
            return PRIORITY_HIGH

    # Then check urgent
    for keyword in urgent_keywords:        # iteration
        if keyword in condition:           # decision
            return PRIORITY_MEDIUM

    # Default to normal
    return PRIORITY_NORMAL


# ================================================================
# FUNCTION 3: Register a new patient into the queue
# ================================================================
def register_patient():
    """
    Collects patient details, assigns a ticket & priority,
    then inserts the patient into the correct queue position.
    Demonstrates: input, loops, decision structures, list operations
    """
    print("\n" + "─" * 50)
    print("  REGISTER NEW PATIENT")
    print("─" * 50)

    # -- Queue capacity check (decision structure)
    if len(queue) >= MAX_QUEUE_SIZE:
        print(f"  [!] Queue is full. Maximum capacity is {MAX_QUEUE_SIZE}.")
        return

    # -- Patient name (str)
    name = input("  Patient Full Name   : ").strip()
    if not name:
        print("  [!] Name cannot be empty.")
        return

    # -- Age with validation loop
    age = None
    while age is None:                          # loop
        try:
            age = int(input("  Patient Age        : "))   # int
            if age <= 0 or age > 120:
                print("  [!] Please enter a valid age (1–120).")
                age = None
        except ValueError:
            print("  [!] Age must be a whole number.")

    # -- Gender (str)
    gender = ""
    while gender not in ["M", "F", "O"]:       # loop + decision
        gender = input("  Gender (M/F/O)     : ").strip().upper()
        if gender not in ["M", "F", "O"]:
            print("  [!] Enter M (Male), F (Female), or O (Other).")

    # -- Condition / complaint
    condition = input("  Condition/Complaint: ").strip()
    if not condition:
        condition = "General checkup"

    # -- Auto-assign ticket and priority
    ticket   = generate_ticket()                       # str
    priority = get_priority_level(condition)           # int
    p_label  = PRIORITY_LABELS[priority]               # str

    # -- Build patient record dict
    patient = {
        "ticket"    : ticket,       # str
        "name"      : name,         # str
        "age"       : age,          # int
        "gender"    : gender,       # str
        "condition" : condition,    # str
        "priority"  : priority,     # int
        "p_label"   : p_label,      # str
        "status"    : "WAITING"     # str
    }

    # -- Insert into queue sorted by priority (lower int = higher priority)
    inserted = False
    for i in range(len(queue)):                # iteration
        if patient["priority"] < queue[i]["priority"]:   # decision
            queue.insert(i, patient)
            inserted = True
            break

    if not inserted:
        queue.append(patient)

    print(f"\n  ✓ Patient registered!")
    print(f"  Ticket  : {ticket}")
    print(f"  Priority: {p_label}")
    print(f"  Position: {queue.index(patient) + 1} in queue")


# ================================================================
# FUNCTION 4: View the full waiting queue
# ================================================================
def view_queue():
    """
    Displays all patients currently in the waiting queue as a
    formatted table sorted by priority.
    Demonstrates: iteration (for loop), output formatting
    """
    print("\n" + "─" * 80)
    print("  CURRENT WAITING QUEUE")
    print("─" * 80)

    if not queue:                               # decision
        print("  Queue is empty. No patients waiting.")
        return

    print(f"  {'POS':<4} {'TICKET':<8} {'NAME':<22} {'AGE':>4} "
          f"{'GENDER':>7} {'PRIORITY':<12} {'CONDITION'}")
    print("  " + "-" * 76)

    for i, p in enumerate(queue, start=1):     # iteration
        print(f"  {i:<4} {p['ticket']:<8} {p['name']:<22} {p['age']:>4} "
              f"  {p['gender']:<6} {p['p_label']:<12} {p['condition']}")

    print("─" * 80)
    print(f"  Total waiting: {len(queue)} patient(s)")


# ================================================================
# FUNCTION 5: Call / serve the next patient
# ================================================================
def call_next_patient():
    """
    Removes the first patient (highest priority) from the queue,
    marks them as SERVED, and moves them to the served[] list.
    Demonstrates: list operations, decision structures
    """
    print("\n" + "─" * 50)
    print("  CALL NEXT PATIENT")
    print("─" * 50)

    if not queue:                               # decision
        print("  [!] No patients in the queue.")
        return

    # Pop from the front (highest priority position)
    patient = queue.pop(0)
    patient["status"] = "SERVED"               # update str field
    served.append(patient)

    print(f"\n  🔔 NOW CALLING:")
    print(f"  Ticket    : {patient['ticket']}")
    print(f"  Name      : {patient['name']}")
    print(f"  Age       : {patient['age']}")
    print(f"  Condition : {patient['condition']}")
    print(f"  Priority  : {patient['p_label']}")
    print(f"\n  Remaining in queue: {len(queue)} patient(s)")


# ================================================================
# FUNCTION 6: Search patient by ticket number
# ================================================================
def search_patient():
    """
    Searches both the active queue and served list by ticket number.
    Demonstrates: iteration, decision structures, nested logic
    """
    print("\n" + "─" * 50)
    print("  SEARCH PATIENT BY TICKET")
    print("─" * 50)

    ticket = input("  Enter Ticket Number (e.g. TK-001): ").strip().upper()
    found  = False

    # Search active queue first
    for p in queue:                             # iteration
        if p["ticket"] == ticket:              # decision
            found = True
            pos   = queue.index(p) + 1
            print(f"\n  ── Patient Found (Currently Waiting) ──")
            print(f"  Ticket    : {p['ticket']}")
            print(f"  Name      : {p['name']}")
            print(f"  Age       : {p['age']}")
            print(f"  Gender    : {p['gender']}")
            print(f"  Condition : {p['condition']}")
            print(f"  Priority  : {p['p_label']}")
            print(f"  Status    : {p['status']}")
            print(f"  Position  : {pos} in queue")
            break

    # If not in queue, search served list
    if not found:
        for p in served:                        # iteration
            if p["ticket"] == ticket:           # decision
                found = True
                print(f"\n  ── Patient Found (Already Served) ──")
                print(f"  Ticket    : {p['ticket']}")
                print(f"  Name      : {p['name']}")
                print(f"  Age       : {p['age']}")
                print(f"  Gender    : {p['gender']}")
                print(f"  Condition : {p['condition']}")
                print(f"  Priority  : {p['p_label']}")
                print(f"  Status    : {p['status']}")
                break

    if not found:
        print(f"  [!] No patient found with ticket: {ticket}")


# ================================================================
# FUNCTION 7: Remove / cancel a patient from the queue
# ================================================================
def remove_patient():
    """
    Cancels and removes a patient from the waiting queue by ticket.
    Demonstrates: iteration, decision, list mutation
    """
    print("\n" + "─" * 50)
    print("  REMOVE / CANCEL PATIENT")
    print("─" * 50)

    ticket = input("  Enter Ticket Number to remove: ").strip().upper()

    for i, p in enumerate(queue):              # iteration
        if p["ticket"] == ticket:             # decision
            confirm = input(
                f"  Remove '{p['name']}' ({ticket}) from queue? (yes/no): "
            ).strip().lower()
            if confirm == "yes":
                queue.pop(i)
                print(f"  ✓ Patient {ticket} removed from the queue.")
            else:
                print("  Removal cancelled.")
            return

    print(f"  [!] Ticket {ticket} not found in the active queue.")


# ================================================================
# FUNCTION 8: Clinic daily summary / statistics
# ================================================================
def clinic_summary():
    """
    Displays a daily statistics report for the clinic session.
    Demonstrates: loops, counters, conditionals, arithmetic
    """
    print("\n" + "─" * 50)
    print("  CLINIC DAILY SUMMARY")
    print("─" * 50)

    total_registered = ticket_count            # int
    total_waiting    = len(queue)              # int
    total_served     = len(served)             # int

    # Count priority breakdown in served list
    emergency_served = 0
    urgent_served    = 0
    regular_served   = 0

    for p in served:                           # iteration
        if p["priority"] == PRIORITY_HIGH:     # decision
            emergency_served += 1
        elif p["priority"] == PRIORITY_MEDIUM:
            urgent_served += 1
        else:
            regular_served += 1

    # Count priority breakdown in waiting queue
    emergency_waiting = 0
    urgent_waiting    = 0
    regular_waiting   = 0

    for p in queue:                            # iteration
        if p["priority"] == PRIORITY_HIGH:     # decision
            emergency_waiting += 1
        elif p["priority"] == PRIORITY_MEDIUM:
            urgent_waiting += 1
        else:
            regular_waiting += 1

    print(f"\n  Total Registered   : {total_registered}")
    print(f"  Currently Waiting  : {total_waiting}")
    print(f"  Total Served       : {total_served}")
    print(f"\n  ── Waiting Breakdown ──")
    print(f"  Emergency Waiting  : {emergency_waiting}")
    print(f"  Urgent Waiting     : {urgent_waiting}")
    print(f"  Regular Waiting    : {regular_waiting}")
    print(f"\n  ── Served Breakdown ──")
    print(f"  Emergency Served   : {emergency_served}")
    print(f"  Urgent Served      : {urgent_served}")
    print(f"  Regular Served     : {regular_served}")

    # Performance assessment (decision structure)
    if total_served == 0:
        efficiency = "No patients served yet"
    elif total_served >= total_waiting:
        efficiency = "Excellent — queue well managed"
    elif total_waiting <= 5:
        efficiency = "Good — queue is manageable"
    else:
        efficiency = "High demand — call more patients"

    print(f"\n  Clinic Status      : {efficiency}")
    print("─" * 50)


# ================================================================
# FUNCTION 9: View served patients log
# ================================================================
def view_served():
    """
    Displays a log of all patients who have already been served.
    Demonstrates: iteration, conditional output
    """
    print("\n" + "─" * 75)
    print("  SERVED PATIENTS LOG")
    print("─" * 75)

    if not served:                             # decision
        print("  No patients have been served yet.")
        return

    print(f"  {'#':<4} {'TICKET':<8} {'NAME':<22} {'AGE':>4} "
          f"{'PRIORITY':<12} {'CONDITION'}")
    print("  " + "-" * 71)

    for i, p in enumerate(served, start=1):   # iteration
        print(f"  {i:<4} {p['ticket']:<8} {p['name']:<22} {p['age']:>4} "
              f"  {p['p_label']:<12} {p['condition']}")

    print("─" * 75)
    print(f"  Total served: {len(served)} patient(s)")


# ================================================================
# FUNCTION 10: Display main menu
# ================================================================
def display_menu():
    """Prints the main menu options. Pure output function."""
    print("\n" + "=" * 50)
    print("    CLINIC QUEUE MANAGEMENT SYSTEM (CQMS)")
    print("    Limkokwing University — Sierra Leone")
    print("    SDG 3: Good Health and Well-Being")
    print("=" * 50)
    print("  [1]  Register New Patient")
    print("  [2]  View Waiting Queue")
    print("  [3]  Call Next Patient")
    print("  [4]  Search Patient by Ticket")
    print("  [5]  Remove / Cancel Patient")
    print("  [6]  View Served Patients Log")
    print("  [7]  Clinic Daily Summary")
    print("  [0]  Exit")
    print("─" * 50)


# ================================================================
# MAIN PROGRAM — Entry point with main event loop
# ================================================================
def main():
    """
    Entry point. Runs the main while loop and routes user choices
    to the correct functions.
    Demonstrates: while loop, if/elif/else, function calls
    """
    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║   Welcome to CQMS — System Starting...  ║")
    print("  ╚══════════════════════════════════════════╝")

    running = True          # bool variable – controls main loop

    while running:          # main loop
        display_menu()
        choice = input("  Select option: ").strip()

        if choice == "1":
            register_patient()
        elif choice == "2":
            view_queue()
        elif choice == "3":
            call_next_patient()
        elif choice == "4":
            search_patient()
        elif choice == "5":
            remove_patient()
        elif choice == "6":
            view_served()
        elif choice == "7":
            clinic_summary()
        elif choice == "0":
            print("\n  Goodbye! CQMS session ended. Stay healthy!")
            running = False         # exit loop
        else:
            print("  [!] Invalid option. Please choose 0–7.")


# ── Program Entry Guard ─────────────────────────────────────
if __name__ == "__main__":
    main()
