# 🏥 Clinic Queue Management System (CQMS)

**Course:** PROG103 — Principles of Structured Programming
**Faculty:** Information and Communication Technology
**University:** Limkokwing University of Creative Technology — Sierra Leone
**SDG Alignment:** SDG 3 — Good Health and Well-Being

---

## 📋 Table of Contents

1. [About the System](#about-the-system)
2. [Prerequisites](#prerequisites)
3. [Running the Program](#running-the-program)
4. [Using the System](#using-the-system)
5. [Priority System Explained](#priority-system-explained)
6. [Setting Up GitHub](#setting-up-github)
7. [Deploying to GitHub](#deploying-to-github)
8. [Submission Checklist](#submission-checklist)

---

## 1. About the System

The **Clinic Queue Management System (CQMS)** is a terminal-based Python application that manages patient queues in a clinic setting. It automatically assigns priority levels based on the patient's condition, ensuring that emergency cases are always attended to first.

The system supports:
- Patient registration with auto-generated ticket numbers
- Smart priority detection (Emergency / Urgent / Regular)
- Queue management — view, call, search, and remove patients
- A served patients log and daily clinic statistics

This system is aligned with **UN SDG 3: Good Health and Well-Being**, promoting efficient and fair healthcare access in communities like Sierra Leone.

---

## 2. Prerequisites

Before running the program, make sure you have the following installed:

- **Python 3.x** — [Download here](https://www.python.org/downloads/)
- **Git** — [Download here](https://git-scm.com/downloads)
- **A GitHub account** — [Sign up here](https://github.com)
- **VS Code (recommended IDE)** — [Download here](https://code.visualstudio.com)

To confirm they are installed, open your terminal and run:

```bash
python --version
git --version
```

Both should print version numbers. If either fails, install using the links above.

> **Note:** No extra Python libraries are needed. CQMS runs on pure Python 3.

---

## 3. Running the Program

### Step 1 — Save the file

Save `clinic_queue.py` into a dedicated folder on your computer. Example:

```
C:\Users\YourName\Documents\PROG103_Assignment\clinic_queue.py
```

### Step 2 — Open your terminal

- **Windows:** Press `Win + R` → type `cmd` → press Enter
- **VS Code:** Click `Terminal` in the top menu → `New Terminal`
- **Mac / Linux:** Open the Terminal app

### Step 3 — Navigate to your project folder

```bash
cd Documents/PROG103_Assignment
```

### Step 4 — Run the program

```bash
python clinic_queue.py
```

> If that does not work, try:
> ```bash
> python3 clinic_queue.py
> ```

### Step 5 — What you will see

The welcome banner and main menu will appear:

```
  ╔══════════════════════════════════════════╗
  ║   Welcome to CQMS — System Starting...  ║
  ╚══════════════════════════════════════════╝

==================================================
    CLINIC QUEUE MANAGEMENT SYSTEM (CQMS)
    Limkokwing University — Sierra Leone
    SDG 3: Good Health and Well-Being
==================================================
  [1]  Register New Patient
  [2]  View Waiting Queue
  [3]  Call Next Patient
  [4]  Search Patient by Ticket
  [5]  Remove / Cancel Patient
  [6]  View Served Patients Log
  [7]  Clinic Daily Summary
  [0]  Exit
--------------------------------------------------
  Select option:
```

Type a number and press **Enter** to select any option.

---

## 4. Using the System

### Option 1 — Register New Patient

Select `1` and fill in the patient details when prompted:

```
  Patient Full Name   : Aminata Koroma
  Patient Age         : 34
  Gender (M/F/O)      : F
  Condition/Complaint : chest pain
```

The system will automatically assign a ticket number and priority:

```
  ✓ Patient registered!
  Ticket  : TK-001
  Priority: EMERGENCY
  Position: 1 in queue
```

### Option 2 — View Waiting Queue

Select `2` to see a full table of all patients currently waiting, sorted from highest to lowest priority:

```
  POS  TICKET   NAME                    AGE  GENDER  PRIORITY     CONDITION
  -------------------------------------------------------------------------
  1    TK-001   Aminata Koroma           34      F   EMERGENCY    chest pain
  2    TK-003   Ibrahim Sesay            22      M   URGENT       fever
  3    TK-002   Fatmata Bangura          45      F   REGULAR      general checkup
```

### Option 3 — Call Next Patient

Select `3` to serve the next patient in line (always the highest priority):

```
  🔔 NOW CALLING:
  Ticket    : TK-001
  Name      : Aminata Koroma
  Condition : chest pain
  Priority  : EMERGENCY

  Remaining in queue: 2 patient(s)
```

The patient is removed from the queue and moved to the Served log automatically.

### Option 4 — Search Patient by Ticket

Select `4` and enter a ticket number to find a patient in either the waiting queue or the served log:

```
  Enter Ticket Number (e.g. TK-001): TK-002
```

The system will display the full patient record and their current status.

### Option 5 — Remove / Cancel Patient

Select `5` to cancel and remove a patient from the waiting queue by their ticket number. The system will ask for confirmation before deleting.

### Option 6 — View Served Patients Log

Select `6` to see a complete list of all patients who have already been called and attended to during this session.

### Option 7 — Clinic Daily Summary

Select `7` to view a statistics report for the current session:

```
  Total Registered   : 5
  Currently Waiting  : 2
  Total Served       : 3

  ── Waiting Breakdown ──
  Emergency Waiting  : 1
  Urgent Waiting     : 1
  Regular Waiting    : 0

  ── Served Breakdown ──
  Emergency Served   : 1
  Urgent Served      : 1
  Regular Served     : 1

  Clinic Status      : Good — queue is manageable
```

### Option 0 — Exit

Select `0` to close the system gracefully.

---

## 5. Priority System Explained

When you enter a patient's condition, the system **automatically detects the priority level** using keyword matching — you do not need to select it manually.

| Priority | Label | Example Conditions |
|----------|-------|--------------------|
| 🔴 Level 1 | EMERGENCY | chest pain, unconscious, bleeding, stroke, seizure, accident, fracture, difficulty breathing |
| 🟡 Level 2 | URGENT | fever, vomiting, pain, burn, wound, infection, dizziness, rash, injury |
| 🟢 Level 3 | REGULAR | general checkup, follow-up, or anything not matching above keywords |

**Emergency patients are always placed at the front of the queue**, regardless of when they registered. This ensures life-threatening cases are never delayed.

---

## 6. Setting Up GitHub

### Step 1 — Create a GitHub Account

Go to [https://github.com](https://github.com) and sign up for a free account if you do not have one.

### Step 2 — Create a New Repository

1. Log in to GitHub
2. Click the **+** icon (top right) → **New repository**
3. Name your repository exactly as required by the assignment brief:

```
PROG103_Assignment1_YourName_YourStudentID
```

Example:
```
PROG103_Assignment1_AminataKoroma_LUC2024022
```

4. Set it to **Public**
5. Do **NOT** tick "Add a README file" (you already have one)
6. Click **Create repository**

Copy the repository URL shown on the next page. It will look like:

```
https://github.com/yourusername/PROG103_Assignment1_YourName_YourID.git
```

### Step 3 — Configure Git on Your Computer

Open your terminal and set your identity (only needs to be done once):

```bash
git config --global user.name "Your Full Name"
git config --global user.email "your.email@example.com"
```

---

## 7. Deploying to GitHub

Run these commands **one by one** in your terminal from inside your project folder.

### Step 1 — Initialise a local Git repository

```bash
git init
```

Expected output:
```
Initialized empty Git repository in .../PROG103_Assignment/.git/
```

### Step 2 — Add your files to staging

```bash
git add clinic_queue.py README.md
```

Or to add everything in the folder at once:

```bash
git add .
```

### Step 3 — Check the status

```bash
git status
```

Expected output:
```
On branch main

No commits yet

Changes to be committed:
        new file:   README.md
        new file:   clinic_queue.py
```

> 📸 **Take a screenshot of this output** — required for your hardcopy submission.

### Step 4 — Commit your files

```bash
git commit -m "Initial commit: PROG103 Assignment 1 - Clinic Queue Management System"
```

Expected output:
```
[main (root-commit) f3a1b2c] Initial commit: PROG103 Assignment 1 - Clinic Queue Management System
 2 files changed, 280 insertions(+)
 create mode 100644 README.md
 create mode 100644 clinic_queue.py
```

> 📸 **Take a screenshot of this output** — required for your hardcopy submission.

### Step 5 — Link your local repository to GitHub

Paste your repository URL from the GitHub setup step:

```bash
git remote add origin https://github.com/yourusername/PROG103_Assignment1_YourName_YourID.git
```

### Step 6 — Rename the branch to main

```bash
git branch -M main
```

### Step 7 — Push your code to GitHub

```bash
git push -u origin main
```

Enter your GitHub username and password (or personal access token) when prompted.

Expected output:
```
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Writing objects: 100% (4/4), done.
To https://github.com/yourusername/PROG103_Assignment1_YourName_YourID.git
 * [new branch]      main -> main
```

> 📸 **Take a screenshot of this output** — required for your hardcopy submission.

### Step 8 — Verify on GitHub

Open your browser, go to your repository URL, and confirm that both `clinic_queue.py` and `README.md` are visible. Copy the repository link for inclusion in your printed report.

---

## 8. Submission Checklist

### ✅ Softcopy (GitHub)
- [ ] GitHub account created
- [ ] Repository named correctly: `PROG103_Assignment1_YourName_YourStudentID`
- [ ] `clinic_queue.py` pushed via terminal commands (not manual upload)
- [ ] `README.md` pushed to the repository
- [ ] Repository is set to **Public**
- [ ] GitHub repository link copied for the report

### ✅ Hardcopy (Printed & Mounted on Board)
- [ ] Cover page printed
- [ ] Two-page rationale written and printed:
  - Problem description
  - System explanation
  - Structured programming application
  - SDG 3 relevance
- [ ] 2 screenshots of the running system printed
- [ ] 2 screenshots of the source code printed
- [ ] Screenshots of `git status`, `git commit`, and `git push` printed
- [ ] Full Python source code (`clinic_queue.py`) printed
- [ ] All pages arranged neatly and mounted on a presentation board
- [ ] Font: Tahoma, Size: 10, Line Spacing: 1.15, Alignment: Justified

---

## SDG 3 — Good Health and Well-Being

This system directly supports **UN Sustainable Development Goal 3: Good Health and Well-Being** by helping clinics in Sierra Leone manage patient queues fairly and efficiently. By automatically prioritising emergency and urgent cases, CQMS reduces the risk of critical patients being overlooked, improves the flow of healthcare services, and supports medical staff in delivering timely care — especially in resource-limited community health settings.

---

*PROG103 Assignment 1 | Limkokwing University of Creative Technology — Sierra Leone | Semester 02, March–July 2026*
