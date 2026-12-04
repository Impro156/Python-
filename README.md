# Python Programming Practical Repository

A GitHub-ready collection of Python practical answers arranged unit-wise. This repository combines the two supplied question documents:

- **Unit 1:** Foundations of Python and Control Structures — 30 questions
- **Unit 2:** Functions and Modular Programming — 5 questions
- **Unit 3:** Strings and Python Collections — 5 questions
- **Unit 4:** Exception Handling, File Processing and Standard Libraries — 5 questions

**Total: 45 practical questions with Python solutions.**

## Repository structure

```text
python-programming-practical-repository/
├── README.md
├── .gitignore
├── LICENSE
├── Unit-1-Foundations-and-Control-Structures/
│   ├── README.md
│   └── 01_...py through 30_...py
├── Unit-2-Functions-and-Modular-Programming/
│   ├── README.md
│   ├── 01_...py through 04_...py
│   └── Q5-Modules-and-Packages/
│       ├── main.py
│       ├── arithmetic.py
│       └── student/
│           ├── __init__.py
│           ├── details.py
│           └── results.py
├── Unit-3-Strings-and-Python-Collections/
│   ├── README.md
│   └── 01_...py through 05_...py
└── Unit-4-Exception-Handling-Files-and-Libraries/
    ├── README.md
    └── 01_...py through 05_...py
```

## Requirements

- Python 3.10 or newer recommended (most examples work on Python 3.8+).
- No third-party packages are required. The programs use Python's standard library only.
- Use a terminal, VS Code, IDLE or another Python editor.

Check Python:

```bash
python --version
```

On some Linux systems, use `python3` instead of `python`.

## How to run

Run any standalone answer from the repository root:

```bash
python Unit-1-Foundations-and-Control-Structures/01_student_marks.py
```

For the Unit 2 module/package practical, change into its folder first:

```bash
cd Unit-2-Functions-and-Modular-Programming/Q5-Modules-and-Packages
python main.py
```

For command-line arguments (Unit 4, Q5):

```bash
python Unit-4-Exception-Handling-Files-and-Libraries/05_command_line_arguments.py 12 4 +
```

## Important academic assumptions

Some supplied questions refer to “specified” salary percentages, electricity slabs, discounts, GST, eligibility criteria, tax slabs, data charges or pass marks without actually giving the values. To keep each program executable, the following examples use **clearly labelled illustrative assumptions**, not official rules:

- Unit 1 Q2: DA 10%, HRA 20% of basic salary, tax 5% of gross salary.
- Unit 1 Q3: progressive electricity rates of ₹1.50, ₹2.50, ₹4 and ₹6 across the documented code's unit bands, plus ₹50 fixed charge.
- Unit 1 Q5: 10% discount at subtotal ₹5,000 or above; 18% GST after discount.
- Unit 1 Q6: grade boundaries are examples and can be changed to match the college rubric.
- Unit 1 Q11: loan age 21–60, monthly income at least ₹25,000, credit score at least 700.
- Unit 1 Q12: at least 50 marks in each subject and 55% aggregate.
- Unit 1 Q13: demonstration PIN is `1234`.
- Unit 1 Q14: illustrative progressive income-tax slabs are described in the program. They are not current tax guidance.
- Unit 1 Q15: illustrative data usage bands and charges are described in the program.
- Unit 1 Q30: pass mark assumed to be 40/100.

**Before submitting:** replace these assumptions with the exact rates/criteria supplied by your instructor, if any. The source questions do not specify those numerical rules, so no solution can truthfully claim one unique official calculation.

## Solution style

- Each question has a separate, descriptively named `.py` file wherever possible.
- Programs use readable variable names, meaningful prompts and comments for important logic.
- Basic validation is included for common invalid inputs.
- Unit 2 Q5 is intentionally split into module and package files to demonstrate real imports.
- Unit 4 Q2 demonstrates explicit `close()` as requested; `with open(...)` is used elsewhere because it closes files safely even if an error occurs.

## Suggested GitHub publishing steps

1. Create a new empty repository on GitHub, for example `python-programming-practicals`.
2. Extract this ZIP file.
3. Open a terminal in the extracted repository folder.
4. Run:

```bash
git init
git add .
git commit -m "Add unit-wise Python practical questions and solutions"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/python-programming-practicals.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use the repository URL shown by GitHub.

## Academic use

Use these solutions to understand the logic and practise running the programs. Be prepared to explain the input, processing, conditions, loops, functions and output during your practical or viva.
