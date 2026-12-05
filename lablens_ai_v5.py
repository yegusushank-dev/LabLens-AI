import streamlit as st
import random
import re
from datetime import datetime

# ============================================================
# LABLENS AI — COMPLETE C PROGRAMMING LEARNING PLATFORM
# Version 5.0 | ISO C17 | Jargon-Decoded | 3-Tier Assessments
# ============================================================

st.set_page_config(
    page_title="LabLens AI | Complete C Mentor v5.0",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------- STYLE ---------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

/* Deep Navy Cyber-Grid Canvas */
.stApp {
    background-color: #050a18;
    background-image:
        radial-gradient(circle at 18% 12%, rgba(56, 189, 248, 0.16), transparent 38%),
        radial-gradient(circle at 82% 15%, rgba(139, 92, 246, 0.18), transparent 42%),
        linear-gradient(rgba(56, 189, 248, 0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(56, 189, 248, 0.04) 1px, transparent 1px);
    background-size: 100% 100%, 100% 100%, 38px 38px, 38px 38px;
    color: #e2e8f0;
    font-family: 'Inter', sans-serif;
}

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 3.5rem;
    max-width: 1260px;
}

/* Frosted Glass Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(8, 16, 36, 0.94) 0%, rgba(11, 20, 44, 0.94) 100%) !important;
    backdrop-filter: blur(20px);
    border-right: 1px solid rgba(56, 189, 248, 0.22);
}

h1, h2, h3 { color: #f8fafc !important; letter-spacing: -0.02em; }
p, li, label, .stMarkdown { color: #cbd5e1; line-height: 1.6; }
code, pre { font-family: 'JetBrains Mono', monospace !important; }

/* 3D Perspective Academy Header Banner */
.academy-banner {
    position: relative;
    padding: 1.6rem 2rem;
    border-radius: 22px;
    background: linear-gradient(125deg, rgba(13, 24, 52, 0.92) 0%, rgba(36, 25, 78, 0.88) 55%, rgba(14, 34, 68, 0.92) 100%);
    border: 1px solid rgba(56, 189, 248, 0.38);
    box-shadow: 0 22px 50px rgba(2, 6, 23, 0.8), 0 0 28px rgba(56, 189, 248, 0.14), inset 0 1px 0 rgba(255,255,255,0.16);
    margin-bottom: 1.3rem;
    overflow: hidden;
}
.academy-pill {
    display: inline-block;
    padding: 0.25rem 0.8rem;
    border-radius: 999px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.4);
    margin-bottom: 0.5rem;
}
.academy-title {
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(90deg, #ffffff 0%, #7dd3fc 52%, #c084fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 0.35rem 0;
}
.academy-sub { color: #cbd5e1; font-size: 0.98rem; margin: 0; max-width: 760px; }

/* Floating 3D Geometric Shapes */
.geo-orb {
    position: absolute; right: 34px; top: 20px; width: 78px; height: 78px; border-radius: 50%;
    background: radial-gradient(circle at 30% 28%, #67e8f9, #3b82f6 48%, #4f46e5 80%, #1e1b4b 100%);
    box-shadow: 0 0 38px rgba(56, 189, 248, 0.55), inset -10px -10px 18px rgba(0,0,0,0.55);
    animation: float3D 4.8s ease-in-out infinite;
}
.geo-prism {
    position: absolute; right: 132px; bottom: 16px; width: 34px; height: 34px; border-radius: 8px;
    background: linear-gradient(135deg, #c084fc, #6366f1);
    box-shadow: 0 0 22px rgba(192, 132, 252, 0.55);
    transform: rotate(28deg);
    animation: spinFloat 6s ease-in-out infinite;
}
@keyframes float3D {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-9px); }
}
@keyframes spinFloat {
    0%, 100% { transform: rotate(28deg) translateY(0px); }
    50% { transform: rotate(42deg) translateY(-6px); }
}

/* 3-Column 3D Perspective Showcase Panels */
.showcase-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.15rem;
    margin: 1.1rem 0 1.5rem 0;
    perspective: 1200px;
}
.panel-3d {
    background: linear-gradient(165deg, rgba(13, 24, 48, 0.92) 0%, rgba(8, 15, 34, 0.95) 100%);
    border: 1px solid rgba(56, 189, 248, 0.42);
    border-radius: 18px;
    padding: 1.25rem 1.3rem;
    box-shadow: 0 18px 40px rgba(2, 6, 23, 0.78), 0 0 22px rgba(56, 189, 248, 0.14), inset 0 1px 0 rgba(255,255,255,0.14);
    transition: transform 0.32s ease, box-shadow 0.32s ease, border-color 0.32s ease;
}
.panel-left  { transform: rotateY(5deg) translateY(4px); }
.panel-mid   { transform: translateY(-6px); border-color: rgba(129, 140, 248, 0.55); box-shadow: 0 24px 48px rgba(2, 6, 23, 0.85), 0 0 28px rgba(99, 102, 241, 0.24); }
.panel-right { transform: rotateY(-5deg) translateY(4px); }
.panel-3d:hover {
    transform: rotateY(0deg) translateY(-8px) scale(1.015);
    border-color: #38bdf8;
    box-shadow: 0 26px 54px rgba(56, 189, 248, 0.28);
}
.panel-icon {
    display: inline-flex; align-items: center; justify-content: center;
    width: 38px; height: 38px; border-radius: 10px;
    background: rgba(56, 189, 248, 0.15); border: 1px solid rgba(56, 189, 248, 0.4);
    font-size: 1.15rem; margin-bottom: 0.65rem;
}
.panel-title { font-size: 1.15rem; font-weight: 700; color: #f8fafc; margin-bottom: 0.25rem; }
.panel-desc  { font-size: 0.85rem; color: #94a3b8; margin-bottom: 0.85rem; }
.panel-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 0.45rem 0.65rem; border-radius: 9px;
    background: rgba(30, 41, 59, 0.52); border: 1px solid rgba(148, 163, 184, 0.14);
    font-size: 0.82rem; color: #e2e8f0; margin-bottom: 0.42rem;
}
.tag-cyan   { color: #38bdf8; font-weight: 600; font-size: 0.76rem; }
.tag-violet { color: #c084fc; font-weight: 600; font-size: 0.76rem; }
.tag-amber  { color: #fbbf24; font-weight: 600; font-size: 0.76rem; }

/* 4-Card 3D Stat Strip */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.9rem;
    margin-bottom: 1.1rem;
}
.stat-card {
    background: linear-gradient(145deg, rgba(16, 27, 56, 0.88), rgba(11, 18, 38, 0.92));
    border: 1px solid rgba(99, 102, 241, 0.32);
    border-radius: 16px;
    padding: 0.95rem 1.1rem;
    box-shadow: 0 12px 28px rgba(2, 6, 23, 0.55);
    transition: transform 0.25s ease, border-color 0.25s ease;
}
.stat-card:hover { transform: translateY(-4px); border-color: #38bdf8; }
.stat-label { font-size: 0.78rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.05em; }
.stat-val   { font-size: 1.55rem; font-weight: 800; color: #ffffff; margin: 0.15rem 0; }
.stat-sub   { font-size: 0.78rem; color: #38bdf8; }

/* Interactive Chapter Cards & Expanders */
div[data-testid="stExpander"] {
    background: rgba(12, 21, 44, 0.78) !important;
    border: 1px solid rgba(56, 189, 248, 0.24) !important;
    border-radius: 14px !important;
    box-shadow: 0 10px 26px rgba(2, 6, 23, 0.5);
    margin-bottom: 0.65rem;
    transition: transform 0.22s ease, border-color 0.22s ease;
}
div[data-testid="stExpander"]:hover {
    border-color: rgba(56, 189, 248, 0.6) !important;
    transform: translateY(-2px);
}

.analogy-box {
    padding: 1.05rem 1.25rem;
    border-left: 4px solid #38bdf8;
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.14), rgba(99, 102, 241, 0.1));
    border-radius: 12px;
    margin: 0.75rem 0 1.2rem 0;
}

/* Sleek Aesthetic Assessment Containers (Non-Cartoon) */
div[data-testid="stForm"] {
    background: rgba(10, 18, 38, 0.84);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 18px;
    padding: 1.5rem;
    box-shadow: 0 18px 42px rgba(2, 6, 23, 0.65);
}
div[role="radiogroup"] > label {
    background: rgba(22, 33, 62, 0.62);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 10px;
    padding: 0.55rem 0.9rem;
    margin-bottom: 0.4rem;
    transition: all 0.2s ease;
}
div[role="radiogroup"] > label:hover {
    background: rgba(56, 189, 248, 0.14);
    border-color: #38bdf8;
    transform: translateX(4px);
}

/* Glowing Progress Bar & Buttons */
div[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #06b6d4 0%, #3b82f6 50%, #8b5cf6 100%) !important;
    border-radius: 999px;
    box-shadow: 0 0 14px rgba(56, 189, 248, 0.6);
}
button[kind="primary"] {
    background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%) !important;
    border: 1px solid rgba(125, 211, 252, 0.45) !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
    box-shadow: 0 8px 22px rgba(79, 70, 229, 0.38) !important;
}
button[kind="secondary"] {
    background: rgba(13, 23, 46, 0.82) !important;
    border: 1px solid rgba(56, 189, 248, 0.25) !important;
    color: #e2e8f0 !important;
    border-radius: 10px !important;
}
button[kind="secondary"]:hover {
    border-color: #38bdf8 !important;
    color: #ffffff !important;
}
div[data-testid="stCodeBlock"] {
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 12px;
    box-shadow: 0 8px 24px rgba(2, 6, 23, 0.5);
}
</style>
""", unsafe_allow_html=True)
# ------------------------ CURRICULUM -------------------------
# 28 focused chapters across 6 levels.
# Every chapter includes:
#   - jargon: list of (Term, Plain Synonyms, Clear Meaning, Daily-Life Example)
#   - analogy: relatable real-world story
#   - visual: ASCII memory/flow diagram
#   - concepts: (Why, How, When)
#   - simple_example + challenging_example (with dry_run)
#   - debug_lab (buggy_code, diagnosis, fixed_code)
#   - mistakes + tiered practice (Easy, Medium, Hard)

LESSONS = [
    {
        "id": "01",
        "level": "Level 1 · Foundations",
        "title": "How Programs Work and Your First C Program",
        "summary": "Understand algorithms, the 4-stage C translation pipeline, and the structure of main().",
        "jargon": [
            ("Algorithm", "Step-by-step plan, blueprint, recipe", "A finite, ordered list of clear instructions to solve a problem before writing any code.", "A cooking recipe for making filter coffee: boil water -> add decoction -> add milk -> serve."),
            ("Source Code", "Human-readable program text, raw code", "The C instructions you type and save in a `.c` file.", "A handwritten letter in English before it gets translated into another language."),
            ("Compiler", "Code translator, language converter", "A tool that checks your C grammar rules and translates source code into machine-level instructions.", "A strict translator who refuses to publish a book if even one sentence has broken grammar."),
            ("Syntax", "Grammar rules, punctuation rules", "The exact spelling and punctuation rules (like semicolons `;` and braces `{}`) required by C.", "Putting a full stop `.` at the end of an English sentence; in C, most statements end with `;`."),
            ("Executable", "Runnable app, final program file", "The final binary file (`.exe` on Windows) that your CPU can run directly.", "A baked cake ready to eat, compared to the raw recipe.")
        ],
        "analogy": "Writing a C program is like writing a factory instruction manual in English (`main.c`). The **compiler** translates the entire manual into machine signals (`program.exe`) *before* the factory starts. If even one instruction breaks grammar rules (**syntax error**), the translator stops and asks you to fix it before building the machine.",
        "visual": """[ main.c ] ──(Preprocessor: expands #include)──> [ main.i ]
                                                    │
[ program.exe ] <──(Linker: attaches printf)── [ main.o ] <──(Compiler + Assembler)""",
        "concepts": [
            ("1. Why Algorithms Come Before Code",
             "A computer is fast but has zero common sense—it does literally what you tell it, not what you *meant*. Always list **Inputs** (what data enters), **Processing** (what math/logic happens), and **Outputs** (what appears on screen) before typing C code."),
            ("2. How the 4-Stage Build Pipeline Works",
             "1) **Preprocessor** (text preparer): pastes header files like `<stdio.h>` into your file.\n"
             "2) **Compiler** (grammar & logic translator): checks rules and translates C into assembly.\n"
             "3) **Assembler** (binary encoder): turns assembly into raw 0s and 1s (`.o` object file).\n"
             "4) **Linker** (connector): attaches pre-built library code (such as `printf`) to create your final executable."),
            ("3. Anatomy of `main()` and `return 0;`",
             "`#include <stdio.h>` unlocks Standard Input/Output tools (`printf`, `scanf`). `int main(void)` is the front door where every C program starts running. `return 0;` tells the operating system 'Everything finished smoothly'—it does **not** print `0` on the screen.")
        ],
        "simple_example": {
            "title": "Simple: Compute and Display Total Marks",
            "why": "Shows headers, `main()`, integer variables, and `printf` formatting.",
            "code": """#include <stdio.h>

int main(void) {
    int theoryMarks = 42;
    int labMarks = 18;
    int total = theoryMarks + labMarks;

    printf("Total Score = %d\\n", total);
    return 0;
}""",
            "output": "Total Score = 60",
            "dry_run": [
                "Line 4: Computer reserves a memory box named `theoryMarks` and puts `42` inside.",
                "Line 5: Computer reserves a memory box named `labMarks` and puts `18` inside.",
                "Line 6: Adds `42 + 18` (= `60`) and stores `60` in `total`.",
                "Line 8: `printf` swaps `%d` (decimal integer placeholder) with `60` and prints `Total Score = 60`.",
                "Line 9: `return 0;` exits `main` cleanly with status 0."
            ]
        },
        "challenging_example": {
            "title": "Challenging: GST Bill Receipt with Escape Sequences & Macros",
            "why": "Combines `#define` constants, tab alignment (`\\t`), and escaped quotes (`\\\"`).",
            "code": """#include <stdio.h>

#define GST_PERCENT 18

int main(void) {
    int itemPrice = 500;
    int tax = (itemPrice * GST_PERCENT) / 100;
    int grandTotal = itemPrice + tax;

    printf("Item:\\t\\"C Mastery Book\\"\\n");
    printf("Base:\\tRs. %d\\n", itemPrice);
    printf("GST (%d%%):\\tRs. %d\\n", GST_PERCENT, tax);
    printf("Total:\\tRs. %d\\n", grandTotal);
    return 0;
}""",
            "output": "Item:\t\"C Mastery Book\"\nBase:\tRs. 500\nGST (18%):\tRs. 90\nTotal:\tRs. 590",
            "dry_run": [
                "Before compiling, the preprocessor replaces every `GST_PERCENT` with `18`.",
                "`tax` calculates `(500 * 18) / 100` = `9000 / 100` = `90`.",
                "`grandTotal` adds `500 + 90` = `590`.",
                "`%%` prints a single literal `%`, and `\\\"` prints double quotes inside text."
            ]
        },
        "debug_lab": {
            "prompt": "Find the 3 syntax errors stopping this program from compiling.",
            "buggy_code": """#include <stdio.h>

int Main(void) {
    int a = 10
    Printf("Value = %d\\n", a);
    return 0;
}""",
            "diagnosis": "1) `Main` has a capital `M`—C is case-sensitive and demands lowercase `main`.\n2) Missing semicolon `;` at the end of `int a = 10`.\n3) `Printf` has a capital `P` instead of lowercase `printf`.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int a = 10;
    printf("Value = %d\\n", a);
    return 0;
}"""
        },
        "mistakes": [
            "Using capital letters in `main` or `printf` (C treats `Main` and `main` as completely different names).",
            "Forgetting `;` at the end of a statement.",
            "Thinking `return 0;` prints `0` on the screen (it only reports success to Windows/Linux)."
        ],
        "practice": {
            "Easy": "Print your full name, city, and college branch on three separate lines.",
            "Medium": "Store `length = 15` and `width = 8`, then calculate and print both area and perimeter.",
            "Hard": "Print a neatly aligned 3-column mini-invoice using `\\t` tabs and `\\\"` escaped quotes."
        }
    },
    {
        "id": "02",
        "level": "Level 1 · Foundations",
        "title": "Variables, Data Types, Constants and Casting",
        "summary": "Pick the right storage containers, check byte sizes, and avoid integer truncation traps.",
        "jargon": [
            ("Variable", "Labelled storage box, named memory slot", "A named place in RAM that holds a value which can change while the program runs.", "A whiteboard box labelled 'Score' where you erase 10 and write 20."),
            ("Data Type", "Container category, value format", "Tells C what kind of data a variable holds (`int` whole number, `double` decimal, `char` single letter) and how many bytes it needs.", "Choosing a small spice jar (`char`) vs. a 2-litre water bottle (`double`)."),
            ("Truncation", "Chopping off decimals, cutting short", "Discarding the fractional part after the decimal point without rounding.", "If a shopkeeper ignores paise and turns Rs. 9.99 into Rs. 9."),
            ("Type Casting", "Explicit conversion, manual reshaping", "Forcing a value from one type into another temporarily, like `(double)5 / 2`.", "Pouring water from a narrow cup into a wide measuring jug so you can measure half-units."),
            ("Overflow", "Spilling past maximum capacity, wrap-around", "When a number grows larger than the maximum value its data type can hold.", "A 3-digit car odometer rolling from `999` back to `000`.")
        ],
        "analogy": "Choosing a **data type** is like packing luggage before a trip: a tiny coin pouch (`char`, 1 byte) holds one character, a standard lunchbox (`int`, usually 4 bytes) holds whole numbers, and a high-precision lab flask (`double`, 8 bytes) holds exact decimal measurements.",
        "visual": """Type       Typical Size   printf Code   scanf Code    Daily-Life Example
──────────────────────────────────────────────────────────────────────────
char          1 byte          %c            %c        Section grade: 'A'
int           4 bytes         %d            %d        Number of students: 64
float         4 bytes         %f            %f        Body temp: 36.6f
double        8 bytes         %f           %lf        Bank balance / GPS: 93.4582""",
        "concepts": [
            ("1. Fundamental Data Types & `sizeof`",
             "`int` stores whole numbers (`-15, 0, 42`), `char` stores a single character (`'A'`, stored internally as its numeric ASCII code `65`), and `double` stores high-precision decimals. Use `sizeof(type)` (printed with `%zu`) to check exact byte size on your machine."),
            ("2. Constants (`const`)",
             "Adding `const` (e.g., `const int DAYS_IN_WEEK = 7;`) locks the box so nobody—not even you—can accidentally overwrite it later."),
            ("3. Integer Division vs. Type Casting",
             "When both numbers are `int`, `5 / 2` chops off `.5` (**truncation**) and gives `2`. Writing `(double)5 / 2` converts `5` into `5.0` *first*, giving `2.5`.")
        ],
        "simple_example": {
            "title": "Simple: Inspecting Data Types, ASCII Codes and Byte Sizes",
            "why": "Shows how `char` is actually a small integer and how `sizeof` measures memory.",
            "code": """#include <stdio.h>

int main(void) {
    int students = 60;
    double percentage = 91.50;
    char grade = 'A';
    const int PASS_MARK = 35;

    printf("Students: %d (takes %zu bytes)\\n", students, sizeof(students));
    printf("Percent:  %.2f%% (takes %zu bytes)\\n", percentage, sizeof(percentage));
    printf("Grade:    %c (ASCII number = %d)\\n", grade, grade);
    printf("Pass Min: %d\\n", PASS_MARK);
    return 0;
}""",
            "output": "Students: 60 (takes 4 bytes)\nPercent:  91.50% (takes 8 bytes)\nGrade:    A (ASCII number = 65)\nPass Min: 35",
            "dry_run": [
                "`grade` stores `'A'`, whose numeric ASCII table code is `65`.",
                "`%c` displays the symbol `'A'`, while `%d` on the same variable displays `65`.",
                "`%.2f` formats `percentage` to 2 decimal places."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Why Casting Order Makes or Breaks Percentage Math",
            "why": "Demonstrates how `(double)(a / b)` fails whereas `(double)a / b` succeeds.",
            "code": """#include <stdio.h>

int main(void) {
    int scored = 467;
    int total = 500;

    double broken = (double)(scored / total) * 100.0;
    double fixed  = ((double)scored / total) * 100.0;

    printf("Broken result: %.2f%%\\n", broken);
    printf("Fixed result:  %.2f%%\\n", fixed);
    return 0;
}""",
            "output": "Broken result: 0.00%\nFixed result:  93.40%",
            "dry_run": [
                "In `broken`, parentheses force `467 / 500` to run FIRST as integer division -> `0`, then `(double)0 * 100` = `0.00`.",
                "In `fixed`, `(double)scored` turns `467` into `467.0` BEFORE dividing by `500` -> `0.934 * 100.0` = `93.40`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this code corrupt `salary` when reading user input?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    double salary = 0.0;
    printf("Enter salary: ");
    scanf("%f", &salary);
    printf("Salary = %d\\n", salary);
    return 0;
}""",
            "diagnosis": "1) `scanf` needs `%lf` ('long float') for a `double` variable; `%f` only writes 4 bytes into an 8-byte `double`!\n2) `printf` needs `%f` for a `double`, not `%d` (which expects an `int`).",
            "fixed_code": """#include <stdio.h>

int main(void) {
    double salary = 0.0;
    printf("Enter salary: ");
    if (scanf("%lf", &salary) == 1) {
        printf("Salary = %.2f\\n", salary);
    }
    return 0;
}"""
        },
        "mistakes": [
            "Using `%f` instead of `%lf` in `scanf` for `double` variables.",
            "Casting *after* integer division: `(double)(5 / 2)` is still `2.0`.",
            "Assuming `int` is always 4 bytes on every microcontroller or computer."
        ],
        "practice": {
            "Easy": "Store your age, height in meters, and first initial, then print all three cleanly.",
            "Medium": "Read 3 integer exam scores and print their exact decimal average to 2 decimal places.",
            "Hard": "Convert a lowercase letter `'m'` to uppercase `'M'` using character subtraction (`'m' - 'a' + 'A'`)."
        }
    },
    {
        "id": "03",
        "level": "Level 1 · Foundations",
        "title": "Input, Output and Operators",
        "summary": "Validate scanf input, master %, relational/logical operators, and avoid side-effect bugs.",
        "jargon": [
            ("Operator", "Action symbol, math/logic sign", "A symbol like `+`, `%`, `==`, or `&&` that tells C to perform an operation on values.", "The `+` or `÷` buttons on a pocket calculator."),
            ("Operand", "Input value, target data", "The value or variable that an operator acts upon.", "In `10 + 5`, `10` and `5` are the operands, and `+` is the operator."),
            ("Modulo (`%`)", "Remainder operator, leftover finder", "Returns the whole-number remainder left over after integer division.", "Sharing 17 chocolates equally among 5 friends: each gets 3 (`17 / 5`), and 2 are left over (`17 % 5`)."),
            ("Short-Circuit Evaluation", "Early stop, smart skip", "In `A && B`, if `A` is false, C skips evaluating `B` completely because the whole result is already guaranteed false.", "If the main gate (`divisor != 0`) is locked, you don't even try opening the inner door (`100 / divisor`)."),
            ("Precedence", "Priority order, BODMAS rule", "The rule deciding which operator runs first when an expression has multiple operators.", "In `2 + 3 * 4`, multiplication runs before addition (`2 + 12 = 14`), just like school BODMAS.")
        ],
        "analogy": "**Short-circuit evaluation (`&&`)** works like a two-step ATM check: Step 1 checks if your card is valid (`cardValid == 1`). If Step 1 fails, the ATM immediately stops and never tries Step 2 (`withdrawCash()`), preventing crashes.",
        "visual": """Operator Priority (Highest → Lowest):
  1. ()   x++   x--           (Parentheses & Postfix)
  2. !    ++x   --x   -x      (Unary NOT, Prefix, Negation)
  3. *    /     %             (Multiply, Divide, Remainder)
  4. +    -                   (Add, Subtract)
  5. <    <=    >     >=      (Relational)
  6. ==   !=                  (Equality)
  7. &&                       (Logical AND)
  8. ||                       (Logical OR)
  9. =    +=    -=    *=      (Assignment)""",
        "concepts": [
            ("1. Checking `scanf` Return Value",
             "`scanf` returns how many items it successfully read. Checking `if (scanf(\"%d %d\", &a, &b) != 2)` catches bad keyboard input (like typing letters instead of numbers) before your math runs on garbage."),
            ("2. Assignment (`=`) vs. Equality (`==`)",
             "`x = 5` **puts** `5` into `x`. `x == 5` **asks** 'Is `x` equal to `5`?' (returning `1` for Yes or `0` for No)."),
            ("3. Prefix (`++i`) vs. Postfix (`i++`)",
             "`++i` adds 1 *first* and gives you the updated value. `i++` gives you the current value *first* and adds 1 afterward. Never modify the same variable twice in one line (`i++ + ++i`).")
        ],
        "simple_example": {
            "title": "Simple: Chocolate Sharing & Validated Arithmetic",
            "why": "Demonstrates `scanf` validation, `/`, `%`, and zero-divisor protection.",
            "code": """#include <stdio.h>

int main(void) {
    int chocolates, friends;
    printf("Enter chocolates and friends: ");
    if (scanf("%d %d", &chocolates, &friends) != 2) {
        printf("Invalid input! Enter whole numbers only.\\n");
        return 1;
    }

    if (friends > 0) {
        printf("Each friend gets: %d\\n", chocolates / friends);
        printf("Leftover chocolates: %d\\n", chocolates % friends);
    } else {
        printf("Friends must be greater than zero!\\n");
    }
    return 0;
}""",
            "output": "For input 17 5:\nEach friend gets: 3\nLeftover chocolates: 2",
            "dry_run": [
                "`scanf` reads `17` into `chocolates` and `5` into `friends`, returning `2`.",
                "`17 / 5` = `3` (quotient); `17 % 5` = `2` (remainder)."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Digit Splitter & Leap Year Compound Logic",
            "why": "Uses `/` and `%` to peel apart a 3-digit number and combines `&&` and `||` safely.",
            "code": """#include <stdio.h>

int main(void) {
    int ticket = 739;
    int ones = ticket % 10;
    int tens = (ticket / 10) % 10;
    int hundreds = ticket / 100;

    int year = 2028;
    int isLeap = (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);

    printf("Ticket %d digits -> %d, %d, %d (Sum = %d)\\n",
           ticket, hundreds, tens, ones, hundreds + tens + ones);
    printf("Is %d a leap year? %d (1=Yes, 0=No)\\n", year, isLeap);
    return 0;
}""",
            "output": "Ticket 739 digits -> 7, 3, 9 (Sum = 19)\nIs 2028 a leap year? 1 (1=Yes, 0=No)",
            "dry_run": [
                "`739 % 10` = `9` (`ones`).",
                "`739 / 10` = `73`; `73 % 10` = `3` (`tens`).",
                "`739 / 100` = `7` (`hundreds`).",
                "`2028` is divisible by 4 and not 100 -> `isLeap = 1`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this program say 150 is between 10 and 50?!",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int x = 150;
    if (10 <= x <= 50) {
        printf("Between 10 and 50!\\n");
    }
    return 0;
}""",
            "diagnosis": "C does not read `10 <= x <= 50` like math! First `10 <= 150` evaluates to `1` (true), and then `1 <= 50` ALSO evaluates to `1` (true)! Always join two comparisons with `&&`: `10 <= x && x <= 50`.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int x = 150;
    if (10 <= x && x <= 50) {
        printf("Between 10 and 50!\\n");
    } else {
        printf("Outside range!\\n");
    }
    return 0;
}"""
        },
        "mistakes": [
            "Writing `10 <= x <= 50` instead of `10 <= x && x <= 50`.",
            "Using `=` instead of `==` inside `if (...)`.",
            "Forgetting `&` in `scanf(\"%d\", &num)`."
        ],
        "practice": {
            "Easy": "Convert a given number of days into full weeks and remaining days using `/` and `%`.",
            "Medium": "Read a 3-digit number and print it reversed using arithmetic operators.",
            "Hard": "Write a single boolean expression (no `if`) that outputs `1` if `n` is divisible by 4 or 6, but NOT both."
        }
    },
    {
        "id": "04",
        "level": "Level 2 · Control Flow",
        "title": "Decision Making: if, else-if, switch and Ternary",
        "summary": "Build clean decision trees, prevent switch fall-through, and validate input boundaries.",
        "jargon": [
            ("Conditional Branch", "Decision fork, traffic junction", "A point in code where the program picks one path out of two or more based on a test.", "A railway track switch sending a train either left toward Hubli or right toward Bengaluru."),
            ("Truthy / Falsy", "Non-zero = True, Zero = False", "In C, exact `0` counts as False, and **any** non-zero number (`1`, `-5`, `99`) counts as True.", "A light switch: `0` is OFF, any power `!= 0` is ON."),
            ("Fall-Through", "Sliding into the next case, missing stop", "In a `switch` block, forgetting `break;` causes execution to continue right into the next `case` below it.", "Taking an elevator to Floor 2, but the doors don't open so you keep riding down to Floor 1."),
            ("Ternary Operator (`?:`)", "Compact 3-part if-else, inline choice", "A shorthand expression `test ? yesValue : noValue` that picks one of two values.", "A toll booth sign: `isAmbulance ? Free : Pay_Rs_50`.")
        ],
        "analogy": "An **`else-if` ladder** is like a coin-sorting tray with holes ordered from largest coin to smallest: if you put the smallest hole at the top, every big coin falls through it and never reaches the big holes below.",
        "visual": """        [ marks ]
            │
     ┌──────┴──────┐  False
  >= 90? ────────> >= 75? ────────> >= 50? ────────> [ Grade F ]
     │ True           │ True           │ True
 [Grade A]        [Grade B]        [Grade C]""",
        "concepts": [
            ("1. Ordering an `else-if` Ladder",
             "C checks conditions top-to-bottom and runs **only the first** matching block. Always check the strictest/highest boundary first (`>= 90`, then `>= 75`, then `>= 50`)."),
            ("2. `switch` Statements & `break`",
             "`switch` jumps directly to a matching whole number or character `case`. End every independent case with `break;` and always add `default:` for invalid choices."),
            ("3. Conditional Operator (`?:`)",
             "Great for simple either-or assignments: `int pass = (marks >= 35) ? 1 : 0;`")
        ],
        "simple_example": {
            "title": "Simple: College Grade Evaluator with Range Check",
            "why": "Shows input range protection and top-down `else-if` ordering.",
            "code": """#include <stdio.h>

int main(void) {
    int marks = 82;

    if (marks < 0 || marks > 100) {
        printf("Error: Marks must be between 0 and 100.\\n");
    } else if (marks >= 90) {
        printf("Grade: S (Outstanding)\\n");
    } else if (marks >= 75) {
        printf("Grade: A (Distinction)\\n");
    } else if (marks >= 50) {
        printf("Grade: B (Pass)\\n");
    } else {
        printf("Grade: F (Reappear)\\n");
    }
    return 0;
}""",
            "output": "Grade: A (Distinction)",
            "dry_run": [
                "`82 < 0 || 82 > 100` is False.",
                "`82 >= 90` is False.",
                "`82 >= 75` is True -> prints `Grade: A (Distinction)` and exits the entire ladder."
            ]
        },
        "challenging_example": {
            "title": "Challenging: ATM Menu Dispatcher with Intentional Case Grouping",
            "why": "Shows how grouping uppercase/lowercase cases (`'b'` and `'B'`) makes menus user-friendly.",
            "code": """#include <stdio.h>

int main(void) {
    char option = 'w';
    int balance = 5000, amount = 1500;

    switch (option) {
        case 'b':
        case 'B':
            printf("Current Balance: Rs. %d\\n", balance);
            break;
        case 'w':
        case 'W':
            if (amount <= balance) {
                balance -= amount;
                printf("Withdrawn Rs. %d | New Balance: Rs. %d\\n", amount, balance);
            } else {
                printf("Insufficient funds!\\n");
            }
            break;
        default:
            printf("Invalid menu key '%c'\\n", option);
            break;
    }
    return 0;
}""",
            "output": "Withdrawn Rs. 1500 | New Balance: Rs. 3500",
            "dry_run": [
                "`option` is `'w'`, jumping straight to `case 'w':`.",
                "Because `case 'w':` intentionally has no `break`, it shares `case 'W':`'s withdrawal code.",
                "`1500 <= 5000` is True -> deducts `1500` and prints `3500`, then hits `break;`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does choosing `day = 1` print BOTH 'Monday' and 'Tuesday'?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int day = 1;
    switch (day) {
        case 1:
            printf("Monday\\n");
        case 2:
            printf("Tuesday\\n");
            break;
        default:
            printf("Other day\\n");
    }
    return 0;
}""",
            "diagnosis": "`case 1:` is missing `break;`, so execution falls straight through into `case 2:` and prints `Tuesday` as well.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int day = 1;
    switch (day) {
        case 1:
            printf("Monday\\n");
            break;
        case 2:
            printf("Tuesday\\n");
            break;
        default:
            printf("Other day\\n");
            break;
    }
    return 0;
}"""
        },
        "mistakes": [
            "Forgetting `break;` inside `switch` cases.",
            "Trying to switch on strings (`switch (name)`) or `double` numbers (C only allows integer/char expressions).",
            "Putting the broadest condition first in an `else-if` ladder."
        ],
        "practice": {
            "Easy": "Check whether an entered year is a century year (`year % 100 == 0`).",
            "Medium": "Build a 4-function arithmetic calculator using `switch` with zero-division checking.",
            "Hard": "Calculate water tax slabs: first 500L free, next 500L @ Rs.2/L, above 1000L @ Rs.5/L."
        }
    },
    {
        "id": "05",
        "level": "Level 2 · Control Flow",
        "title": "Loops: for, while, do-while and Nested Iteration",
        "summary": "Repeat work safely, choose between entry- and exit-controlled loops, and trace nested cycles.",
        "jargon": [
            ("Iteration", "One single pass, one lap", "A single execution of the statements inside a loop body.", "Running one 400-meter lap around a stadium track."),
            ("Sentinel Value", "Stop signal, special exit code", "A special input value (like `-1` or `0`) used to tell a `while` loop that input has finished.", "Typing `EXIT` in a chat window to close the conversation."),
            ("Entry-Controlled Loop", "Check-first loop (`for`, `while`)", "Tests the condition *before* running the body; if false initially, runs 0 times.", "Checking if a bus has empty seats *before* boarding."),
            ("Exit-Controlled Loop", "Run-first loop (`do-while`)", "Runs the body once *before* checking the condition; guaranteed to run at least 1 time.", "Tasting a spoonful of soup *first*, then deciding whether to add more salt."),
            ("Infinite Loop", "Endless cycle, non-stopping loop", "A loop whose stopping condition never becomes false.", "A ceiling fan with a broken off-switch spinning forever.")
        ],
        "analogy": "A **`while` loop** is checking your wallet *before* ordering food (0 orders if broke). A **`do-while` loop** is showing a PIN screen on an ATM—it must show the prompt *at least once* before checking if your PIN was right.",
        "visual": """for ( init ; condition ; update )
       │         │           ▲
       ▼         ▼ (True)    │
     [once] ──> [ body ] ────┘
                 │ (False)
                 ▼
              [ exit ]""",
        "concepts": [
            ("1. Picking `for` vs. `while` vs. `do-while`",
             "- **`for`**: Known repeat count (`for (int i = 1; i <= 10; i++)`).\n"
             "- **`while`**: Unknown repeat count until a condition changes.\n"
             "- **`do-while`**: Must run at least once (ends with a semicolon `while (cond);`)."),
            ("2. `break` vs. `continue`",
             "`break` smashes out of the loop immediately. `continue` skips the rest of the current lap and jumps straight to the next lap."),
            ("3. Nested Loops (Clock Hands Analogy)",
             "Like the minute hand completing 60 ticks for every 1 tick of the hour hand, an inner loop finishes its entire cycle for every single iteration of the outer loop.")
        ],
        "simple_example": {
            "title": "Simple: Multiplication Table Using a `for` Loop",
            "why": "Demonstrates clean counter bounds and formatted output.",
            "code": """#include <stdio.h>

int main(void) {
    int num = 7;
    for (int i = 1; i <= 5; i++) {
        printf("%d x %d = %d\\n", num, i, num * i);
    }
    return 0;
}""",
            "output": "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35",
            "dry_run": [
                "`i` starts at `1`, prints `7 x 1 = 7`, then `i++` makes `i = 2`.",
                "Continues through `i = 5` (`7 x 5 = 35`), then `i = 6` fails `i <= 5` and stops."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Fast Prime Number Checker Using Square-Root Bound",
            "why": "Combines `break` early exit with the math rule that factors come in pairs around $\\sqrt{n}$.",
            "code": """#include <stdio.h>

int main(void) {
    int n = 37;
    int isPrime = (n >= 2);

    for (int d = 2; d * d <= n; d++) {
        if (n % d == 0) {
            isPrime = 0;
            break;
        }
    }

    printf("%d is %s\\n", n, isPrime ? "Prime" : "Composite");
    return 0;
}""",
            "output": "37 is Prime",
            "dry_run": [
                "`isPrime` starts at `1` (`37 >= 2`).",
                "`d = 2` (`4 <= 37`), `d = 3` (`9 <= 37`), `d = 4` (`16 <= 37`), `d = 5` (`25 <= 37`), `d = 6` (`36 <= 37`): none divide `37` evenly.",
                "`d = 7` (`49 <= 37` is False) -> loop stops; `isPrime` stays `1`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this loop freeze forever instead of printing 1 to 5?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int i = 1;
    while (i <= 5); {
        printf("%d ", i);
        i++;
    }
    return 0;
}""",
            "diagnosis": "The stray semicolon right after `while (i <= 5);` creates an empty body! `i` stays `1` forever, so `1 <= 5` never stops.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int i = 1;
    while (i <= 5) {
        printf("%d ", i);
        i++;
    }
    printf("\\n");
    return 0;
}"""
        },
        "mistakes": [
            "Putting `;` immediately after `for (...)` or `while (...)`.",
            "Forgetting `;` after `do { ... } while (cond);`.",
            "Forgetting to update the counter inside a `while` loop."
        ],
        "practice": {
            "Easy": "Print all multiples of 3 from 3 to 30.",
            "Medium": "Reverse the digits of an integer (e.g., `1234` -> `4321`) using a `while` loop.",
            "Hard": "Print Floyd's Triangle of numbers up to 5 rows using nested `for` loops."
        }
    },
    {
        "id": "06",
        "level": "Level 2 · Control Flow",
        "title": "Functions, Prototypes and Pass-by-Value",
        "summary": "Break large programs into reusable functions and understand stack frames and pass-by-value.",
        "jargon": [
            ("Function", "Mini-machine, reusable sub-program", "A named block of code that takes inputs, performs a specific task, and optionally returns a result.", "A juicer: you put oranges in (arguments), it runs its internal blades, and pours juice out (return value)."),
            ("Prototype", "Advance notice, function signature", "A one-line declaration before `main()` telling the compiler a function's name, return type, and parameter types.", "A restaurant menu listing dish names and prices before you order from the kitchen."),
            ("Pass-by-Value", "Photocopy passing, value duplication", "C sends a *copy* of a variable's value into a function, leaving the caller's original variable untouched.", "Sending someone a photocopy of your notes: if they highlight their copy, your original notebook stays clean."),
            ("Call Stack", "Active function pile, scratchpad memory", "Temporary memory where each running function gets its own private workspace (**stack frame**) that vanishes when it returns.", "A stack of sticky notes: each function writes on the top note and tears it off when finished.")
        ],
        "analogy": "Calling a C function **by value** is like emailing someone a copy of a Word document: they can edit their copy however they want, and your original file on your laptop never changes.",
        "visual": """main() Stack Frame             addBonus(int marks) Stack Frame
┌──────────────────┐           ┌────────────────────────────┐
│  score = [ 80 ]  │ ──copy──> │  marks = [ 80 ] -> [ 85 ]  │
└──────────────────┘           └────────────────────────────┘
(score remains 80!)            (marks is destroyed on return)""",
        "concepts": [
            ("1. Prototype, Definition, and Call",
             "Declare the prototype (`int square(int n);`) above `main()`, call `square(6)` inside `main()`, and write the full definition below `main()`."),
            ("2. Why Pass-by-Value Protects Caller Data",
             "Parameters receive copies of arguments. To actually modify a variable in `main()`, you must pass its memory address using a pointer (covered in Level 4)."),
            ("3. `void` Functions",
             "Use `void` when a function performs an action (like printing a banner) and returns no answer.")
        ],
        "simple_example": {
            "title": "Simple: Modular Helper Function for Larger of Two Numbers",
            "why": "Shows clean prototype declaration, call, and return value.",
            "code": """#include <stdio.h>

int larger(int a, int b);

int main(void) {
    int p = 18, q = 29;
    printf("Larger = %d\\n", larger(p, q));
    return 0;
}

int larger(int a, int b) {
    return (a > b) ? a : b;
}""",
            "output": "Larger = 29",
            "dry_run": [
                "`main` copies `18` into `a` and `29` into `b`.",
                "`18 > 29` is false -> `larger` returns `29` to `printf`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Overflow-Safe LCM Using Euclidean GCD Function",
            "why": "Shows function composition (`lcm` calling `gcd`) and dividing before multiplying.",
            "code": """#include <stdio.h>

int gcd(int a, int b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int rem = a % b;
        a = b;
        b = rem;
    }
    return a;
}

int lcm(int a, int b) {
    if (a == 0 || b == 0) return 0;
    return (a / gcd(a, b)) * b;
}

int main(void) {
    printf("GCD(48, 18) = %d\\n", gcd(48, 18));
    printf("LCM(48, 18) = %d\\n", lcm(48, 18));
    return 0;
}""",
            "output": "GCD(48, 18) = 6\nLCM(48, 18) = 144",
            "dry_run": [
                "`gcd(48, 18)` reduces `(48,18)` -> `(18,12)` -> `(12,6)` -> `(6,0)` -> returns `6`.",
                "`lcm(48, 18)` computes `(48 / 6) * 18` = `8 * 18` = `144`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `doubleScore` fail to change `myScore` in `main`?",
            "buggy_code": """#include <stdio.h>

void doubleScore(int s) {
    s = s * 2;
}

int main(void) {
    int myScore = 40;
    doubleScore(myScore);
    printf("Score = %d\\n", myScore);
    return 0;
}""",
            "diagnosis": "Because C passes arguments by value, `s` is just a temporary copy of `myScore`. Return the new value (`int doubleScore(int s)`) and assign `myScore = doubleScore(myScore);`.",
            "fixed_code": """#include <stdio.h>

int doubleScore(int s) {
    return s * 2;
}

int main(void) {
    int myScore = 40;
    myScore = doubleScore(myScore);
    printf("Score = %d\\n", myScore);
    return 0;
}"""
        },
        "mistakes": [
            "Expecting `void fn(int x)` to modify the caller's variable.",
            "Forgetting a `return` statement on all branches of a non-`void` function.",
            "Mismatched parameter types between the prototype and the function definition."
        ],
        "practice": {
            "Easy": "Write a function `double toCelsius(double fahrenheit)` and test it on `98.6`.",
            "Medium": "Write a function `int isArmstrong(int n)` for 3-digit numbers (e.g., $1^3 + 5^3 + 3^3 = 153$).",
            "Hard": "Write `long fastPower(int base, int exp)` using squaring in $O(\\log n)$ steps."
        }
    },
    {
        "id": "07",
        "level": "Level 2 · Control Flow",
        "title": "Recursion and the Call Stack",
        "summary": "Solve self-similar problems with base cases, trace stack unwinding, and prevent stack overflow.",
        "jargon": [
            ("Recursion", "Self-calling function, Russian-doll method", "A function that solves a big problem by calling a smaller copy of itself.", "Opening a Russian nesting doll: each doll opens to reveal a smaller doll inside until you reach the tiniest solid doll."),
            ("Base Case", "Stopping rule, smallest trivial case", "The simple condition where recursion stops calling itself and returns a direct answer.", "The tiniest solid Russian doll that does not open any further."),
            ("Stack Unwinding", "Returning step-by-step, collapsing frames", "Once the base case returns, each waiting function call finishes its math and closes in reverse order.", "Walking back down a staircase step-by-step after reaching the top floor."),
            ("Stack Overflow", "Call-stack crash, memory exhaustion", "A crash caused when too many unfinished recursive calls pile up and fill all stack memory.", "Piling 10,000 heavy plates onto a table until the table collapses.")
        ],
        "analogy": "Imagine sitting in Row 10 of a dark cinema and asking the person in Row 9 'Which row am I in?'. They ask Row 8, who asks Row 7... all the way to Row 1 (**base case**), who says 'I am Row 1!'. Each person adds 1 and passes the answer back up to you (**stack unwinding**).",
        "visual": """factorial(3)
  └─> 3 * factorial(2)
            └─> 2 * factorial(1)
                      └─> returns 1  <── Base Case (Stops here!)
            └─> returns 2 * 1 = 2
  └─> returns 3 * 2 = 6""",
        "concepts": [
            ("1. Two Mandatory Ingredients",
             "Every valid recursive function needs: (a) a **Base Case** that stops recursion immediately, and (b) a **Recursive Step** that strictly shrinks the input toward that base case."),
            ("2. Pre-Call vs. Post-Call Work",
             "Code *before* the recursive call runs on the way down; code *after* the recursive call runs in reverse order during **stack unwinding**."),
            ("3. When to Avoid Recursion",
             "Avoid recursion for deep linear counts ($N = 100,000$) or overlapping subproblems like naive Fibonacci (`fib(n-1) + fib(n-2)`), which repeats identical work exponentially.")
        ],
        "simple_example": {
            "title": "Simple: Recursive Sum of Digits",
            "why": "Shows how `n / 10` shrinks the problem and `n % 10` extracts each digit.",
            "code": """#include <stdio.h>

int sumDigits(int n) {
    if (n == 0) {
        return 0;
    }
    return (n % 10) + sumDigits(n / 10);
}

int main(void) {
    printf("Sum of digits of 472 = %d\\n", sumDigits(472));
    return 0;
}""",
            "output": "Sum of digits of 472 = 13",
            "dry_run": [
                "`sumDigits(472)` -> `2 + sumDigits(47)`.",
                "`sumDigits(47)` -> `7 + sumDigits(4)`.",
                "`sumDigits(4)` -> `4 + sumDigits(0)`.",
                "`sumDigits(0)` returns `0` -> unwinds `4 + 7 + 2 = 13`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Decimal-to-Binary Converter via Post-Call Unwinding",
            "why": "Uses stack unwinding to print binary digits in natural left-to-right order without an array.",
            "code": """#include <stdio.h>

void printBinary(unsigned int n) {
    if (n > 1) {
        printBinary(n / 2);
    }
    printf("%u", n % 2);
}

int main(void) {
    printf("13 in binary = ");
    printBinary(13);
    printf("\\n");
    return 0;
}""",
            "output": "13 in binary = 1101",
            "dry_run": [
                "`printBinary(13)` pauses before `printf` and calls `printBinary(6)` -> `printBinary(3)` -> `printBinary(1)`.",
                "`printBinary(1)` prints `1`, then `3` prints `1`, `6` prints `0`, `13` prints `1` -> `1101`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `countdown(5)` crash with a segmentation fault?",
            "buggy_code": """#include <stdio.h>

void countdown(int n) {
    printf("%d ", n);
    countdown(n - 1);
}

int main(void) {
    countdown(5);
    return 0;
}""",
            "diagnosis": "Missing base case! It keeps calling `countdown(0)`, `countdown(-1)`, `countdown(-2)` forever until the call stack overflows.",
            "fixed_code": """#include <stdio.h>

void countdown(int n) {
    if (n < 0) return;
    printf("%d ", n);
    countdown(n - 1);
}

int main(void) {
    countdown(5);
    printf("\\n");
    return 0;
}"""
        },
        "mistakes": [
            "Forgetting the base case or forgetting `return` before a non-void recursive call.",
            "Writing `sum(n--)` instead of `sum(n - 1)` (post-decrement passes the *unchanged* `n` infinitely!).",
            "Using naive recursion for Fibonacci when a simple loop runs in $O(n)$."
        ],
        "practice": {
            "Easy": "Write a recursive function `int countDigits(int n)` for positive integers.",
            "Medium": "Write a recursive function `int recursiveGCD(int a, int b)` using Euclid's rule.",
            "Hard": "Implement Tower of Hanoi `void hanoi(int disks, char src, char dst, char aux)` and print every move."
        }
    },
    {
        "id": "08",
        "level": "Level 3 · Arrays & Strings",
        "title": "One-Dimensional Arrays and Bounds Safety",
        "summary": "Store contiguous sequences of items, compute lengths safely, and avoid out-of-bounds bugs.",
        "jargon": [
            ("Array", "Contiguous row of boxes, fixed-size list", "A single block of RAM divided into equal-sized slots holding items of the exact same data type.", "A row of 5 numbered post-office lockers side by side on a wall."),
            ("Index (Subscript)", "Slot position, offset from start", "The integer position inside `arr[index]`, starting at `0` for the first item.", "Ground floor is Floor 0; 5 floors are numbered 0, 1, 2, 3, 4."),
            ("Contiguous Memory", "Side-by-side RAM, zero gaps", "Elements are stored immediately next to each other in RAM with no empty gaps between them.", "Train coaches coupled directly bumper-to-bumper."),
            ("Out-of-Bounds Access", "Stepping off the edge, invalid index", "Reading or writing `arr[-1]` or `arr[N]` outside the array's valid `0..N-1` range.", "Opening Locker #6 when only Lockers #0 to #4 belong to you.")
        ],
        "analogy": "A 1D array `int marks[5]` is like a 5-seat bench in a classroom: Seat `0` is on the far left, Seat `4` is on the far right, and there is **no Seat 5**. C has no security guard stopping you from sitting on Seat 5—you just end up sitting on someone else's lap (**undefined behaviour**).",
        "visual": """int marks[5] = { 78, 91, 65, 88, 72 };
Index:           0    1    2    3    4
RAM Slots:     [78] [91] [65] [88] [72]
                ▲                   ▲
             First               Last (index = length - 1)""",
        "concepts": [
            ("1. Zero-Based Indexing (`0` to `N - 1`)",
             "Always loop with `for (int i = 0; i < n; i++)`. Using `i <= n` reads one slot past the end."),
            ("2. Safe Length Formula (`sizeof`)",
             "`int n = (int)(sizeof(arr) / sizeof(arr[0]));` divides total array bytes by one element's byte size."),
            ("3. Initialising Min and Max from `arr[0]`",
             "Never set `max = 0`—if all numbers are negative (`{-8, -3, -15}`), `0` will falsely win! Start both `min` and `max` at `arr[0]`.")
        ],
        "simple_example": {
            "title": "Simple: Min, Max and Average Temperature Tracker",
            "why": "Demonstrates `sizeof` element counting and safe negative-number `max` handling.",
            "code": """#include <stdio.h>

int main(void) {
    int temps[] = {-4, -9, -2, -7, -5};
    int n = (int)(sizeof(temps) / sizeof(temps[0]));
    int min = temps[0], max = temps[0], sum = 0;

    for (int i = 0; i < n; i++) {
        sum += temps[i];
        if (temps[i] < min) min = temps[i];
        if (temps[i] > max) max = temps[i];
    }

    printf("Min = %d, Max = %d, Avg = %.2f\\n", min, max, (double)sum / n);
    return 0;
}""",
            "output": "Min = -9, Max = -2, Avg = -5.40",
            "dry_run": [
                "`min` and `max` start at `-4` (`temps[0]`).",
                "`i = 1` (`-9`): `-9 < -4` -> `min = -9`.",
                "`i = 2` (`-2`): `-2 > -4` -> `max = -2`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: In-Place Array Reversal (Two-Index Swap)",
            "why": "Reverses an array in $O(n)$ time and $O(1)$ extra memory without creating a second array.",
            "code": """#include <stdio.h>

int main(void) {
    int a[] = {10, 20, 30, 40, 50, 60};
    int n = (int)(sizeof(a) / sizeof(a[0]));

    for (int left = 0, right = n - 1; left < right; left++, right--) {
        int temp = a[left];
        a[left] = a[right];
        a[right] = temp;
    }

    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\\n");
    return 0;
}""",
            "output": "60 50 40 30 20 10",
            "dry_run": [
                "`left=0, right=5`: swaps `10` & `60`.",
                "`left=1, right=4`: swaps `20` & `50`.",
                "`left=2, right=3`: swaps `30` & `40`. Next `left=3, right=2` stops."
            ]
        },
        "debug_lab": {
            "prompt": "Find the out-of-bounds loop bug below.",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int arr[4] = {5, 10, 15, 20};
    for (int i = 0; i <= 4; i++) {
        printf("%d ", arr[i]);
    }
    return 0;
}""",
            "diagnosis": "`i <= 4` runs when `i == 4`, reading `arr[4]` past the valid indices `0..3`. Change `<=` to `<`.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int arr[4] = {5, 10, 15, 20};
    for (int i = 0; i < 4; i++) {
        printf("%d ", arr[i]);
    }
    printf("\\n");
    return 0;
}"""
        },
        "mistakes": [
            "Using `i <= n` instead of `i < n`.",
            "Setting `max = 0` instead of `max = arr[0]`.",
            "Trying to copy arrays with `b = a;` (C requires copying element-by-element in a loop or `memcpy`)."
        ],
        "practice": {
            "Easy": "Read 6 numbers into an array and count how many are even vs. odd.",
            "Medium": "Shift every element in an array one step to the right (wrapping the last element to index 0).",
            "Hard": "Find the second-largest distinct value in an array using a single `for` loop."
        }
    },
    {
        "id": "09",
        "level": "Level 3 · Arrays & Strings",
        "title": "Two-Dimensional Arrays and Matrix Operations",
        "summary": "Understand row-major memory layout and code matrix transpose and multiplication.",
        "jargon": [
            ("2D Array (Matrix)", "Grid, table of rows and columns", "An array of arrays accessed via `grid[row][col]`.", "A cinema seating chart with Row 0, Row 1, and Seat 0, Seat 1, Seat 2."),
            ("Row-Major Order", "Row-by-row RAM layout", "C stores all columns of Row 0 first in RAM, immediately followed by Row 1.", "Reading an English book line-by-line from left to right, top row to bottom row."),
            ("Transpose", "Row-column flip, diagonal mirror", "Swapping rows into columns so `T[col][row] = A[row][col]`.", "Rotating a spreadsheet so horizontal rows become vertical columns."),
            ("Dot Product", "Multiply-and-sum pair", "Multiplying matching numbers from a row of Matrix A and a column of Matrix B, then adding them up.", "Calculating total grocery bill: `(apples × price1) + (bananas × price2) + (milk × price3)`.")
        ],
        "analogy": "Even though we draw a 2D array as a rectangle, computer RAM is a single straight line—so C flattens the grid **row by row** (**row-major order**), placing Row 0's seats first and Row 1's seats right behind them.",
        "visual": """Logical 2x3 Grid:          Physical RAM (Row-Major):
  Col 0  Col 1  Col 2       [0][0] [0][1] [0][2] │ [1][0] [1][1] [1][2]
Row 0:  1      2      3       └─── Row 0 ───┘     └─── Row 1 ───┘
Row 1:  4      5      6""",
        "concepts": [
            ("1. Row-First Traversal",
             "Loop `r` (rows) in the outer loop and `c` (columns) in the inner loop so your CPU reads memory sequentially without jumping."),
            ("2. Matrix Transpose",
             "An $R \\times C$ matrix becomes a $C \\times R$ matrix (`T[c][r] = A[r][c]`)."),
            ("3. Matrix Multiplication Rule",
             "To multiply `A` ($R \\times K$) by `B` ($K \\times C$), inner dimensions `K` must match, and the result `C` has size $R \\times C$ (zero-initialised before `+=`).")
        ],
        "simple_example": {
            "title": "Simple: Matrix Transpose (2x3 to 3x2)",
            "why": "Demonstrates reversed row/column dimensions in the destination matrix.",
            "code": """#include <stdio.h>

int main(void) {
    int a[2][3] = {{1, 2, 3}, {4, 5, 6}};
    int t[3][2];

    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 3; c++) {
            t[c][r] = a[r][c];
        }
    }

    for (int r = 0; r < 3; r++) {
        printf("%d %d\\n", t[r][0], t[r][1]);
    }
    return 0;
}""",
            "output": "1 4\n2 5\n3 6",
            "dry_run": [
                "`a[0][2]` (`3`) moves to `t[2][0]`.",
                "`a[1][0]` (`4`) moves to `t[0][1]`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: 2x2 Matrix Multiplication with Zero-Initialised Result",
            "why": "Demonstrates the 3-loop dot-product engine.",
            "code": """#include <stdio.h>

int main(void) {
    int A[2][2] = {{1, 2}, {3, 4}};
    int B[2][2] = {{5, 6}, {7, 8}};
    int C[2][2] = {0};

    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 2; c++) {
            for (int k = 0; k < 2; k++) {
                C[r][c] += A[r][k] * B[k][c];
            }
        }
    }

    printf("%d %d\\n%d %d\\n", C[0][0], C[0][1], C[1][0], C[1][1]);
    return 0;
}""",
            "output": "19 22\n43 50",
            "dry_run": [
                "`C[0][0]` = `1*5 + 2*7 = 19`; `C[0][1]` = `1*6 + 2*8 = 22`.",
                "`C[1][0]` = `3*5 + 4*7 = 43`; `C[1][1]` = `3*6 + 4*8 = 50`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `C` output random garbage numbers?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int A[2][2] = {{1, 1}, {1, 1}}, B[2][2] = {{2, 2}, {2, 2}};
    int C[2][2];
    for (int r = 0; r < 2; r++)
        for (int c = 0; c < 2; c++)
            for (int k = 0; k < 2; k++)
                C[r][c] += A[r][k] * B[k][c];
    printf("%d\\n", C[0][0]);
    return 0;
}""",
            "diagnosis": "`int C[2][2];` was never zeroed (`= {0}`), so `+=` adds onto random stack garbage!",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int A[2][2] = {{1, 1}, {1, 1}}, B[2][2] = {{2, 2}, {2, 2}};
    int C[2][2] = {0};
    for (int r = 0; r < 2; r++)
        for (int c = 0; c < 2; c++)
            for (int k = 0; k < 2; k++)
                C[r][c] += A[r][k] * B[k][c];
    printf("%d\\n", C[0][0]);
    return 0;
}"""
        },
        "mistakes": [
            "Forgetting `= {0}` on the output matrix before using `+=`.",
            "Confusing `arr[rows][cols]` order.",
            "Attempting to add matrices of unequal dimensions."
        ],
        "practice": {
            "Easy": "Compute the row-wise sum of each row in a 3x3 matrix.",
            "Medium": "Sum both diagonals of a 3x3 square matrix.",
            "Hard": "Verify whether a 3x3 matrix is an Identity Matrix (`1`s on main diagonal, `0`s elsewhere)."
        }
    },
    {
        "id": "10",
        "level": "Level 3 · Arrays & Strings",
        "title": "Strings, Null Terminators and Safe Buffer I/O",
        "summary": "Work with null-terminated char arrays, safe fgets() line reading, and <string.h> functions.",
        "jargon": [
            ("C String", "Null-terminated character array, text buffer", "A `char` array whose text ends at the special sentinel character `'\\0'`.", "A beaded necklace with a knot at the end so the beads don't fall off."),
            ("Null Terminator (`'\\0'`)", "End-of-string marker, ASCII zero byte", "A hidden zero byte (`0`) automatically added at the end of string literals so `printf` and `strlen` know where to stop.", "Saying 'Over' on a walkie-talkie so the listener knows you finished speaking."),
            ("Buffer Overflow", "Spilling past array capacity, memory overwrite", "Writing more characters into a `char` array than it was sized to hold.", "Pouring 2 litres of milk into a 1-litre jug so it spills all over the table."),
            ("Lexicographical Order", "Dictionary order, ASCII alphabetical order", "Comparing strings character-by-character using their ASCII codes (`'A'` = 65, `'a'` = 97).", "How words are ordered in an English dictionary.")
        ],
        "analogy": "A C string is like a train where the final coach carries a glowing red **STOP (`'\\0'`)** sign. Functions like `printf(\"%s\")` and `strlen()` walk down the train until they see `'\\0'`. Without `'\\0'`, they keep walking into random memory!",
        "visual": """char city[6] = "HUBLI";
Index:   0     1     2     3     4     5
Bytes: ['H'] ['U'] ['B'] ['L'] ['I'] ['\\0']  <-- Null terminator (ASCII 0)
strlen(city) == 5   |   sizeof(city) == 6""",
        "concepts": [
            ("1. Always Leave +1 Byte for `'\\0'`",
             "`\"HELLO\"` has 5 letters, so it requires `char s[6]` (5 letters + 1 `'\\0'`). Note: `'\\0'` (ASCII 0) is completely different from `'0'` (digit zero, ASCII 48)."),
            ("2. Safe Line Input with `fgets()` (and `scanf` Newline Trap)",
             "Never use `gets()`. Use `fgets(buf, sizeof(buf), stdin)` and remove trailing `'\\n'` with `buf[strcspn(buf, \"\\n\")] = '\\0';`. Note: if `scanf(\"%d\", &n)` runs right before `fgets`, `scanf` leaves `'\\n'` in the input buffer—consume it first!"),
            ("3. Comparing Strings with `strcmp()`",
             "`s1 == s2` compares memory addresses, NOT text! Always check `strcmp(s1, s2) == 0`.")
        ],
        "simple_example": {
            "title": "Simple: Counting Vowels Until `'\\0'`",
            "why": "Demonstrates walking a string safely without needing `strlen` upfront.",
            "code": """#include <stdio.h>

int main(void) {
    char college[] = "Bapuji Institute";
    int vowels = 0;

    for (int i = 0; college[i] != '\\0'; i++) {
        char c = college[i];
        if (c=='a'||c=='e'||c=='i'||c=='o'||c=='u'||
            c=='A'||c=='E'||c=='I'||c=='O'||c=='U') {
            vowels++;
        }
    }

    printf("Vowels in \\"%s\\" = %d\\n", college, vowels);
    return 0;
}""",
            "output": "Vowels in \"Bapuji Institute\" = 7",
            "dry_run": [
                "Loop checks `college[i] != '\\0'` at each index `0..15`.",
                "Counts `'a','u','i','I','i','u','e'` -> `7` vowels, stopping at index 16 (`'\\0'`)."
            ]
        },
        "challenging_example": {
            "title": "Challenging: In-Place Palindrome Check & Strip Spaces",
            "why": "Demonstrates two-index string manipulation in $O(n)$ time without extra buffers.",
            "code": """#include <stdio.h>
#include <string.h>

int main(void) {
    char word[] = "level";
    size_t len = strlen(word);
    int isPalindrome = 1;

    for (size_t i = 0; i < len / 2; i++) {
        if (word[i] != word[len - 1 - i]) {
            isPalindrome = 0;
            break;
        }
    }

    printf("\\"%s\\" -> %s\\n", word, isPalindrome ? "Palindrome" : "Not Palindrome");
    return 0;
}""",
            "output": "\"level\" -> Palindrome",
            "dry_run": [
                "`len = 5`, `len / 2 = 2`.",
                "`i = 0`: `word[0]` (`'l'`) == `word[4]` (`'l'`).",
                "`i = 1`: `word[1]` (`'e'`) == `word[3]` (`'e'`). Middle `'v'` matches itself."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `if (a == b)` print 'Different' even though both hold \"C17\"?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    char a[] = "C17";
    char b[] = "C17";
    if (a == b) printf("Same\\n");
    else printf("Different\\n");
    return 0;
}""",
            "diagnosis": "`a == b` compares the starting RAM addresses of two separate arrays, which are always different! Use `strcmp(a, b) == 0`.",
            "fixed_code": """#include <stdio.h>
#include <string.h>

int main(void) {
    char a[] = "C17";
    char b[] = "C17";
    if (strcmp(a, b) == 0) printf("Same\\n");
    else printf("Different\\n");
    return 0;
}"""
        },
        "mistakes": [
            "Using `==` instead of `strcmp(s1, s2) == 0`.",
            "Forgetting space for `'\\0'` (`char s[3] = \"CAT\";` truncates `'\\0'`).",
            "Using `gets()` instead of `fgets()`."
        ],
        "practice": {
            "Easy": "Read a full name with `fgets`, strip `'\\n'`, and print its length manually without `strlen`.",
            "Medium": "Reverse a string in-place without declaring a second array.",
            "Hard": "Write a function that removes all spaces from a string in-place using read/write indices."
        }
    },
    {
        "id": "11",
        "level": "Level 3 · Arrays & Strings",
        "title": "Searching Algorithms: Linear and Binary Search",
        "summary": "Find target values in unsorted and sorted arrays and understand O(n) vs O(log n) speed.",
        "jargon": [
            ("Linear Search", "Sequential scan, one-by-one check", "Checking every element from index `0` to `n - 1` until the target is found.", "Checking every shirt on a clothing rack from left to right to find Medium size."),
            ("Binary Search", "Half-interval search, dictionary lookup", "Repeatedly checking the middle element of a **sorted** array and throwing away the half that cannot contain the target.", "Looking up 'Sushank' in a dictionary: open the middle ('M'), discard A–M, open the middle of N–Z, and repeat."),
            ("Big-O Complexity", "Growth rate, step-count scaling", "Describes how fast the number of steps grows as input size `n` grows ($O(n)$ = linear, $O(\\log n)$ = logarithmic).", "Comparing walking 1,000 stairs one-by-one ($O(n)$) vs. taking an express lift that halves the remaining floors each stop ($O(\\log n)$)."),
            ("Precondition", "Mandatory requirement before starting", "A rule that must already be true before calling an algorithm (Binary Search requires sorted data).", "You must plug in a toaster before pressing the lever.")
        ],
        "analogy": "Suppose I pick a secret number between 1 and 1,000. Guessing 1, 2, 3... (**Linear Search**) takes up to 1,000 guesses. Guessing 500, then 750, then 875 (**Binary Search**) finds *any* number in at most **10 guesses**!",
        "visual": """Binary Search for target = 23:
[ 4,  8, 15, 16, 23, 42, 50 ]   low=0, high=6 -> mid=3 (16 < 23, discard left!)
                  ▲   ▲   ▲
[ 4,  8, 15, 16, 23, 42, 50 ]   low=4, high=6 -> mid=5 (42 > 23, discard right!)
                  ▲
[ 4,  8, 15, 16, 23, 42, 50 ]   low=4, high=4 -> mid=4 (23 == 23 FOUND!)""",
        "concepts": [
            ("1. Linear Search — $O(n)$",
             "Works on **both sorted and unsorted** arrays. Returns the first matching index, or `-1` if absent."),
            ("2. Binary Search — $O(\\log n)$",
             "Requires a **sorted** array. Always compute `mid = low + (high - low) / 2` so `low + high` never overflows `int`."),
            ("3. Updating `low` and `high` Properly",
             "Move `low = mid + 1` or `high = mid - 1` (never `mid` itself) so the search range strictly shrinks every step.")
        ],
        "simple_example": {
            "title": "Simple: Linear Search with `-1` Sentinel",
            "why": "Demonstrates clean early return on match and `-1` when missing.",
            "code": """#include <stdio.h>

int linearSearch(const int a[], int n, int target) {
    for (int i = 0; i < n; i++) {
        if (a[i] == target) return i;
    }
    return -1;
}

int main(void) {
    int rolls[] = {45, 12, 89, 33, 71};
    printf("Index of 33: %d\\n", linearSearch(rolls, 5, 33));
    printf("Index of 99: %d\\n", linearSearch(rolls, 5, 99));
    return 0;
}""",
            "output": "Index of 33: 3\nIndex of 99: -1",
            "dry_run": [
                "Scans indices `0, 1, 2, 3`; finds `33` at index `3` and returns `3`.",
                "For `99`, finishes all 5 checks and returns `-1`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Overflow-Safe Iterative Binary Search",
            "why": "Demonstrates logarithmic narrowing and comparison counting.",
            "code": """#include <stdio.h>

int binarySearch(const int a[], int n, int target) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}

int main(void) {
    int sorted[] = {10, 20, 30, 40, 50, 60, 70};
    printf("Found 60 at index: %d\\n", binarySearch(sorted, 7, 60));
    return 0;
}""",
            "output": "Found 60 at index: 5",
            "dry_run": [
                "`low=0, high=6` -> `mid=3` (`40 < 60`) -> `low=4`.",
                "`low=4, high=6` -> `mid=5` (`60 == 60`) -> returns `5` in just 2 steps!"
            ]
        },
        "debug_lab": {
            "prompt": "Why does this Binary Search hang forever on a missing target?",
            "buggy_code": """int badBinary(const int a[], int n, int target) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = (low + high) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) low = mid;
        else high = mid;
    }
    return -1;
}""",
            "diagnosis": "Setting `low = mid` or `high = mid` fails to exclude `mid`, trapping `low` and `high` forever when 2 elements remain! Use `mid + 1` and `mid - 1`.",
            "fixed_code": """int goodBinary(const int a[], int n, int target) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}"""
        },
        "mistakes": [
            "Running Binary Search on an unsorted array.",
            "Returning `0` instead of `-1` when not found (`0` is the first valid index!).",
            "Writing `low = mid` instead of `low = mid + 1`."
        ],
        "practice": {
            "Easy": "Count how many times `target` appears in an unsorted array using linear search.",
            "Medium": "Implement recursive binary search and trace its base case.",
            "Hard": "Use binary search to find the **first** occurrence of `target` in a sorted array with duplicates."
        }
    },
    {
        "id": "12",
        "level": "Level 3 · Arrays & Strings",
        "title": "Elementary Sorting: Bubble, Selection and Insertion Sort",
        "summary": "Compare O(n^2) sorting strategies, swap counts, best-case behavior, and stability.",
        "jargon": [
            ("In-Place Sort", "Zero-extra-array sort, $O(1)$ memory sort", "Rearranging elements directly inside the original array without allocating a second copy.", "Rearranging books on a single shelf by swapping them rather than buying a second bookshelf."),
            ("Stable Sort", "Order-preserving sort, tie-breaker safe", "If two items have equal keys (e.g., two students both scored 90), they stay in their original arrival order.", "Two people arriving at a queue at the same time keep their exact arrival order after sorting by ticket class."),
            ("Pass", "One full sweep, one outer loop round", "One complete scan across the unsorted portion of the array.", "Checking every height in a line of students once from front to back.")
        ],
        "analogy": "**Insertion Sort** is exactly how you arrange playing cards in your hand: you pick up each new card and slide bigger cards one slot right until you create the exact gap where the new card fits.",
        "visual": """Algorithm        Best Case    Worst Case    Swaps       Stable?
────────────────────────────────────────────────────────────────
Bubble Sort        O(n)*        O(n^2)      Many         Yes
Selection Sort     O(n^2)       O(n^2)      <= n - 1     No
Insertion Sort     O(n)         O(n^2)      Shifts       Yes
(*requires early-exit `swapped` flag)""",
        "concepts": [
            ("1. Bubble Sort",
             "Swaps adjacent out-of-order pairs (`a[j] > a[j+1]`), bubbling the largest value to the end each pass. Stopping early when `swapped == 0` gives $O(n)$ best-case speed."),
            ("2. Selection Sort",
             "Finds the smallest item in the remaining unsorted region and swaps it once into slot `i` (at most `n - 1` swaps total, always $O(n^2)$ comparisons)."),
            ("3. Insertion Sort",
             "Shifts elements strictly greater than `key` (`a[j] > key`) right and drops `key` into the gap—fast $O(n)$ on nearly sorted data and naturally **stable**.")
        ],
        "simple_example": {
            "title": "Simple: Selection Sort (Minimum Swaps)",
            "why": "Demonstrates finding `minIdx` first before performing a single swap per pass.",
            "code": """#include <stdio.h>

void selectionSort(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int minIdx = i;
        for (int j = i + 1; j < n; j++) {
            if (a[j] < a[minIdx]) minIdx = j;
        }
        if (minIdx != i) {
            int tmp = a[i];
            a[i] = a[minIdx];
            a[minIdx] = tmp;
        }
    }
}

int main(void) {
    int arr[] = {29, 10, 14, 37, 13};
    selectionSort(arr, 5);
    for (int i = 0; i < 5; i++) printf("%d ", arr[i]);
    printf("\\n");
    return 0;
}""",
            "output": "10 13 14 29 37",
            "dry_run": [
                "`i=0`: smallest is `10` (idx 1) -> swaps with `29`.",
                "`i=1`: smallest in `1..4` is `13` (idx 4) -> swaps with `29`.",
                "`i=2`: `14` is already smallest -> 0 swaps. `i=3`: swaps `29` and `37`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Stable Insertion Sort with Shift Tracking",
            "why": "Shows shift-based insertion without swaps and preserves stability via strict `>`.",
            "code": """#include <stdio.h>

void insertionSort(int a[], int n) {
    for (int i = 1; i < n; i++) {
        int key = a[i];
        int j = i - 1;
        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}

int main(void) {
    int data[] = {12, 11, 13, 5, 6};
    insertionSort(data, 5);
    for (int i = 0; i < 5; i++) printf("%d ", data[i]);
    printf("\\n");
    return 0;
}""",
            "output": "5 6 11 12 13",
            "dry_run": [
                "`i=1 (key=11)`: shifts `12` right -> `{11, 12, 13, 5, 6}`.",
                "`i=3 (key=5)`: shifts `13, 12, 11` right -> `{5, 11, 12, 13, 6}`.",
                "`i=4 (key=6)`: shifts `13, 12, 11` right -> `{5, 6, 11, 12, 13}`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this Bubble Sort read out of bounds on `a[j + 1]`?",
            "buggy_code": """void badBubble(int a[], int n) {
    for (int p = 0; p < n - 1; p++) {
        for (int j = 0; j < n; j++) {
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }
        }
    }
}""",
            "diagnosis": "When `j == n - 1`, `a[j + 1]` reads `a[n]` (out of bounds)! Bound `j < n - 1 - p`.",
            "fixed_code": """void goodBubble(int a[], int n) {
    for (int p = 0; p < n - 1; p++) {
        int swapped = 0;
        for (int j = 0; j < n - 1 - p; j++) {
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                swapped = 1;
            }
        }
        if (!swapped) break;
    }
}"""
        },
        "mistakes": [
            "Using `j < n` instead of `j < n - 1` when accessing `a[j + 1]`.",
            "Writing `a[j] >= key` in Insertion Sort (breaks stability).",
            "Assuming $O(n^2)$ sorts are fast enough for 1,000,000 items (use `qsort` in $O(n \\log n)$)."
        ],
        "practice": {
            "Easy": "Modify Selection Sort to arrange numbers in descending order.",
            "Medium": "Count total comparisons and swaps made by Bubble Sort on `{5, 4, 3, 2, 1}`.",
            "Hard": "Sort an array of C strings alphabetically using Selection Sort and `strcmp`."
        }
    },
    {
        "id": "13",
        "level": "Level 4 · Pointers Mastery",
        "title": "Computer Memory, Addresses and Pointer Basics",
        "summary": "Demystify RAM addresses, `&` (address-of), pointer declaration, and `*` (dereferencing).",
        "jargon": [
            ("Memory Address", "RAM house number, byte location", "A unique hexadecimal number (like `0x1004`) identifying where a byte lives in computer RAM.", "Your home's street door number (e.g., #42 Vidya Nagar)."),
            ("Pointer", "Address holder, location variable", "A variable whose stored value is the **memory address** of another variable—NOT the target's data itself.", "A sticky note with '#42 Vidya Nagar' written on it. The note is not the house; it tells you where the house is."),
            ("Address-Of (`&`)", "Location finder, 'where-is' operator", "Unary `&` placed before a variable (`&score`) asks C: 'What RAM address does `score` live at?'", "Looking up a friend's home address in your phone contacts."),
            ("Dereference (`*`)", "Follow-the-address, indirect access", "Unary `*` placed before a pointer (`*ptr`) follows the address inside `ptr` to read or edit the target variable.", "Driving to '#42 Vidya Nagar' and painting the front door."),
            ("Indirection", "Indirect access, accessing via address", "Reading or changing a variable through its pointer instead of using its original name directly.", "Asking a courier to deliver a package to an address rather than handing it to the person yourself.")
        ],
        "analogy": "Imagine RAM is a long hostel corridor with numbered rooms. `int score = 20;` puts the student (`20`) inside **Room `0x1004`**. `int *ptr = &score;` writes **`0x1004`** on a slip of paper (`ptr`). Writing `*ptr = 95;` means: *'Walk to the room written on `ptr` (`0x1004`) and change the value inside to `95`!'*",
        "visual": """Variable     RAM Address     Stored Value       What It Actually Is
──────────────────────────────────────────────────────────────────────
score          0x1004        [    20    ]       The actual integer data
ptr            0x1008        [  0x1004  ] ──┐   Only the RAM address of score!
                                            │
*ptr  ──(follow address 0x1004)─────────────┘──> reads or changes 20""",
        "concepts": [
            ("1. What a Pointer Stores vs. What It Does NOT Store",
             "A pointer (`int *ptr;`) stores **only an address** (or `NULL`). It does NOT store the integer `20`, and declaring `int *ptr;` does NOT create an `int` to point to—you must point it at an existing variable (`ptr = &score;`)."),
            ("2. Two Meanings of `*`",
             "1) In a **declaration** (`int *ptr;`), `*` tells the compiler '`ptr` is a pointer to `int`'.\n"
             "2) In an **expression** (`*ptr = 95;`), `*` **dereferences** (follows) that address."),
            ("3. Printing Addresses Safely",
             "Always use `%p` with `(void *)ptr` in `printf` to inspect addresses.")
        ],
        "simple_example": {
            "title": "Simple: Viewing Addresses and Changing a Variable via `*ptr`",
            "why": "Proves that `ptr` holds `&score` and that `*ptr = 95` mutates `score` directly.",
            "code": """#include <stdio.h>

int main(void) {
    int score = 20;
    int *ptr = &score;

    printf("score value:   %d\\n", score);
    printf("score address: %p\\n", (void *)&score);
    printf("ptr holds:     %p\\n", (void *)ptr);
    printf("*ptr reads:    %d\\n", *ptr);

    *ptr = 95;
    printf("Updated score: %d\\n", score);
    return 0;
}""",
            "output": "score value:   20\nscore address: 0x7ffd... (matches ptr)\nptr holds:     0x7ffd... (matches &score)\n*ptr reads:    20\nUpdated score: 95",
            "dry_run": [
                "`score` lives at address (say) `0x1004` with value `20`.",
                "`ptr` stores `0x1004` (`&score`).",
                "`*ptr = 95` follows `0x1004` and overwrites `20` with `95`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Rebinding a Pointer vs. Pointer-to-Pointer (`int **`)",
            "why": "Clarifies changing *which house* a pointer points to vs. changing the value inside the house.",
            "code": """#include <stdio.h>

int main(void) {
    int roomA = 10, roomB = 20;
    int *p = &roomA;
    int **pp = &p;

    **pp += 5;      /* Two hops: pp -> p -> roomA becomes 15 */
    *pp = &roomB;   /* One hop: changes p itself to point to roomB! */
    *p += 100;      /* One hop: roomB becomes 120 */

    printf("roomA = %d, roomB = %d, *p = %d\\n", roomA, roomB, *p);
    return 0;
}""",
            "output": "roomA = 15, roomB = 120, *p = 120",
            "dry_run": [
                "Start: `pp` points to `p`, and `p` points to `roomA` (`10`).",
                "`**pp += 5` follows both arrows to `roomA`, making `roomA = 15`.",
                "`*pp = &roomB` dereferences `pp` once, changing `p` itself to `&roomB`.",
                "`*p += 100` now edits `roomB` (`120`), leaving `roomA` at `15`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this snippet crash immediately with a Segmentation Fault?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int *ptr;
    *ptr = 42;
    printf("%d\\n", *ptr);
    return 0;
}""",
            "diagnosis": "`int *ptr;` is **uninitialised**—it holds a random garbage address! `*ptr = 42` tries to write `42` into unowned memory and crashes. Always point `ptr` to a real variable (`&x`) or `NULL` first.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int x = 0;
    int *ptr = &x;
    *ptr = 42;
    printf("%d\\n", *ptr);
    return 0;
}"""
        },
        "mistakes": [
            "Writing `int* a, b;` thinking both are pointers (`b` is a plain `int`! Write `int *a, *b;`).",
            "Confusing `ptr` (the address) with `*ptr` (the value at that address).",
            "Dereferencing an uninitialised pointer."
        ],
        "practice": {
            "Easy": "Point one `int *p` at `a = 10`, print `*p`, then rebind `p = &b` (`b = 25`) and print `*p`.",
            "Medium": "Add two `double` numbers using only pointers (`*p1 + *p2`) and save the answer via `*pOut`.",
            "Hard": "Use `int **` to write a function `void redirect(int **ptrRef, int *newTarget)` that rebinds a caller's pointer."
        }
    },
    {
        "id": "14",
        "level": "Level 4 · Pointers Mastery",
        "title": "Pointers, Arrays and Pointer Arithmetic",
        "summary": "Master array-to-pointer decay, scaled pointer stepping (`p + k`), and `const` pointer rules.",
        "jargon": [
            ("Array Decay", "Implicit pointer conversion, shrinking to first address", "In most expressions, an array's name automatically converts into a pointer to its first element (`&arr[0]`).", "Handing someone the street address of the first house on a block instead of lifting the entire block of houses."),
            ("Pointer Arithmetic", "Element-scaled stepping, typed address math", "Adding `1` to `int *p` advances by `sizeof(int)` bytes (4 bytes), landing squarely on the next `int`.", "Saying 'walk 2 houses down': you move 2 full house-widths, not 2 centimeters."),
            ("Lvalue", "Modifiable memory location, assignable target", "An expression referring to an assignable memory slot (variables and `*ptr` are lvalues; array names are non-modifiable lvalues).", "A whiteboard you can erase and rewrite vs. a printed street sign bolted into concrete.")
        ],
        "analogy": "Pointer arithmetic scales automatically by the item's size: adding `+ 1` to a `char *` steps **1 byte** forward, while adding `+ 1` to an `int *` steps **4 bytes** forward—always landing cleanly on the start of the next item.",
        "visual": """int arr[4] = { 10, 20, 30, 40 };   (assuming sizeof(int) == 4)
Address:     0x2000   0x2004   0x2008   0x200C
Pointer:      p        p + 1    p + 2    p + 3
Subscript:   arr[0]   arr[1]   arr[2]   arr[3]   <-- arr[i] === *(arr + i)""",
        "concepts": [
            ("1. `arr[i]` Is Literally `*(arr + i)`",
             "When `arr` decays to `&arr[0]`, adding `i` steps `i` elements forward and `*` reads that element."),
            ("2. One-Past-the-End Boundary Rule",
             "C allows computing `int *end = arr + N;` to mark where a loop stops (`while (p < end)`), **but you must never dereference `*end`**."),
            ("3. Reading `const` with Pointers Right-to-Left",
             "- `const int *p`: Data is read-only (`*p = 5` illegal; `p++` allowed).\n"
             "- `int *const p`: Pointer is locked (`*p = 5` allowed; `p++` illegal).\n"
             "- `const int *const p`: Both pointer and data are read-only.")
        ],
        "simple_example": {
            "title": "Simple: Summing an Array via Pointer Stepping",
            "why": "Shows `p < end` sentinel traversal without an integer index `i`.",
            "code": """#include <stdio.h>

int main(void) {
    int values[] = {10, 20, 30, 40, 50};
    int *p = values;
    int *end = values + 5;
    int total = 0;

    while (p < end) {
        total += *p;
        p++;
    }

    printf("Total = %d\\n", total);
    return 0;
}""",
            "output": "Total = 150",
            "dry_run": [
                "`p` starts at `&values[0]`; `end` points just past `&values[4]`.",
                "Each `p++` advances 4 bytes to the next integer until `p == end`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Two-Pointer In-Place Array Reversal",
            "why": "Uses `left < right` pointer comparison and dereferenced swaps.",
            "code": """#include <stdio.h>

void reverseArray(int *left, int *right) {
    while (left < right) {
        int tmp = *left;
        *left = *right;
        *right = tmp;
        left++;
        right--;
    }
}

int main(void) {
    int nums[] = {10, 20, 30, 40, 50};
    reverseArray(nums, nums + 4);
    for (int i = 0; i < 5; i++) printf("%d ", nums[i]);
    printf("\\n");
    return 0;
}""",
            "output": "50 40 30 20 10",
            "dry_run": [
                "`left` (`&nums[0]`) and `right` (`&nums[4]`) swap `10` & `50`, then `20` & `40`.",
                "When both meet at `&nums[2]`, `left < right` becomes false and stops."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `sizeof(arr)` inside `checkSize` print `8` instead of `20`?",
            "buggy_code": """#include <stdio.h>

void checkSize(int arr[5]) {
    printf("Bytes = %zu\\n", sizeof(arr));
}

int main(void) {
    int data[5] = {1, 2, 3, 4, 5};
    checkSize(data);
    return 0;
}""",
            "diagnosis": "In a function parameter list, `int arr[5]` decays into `int *arr` (an 8-byte pointer on 64-bit systems). Always pass the element count `size_t n` as a separate parameter!",
            "fixed_code": """#include <stdio.h>

void checkSize(const int *arr, size_t n) {
    printf("Bytes = %zu\\n", n * sizeof(*arr));
}

int main(void) {
    int data[5] = {1, 2, 3, 4, 5};
    checkSize(data, 5);
    return 0;
}"""
        },
        "mistakes": [
            "Using `sizeof(arr)` inside a function expecting the caller's full array size.",
            "Dereferencing the one-past-the-end pointer `arr + n`.",
            "Trying to reassign an array name (`arr = ptr;`)."
        ],
        "practice": {
            "Easy": "Compute string length `myStrlen(const char *s)` using pointer subtraction (`end - s`).",
            "Medium": "Write `int *findValue(int *arr, int n, int target)` returning a pointer to the match or `NULL`.",
            "Hard": "Write `void copyBytes(char *dst, const char *src, size_t n)` using pointer arithmetic only."
        }
    },
    {
        "id": "15",
        "level": "Level 4 · Pointers Mastery",
        "title": "Passing Pointers to Functions and Pointer Hazards",
        "summary": "Return multiple values via out-pointers and eliminate NULL, wild, and dangling pointers.",
        "jargon": [
            ("Out-Parameter", "Output pointer, write-back address", "A pointer passed to a function so the function can write results directly into the caller's variables.", "Handing an empty envelope (`&result`) to a clerk so they can put your receipt inside it."),
            ("NULL Pointer", "Empty address sentinel, intentional zero pointer", "A pointer explicitly set to `NULL` to indicate 'I currently point to nothing valid.'", "A blank contact entry showing 'No Phone Number' instead of a fake number."),
            ("Wild Pointer", "Uninitialised pointer, garbage address", "A local pointer declared without `= NULL` or `= &var`, holding random stack junk.", "Dialing a random scribbled number on a scrap of paper."),
            ("Dangling Pointer", "Stale address, dead-target pointer", "A pointer that still holds the address of a variable whose lifetime has already ended (returned stack frame or freed heap).", "Keeping a hotel keycard after checking out—the room is no longer yours.")
        ],
        "analogy": "A **dangling pointer** is like saving the table number of a food-court table after you leave: later, someone else sits there, and walking back to grab food from that table (**dereferencing**) causes trouble!",
        "visual": """Hazard Type          How It Happens                        How to Prevent It
────────────────────────────────────────────────────────────────────────────
Wild Pointer         `int *p;` (uninitialised)             Always init: `int *p = NULL;`
NULL Dereference     `*p` when `p == NULL`                 Check `if (p != NULL)` first
Dangling Pointer     `return &localVar;` or use after free Never return local addresses""",
        "concepts": [
            ("1. Returning Multiple Outputs via Pointers",
             "Since `return` sends back only one value, pass pointers (`int *minOut, int *maxOut`) to fill multiple variables in `main()`."),
            ("2. Why `return &localVar;` Is Always a Bug",
             "Local variables vanish the instant their function returns. Returning `&localVar` hands the caller a **dangling pointer**."),
            ("3. Defensive Guard Clauses",
             "Always check `if (ptr == NULL) return 0;` at the top of functions accepting pointers.")
        ],
        "simple_example": {
            "title": "Simple: Returning Quotient and Remainder Together",
            "why": "Uses the return value for success/failure (`1`/`0`) and pointers for the two outputs.",
            "code": """#include <stdio.h>

int divideWithRemainder(int a, int b, int *quot, int *rem) {
    if (b == 0 || quot == NULL || rem == NULL) {
        return 0;
    }
    *quot = a / b;
    *rem = a % b;
    return 1;
}

int main(void) {
    int q = 0, r = 0;
    if (divideWithRemainder(23, 5, &q, &r)) {
        printf("23 / 5 -> Quotient = %d, Remainder = %d\\n", q, r);
    }
    return 0;
}""",
            "output": "23 / 5 -> Quotient = 4, Remainder = 3",
            "dry_run": [
                "`main` passes `&q` and `&r`.",
                "`divideWithRemainder` checks `b != 0` and non-null pointers, writes `4` into `*quot` and `3` into `*rem`, and returns `1`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Safe Array Min/Max Extractor API",
            "why": "Combines `const` read-only input array protection with validated out-pointers.",
            "code": """#include <stdio.h>

int getMinMax(const int *arr, size_t n, int *outMin, int *outMax) {
    if (arr == NULL || n == 0 || outMin == NULL || outMax == NULL) {
        return 0;
    }
    int lo = arr[0], hi = arr[0];
    for (size_t i = 1; i < n; i++) {
        if (arr[i] < lo) lo = arr[i];
        if (arr[i] > hi) hi = arr[i];
    }
    *outMin = lo;
    *outMax = hi;
    return 1;
}

int main(void) {
    int scores[] = {74, 92, 61, 88, 95};
    int lowest = 0, highest = 0;
    if (getMinMax(scores, 5, &lowest, &highest)) {
        printf("Lowest = %d, Highest = %d\\n", lowest, highest);
    }
    return 0;
}""",
            "output": "Lowest = 61, Highest = 95",
            "dry_run": [
                "Guard clause blocks `NULL` pointers or empty arrays (`n == 0`).",
                "Finds `61` and `95` in one pass and writes them into `lowest` and `highest`."
            ]
        },
        "debug_lab": {
            "prompt": "Why is returning `&answer` from `makeInt` undefined behaviour?",
            "buggy_code": """#include <stdio.h>

int *makeInt(void) {
    int answer = 99;
    return &answer;
}

int main(void) {
    int *p = makeInt();
    printf("%d\\n", *p);
    return 0;
}""",
            "diagnosis": "`answer` is destroyed when `makeInt()` finishes! `p` becomes a dangling pointer. Fix by passing an out-pointer from `main()`.",
            "fixed_code": """#include <stdio.h>

void setInt(int *out) {
    if (out != NULL) *out = 99;
}

int main(void) {
    int value = 0;
    setInt(&value);
    printf("%d\\n", value);
    return 0;
}"""
        },
        "mistakes": [
            "Returning the address of a local non-static variable.",
            "Passing `x` instead of `&x` to a function expecting `int *`.",
            "Dereferencing a pointer before checking `ptr != NULL`."
        ],
        "practice": {
            "Easy": "Write `void swapInts(int *a, int *b)` and test it on two integers.",
            "Medium": "Write `void orderTwo(int *small, int *large)` so `*small <= *large` after calling.",
            "Hard": "Write `int splitTime(int totalSec, int *h, int *m, int *s)` rejecting negative seconds."
        }
    },
    {
        "id": "16",
        "level": "Level 4 · Pointers Mastery",
        "title": "Dynamic Memory Allocation: malloc, calloc, realloc and free",
        "summary": "Allocate heap memory at runtime, resize safely with realloc, and prevent memory leaks.",
        "jargon": [
            ("Heap", "Dynamic memory pool, runtime warehouse", "A large pool of RAM where your program can request custom-sized memory blocks at runtime that survive across function calls.", "Renting a warehouse unit: it stays yours until you explicitly cancel the lease (`free`)."),
            ("`malloc`", "Memory allocate, raw heap request", "Requests `N` bytes on the heap; fast, but leaves random uninitialised bytes inside.", "Renting an empty unfurnished apartment—you must put furniture inside before using it."),
            ("`calloc`", "Clear allocate, zeroed heap array", "Allocates space for `count` items and wipes every byte to `0` automatically.", "Renting a freshly cleaned, zeroed-out room."),
            ("Memory Leak", "Forgotten allocation, lost heap block", "Heap memory allocated with `malloc`/`calloc` that you never `free()` and lose the pointer to.", "Renting 100 warehouse units and throwing away the keys—you keep paying RAM until the program closes."),
            ("Use-After-Free", "Accessing released RAM, stale heap read", "Reading or writing heap memory *after* calling `free(ptr)` on it.", "Walking back into a warehouse unit after ending your lease.")
        ],
        "analogy": "**Stack memory** is like a restaurant paper napkin—automatically given and thrown away when your meal ends. **Heap memory (`malloc`)** is like a rented bike—you can ride it anywhere in the city across multiple functions, **but you are responsible for returning it (`free`)** when done.",
        "visual": """Stack (Automatic)                 Heap (<stdlib.h> Manual)
┌──────────────────┐              ┌──────────────────────────────────┐
│ int *arr ────────┼─────────────>│ [ 100 ][ 200 ][ 300 ][ 400 ]     │
└──────────────────┘              └──────────────────────────────────┘
Vanishes on return                Survives until free(arr) is called!""",
        "concepts": [
            ("1. `malloc` vs. `calloc` and `sizeof *ptr`",
             "Write `int *p = malloc(n * sizeof *p);` (or `calloc(n, sizeof *p)` for zeroed memory). Always check `if (p == NULL)` immediately."),
            ("2. Never Overwrite `ptr` Directly with `realloc`",
             "Always use a temporary pointer: `int *tmp = realloc(p, newBytes);`—if `realloc` fails and returns `NULL`, your original `p` is still intact so you can free it without leaking!"),
            ("3. One `free()` per Allocation + Set `p = NULL`",
             "Never `free` the same block twice (**double-free UB**). Set `p = NULL;` right after `free(p);`.")
        ],
        "simple_example": {
            "title": "Simple: Runtime Dynamic Array with `malloc` and `free`",
            "why": "Demonstrates `sizeof *arr`, `NULL` guard, and safe `free` cleanup.",
            "code": """#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t n = 4;
    int *arr = malloc(n * sizeof *arr);
    if (arr == NULL) {
        fprintf(stderr, "Out of memory!\\n");
        return 1;
    }

    for (size_t i = 0; i < n; i++) {
        arr[i] = (int)(i + 1) * 100;
        printf("%d ", arr[i]);
    }
    printf("\\n");

    free(arr);
    arr = NULL;
    return 0;
}""",
            "output": "100 200 300 400",
            "dry_run": [
                "`malloc(4 * sizeof(int))` allocates 16 bytes on the heap.",
                "Populates `100, 200, 300, 400`, prints them, releases RAM with `free(arr)`, and resets `arr = NULL`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Safe Buffer Expansion with Temporary `realloc`",
            "why": "Prevents leaking the original allocation if `realloc` returns `NULL`.",
            "code": """#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t cap = 2;
    int *list = calloc(cap, sizeof *list);
    if (list == NULL) return 1;

    list[0] = 10;
    list[1] = 20;

    size_t newCap = 4;
    int *tmp = realloc(list, newCap * sizeof *list);
    if (tmp == NULL) {
        free(list);
        return 1;
    }
    list = tmp;
    list[2] = 30;
    list[3] = 40;

    for (size_t i = 0; i < newCap; i++) printf("%d ", list[i]);
    printf("\\n");

    free(list);
    list = NULL;
    return 0;
}""",
            "output": "10 20 30 40",
            "dry_run": [
                "`calloc` creates 2 zeroed integers (`10, 20` written).",
                "`realloc` grows the block to 4 integers via `tmp`, copies `10, 20`, and frees the old 2-int block."
            ]
        },
        "debug_lab": {
            "prompt": "Why does reading `*p` after `free(p)` cause undefined behaviour?",
            "buggy_code": """#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *p = malloc(sizeof *p);
    if (!p) return 1;
    *p = 10;
    free(p);
    printf("%d\\n", *p);
    return 0;
}""",
            "diagnosis": "Use-after-free bug! Once `free(p)` runs, that heap address no longer belongs to you. Print `*p` *before* calling `free(p)`.",
            "fixed_code": """#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *p = malloc(sizeof *p);
    if (!p) return 1;
    *p = 10;
    printf("%d\\n", *p);
    free(p);
    p = NULL;
    return 0;
}"""
        },
        "mistakes": [
            "Writing `p = realloc(p, size)` without a temporary pointer.",
            "Reading `malloc` memory before writing initial values into it.",
            "Forgetting `free()` before returning early on an error."
        ],
        "practice": {
            "Easy": "Allocate `n` doubles with `calloc`, fill them with `2.5 * i`, print, and `free`.",
            "Medium": "Write `int *duplicateArray(const int *src, size_t n)` returning a heap-allocated copy.",
            "Hard": "Dynamically allocate a `rows x cols` 2D grid using an array of row pointers and free every row cleanly."
        }
    },
    {
        "id": "17",
        "level": "Level 5 · Custom Types & Files",
        "title": "Structures, Nested Structures and Structure Pointers",
        "summary": "Bundle mixed data fields into records and access them with `.` and `->`.",
        "jargon": [
            ("Structure (`struct`)", "Custom record, bundled data packet", "A user-defined type that groups variables of different types under one single name.", "A college ID card holding your Roll Number (`int`), Name (`char[]`), and CGPA (`double`) together."),
            ("Member / Field", "Individual slot, record attribute", "One variable inside a `struct` definition.", "The 'Name' line printed on an ID card."),
            ("Dot Operator (`.`)", "Direct member access", "Used when you have an actual `struct` variable (`student.id`).", "Opening your own wallet directly to check your ID."),
            ("Arrow Operator (`->`)", "Pointer member access", "Used when you have a **pointer** to a `struct` (`ptr->id`, shorthand for `(*ptr).id`).", "Following an address to someone's house and checking their mailbox.")
        ],
        "analogy": "An array is like an egg tray (every slot must hold the exact same type). A **`struct`** is like a student admission form—one box holds a number (Roll ID), one holds text (Name), and one holds a decimal (CGPA), all stapled together as one record.",
        "visual": """struct Student s = { 101, "Asha", 9.25 };
struct Student *ptr = &s;

Direct value access:   s.id        s.name       s.cgpa
Pointer access:        ptr->id     ptr->name    ptr->cgpa  (=== (*ptr).id)""",
        "concepts": [
            ("1. Defining & Initialising Structures",
             "End every `struct` definition with a semicolon `;`. Designated initialisers (`{.id = 101, .cgpa = 9.25}`) zero-fill any omitted fields automatically."),
            ("2. Dot (`.`) vs. Arrow (`->`)",
             "Use `.` on struct values (`s.cgpa`) and `->` on struct pointers (`ptr->cgpa`)."),
            ("3. Passing Structs by Pointer",
             "Pass `const struct Student *s` for read-only functions so C copies an 8-byte pointer instead of copying the whole struct.")
        ],
        "simple_example": {
            "title": "Simple: Student Record Updated via `->` Pointer",
            "why": "Demonstrates designated initialisation and `->` member mutation.",
            "code": """#include <stdio.h>

struct Student {
    int id;
    char name[32];
    double cgpa;
};

void addGrace(struct Student *s, double bonus) {
    if (s != NULL) {
        s->cgpa += bonus;
        if (s->cgpa > 10.0) s->cgpa = 10.0;
    }
}

int main(void) {
    struct Student st = {.id = 101, .name = "Sushank", .cgpa = 9.15};
    addGrace(&st, 0.25);
    printf("ID %d | %s | CGPA: %.2f\\n", st.id, st.name, st.cgpa);
    return 0;
}""",
            "output": "ID 101 | Sushank | CGPA: 9.40",
            "dry_run": [
                "`st` starts with `cgpa = 9.15`.",
                "`addGrace(&st, 0.25)` uses `s->cgpa` to update `st.cgpa` to `9.40`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Array of Nested Structures (Top-Scorer Finder)",
            "why": "Combines nested structs (`Date` inside `Exam`) and pointer tracking.",
            "code": """#include <stdio.h>

struct Date { int day, month, year; };

struct Exam {
    char subject[20];
    int marks;
    struct Date date;
};

int main(void) {
    struct Exam exams[3] = {
        {"C Programming", 94, {12, 12, 2026}},
        {"Physics",       86, {15, 12, 2026}},
        {"Mathematics",   97, {18, 12, 2026}}
    };

    const struct Exam *best = &exams[0];
    for (int i = 1; i < 3; i++) {
        if (exams[i].marks > best->marks) best = &exams[i];
    }

    printf("Topper: %s (%d) on %02d-%02d-%d\\n",
           best->subject, best->marks,
           best->date.day, best->date.month, best->date.year);
    return 0;
}""",
            "output": "Topper: Mathematics (97) on 18-12-2026",
            "dry_run": [
                "`best` points to `exams[0]` (`94`), then rebinds to `&exams[2]` (`97`).",
                "`best->date.day` uses `->` for pointer `best` and `.` for nested struct `date`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `p.x` fail to compile here?",
            "buggy_code": """#include <stdio.h>

struct Point { int x, y; };

void printPoint(const struct Point *p) {
    printf("(%d, %d)\\n", p.x, p.y);
}""",
            "diagnosis": "`p` is a pointer (`const struct Point *`), so you must use `p->x` and `p->y` instead of `p.x`.",
            "fixed_code": """#include <stdio.h>

struct Point { int x, y; };

void printPoint(const struct Point *p) {
    if (p != NULL) printf("(%d, %d)\\n", p->x, p->y);
}"""
        },
        "mistakes": [
            "Using `.` instead of `->` on a struct pointer.",
            "Trying to compare structs with `s1 == s2` (compare fields individually instead).",
            "Forgetting `;` after `struct Name { ... };`."
        ],
        "practice": {
            "Easy": "Define `struct Book` (title, author, price) and print a formatted book summary.",
            "Medium": "Write `double segmentLength(const struct Point *a, const struct Point *b)`.",
            "Hard": "Store 5 `Student` records in an array and sort them by marks descending."
        }
    },
    {
        "id": "18",
        "level": "Level 5 · Custom Types & Files",
        "title": "Unions, Enumerations and typedef",
        "summary": "Model overlapping memory variants with tagged unions, readable states with enum, and type aliases.",
        "jargon": [
            ("Union", "Shared-memory container, overlapping fields", "A special type where all members share the **exact same RAM slot**; only one member holds valid data at a time.", "A single reversible jacket: you can wear the blue side OR the black side, never both simultaneously."),
            ("Tagged Union", "Labelled variant, enum + union pair", "Wrapping a `union` inside a `struct` alongside an `enum` tag that records which member is currently active.", "A storage box with a switch label on the lid saying 'Currently holding: Liquids' or 'Currently holding: Solids'."),
            ("Enumeration (`enum`)", "Named integer constants, readable state list", "Assigns human-readable names (`RED = 0, YELLOW = 1, GREEN = 2`) to whole numbers.", "Naming hostel floors 'Ground', 'First', 'Second' instead of remembering raw numbers."),
            ("`typedef`", "Type nickname, readable alias", "Gives an existing type a shorter, cleaner name (`typedef struct Node Node;`).", "Calling 'Bapuji Institute of Engineering and Technology' simply 'BIET'.")
        ],
        "analogy": "A **`struct`** is a 3-bedroom flat where each person gets their own private room. A **`union`** is a 1-room studio apartment shared by 3 shifts—only one occupant can be inside at any moment, and the room size matches the largest occupant.",
        "visual": """struct Data (Separate RAM):       union Data (Overlapping RAM):
[ int i (4B) ][ double d (8B) ]    [      double d (8 bytes)      ]
Total = 12–16 bytes                [ int i (4B) ] (shares same 8B!)""",
        "concepts": [
            ("1. Tagged Unions Prevent Bit Misinterpretation",
             "Writing to `u.f` overwrites `u.i`. Always pair a `union` with an `enum` tag so you only read the member that was actually written."),
            ("2. `enum` Auto-Numbering",
             "By default, `enum` starts at `0` and increments by `+1` from the previous constant."),
            ("3. Clean `typedef` Usage",
             "Use `typedef` for structs and enums, but avoid hiding pointers inside `typedef` (like `typedef int *IntPtr;`).")
        ],
        "simple_example": {
            "title": "Simple: Traffic Signal State Machine with `enum` & `typedef`",
            "why": "Replaces magic numbers `0, 1, 2` with self-documenting constants.",
            "code": """#include <stdio.h>

typedef enum {
    SIGNAL_RED,
    SIGNAL_YELLOW,
    SIGNAL_GREEN
} SignalState;

const char *getInstruction(SignalState s) {
    switch (s) {
        case SIGNAL_RED:    return "STOP";
        case SIGNAL_YELLOW: return "SLOW DOWN";
        case SIGNAL_GREEN:  return "GO";
        default:            return "INVALID";
    }
}

int main(void) {
    SignalState now = SIGNAL_GREEN;
    printf("Traffic Light: %s\\n", getInstruction(now));
    return 0;
}""",
            "output": "Traffic Light: GO",
            "dry_run": [
                "`SIGNAL_RED=0, SIGNAL_YELLOW=1, SIGNAL_GREEN=2`.",
                "`now` is `2`, matching `case SIGNAL_GREEN:` -> prints `GO`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: IoT Sensor Tagged Union",
            "why": "Stores either an integer pulse count or a decimal temperature safely in shared memory.",
            "code": """#include <stdio.h>

typedef enum { KIND_COUNT, KIND_TEMP } SensorKind;

typedef struct {
    SensorKind kind;
    union {
        int count;
        double celsius;
    } data;
} SensorReading;

void displayReading(const SensorReading *r) {
    if (r->kind == KIND_COUNT) {
        printf("Motion Triggers: %d\\n", r->data.count);
    } else {
        printf("Soil Temp: %.1f C\\n", r->data.celsius);
    }
}

int main(void) {
    SensorReading r1 = {.kind = KIND_COUNT, .data.count = 14};
    SensorReading r2 = {.kind = KIND_TEMP,  .data.celsius = 28.4};
    displayReading(&r1);
    displayReading(&r2);
    return 0;
}""",
            "output": "Motion Triggers: 14\nSoil Temp: 28.4 C",
            "dry_run": [
                "`r1.kind` is `KIND_COUNT`, so `displayReading` reads `r1.data.count` (`14`).",
                "`r2.kind` is `KIND_TEMP`, so `displayReading` reads `r2.data.celsius` (`28.4`)."
            ]
        },
        "debug_lab": {
            "prompt": "Why does printing `u.i` after `u.f = 3.14f` output a weird huge integer?",
            "buggy_code": """#include <stdio.h>

union Box { int i; float f; };

int main(void) {
    union Box u;
    u.i = 10;
    u.f = 3.14f;
    printf("i = %d\\n", u.i);
    return 0;
}""",
            "diagnosis": "`u.f = 3.14f` overwrote the shared memory bytes of `u.i`! Reading `u.i` reads the raw decimal bits of `3.14f` as an integer. Only read the member most recently written.",
            "fixed_code": """#include <stdio.h>

union Box { int i; float f; };

int main(void) {
    union Box u;
    u.i = 10;
    printf("i = %d\\n", u.i);
    u.f = 3.14f;
    printf("f = %.2f\\n", u.f);
    return 0;
}"""
        },
        "mistakes": [
            "Reading an inactive union member.",
            "Assuming `sizeof(union)` equals the sum of all fields (it equals the *largest* field + padding).",
            "Hiding pointers inside `typedef`."
        ],
        "practice": {
            "Easy": "Define `enum Month { JAN = 1, FEB, ... DEC }` and verify that `DEC == 12`.",
            "Medium": "Print `sizeof` of a `struct` vs `union` containing `char`, `int`, and `double`.",
            "Hard": "Create a tagged union `Payment` supporting either `cashRupees` (`int`) or `upiId` (`char[32]`)."
        }
    },
    {
        "id": "19",
        "level": "Level 5 · Custom Types & Files",
        "title": "File Handling: Text Streams, Binary I/O and EOF",
        "summary": "Save and load persistent files with fopen, fgets, fprintf, fread/fwrite, and EOF safety.",
        "jargon": [
            ("File Stream (`FILE *`)", "Data pipeline, open file handle", "A connection managed by `<stdio.h>` between your program in RAM and a file on disk.", "A water pipe connecting your house tank (RAM) to the city reservoir (Hard Drive)."),
            ("Truncate (`\"w\"` mode)", "Wipe clean, erase to zero bytes", "Opening an existing file in `\"w\"` mode immediately deletes all its previous contents.", "Erasing a blackboard completely before writing new notes."),
            ("Buffer", "Temporary staging area, RAM batch", "C collects output bytes in fast RAM and writes them to the slower hard disk in batches.", "Filling a shopping basket first before walking to the billing counter."),
            ("`EOF` (End-Of-File)", "End-of-stream signal, negative `-1` flag", "A special negative integer constant returned when no more bytes can be read from a file.", "Reaching the back cover of a book.")
        ],
        "analogy": "Writing to a file in C is like writing a letter and putting it in an outbox tray (**buffer**): `fprintf` places letters in the tray, and **`fclose(fp)`** seals the envelope and mails it to the hard disk. Forgetting `fclose` can leave unsent letters stuck in the tray!",
        "visual": """Program RAM  ──fprintf / fwrite──>  [ FILE * Buffer ] ──fclose()──> Hard Disk
Program RAM  <──fgets / fread────   [ FILE * Buffer ] <──fopen()─── Hard Disk""",
        "concepts": [
            ("1. File Modes (`\"r\"`, `\"w\"`, `\"a\"`, `\"rb\"`, `\"wb\"`)",
             "`\"r\"` reads (returns `NULL` if missing); `\"w\"` creates or **erases**; `\"a\"` appends at the bottom. Add `b` for raw binary files."),
            ("2. Why `fgetc` Must Be Stored in `int`",
             "`EOF` is `-1`. Storing `fgetc()` in a 1-byte `char` cannot reliably separate valid byte `255` (`0xFF`) from `EOF` (`-1`). Always use `int ch;`."),
            ("3. Always Check `fopen` and `fclose`",
             "Check `if (fp == NULL)` on open, and `if (fclose(fp) != 0)` on write close.")
        ],
        "simple_example": {
            "title": "Simple: Write and Read Back a Text File",
            "why": "Demonstrates `fopen`, `fprintf`, `fclose`, and `fgets` line reading.",
            "code": """#include <stdio.h>

int main(void) {
    FILE *out = fopen("notes.txt", "w");
    if (out == NULL) {
        perror("fopen write");
        return 1;
    }
    fprintf(out, "C17 File Handling\\nStatus: Verified\\n");
    fclose(out);

    FILE *in = fopen("notes.txt", "r");
    if (in == NULL) {
        perror("fopen read");
        return 1;
    }
    char line[128];
    while (fgets(line, sizeof line, in) != NULL) {
        printf("%s", line);
    }
    fclose(in);
    return 0;
}""",
            "output": "C17 File Handling\nStatus: Verified",
            "dry_run": [
                "`fopen(\"notes.txt\", \"w\")` creates the file and writes 2 lines; `fclose` flushes to disk.",
                "`fgets` reads line by line until returning `NULL` at EOF."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Binary Struct Persistence with `fwrite` and `fread`",
            "why": "Saves and reloads an array of `Account` structs in raw binary mode.",
            "code": """#include <stdio.h>

typedef struct {
    int id;
    double balance;
} Account;

int main(void) {
    Account list[2] = {{101, 2500.50}, {102, 8400.75}};

    FILE *fp = fopen("bank.bin", "wb");
    if (fp == NULL) return 1;
    size_t wrote = fwrite(list, sizeof(Account), 2, fp);
    fclose(fp);

    Account loaded[2] = {0};
    fp = fopen("bank.bin", "rb");
    if (fp == NULL) return 1;
    size_t read = fread(loaded, sizeof(Account), 2, fp);
    fclose(fp);

    if (wrote == 2 && read == 2) {
        printf("Loaded ID %d -> Rs. %.2f\\n", loaded[1].id, loaded[1].balance);
    }
    return 0;
}""",
            "output": "Loaded ID 102 -> Rs. 8400.75",
            "dry_run": [
                "`fwrite` writes 2 `Account` records (`\"wb\"`).",
                "`fread` reads 2 records back into `loaded` and verifies `read == 2`."
            ]
        },
        "debug_lab": {
            "prompt": "Find the two bugs in this file-reading loop.",
            "buggy_code": """#include <stdio.h>

int main(void) {
    FILE *fp = fopen("missing.txt", "r");
    char ch;
    while ((ch = fgetc(fp)) != EOF) {
        putchar(ch);
    }
    return 0;
}""",
            "diagnosis": "1) Missing `if (fp == NULL)` check—if the file doesn't exist, `fgetc(NULL)` crashes.\n2) `ch` must be `int`, not `char`, to detect `EOF` reliably. Also missing `fclose(fp)`.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    FILE *fp = fopen("missing.txt", "r");
    if (fp == NULL) { perror("missing.txt"); return 1; }
    int ch;
    while ((ch = fgetc(fp)) != EOF) {
        putchar(ch);
    }
    fclose(fp);
    return 0;
}"""
        },
        "mistakes": [
            "Using `while (!feof(fp))` (processes the last line twice after EOF).",
            "Storing `fgetc` in `char` instead of `int`.",
            "Opening an existing data file with `\"w\"` instead of `\"a\"`."
        ],
        "practice": {
            "Easy": "Count total lines and characters in a text file.",
            "Medium": "Copy `input.txt` to `upper.txt` while converting all letters to uppercase.",
            "Hard": "Append daily expenses to `expenses.csv` and write a function that totals all amounts."
        }
    },
    {
        "id": "20",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Preprocessor, Header Guards and Multi-File Projects",
        "summary": "Split code cleanly into .h interfaces and .c implementations, and avoid macro side-effect traps.",
        "jargon": [
            ("Header File (`.h`)", "Public menu, interface contract", "Contains function prototypes, `struct` layouts, and macros shared across multiple `.c` files.", "A restaurant menu showing dish names and prices—not the kitchen stove."),
            ("Include Guard", "Duplicate blocker, one-time wrapper", "`#ifndef NAME_H / #define NAME_H / #endif` preventing a header from being pasted twice into one file.", "A wristband stamped at a concert gate so you don't get counted twice."),
            ("Function-Like Macro", "Text-replacement template, `#define` formula", "A preprocessor rule like `#define SQR(x) ((x)*(x))` that pastes text before compilation.", "Using Find-and-Replace in a text editor before saving."),
            ("Translation Unit", "Single `.c` file + its included headers", "One `.c` source file together with all `.h` files pasted into it by the preprocessor.", "One complete chapter sent to the printing press before all chapters are bound together.")
        ],
        "analogy": "In a multi-file C project, **`.h` files** are the electrical sockets visible on the wall (the interface), and **`.c` files** are the hidden wiring behind the plaster (the implementation). Never put function bodies inside `.h` files!",
        "visual": """utils.h (Prototypes + Include Guard)
  ├── #include "utils.h" ──> utils.c (Function Bodies) ──> utils.o ──┐
  └── #include "utils.h" ──> main.c  (Caller)          ──> main.o  ──┼─(Linker)─> app
                                                                     ┘""",
        "concepts": [
            ("1. Include Guards",
             "Always wrap every `.h` file in `#ifndef MY_HEADER_H`, `#define MY_HEADER_H`, ..., `#endif`."),
            ("2. Why Macros Break Without Parentheses (and with `i++`)",
             "`#define MUL(a,b) a*b` turns `MUL(2+3, 4)` into `2 + 3 * 4 = 14`! Wrap every parameter AND the outer expression: `((a) * (b))`. Even better, use `static inline` functions when passing `i++`."),
            ("3. Declarations in `.h`, Definitions in `.c`",
             "Put prototypes and `extern` declarations in `.h`; put function code and global variables in `.c`.")
        ],
        "simple_example": {
            "title": "Simple: Broken Macro vs. Parenthesised Macro",
            "why": "Shows why operator precedence breaks unparenthesised macros.",
            "code": """#include <stdio.h>

#define BAD_SQR(x)  x * x
#define GOOD_SQR(x) ((x) * (x))

int main(void) {
    printf("BAD_SQR(2 + 3)  = %d\\n", BAD_SQR(2 + 3));
    printf("GOOD_SQR(2 + 3) = %d\\n", GOOD_SQR(2 + 3));
    return 0;
}""",
            "output": "BAD_SQR(2 + 3)  = 11\nGOOD_SQR(2 + 3) = 25",
            "dry_run": [
                "`BAD_SQR(2 + 3)` pastes `2 + 3 * 2 + 3` = `2 + 6 + 3` = `11`!",
                "`GOOD_SQR(2 + 3)` pastes `((2 + 3) * (2 + 3))` = `25`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Multi-File Header Blueprint & Conditional Debug Logging",
            "why": "Demonstrates include guards and `#if DEBUG_MODE` compile-time switches.",
            "code": """/* --- clamp.h --- */
#ifndef CLAMP_H
#define CLAMP_H
#define DEBUG_MODE 1
int clamp(int val, int minVal, int maxVal);
#endif

/* --- main.c --- */
#include <stdio.h>

int clamp(int val, int minVal, int maxVal) {
    if (val < minVal) return minVal;
    if (val > maxVal) return maxVal;
    return val;
}

int main(void) {
    int raw = 145;
    int safe = clamp(raw, 0, 100);
#if DEBUG_MODE
    printf("[DEBUG] Clamped %d -> %d\\n", raw, safe);
#endif
    printf("Output = %d\\n", safe);
    return 0;
}""",
            "output": "[DEBUG] Clamped 145 -> 100\nOutput = 100",
            "dry_run": [
                "`#ifndef CLAMP_H` protects against duplicate inclusion.",
                "`#if DEBUG_MODE` includes debug `printf` only when `DEBUG_MODE` is non-zero."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `GOOD_SQR(i++)` trigger undefined behaviour?",
            "buggy_code": """#include <stdio.h>
#define GOOD_SQR(x) ((x) * (x))

int main(void) {
    int i = 3;
    int ans = GOOD_SQR(i++);
    printf("ans = %d, i = %d\\n", ans, i);
    return 0;
}""",
            "diagnosis": "`GOOD_SQR(i++)` expands to `((i++) * (i++))`, modifying `i` twice in one expression! Use a `static inline` function instead.",
            "fixed_code": """#include <stdio.h>

static inline int sqr(int x) { return x * x; }

int main(void) {
    int i = 3;
    int ans = sqr(i++);
    printf("ans = %d, i = %d\\n", ans, i);
    return 0;
}"""
        },
        "mistakes": [
            "Putting non-inline function bodies inside `.h` files.",
            "Passing `i++` into function-like macros.",
            "Putting a semicolon at the end of `#define SIZE 10;`."
        ],
        "practice": {
            "Easy": "Write a safe macro `MIN2(a, b)` with full parentheses and test it on expressions.",
            "Medium": "Split a small `calc.h` and `calc.c` module with include guards and compile both together.",
            "Hard": "Use `#ifdef _WIN32` conditional compilation to select between Windows and Linux terminal commands."
        }
    },
    {
        "id": "21",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Storage Classes, Scope, Linkage and Lifetime",
        "summary": "Master visibility (scope), existence duration (lifetime), and cross-file sharing (linkage).",
        "jargon": [
            ("Scope", "Name visibility zone, where a name works", "The region of source code where a variable or function name is recognised.", "A college Wi-Fi password that only works inside the campus boundary."),
            ("Lifetime (Storage Duration)", "Existence span, how long RAM stays reserved", "How long a variable stays alive in RAM while the program runs.", "A temporary visitor pass (expires at 5 PM) vs. a permanent faculty ID (valid all year)."),
            ("Linkage", "Cross-file visibility, linker connection", "Whether a global name can be shared across multiple `.c` files (**external**) or stays private to one `.c` file (**internal**).", "A public phone number vs. an internal office extension."),
            ("Shadowing", "Inner name hiding outer name", "Declaring a variable inside `{ }` with the exact same name as an outer variable, temporarily hiding the outer one.", "Two students named 'Ravi'—calling 'Ravi' inside Section G refers to Section G's Ravi, not Section A's.")
        ],
        "analogy": "**Scope** is *who knows your secret*; **Lifetime** is *how long the secret exists*. A `static` local variable inside a function keeps its memory alive for the entire program (**lifetime**), even though only that one function is allowed to see it (**scope**).",
        "visual": """Declaration                 Scope    Lifetime        Linkage
────────────────────────────────────────────────────────────────────
int x; (inside function)    Block    Automatic       None
static int x; (in func)     Block    Entire program  None
int g; (outside func)       File     Entire program  External (public)
static int g; (outside)     File     Entire program  Internal (file-private)""",
        "concepts": [
            ("1. Block-Scope `static` (Remembering State Between Calls)",
             "`static int count = 0;` inside a function is initialised **once** and remembers its value across future calls."),
            ("2. File-Scope `static` (Private Module Helpers)",
             "`static` on a global variable or helper function hides it from other `.c` files, preventing name clashes."),
            ("3. `extern` for Shared Globals",
             "`extern int sharedScore;` in a `.h` file tells other `.c` files that `sharedScore` is defined in one `.c` file.")
        ],
        "simple_example": {
            "title": "Simple: Auto-Incrementing Token Dispenser with Block `static`",
            "why": "Demonstrates persistent local state across multiple function calls.",
            "code": """#include <stdio.h>

int nextToken(void) {
    static int token = 100;
    token++;
    return token;
}

int main(void) {
    printf("Token: %d\\n", nextToken());
    printf("Token: %d\\n", nextToken());
    printf("Token: %d\\n", nextToken());
    return 0;
}""",
            "output": "Token: 101\nToken: 102\nToken: 103",
            "dry_run": [
                "Call 1: `token` starts at `100`, increments to `101`.",
                "Calls 2 & 3: `static int token = 100;` is skipped; `token` continues from `101` -> `102` -> `103`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Encapsulated Error Logger Using File-Scope `static`",
            "why": "Protects module-internal counters from external tampering while exposing a clean public API.",
            "code": """#include <stdio.h>

static int errorTotal = 0; /* Private to this .c file */

static void printBadge(void) {
    printf("[ALERT #%d] ", errorTotal);
}

void logFailure(const char *reason) {
    errorTotal++;
    printBadge();
    printf("%s\\n", reason);
}

int main(void) {
    logFailure("Sensor disconnected");
    logFailure("Timeout exceeded");
    printf("Total errors = %d\\n", errorTotal);
    return 0;
}""",
            "output": "[ALERT #1] Sensor disconnected\n[ALERT #2] Timeout exceeded\nTotal errors = 2",
            "dry_run": [
                "`errorTotal` and `printBadge` cannot be accessed directly from other `.c` files.",
                "All updates pass safely through `logFailure()`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does outer `x` stay `10` after the `if` block finishes?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    int x = 10;
    if (x > 5) {
        int x = 99;
        printf("Inner x = %d\\n", x);
    }
    printf("Outer x = %d\\n", x);
    return 0;
}""",
            "diagnosis": "Writing `int x = 99;` inside `{ }` creates a brand-new inner variable that **shadows** outer `x`! Remove `int` inside the `if` block to update outer `x`.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    int x = 10;
    if (x > 5) {
        x = 99;
        printf("Inner x = %d\\n", x);
    }
    printf("Outer x = %d\\n", x);
    return 0;
}"""
        },
        "mistakes": [
            "Confusing block `static` (persistent lifetime) with file `static` (private linkage).",
            "Accidentally redeclaring a variable name inside an inner `{ }` block (shadowing).",
            "Defining global variables inside `.h` headers instead of using `extern`."
        ],
        "practice": {
            "Easy": "Write a function `void ping(void)` that prints how many times it has been called.",
            "Medium": "Create a `static` PIN-attempt guard that locks out after 3 failed calls.",
            "Hard": "Build a two-file module (`seq.h` / `seq.c`) using file-scope `static` state and `next()`/`reset()` functions."
        }
    },
    {
        "id": "22",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Bitwise Operators and Hardware Bit Manipulation",
        "summary": "Flip, clear, toggle, and inspect individual binary bits using unsigned bitmasks.",
        "jargon": [
            ("Bit", "Binary digit, single 0 or 1 switch", "The smallest unit of computer memory, holding either `0` (OFF) or `1` (ON).", "A single wall light switch that is either OFF (`0`) or ON (`1`)."),
            ("Bitmask", "Bit filter, switch pattern", "A binary pattern like `(1u << 2)` used with `&`, `|`, `^`, or `~` to target specific bit positions.", "A cardboard stencil with holes punched only over the switches you want to inspect or flip."),
            ("Bit Shift (`<<`, `>>`)", "Slide bits left or right", "`x << k` slides all bits `k` places left (multiplying unsigned numbers by $2^k$); `x >> k` slides bits right.", "Shifting digits left on a calculator (`5` -> `50` -> `500`), except in base-2 binary."),
            ("Bitwise XOR (`^`)", "Difference detector, bit toggler", "Outputs `1` when two bits are **different**, and `0` when they are identical.", "A two-way staircase light switch: flipping either switch toggles the bulb ON/OFF.")
        ],
        "analogy": "Instead of wasting 8 separate `int` variables (32 bytes) to store 8 ON/OFF sensor flags, embedded C packs all **8 switches into 1 single byte (`uint8_t`)** and flips individual switches using **bitmasks**.",
        "visual": """Bit Index:     7   6   5   4   3   2   1   0
Value (5):   [ 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 ]  = 5 (0b00000101)
Mask (1<<1): [ 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 ]  = 2 (0b00000010)
5 | (1<<1):  [ 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 ]  = 7 (Bit 1 turned ON!)""",
        "concepts": [
            ("1. The 4 Essential Bitmask Operations (`MASK = 1u << pos`)",
             "- **Turn ON (Set)**: `flags |= MASK;`\n"
             "- **Turn OFF (Clear)**: `flags &= ~MASK;`\n"
             "- **Flip (Toggle)**: `flags ^= MASK;`\n"
             "- **Check (Test)**: `if ((flags & MASK) != 0)`"),
            ("2. Bitwise (`&`, `|`) vs. Logical (`&&`, `||`)",
             "`5 & 3` compares bit-by-bit (`0101 & 0011 = 0001` = `1`), whereas `5 && 3` checks truthiness (`true && true = 1`)."),
            ("3. Always Use `unsigned` Types for Bit Shifts",
             "Shifting signed negative integers causes undefined or implementation-defined behaviour; always use `unsigned int` or `uint32_t`.")
        ],
        "simple_example": {
            "title": "Simple: Packing Read/Write/Execute Permissions in One Integer",
            "why": "Demonstrates setting, clearing, toggling, and testing bit flags.",
            "code": """#include <stdio.h>

int main(void) {
    const unsigned int READ  = 1u << 0; /* 001 */
    const unsigned int WRITE = 1u << 1; /* 010 */
    const unsigned int EXEC  = 1u << 2; /* 100 */

    unsigned int perms = 0u;
    perms |= (READ | WRITE);
    printf("Write enabled? %s\\n", (perms & WRITE) ? "Yes" : "No");

    perms &= ~WRITE;
    perms ^= EXEC;
    printf("Write enabled? %s | Exec enabled? %s\\n",
           (perms & WRITE) ? "Yes" : "No",
           (perms & EXEC)  ? "Yes" : "No");
    return 0;
}""",
            "output": "Write enabled? Yes\nWrite enabled? No | Exec enabled? Yes",
            "dry_run": [
                "`perms |= (READ | WRITE)` sets bits 0 and 1 (`0b011` = 3).",
                "`perms &= ~WRITE` clears bit 1 (`0b001` = 1); `perms ^= EXEC` flips bit 2 ON (`0b101` = 5)."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Fast Set-Bit Counter (`n & (n - 1)`) & Power-of-2 Test",
            "why": "Uses Brian Kernighan's bit trick to clear the lowest `1` bit in each loop step.",
            "code": """#include <stdio.h>

int countOnes(unsigned int n) {
    int count = 0;
    while (n != 0u) {
        n &= (n - 1u);
        count++;
    }
    return count;
}

int isPowerOfTwo(unsigned int n) {
    return (n != 0u) && ((n & (n - 1u)) == 0u);
}

int main(void) {
    unsigned int val = 29u; /* Binary: 11101 -> four 1s */
    printf("1-bits in %u = %d\\n", val, countOnes(val));
    printf("Is 64 a power of 2? %d\\n", isPowerOfTwo(64u));
    return 0;
}""",
            "output": "1-bits in 29 = 4\nIs 64 a power of 2? 1",
            "dry_run": [
                "`29` (`11101`) & `28` (`11100`) = `28` (`count = 1`).",
                "Repeats clearing the rightmost `1` bit 4 times until `n == 0`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `flags & 0x04u == 0x04u` fail due to operator precedence?",
            "buggy_code": """#include <stdio.h>

int main(void) {
    unsigned int flags = 0x04u;
    if (flags & 0x04u == 0x04u) {
        printf("Bit 2 is ON\\n");
    } else {
        printf("Bug: missed Bit 2!\\n");
    }
    return 0;
}""",
            "diagnosis": "`==` runs BEFORE `&`! So `flags & (0x04u == 0x04u)` becomes `4 & 1 = 0`! Always add parentheses: `(flags & 0x04u) == 0x04u`.",
            "fixed_code": """#include <stdio.h>

int main(void) {
    unsigned int flags = 0x04u;
    if ((flags & 0x04u) == 0x04u) {
        printf("Bit 2 is ON\\n");
    }
    return 0;
}"""
        },
        "mistakes": [
            "Omitting parentheses around `(flags & MASK) == MASK`.",
            "Confusing `~` (flips every bit) with `!` (turns any non-zero into `0`).",
            "Shifting by a count `>=` the bit width of the type (undefined behaviour)."
        ],
        "practice": {
            "Easy": "Test whether an unsigned integer is odd or even using `& 1u`.",
            "Medium": "Write a function that prints all 8 bits of an `unsigned char` from bit 7 down to bit 0.",
            "Hard": "Swap two integers without a temp variable using XOR (`a ^= b; b ^= a; a ^= b;`) and explain why `&a != &b` is required."
        }
    },
    {
        "id": "23",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Function Pointers, Callbacks and Dispatch Tables",
        "summary": "Pass behavior as arguments (callbacks), sort custom structs with qsort(), and build jump tables.",
        "jargon": [
            ("Function Pointer", "Code address holder, callable pointer", "A variable that stores the starting memory address of a function so you can call it dynamically.", "A speed-dial button on a phone: you can assign 'Mom' or 'Doctor' to Button #1 at runtime."),
            ("Callback", "Plug-in function, delegated rule", "A function passed as an argument to another function (like `qsort`) so it can call your rule later.", "Leaving your phone number at a busy restaurant so they call you when a table opens."),
            ("Dispatch Table", "Array of functions, O(1) jump table", "An array of function pointers indexed by a menu code (`ops[choice](a, b)`) instead of a long `switch`.", "An elevator button panel where pressing index `2` directly triggers Floor 2's motor.")
        ],
        "analogy": "C's built-in `qsort()` knows *how* to rearrange array bytes quickly, **but it doesn't know whether you want ascending, descending, or alphabetical order**. Passing a **callback comparator** hands `qsort()` your custom rulebook!",
        "visual": """int (*op)(int, int) = multiply;
        │
        └──(points to machine code of multiply)──> op(6, 7) returns 42""",
        "concepts": [
            ("1. Parentheses in `int (*op)(int, int)`",
             "`(*op)` binds `*` to `op` first (pointer to function). Without parentheses, `int *op(int, int)` is a function returning `int *`."),
            ("2. `qsort` Comparator Contract",
             "Return `< 0` if `a` goes before `b`, `0` if equal, and `> 0` if `a` goes after `b`."),
            ("3. Overflow-Safe Comparator Math",
             "Use `(x > y) - (x < y)` instead of `x - y` so large numbers never overflow signed `int`.")
        ],
        "simple_example": {
            "title": "Simple: Calculator Dispatch Table",
            "why": "Demonstrates `typedef` for function pointers and $O(1)$ array dispatch.",
            "code": """#include <stdio.h>

typedef int (*MathOp)(int, int);

int add(int a, int b) { return a + b; }
int sub(int a, int b) { return a - b; }
int mul(int a, int b) { return a * b; }

int main(void) {
    MathOp ops[3] = {add, sub, mul};
    int choice = 2; /* 0: add, 1: sub, 2: mul */

    if (choice >= 0 && choice < 3) {
        printf("Answer = %d\\n", ops[choice](6, 7));
    }
    return 0;
}""",
            "output": "Answer = 42",
            "dry_run": [
                "`ops` stores pointers to `{add, sub, mul}`.",
                "`ops[2](6, 7)` calls `mul(6, 7)` and returns `42`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Sorting Student Structs by Marks with `qsort`",
            "why": "Shows `const void *` casting inside a real-world callback comparator.",
            "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    char name[20];
    int score;
} Player;

int byScoreDesc(const void *a, const void *b) {
    const Player *p1 = (const Player *)a;
    const Player *p2 = (const Player *)b;
    return (p2->score > p1->score) - (p2->score < p1->score);
}

int main(void) {
    Player team[3] = {{"Ravi", 78}, {"Meera", 95}, {"Kiran", 88}};
    qsort(team, 3, sizeof(Player), byScoreDesc);

    for (int i = 0; i < 3; i++) {
        printf("%d. %s (%d)\\n", i + 1, team[i].name, team[i].score);
    }
    return 0;
}""",
            "output": "1. Meera (95)\n2. Kiran (88)\n3. Ravi (78)",
            "dry_run": [
                "`qsort` passes generic `const void *` pointers to two `Player` items into `byScoreDesc`.",
                "`(p2->score > p1->score) - (p2->score < p1->score)` sorts highest score first without overflow."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `return x - y;` inside a `qsort` comparator break for extreme integers?",
            "buggy_code": """int riskyCmp(const void *a, const void *b) {
    int x = *(const int *)a;
    int y = *(const int *)b;
    return x - y;
}""",
            "diagnosis": "If `x = 2000000000` and `y = -2000000000`, `x - y` overflows signed `int` (undefined behaviour)! Use `(x > y) - (x < y)`.",
            "fixed_code": """int safeCmp(const void *a, const void *b) {
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (x > y) - (x < y);
}"""
        },
        "mistakes": [
            "Missing parentheses around `(*fn)` in declarations.",
            "Using `a - b` in `qsort` comparators instead of `(a > b) - (a < b)`.",
            "Calling a `NULL` or mismatched-signature function pointer."
        ],
        "practice": {
            "Easy": "Write `void transform(int *arr, int n, int (*fn)(int))` to apply any math function to every element.",
            "Medium": "Use `qsort` to sort an array of `double` values in ascending order.",
            "Hard": "Use `qsort` with `strcmp` to sort an array of `const char *` names alphabetically."
        }
    },
    {
        "id": "24",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Command-Line Arguments and Defensive Error Handling",
        "summary": "Parse argc/argv with strtol, separate stdout/stderr streams, and build crash-proof CLI tools.",
        "jargon": [
            ("`argc` & `argv`", "Argument count & argument vector", "`argc` is how many command-line words were typed; `argv` is the array of text strings for those words.", "Boarding pass count (`argc`) and the list of passenger names (`argv`)."),
            ("`strtol`", "Safe string-to-long parser", "Converts text like `\"128\"` to an integer while telling you via `endptr` if leftover junk letters like `\"128abc\"` were present.", "A strict ticket scanner that rejects a ticket with torn or scribbled text, unlike `atoi` which guesses."),
            ("`stderr` vs. `stdout`", "Error channel vs. normal output channel", "`stdout` carries normal program output; `stderr` carries error alerts so redirecting output to a file doesn't hide error messages.", "Dashboard warning lights (`stderr`) vs. the car radio (`stdout`)."),
            ("Assertion (`assert`)", "Developer sanity check, internal invariant", "A debugging macro in `<assert.h>` that aborts immediately if an internal assumption is false.", "A smoke alarm inside the kitchen during testing—not a customer doorbell.")
        ],
        "analogy": "Using `atoi(\"abc\")` is like a careless guard who lets anyone with a fake ID walk in as Guest #0. Using **`strtol()`** checks every character up to `'\\0'` and rejects malformed input cleanly.",
        "visual": """Terminal Command:  ./calc   25   40
argc = 3
argv[0] ──> "./calc\\0"
argv[1] ──> "25\\0"
argv[2] ──> "40\\0"
argv[3] ──> NULL""",
        "concepts": [
            ("1. Always Check `argc` Before Reading `argv[1]`",
             "If a user launches `./app` with zero extra arguments, `argv[1]` is `NULL`—touching it crashes immediately."),
            ("2. Strict Number Parsing with `strtol`",
             "Verify `errno != ERANGE`, `end != str`, and `*end == '\\0'` to reject empty strings, trailing letters, and overflow."),
            ("3. Never Validate User Input with `assert()`",
             "Compiling release builds with `-DNDEBUG` completely removes `assert()` statements!")
        ],
        "simple_example": {
            "title": "Simple: Listing Command-Line Arguments Safely",
            "why": "Demonstrates `argc` loop bounds and `argv[0]` program name.",
            "code": """#include <stdio.h>

int main(int argc, char *argv[]) {
    printf("Executable: %s (Total args = %d)\\n", argv[0], argc);
    for (int i = 1; i < argc; i++) {
        printf("  argv[%d] = \\"%s\\"\\n", i, argv[i]);
    }
    return 0;
}""",
            "output": "When run without extra args:\nExecutable: ./app (Total args = 1)",
            "dry_run": [
                "`argv[0]` holds the program invocation name, so `argc` is at least `1`.",
                "Loop starts at `i = 1` to inspect user-supplied arguments."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Bulletproof CLI Integer Validator with `strtol`",
            "why": "Rejects `\"12abc\"`, empty text, and `INT_MAX` overflow cleanly.",
            "code": """#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <limits.h>

int parseIntStrict(const char *str, int *out) {
    if (str == NULL || *str == '\\0' || out == NULL) return 0;
    char *end = NULL;
    errno = 0;
    long val = strtol(str, &end, 10);
    if (errno == ERANGE || *end != '\\0' || val < INT_MIN || val > INT_MAX) {
        return 0;
    }
    *out = (int)val;
    return 1;
}

int main(void) {
    int num = 0;
    printf("'256'   -> valid=%d, val=%d\\n", parseIntStrict("256", &num), num);
    printf("'25xyz' -> valid=%d\\n", parseIntStrict("25xyz", &num));
    return 0;
}""",
            "output": "'256'   -> valid=1, val=256\n'25xyz' -> valid=0",
            "dry_run": [
                "For `\"256\"`, `strtol` stops at `'\\0'`, so `*end == '\\0'` passes.",
                "For `\"25xyz\"`, `strtol` stops at `'x'`, so `*end != '\\0'` rejects it."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this program crash when run as `./prog` with no arguments?",
            "buggy_code": """#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    int count = atoi(argv[1]);
    printf("Count = %d\\n", count);
    return 0;
}""",
            "diagnosis": "When `argc == 1`, `argv[1]` is `NULL`! Always guard with `if (argc < 2)` before touching `argv[1]`.",
            "fixed_code": """#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <count>\\n", argv[0]);
        return 1;
    }
    int count = (int)strtol(argv[1], NULL, 10);
    printf("Count = %d\\n", count);
    return 0;
}"""
        },
        "mistakes": [
            "Reading `argv[1]` without checking `argc >= 2`.",
            "Using `atoi()` where invalid text silently turns into `0`.",
            "Using `assert()` for user input or file open checks."
        ],
        "practice": {
            "Easy": "Sum all integer arguments passed on the command line.",
            "Medium": "Create `./repeat <word> <times>` with full `argc` and `strtol` error handling.",
            "Hard": "Build `./calc <num1> <op> <num2>` supporting `+`, `-`, `x`, `/` with `stderr` diagnostics."
        }
    },
    {
        "id": "25",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Data Structures I: Singly Linked Lists",
        "summary": "Chain dynamic heap nodes with pointers, insert at head in O(1), and free lists without leaks.",
        "jargon": [
            ("Node", "Chain link, data + next-address packet", "A dynamically allocated `struct` holding a value (`data`) and a pointer (`next`) to the following node.", "A treasure-hunt clue card containing a prize and the address of the next clue."),
            ("Head Pointer", "Chain entry point, first-node address", "A pointer storing the address of the very first node in the list (`NULL` if the list is empty).", "The front engine hook of a train—if you lose it, you lose the entire train."),
            ("Self-Referential Struct", "Struct pointing to its own type", "A `struct Node` containing `struct Node *next;`—legal because pointers have a known fixed size.", "A folder containing a shortcut link to another folder of the exact same kind.")
        ],
        "analogy": "An **array** is like a row of cinema seats bolted to the floor—you can jump to Seat #50 instantly ($O(1)$), but you can't squeeze a new seat into the middle. A **linked list** is like a conga line of people holding shoulders—anyone can join the front instantly ($O(1)$), and nodes can sit anywhere in heap RAM!",
        "visual": """head
 │
 ▼
[ 10 | •──]───> [ 20 | •──]───> [ 30 | NULL ]
  Node 1          Node 2          Node 3""",
        "concepts": [
            ("1. $O(1)$ Head Insertion vs. $O(n)$ Lookup",
             "Adding at `head` takes 2 pointer steps ($O(1)$). Reaching the $k$-th item requires walking `k` pointers from `head` ($O(n)$)."),
            ("2. Never Lose `head` During Traversal",
             "Walk using a temporary `Node *curr = head;` pointer, never `head = head->next;`."),
            ("3. Save `curr->next` Before `free(curr)`",
             "When destroying a list, copy `Node *next = curr->next;` *before* calling `free(curr)` to avoid use-after-free UB.")
        ],
        "simple_example": {
            "title": "Simple: Build, Print and Free a 3-Node Linked List",
            "why": "Demonstrates `pushFront`, safe traversal, and leak-free `freeList`.",
            "code": """#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int data;
    struct Node *next;
} Node;

Node *pushFront(Node *head, int val) {
    Node *n = malloc(sizeof *n);
    if (n == NULL) return head;
    n->data = val;
    n->next = head;
    return n;
}

void freeList(Node *head) {
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
}

int main(void) {
    Node *head = NULL;
    head = pushFront(head, 30);
    head = pushFront(head, 20);
    head = pushFront(head, 10);

    for (const Node *c = head; c != NULL; c = c->next) {
        printf("%d -> ", c->data);
    }
    printf("NULL\\n");

    freeList(head);
    return 0;
}""",
            "output": "10 -> 20 -> 30 -> NULL",
            "dry_run": [
                "`pushFront` prepends `30`, then `20`, then `10`, returning the new `head` each time.",
                "`freeList` caches `head->next` before freeing each node so all 3 blocks are released safely."
            ]
        },
        "challenging_example": {
            "title": "Challenging: In-Place 3-Pointer Linked List Reversal",
            "why": "Flips every `next` pointer in $O(n)$ time and $O(1)$ space.",
            "code": """#include <stdio.h>

typedef struct Node {
    int data;
    struct Node *next;
} Node;

Node *reverseList(Node *head) {
    Node *prev = NULL, *curr = head;
    while (curr != NULL) {
        Node *nextTemp = curr->next;
        curr->next = prev;
        prev = curr;
        curr = nextTemp;
    }
    return prev;
}

int main(void) {
    Node n3 = {30, NULL}, n2 = {20, &n3}, n1 = {10, &n2};
    Node *rev = reverseList(&n1);

    for (const Node *p = rev; p != NULL; p = p->next) {
        printf("%d -> ", p->data);
    }
    printf("NULL\\n");
    return 0;
}""",
            "output": "30 -> 20 -> 10 -> NULL",
            "dry_run": [
                "Iter 1: `10->next` becomes `NULL`; `prev=10, curr=20`.",
                "Iter 2: `20->next` becomes `10`; `prev=20, curr=30`.",
                "Iter 3: `30->next` becomes `20`; `prev=30, curr=NULL` -> returns `30`."
            ]
        },
        "debug_lab": {
            "prompt": "Why does this cleanup loop trigger use-after-free undefined behaviour?",
            "buggy_code": """void badFree(Node *head) {
    for (Node *p = head; p != NULL; p = p->next) {
        free(p);
    }
}""",
            "diagnosis": "`p = p->next` runs *after* `free(p)` has already destroyed `p`! Save `Node *next = p->next;` first.",
            "fixed_code": """void goodFree(Node *head) {
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
}"""
        },
        "mistakes": [
            "Reading `p->next` after calling `free(p)`.",
            "Advancing `head` itself during printing (loses the start of the list).",
            "Forgetting to set the last node's `next = NULL`."
        ],
        "practice": {
            "Easy": "Write `int countNodes(const Node *head)` to return the length of a linked list.",
            "Medium": "Write `Node *deleteFirstMatch(Node *head, int target)` to unlink and free one node safely.",
            "Hard": "Detect if a linked list has a loop using Floyd's slow (`+1`) and fast (`+2`) pointers."
        }
    },
    {
        "id": "26",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Data Structures II: Stacks (LIFO) and Circular Queues (FIFO)",
        "summary": "Implement bounded stacks and wrap-around circular queues with overflow/underflow safety.",
        "jargon": [
            ("Stack (LIFO)", "Last-In First-Out pile, spring-loaded tray stack", "A linear structure where items are added (`push`) and removed (`pop`) strictly from the `top`.", "A stack of chapatis on a plate: you always pick the top chapati that was placed last."),
            ("Queue (FIFO)", "First-In First-Out line, ticket counter queue", "A linear structure where items enter at the `rear` (`enqueue`) and leave from the `front` (`dequeue`).", "Students standing in a canteen line: whoever arrived first gets served first."),
            ("Circular Queue", "Wrap-around ring buffer, modular queue", "Uses `(index + 1) % CAPACITY` so `rear` wraps back to index `0` to reuse slots freed by `dequeue`.", "Seats around a circular merry-go-round."),
            ("Overflow / Underflow", "Full-push error / Empty-pop error", "**Overflow** happens when pushing/enqueuing into a full container; **Underflow** happens when popping/dequeuing from an empty one.", "Trying to pour water into a full bottle (Overflow) or sip from an empty cup (Underflow).")
        ],
        "analogy": "Your browser's **Back button** is a **Stack (LIFO)**—pressing Back returns to the page you visited most recently. A **printer job list** is a **Queue (FIFO)**—documents print in the exact order people clicked Print.",
        "visual": """STACK (LIFO):                  CIRCULAR QUEUE (FIFO):
  push(30) ──> [ 30 ] <─ top     front ──> [ 10 ][ 20 ][ 30 ][   ] <── rear
               [ 20 ]            (wraps around via `(idx + 1) % CAP`!)
               [ 10 ]""",
        "concepts": [
            ("1. Prefix `++top` on Empty Stack (`top = -1`)",
             "When `top` starts at `-1`, always increment *before* indexing: `items[++top] = val;`."),
            ("2. Why Circular Queues Beat Naive Linear Queues",
             "Modular wrap-around `(rear + 1) % CAP` reuses emptied front slots in $O(1)$ time without shifting elements."),
            ("3. Tracking `count` in a Circular Queue",
             "Keeping an integer `count` makes `isEmpty` (`count == 0`) and `isFull` (`count == CAP`) effortless.")
        ],
        "simple_example": {
            "title": "Simple: Bounded Integer Stack (`push` & `pop`)",
            "why": "Demonstrates overflow and underflow protection.",
            "code": """#include <stdio.h>

#define CAP 4

typedef struct {
    int items[CAP];
    int top;
} Stack;

int push(Stack *s, int val) {
    if (s->top >= CAP - 1) return 0;
    s->items[++(s->top)] = val;
    return 1;
}

int pop(Stack *s, int *out) {
    if (s->top < 0) return 0;
    *out = s->items[(s->top)--];
    return 1;
}

int main(void) {
    Stack s = {.top = -1};
    push(&s, 10);
    push(&s, 20);
    push(&s, 30);

    int x = 0;
    while (pop(&s, &x)) printf("Popped: %d\\n", x);
    return 0;
}""",
            "output": "Popped: 30\nPopped: 20\nPopped: 10",
            "dry_run": [
                "Pushes `10, 20, 30` (`top` goes `-1 -> 0 -> 1 -> 2`).",
                "`pop` retrieves `30`, `20`, `10` in reverse LIFO order until `top == -1`."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Wrap-Around Circular Array Queue",
            "why": "Demonstrates modular index wrap-around without shifting elements.",
            "code": """#include <stdio.h>

#define Q_CAP 3

typedef struct {
    int buf[Q_CAP];
    int front, rear, count;
} RingQueue;

int enqueue(RingQueue *q, int val) {
    if (q->count == Q_CAP) return 0;
    q->buf[q->rear] = val;
    q->rear = (q->rear + 1) % Q_CAP;
    q->count++;
    return 1;
}

int dequeue(RingQueue *q, int *out) {
    if (q->count == 0) return 0;
    *out = q->buf[q->front];
    q->front = (q->front + 1) % Q_CAP;
    q->count--;
    return 1;
}

int main(void) {
    RingQueue q = {0};
    enqueue(&q, 100);
    enqueue(&q, 200);
    int v = 0;
    dequeue(&q, &v);
    printf("Served: %d\\n", v);
    enqueue(&q, 300);
    enqueue(&q, 400); /* Wraps around to index 0! */
    while (dequeue(&q, &v)) printf("Served: %d\\n", v);
    return 0;
}""",
            "output": "Served: 100\nServed: 200\nServed: 300\nServed: 400",
            "dry_run": [
                "`100` (idx 0) and `200` (idx 1) enqueued; `dequeue` serves `100` (`front = 1`).",
                "`enqueue(300)` fills idx 2 (`rear` wraps to `0`); `enqueue(400)` reuses idx 0!"
            ]
        },
        "debug_lab": {
            "prompt": "Why does this `push` write out-of-bounds to `items[-1]`?",
            "buggy_code": """void badPush(Stack *s, int val) {
    s->items[(s->top)++] = val;
}""",
            "diagnosis": "`s->top` starts at `-1`! Postfix `top++` writes to `s->items[-1]` before incrementing `top` to `0`. Use prefix `++(s->top)`.",
            "fixed_code": """int goodPush(Stack *s, int val) {
    if (s->top >= CAP - 1) return 0;
    s->items[++(s->top)] = val;
    return 1;
}"""
        },
        "mistakes": [
            "Using postfix `top++` instead of prefix `++top` when `top` starts at `-1`.",
            "Forgetting overflow/underflow checks.",
            "Forgetting `% CAPACITY` in circular queues."
        ],
        "practice": {
            "Easy": "Reverse a word by pushing all characters onto a `char` stack and popping them.",
            "Medium": "Check if brackets `()`, `[]`, `{}` in a string are balanced using a stack.",
            "Hard": "Implement a linked-list Queue with `front` and `rear` pointers supporting $O(1)$ enqueue and dequeue."
        }
    },
    {
        "id": "27",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Type Qualifiers, Struct Alignment and Portability",
        "summary": "Understand volatile, restrict, structure alignment padding, and exact-width <stdint.h> types.",
        "jargon": [
            ("Memory Alignment", "Even-boundary parking, CPU word rule", "CPUs read multi-byte types fastest when their RAM address is a multiple of their size (e.g., 4-byte `int` at an address divisible by 4).", "Parking cars neatly inside painted 4-meter bays rather than straddling two bays."),
            ("Structure Padding", "Invisible spacer bytes, alignment gap", "Empty filler bytes inserted by the compiler between struct members so the next member stays aligned.", "Putting foam spacers inside a shipping box so fragile items sit in exact slots."),
            ("`volatile`", "Hardware-changing variable, no-cache hint", "Tells the compiler never to cache or delete reads/writes to a variable because hardware or an interrupt may change it anytime.", "Checking a live outdoor thermometer every time instead of assuming it still shows morning's temperature."),
            ("`restrict`", "Exclusive-access promise, non-overlapping pointer", "A promise by the programmer that no other pointer aliases the same memory block in that scope.", "Giving one chef exclusive use of a cutting board so they can chop fast without checking for collisions.")
        ],
        "analogy": "Imagine packing a 1-byte notebook (`char`) and a 4-byte laptop (`int`) into fixed 4-byte shelf cubbies: the notebook takes 1 byte of Cubby 1, leaving **3 empty padding bytes** so the laptop fits cleanly into Cubby 2.",
        "visual": """struct Padded { char tag; int id; };
Byte Offset:   0       1   2   3       4   5   6   7
RAM Layout: [ tag ] [  padding  ] [       id      ]
offsetof(struct Padded, id) == 4  |  sizeof(struct Padded) == 8""",
        "concepts": [
            ("1. Minimising Struct Padding",
             "Order struct fields from largest alignment (`double`, pointers, `int`) down to smallest (`char`) to eliminate internal gaps."),
            ("2. `volatile` Is NOT Thread Synchronisation",
             "`volatile` is for memory-mapped hardware registers; for multi-threaded locking, use `<stdatomic.h>` or mutexes."),
            ("3. Exact-Width Types (`<stdint.h>`)",
             "Use `uint8_t`, `int32_t`, `uint64_t` whenever binary files or hardware protocols require exact bit sizes.")
        ],
        "simple_example": {
            "title": "Simple: Saving 33% RAM by Reordering Struct Fields",
            "why": "Uses `sizeof` and `offsetof` to prove how field order changes memory footprint.",
            "code": """#include <stdio.h>
#include <stddef.h>

struct Wasteful { char a; int b; char c; };
struct Compact  { int b; char a; char c; };

int main(void) {
    printf("Wasteful size = %zu (b at offset %zu)\\n",
           sizeof(struct Wasteful), offsetof(struct Wasteful, b));
    printf("Compact  size = %zu (b at offset %zu)\\n",
           sizeof(struct Compact), offsetof(struct Compact, b));
    return 0;
}""",
            "output": "Wasteful size = 12 (b at offset 4)\nCompact  size = 8 (b at offset 0)",
            "dry_run": [
                "`Wasteful` pads 3 bytes after `a` and 3 trailing bytes after `c` = 12 bytes.",
                "`Compact` groups `a` and `c` together after `b` = 8 bytes."
            ]
        },
        "challenging_example": {
            "title": "Challenging: High-Speed Vector Addition with `restrict` & `int32_t`",
            "why": "Demonstrates `<stdint.h>` exact widths and `restrict` non-aliasing contracts.",
            "code": """#include <stdio.h>
#include <stdint.h>

void addArrays(size_t n, int32_t * restrict dst,
               const int32_t * restrict a,
               const int32_t * restrict b) {
    for (size_t i = 0; i < n; i++) {
        dst[i] = a[i] + b[i];
    }
}

int main(void) {
    int32_t x[3] = {10, 20, 30}, y[3] = {4, 5, 6}, out[3] = {0};
    addArrays(3, out, x, y);
    printf("out = [%d, %d, %d]\\n", out[0], out[1], out[2]);
    return 0;
}""",
            "output": "out = [14, 25, 36]",
            "dry_run": [
                "`restrict` guarantees `out`, `x`, and `y` never overlap in RAM, enabling CPU SIMD vectorisation."
            ]
        },
        "debug_lab": {
            "prompt": "Why does `memcmp(&p1, &p2, sizeof p1)` fail even when `tag` and `id` match?",
            "buggy_code": """#include <stdio.h>
#include <string.h>

struct Pair { char tag; int id; };

int main(void) {
    struct Pair p1, p2;
    p1.tag = 'A'; p1.id = 10;
    p2.tag = 'A'; p2.id = 10;
    printf("memcmp = %d\\n", memcmp(&p1, &p2, sizeof p1));
    return 0;
}""",
            "diagnosis": "The 3 padding bytes between `tag` and `id` contain uninitialised stack garbage! Always compare struct fields explicitly (`p1.tag == p2.tag && p1.id == p2.id`).",
            "fixed_code": """#include <stdio.h>

struct Pair { char tag; int id; };

int main(void) {
    struct Pair p1 = {'A', 10}, p2 = {'A', 10};
    printf("Equal = %d\\n", p1.tag == p2.tag && p1.id == p2.id);
    return 0;
}"""
        },
        "mistakes": [
            "Using `memcmp` on structs containing padding bytes.",
            "Assuming `volatile` makes `count++` thread-safe across CPU cores.",
            "Passing overlapping buffers to `restrict` functions like `memcpy` (use `memmove` when overlapping)."
        ],
        "practice": {
            "Easy": "Print `sizeof` and `offsetof` for every member in a struct with `char`, `double`, and `int`.",
            "Medium": "Reorder that struct's members to reach its smallest possible `sizeof`.",
            "Hard": "Write a portable big-endian encoder `void packU32BE(uint8_t out[4], uint32_t v)` using bit shifts."
        }
    },
    {
        "id": "28",
        "level": "Level 6 · Systems & Data Structures",
        "title": "Software Architecture, Testing and Capstone Design",
        "summary": "Separate logic from I/O, enable compiler sanitizers, and build tested production C projects.",
        "jargon": [
            ("Decoupling", "Separation of concerns, modular split", "Keeping core math/logic functions completely separate from `printf`/`scanf` user-interface code.", "Separating a car's engine from its steering wheel and dashboard."),
            ("Unit Test", "Automated micro-check, isolated function test", "A small automated test using `assert()` that verifies a single function on normal and edge inputs.", "Testing each brick's strength before building a wall."),
            ("Sanitizer (ASan/UBSan)", "Runtime bug detector, memory X-ray", "Compiler flags (`-fsanitize=address,undefined`) that catch buffer overflows, memory leaks, and UB during testing.", "An airport X-ray scanner catching hidden hazards before takeoff."),
            ("Regression Testing", "Re-verifying old features after edits", "Re-running all unit tests after changing code to prove nothing previously working was broken.", "Re-checking brakes and headlights after replacing a car battery.")
        ],
        "analogy": "Building a capstone C app is like constructing a bridge: you test individual steel beams (**pure functions + `assert` unit tests**) in the lab before bolting them together, and inspect every weld with an X-ray (**AddressSanitizer**).",
        "visual": """┌───────────────────┐     ┌────────────────────┐     ┌──────────────────┐
│  CLI / File I/O   │ ──> │  Pure Core Logic   │ ──> │  Formatted View  │
│ (Parsing & Input) │     │ (Testable, No I/O) │     │ (stdout / CSV)   │
└───────────────────┘     └────────────────────┘     └──────────────────┘""",
        "concepts": [
            ("1. Pure Core Functions + Automated `assert` Tests",
             "When calculation functions take parameters and return results without `printf`/`scanf`, you can test 50 edge cases in 1 millisecond."),
            ("2. Strict Compiler Flags",
             "Compile with `gcc -std=c17 -Wall -Wextra -Wpedantic` and fix every warning."),
            ("3. Incremental 4-Step Capstone Build",
             "1) Core structs & in-memory functions -> 2) Input validation -> 3) File persistence -> 4) Boundary unit tests.")
        ],
        "simple_example": {
            "title": "Simple: Self-Testing Pure Function Module",
            "why": "Demonstrates decoupled calculation + `assert()` regression checks.",
            "code": """#include <stdio.h>
#include <assert.h>

double calcAverage(const int *marks, size_t n) {
    if (marks == NULL || n == 0) return 0.0;
    long sum = 0;
    for (size_t i = 0; i < n; i++) sum += marks[i];
    return (double)sum / (double)n;
}

int main(void) {
    int sample[] = {80, 90, 100};
    assert(calcAverage(sample, 3) == 90.0);
    assert(calcAverage(NULL, 0) == 0.0);
    printf("All unit tests passed!\\n");
    return 0;
}""",
            "output": "All unit tests passed!",
            "dry_run": [
                "Tests both normal input `{80, 90, 100}` and empty/NULL edge case `0.0` automatically."
            ]
        },
        "challenging_example": {
            "title": "Challenging: Student Record Engine with CSV Persistence & Lookup",
            "why": "Integrates structs, file persistence, `fclose` verification, and `const` pointer lookup.",
            "code": """#include <stdio.h>

typedef struct {
    int roll;
    char name[32];
    double marks;
} Record;

int exportCSV(const char *path, const Record *list, size_t n) {
    FILE *fp = fopen(path, "w");
    if (fp == NULL) return 0;
    for (size_t i = 0; i < n; i++) {
        fprintf(fp, "%d,%s,%.2f\\n", list[i].roll, list[i].name, list[i].marks);
    }
    return fclose(fp) == 0;
}

const Record *findRoll(const Record *list, size_t n, int roll) {
    for (size_t i = 0; i < n; i++) {
        if (list[i].roll == roll) return &list[i];
    }
    return NULL;
}

int main(void) {
    Record batch[2] = {{101, "Sushank", 94.5}, {102, "Vignesh", 89.0}};
    if (exportCSV("batch.csv", batch, 2)) {
        const Record *r = findRoll(batch, 2, 101);
        if (r != NULL) printf("Saved & Verified: %s (%.2f)\\n", r->name, r->marks);
    }
    return 0;
}""",
            "output": "Saved & Verified: Sushank (94.50)",
            "dry_run": [
                "`exportCSV` writes CSV rows and verifies `fclose(fp) == 0`.",
                "`findRoll` returns a `const` pointer to the matching record."
            ]
        },
        "debug_lab": {
            "prompt": "Why does omitting `fclose(fp)` risk losing written data?",
            "buggy_code": """#include <stdio.h>

void saveScore(void) {
    FILE *fp = fopen("score.txt", "w");
    if (!fp) return;
    fprintf(fp, "Final Score: 98\\n");
    /* Forgot fclose(fp)! */
}""",
            "diagnosis": "Buffered data in RAM may never flush to disk if the process crashes or exits unexpectedly, and the OS file handle leaks. Always close with `fclose(fp)`.",
            "fixed_code": """#include <stdio.h>

int saveScore(void) {
    FILE *fp = fopen("score.txt", "w");
    if (fp == NULL) return 0;
    fprintf(fp, "Final Score: 98\\n");
    return fclose(fp) == 0;
}"""
        },
        "mistakes": [
            "Putting all UI, file I/O, and calculations inside one giant `main()`.",
            "Compiling without `-Wall -Wextra`.",
            "Skipping boundary tests (`0`, `1`, `NULL`, empty inputs)."
        ],
        "practice": {
            "Easy": "Write 4 `assert()` tests covering positive, negative, zero, and boundary inputs for a `clamp()` function.",
            "Medium": "Build a CSV expense logger that writes entries to disk and reloads them on startup.",
            "Hard": "Build a complete CLI Student Manager with dynamic `realloc` storage, `qsort` ranking, binary search, and CSV persistence."
        }
    }
]

# -------------------------- QUESTIONS -------------------------
# Format:
# (question_text, [opt0, opt1, opt2, opt3], correct_idx, [why0, why1, why2, why3], proof_code_example)
# Every single question includes:
#   - Specific diagnostic explanation for all 4 choices
#   - A concrete mini C code example proving the concept when reviewed!

QUIZZES = {
    "01": [
        ("What is the exact role of the linker in the C build pipeline?",
         ["Expands #include headers", "Translates C syntax into assembly", "Combines object files with library code into an executable", "Runs the program line by line"], 2,
         ["That is the preprocessor's job.", "That is the compiler's job.", "Correct! The linker connects your `.o` object code with standard libraries like `printf` to produce the executable.", "C is compiled ahead-of-time, not interpreted line by line."],
         "#include <stdio.h> /* Linker connects printf() body */\nint main(void) { printf(\"Linked!\\n\"); return 0; }"),
        ("What does `return 0;` at the end of `main` do?",
         ["Prints 0 on the screen", "Signals successful completion to the operating system", "Restarts main() from the top", "Clears all variables to zero"], 1,
         ["Only output functions like `printf` display text on screen.", "Correct! Exit status `0` tells Windows/Linux the program finished without errors.", "`return` exits the function immediately; it never loops.", "Local variables are discarded automatically on return."],
         "int main(void) {\n    return 0; /* OS receives exit code 0 (success) */\n}"),
        ("Why does `Printf(\"Hi\");` fail to compile in C?",
         ["Missing header file", "C is case-sensitive so Printf is an undeclared identifier", "Double quotes are illegal in C", "printf cannot print two letters"], 1,
         ["Even with `<stdio.h>`, exact lowercase spelling is required.", "Correct! C distinguishes uppercase and lowercase letters; the standard name is `printf`.", "Double quotes are required for string literals.", "`printf` prints strings of any length."],
         "#include <stdio.h>\nint main(void) { printf(\"Hi\\n\"); return 0; }"),
        ("Which build stage processes `#define TAX 18`?",
         ["Preprocessor", "Assembler", "Linker", "Operating System loader"], 0,
         ["Correct! The preprocessor performs macro text substitution before compilation.", "The assembler turns assembly into machine object code.", "The linker resolves external symbols across `.o` files.", "The loader copies the finished executable into RAM."],
         "#define TAX 18\nint x = TAX; /* Preprocessor turns this into: int x = 18; */"),
        ("What is a logic error?",
         ["A missing semicolon", "Using an undeclared variable", "A program that compiles and runs cleanly but outputs the wrong answer", "A linker missing library error"], 2,
         ["Missing semicolons are syntax errors caught by the compiler.", "Undeclared variables trigger compile-time errors.", "Correct! Logic errors pass compilation without errors but compute wrong results due to a flawed formula.", "Missing libraries cause link-time errors."],
         "int avg = 10 + 20 / 2; /* Logic bug: gives 20 instead of (10+20)/2 = 15 */")
    ],
    "02": [
        ("What does `double x = 5 / 2;` store in `x`?",
         ["2.5", "2.0", "3.0", "Compile error"], 1,
         ["5 and 2 are both `int`, so integer truncation happens before assignment.", "Correct! `5 / 2` evaluates to integer `2`, which then converts to `2.0`.", "C truncates toward zero; it does not round up.", "Assigning an `int` to a `double` is valid C."],
         "double wrong = 5 / 2;        /* 2.0 */\ndouble right = (double)5 / 2; /* 2.5 */"),
        ("Which `scanf` format specifier matches `double val;`?",
         ["%f", "%d", "%lf", "%c"], 2,
         ["`%f` in `scanf` expects `float *`, corrupting an 8-byte `double`.", "`%d` reads a signed `int *`.", "Correct! `scanf` requires `%lf` for `double *`.", "`%c` reads a single character."],
         "double val = 0.0;\nscanf(\"%lf\", &val); /* %lf for double in scanf */"),
        ("What is guaranteed by `sizeof(char)` in standard C?",
         ["Always 1 byte", "Always 2 bytes", "Always 4 bytes", "Depends on CPU"], 0,
         ["Correct! By definition in the C standard, `sizeof(char)` is always `1`.", "C `char` is 1 byte; wide characters use `wchar_t`.", "4 bytes is typical for `int` or `float`.", "Unlike `int`, `sizeof(char)` is fixed at 1 everywhere."],
         "printf(\"char size = %zu\\n\", sizeof(char)); /* Always prints 1 */"),
        ("Why prefer `const int MAX = 50;` over `#define MAX 50`?",
         ["const runs faster", "const has type checking and respects block scope", "const allows modifying MAX later", "#define cannot hold numbers"], 1,
         ["Both compile to identical machine constants.", "Correct! `const` participates in C's type system and scoping rules.", "`const` explicitly forbids modification through that identifier.", "#define can hold numbers, just without type safety."],
         "const int MAX = 50;\n/* MAX = 60; -> Compiler catches this mistake! */"),
        ("What happens on signed integer overflow in C?",
         ["Safely wraps around to negative", "Saturates at INT_MAX", "Undefined behaviour", "Promotes to double"], 2,
         ["Modulo wrap-around is guaranteed ONLY for `unsigned` integers.", "Standard C does not saturate integers.", "Correct! Signed integer overflow is undefined behaviour.", "Types never change dynamically at runtime."],
         "unsigned int u = 0u - 1u; /* Well-defined wrap-around to UINT_MAX */")
    ],
    "03": [
        ("What does `scanf(\"%d %d\", &a, &b)` return when the user types `12 hello`?",
         ["0", "1", "2", "EOF"], 1,
         ["The first integer `12` succeeded before `hello` failed.", "Correct! `scanf` returns the count of items successfully assigned (`1`).", "Only one item matched `%d`; `b` was not assigned.", "EOF is returned only if input ends before any conversion."],
         "int a, b;\nint ok = scanf(\"%d %d\", &a, &b); /* Returns 1 for '12 hello' */"),
        ("Why does `10 <= x <= 20` fail to test whether `x` is between 10 and 20?",
         ["Syntax error", "It evaluates `(10 <= x)` to 0 or 1, which is always `<= 20`", "It checks `x == 10` only", "Operators associate right-to-left"], 1,
         ["It compiles without syntax errors.", "Correct! `(10 <= x)` yields `0` or `1`, and both `0 <= 20` and `1 <= 20` are always `1` (true)!", "It compares 10 against `x` first.", "Relational operators associate left-to-right."],
         "int x = 99;\nint wrong = (10 <= x <= 20);       /* 1 (BUG!) */\nint right = (10 <= x && x <= 20);  /* 0 (CORRECT) */"),
        ("In `a != 0 && (100 / a > 5)`, what happens when `a` is `0`?",
         ["Crashes with division by zero", "Short-circuit `&&` stops after `a != 0` is false and skips `100 / a`", "Both sides always run", "Evaluates to 1"], 1,
         ["Short-circuit evaluation prevents the right side from running.", "Correct! Because `a != 0` is false, `&&` yields `0` immediately without evaluating `100 / a`.", "`&&` evaluates left-to-right with short-circuiting.", "Result is `0`."],
         "int a = 0;\nif (a != 0 && (100 / a > 5)) { /* Safe: 100/a never runs! */ }"),
        ("Which expression causes undefined behaviour?",
         ["x += 5;", "y = ++x;", "z = i++ + ++i;", "a = (b + c) * d;"], 2,
         ["Compound assignment modifies `x` once.", "Prefix increment modifies `x` once.", "Correct! Modifying `i` twice without an intervening sequence point is undefined behaviour.", "Standard arithmetic is well-defined."],
         "int i = 1;\n/* i++ + ++i; -> NEVER write this! Split into separate statements. */"),
        ("What is `-7 % 2` in C17?",
         ["1", "-1", "0", "3"], 1,
         ["In C17, `%` keeps the sign of the dividend (`-7`).", "Correct! `-7 / 2` truncates toward zero (`-3`), leaving remainder `-1`.", "7 is odd, so remainder is non-zero.", "3 is the quotient's magnitude."],
         "printf(\"%d\\n\", -7 % 2); /* Prints -1 */")
    ],
    "04": [
        ("What happens if you omit `break;` inside a `switch` case?",
         ["Compiler error", "Execution falls through into the next case's statements", "The switch exits automatically", "Jumps to default"], 1,
         ["Omitting `break` is valid C syntax.", "Correct! Without `break`, control continues straight down into subsequent cases.", "Only `break` or `return` exits early.", "`default` runs only if reached."],
         "switch (1) {\n    case 1: printf(\"A\"); /* falls through! */\n    case 2: printf(\"B\"); break;\n} /* Prints AB */"),
        ("Which type is NOT allowed in a `switch (expr)` expression?",
         ["int", "char", "enum", "double"], 3,
         ["`int` is valid in `switch`.", "`char` is an integer type and valid in `switch`.", "`enum` values are integers and valid in `switch`.", "Correct! Floating-point types (`float`, `double`) are illegal in `switch`."],
         "char grade = 'A';\nswitch (grade) { case 'A': break; } /* Valid; double is illegal */"),
        ("Why must an `else-if` grading ladder check `marks >= 90` BEFORE `marks >= 60`?",
         ["90 uses more RAM", "If `>= 60` came first, a score of 95 would match `>= 60` and never reach `>= 90`", "C requires descending order", "Prevents overflow"], 1,
         ["Memory representation doesn't restrict order.", "Correct! `else-if` executes only the FIRST true branch.", "C allows any order syntactically.", "Comparisons don't overflow."],
         "int m = 95;\nif (m >= 90) printf(\"S\"); else if (m >= 60) printf(\"B\"); /* S */"),
        ("What does `int r = (5 > 8) ? 10 : 20;` assign to `r`?",
         ["5", "8", "10", "20"], 3,
         ["5 is part of the condition.", "8 is part of the condition.", "10 is chosen only if the condition is true.", "Correct! Since `5 > 8` is false, the ternary expression evaluates to `20`."],
         "int r = (5 > 8) ? 10 : 20; /* r becomes 20 */"),
        ("Which condition checks if `ch` is an uppercase ASCII letter?",
         ["ch >= 'A' || ch <= 'Z'", "ch >= 'A' && ch <= 'Z'", "'A' <= ch <= 'Z'", "ch == 'A'..'Z'"], 1,
         ["`||` is true for EVERY character!", "Correct! Both bounds must hold simultaneously via `&&`.", "Chained `<=` evaluates `('A' <= ch) <= 'Z'`, which is always true.", "`..` range syntax does not exist in C."],
         "char ch = 'G';\nif (ch >= 'A' && ch <= 'Z') printf(\"Uppercase\\n\");")
    ],
    "05": [
        ("How many times does `do { x++; } while (0);` execute its body?",
         ["0 times", "1 time", "Infinitely", "Compile error"], 1,
         ["`while (0)` runs 0 times, but `do-while` tests AFTER running once.", "Correct! `do-while` is exit-controlled, so its body always runs at least once.", "Condition `0` is false after pass 1.", "`do { ... } while (0);` is standard C."],
         "int x = 0;\ndo { x++; } while (0); /* x is now 1 */"),
        ("What does `continue;` do inside a `for` loop?",
         ["Exits the loop completely", "Skips the rest of the current iteration and jumps to the update step", "Restarts from i = 0", "Terminates main()"], 1,
         ["That is what `break;` does.", "Correct! `continue` skips remaining body statements and starts the next iteration.", "It moves to the *next* iteration, not the beginning.", "Only `return` or `exit()` ends `main()`."],
         "for (int i = 1; i <= 3; i++) {\n    if (i == 2) continue;\n    printf(\"%d \", i); /* Prints 1 3 */\n}"),
        ("If an outer loop runs 4 times and an inner loop runs 5 times per pass, how many times does the inner body run?",
         ["9", "20", "4", "5"], 1,
         ["4 + 5 adds instead of multiplying.", "Correct! 4 outer passes × 5 inner passes = 20 executions.", "4 is only the outer loop count.", "5 is only one inner pass."],
         "int count = 0;\nfor (int i = 0; i < 4; i++)\n    for (int j = 0; j < 5; j++) count++; /* count == 20 */"),
        ("What is the bug in `for (int i = 0; i < 5; i++); printf(\"%d\", i);`?",
         ["Infinite loop", "The stray semicolon ends the loop early, and `i` is out of scope in `printf`", "i starts at 0", "printf needs &i"], 1,
         ["`i` increments to 5 and finishes.", "Correct! The `;` makes the loop body empty, and `i` goes out of scope at `;`!", "Starting at 0 is standard.", "`printf` takes `i` by value."],
         "for (int i = 0; i < 5; i++) {\n    printf(\"%d \", i); /* No semicolon after for(...)! */\n}"),
        ("Which loop is ideal when repeating until the user enters sentinel `-1`?",
         ["while loop", "for loop with 100 fixed iterations", "switch statement", "if-else"], 0,
         ["Correct! A sentinel `while` loop repeats until `-1` is read.", "A fixed count fails if fewer or more items are entered.", "`switch` branches once.", "`if-else` branches once."],
         "int x;\nwhile (scanf(\"%d\", &x) == 1 && x != -1) { /* process x */ }")
    ],
    "06": [
        ("How are scalar arguments passed to functions in C?",
         ["By reference automatically", "By value (a copy is passed)", "By global shared RAM", "By name"], 1,
         ["C passes by value; pointers must be passed explicitly.", "Correct! C copies argument values into parameters.", "Parameters live in the function's local stack frame.", "Call-by-name is not used in C."],
         "void f(int x) { x = 99; }\nint main(void) { int a = 1; f(a); /* a is still 1 */ }"),
        ("Why do we write function prototypes before `main()`?",
         ["To speed up execution", "So the compiler knows the function's return and parameter types before seeing its body", "To allocate heap memory", "Mandatory even if defined above main"], 1,
         ["Prototypes are compile-time declarations.", "Correct! Prototypes allow type-checking calls before the definition appears.", "Prototypes allocate zero RAM.", "Definitions above `main()` act as their own prototypes."],
         "int add(int a, int b); /* Prototype */\nint main(void) { return add(2, 3); }\nint add(int a, int b) { return a + b; }"),
        ("What happens if a non-void function reaches `}` without returning a value and the caller uses it?",
         ["Safely returns 0", "Undefined behaviour", "Returns -1", "Auto-inserts return 0"], 1,
         ["Only `main()` has the special implicit `return 0` rule.", "Correct! Using the return value of a non-void function that didn't return anything is UB.", "C never invents `-1`.", "Compilers do not insert returns for regular functions."],
         "int validFn(int x) { return x * 2; /* Always return a value! */ }"),
        ("Where do local automatic variables live, and when are they destroyed?",
         ["Heap; destroyed manually", "Call stack; destroyed when the function returns", "Global RAM forever", "CPU registers permanently"], 1,
         ["Heap is only for `malloc`/`calloc`/`realloc`.", "Correct! Automatic variables live in the stack frame and vanish on return.", "Only `static` or file-scope objects live for the whole run.", "Registers are temporary CPU scratchpads."],
         "void demo(void) { int temp = 5; } /* temp is destroyed at '}' */"),
        ("Which keyword indicates a function returns no value?",
         ["null", "empty", "void", "none"], 2,
         ["`NULL` is a null pointer macro.", "`empty` is not a keyword.", "Correct! `void` specifies no return value.", "`none` is not a keyword."],
         "void greet(void) { printf(\"Hello!\\n\"); }")
    ],
    "07": [
        ("What happens if a recursive function lacks a base case?",
         ["Returns 0 automatically", "Calls itself infinitely until Stack Overflow crashes the program", "Converted to a loop", "Runs once"], 1,
         ["Recursion never stops without an explicit base case.", "Correct! Each call pushes a stack frame until call-stack memory runs out.", "Compilers cannot invent stopping rules.", "Without a base case, it never stops at 1 call."],
         "void safe(int n) { if (n <= 0) return; safe(n - 1); }"),
        ("In `printBinary(13)`, why does `printf(\"%u\", n % 2);` appear AFTER `printBinary(n / 2);`?",
         ["To print most-significant bits first as the call stack unwinds", "To prevent stack overflow", "Because `%` cannot run before `/`", "To make it tail-recursive"], 0,
         ["Correct! Printing during stack unwinding outputs bits in reverse (MSB to LSB).", "Recursion depth is identical.", "Placement controls print order, not operator legality.", "Code after the recursive call is non-tail-recursive."],
         "void bin(unsigned n) { if (n > 1) bin(n / 2); printf(\"%u\", n % 2); }"),
        ("How many stack frames exist simultaneously at the deepest point of `sumToN(4)` (base case `n == 0`)?",
         ["1", "4", "5", "16"], 2,
         ["Frame 4 waits for 3, 2, 1, and 0.", "Include the base case frame `sumToN(0)`!", "Correct! Frames for `n = 4, 3, 2, 1, 0` (5 frames) coexist on the stack.", "The recursion depth is linear (`n + 1`)."],
         "int sumToN(int n) { return (n <= 0) ? 0 : n + sumToN(n - 1); }"),
        ("Why is naive recursive Fibonacci `fib(n-1) + fib(n-2)` slow for `n = 45`?",
         ["Stack overflow at n = 45", "It recomputes identical subproblems exponentially many times — O(2^n)", "Division slows it down", "Two recursive calls are illegal"], 1,
         ["Depth 45 uses only 45 frames.", "Correct! Overlapping subtrees cause $O(2^n)$ redundant calls.", "Fibonacci uses addition.", "Multiple recursive calls are valid C."],
         "/* Prefer an O(n) loop over O(2^n) naive recursive Fibonacci! */"),
        ("Why does `countdown(n--)` cause infinite recursion?",
         ["`--` is illegal in arguments", "Postfix `n--` passes the UNCHANGED value of `n` to the recursive call", "It skips `n == 0`", "It decrements twice"], 1,
         ["It compiles cleanly.", "Correct! `n--` evaluates to the old `n` before decrementing the local copy, so `countdown(5)` calls `countdown(5)` forever! Use `n - 1`.", "It never even reaches `0`.", "It passes the original value."],
         "void countdown(int n) { if (n < 0) return; countdown(n - 1); /* NOT n-- */ }")
    ],
    "08": [
        ("What are the valid indices for `int scores[10];`?",
         ["1 through 10", "0 through 10", "0 through 9", "-1 through 9"], 2,
         ["C arrays are 0-indexed.", "Index 10 is out of bounds.", "Correct! Valid indices for length `N` are `0` through `N - 1`.", "Negative indices are out of bounds."],
         "int scores[10]; /* First: scores[0], Last: scores[9] */"),
        ("Why initialise `int max = arr[0];` instead of `int max = 0;`?",
         ["arr[0] is always largest", "If all elements are negative, `max = 0` falsely reports 0 as the maximum", "C forbids max = 0", "Avoids looping"], 1,
         ["`arr[0]` is just the starting candidate.", "Correct! Using an actual element `arr[0]` works for negative, positive, and mixed arrays.", "`max = 0` compiles, creating a logic bug.", "You still loop `1 .. n-1`."],
         "int a[3] = {-9, -4, -12};\nint max = a[0]; /* -9, so -4 wins properly! */"),
        ("How do you compute element count for `double data[12];` in its declaration scope?",
         ["sizeof(data)", "sizeof(data) / sizeof(data[0])", "strlen(data)", "length(data)"], 1,
         ["`sizeof(data)` gives total bytes (`96`), not element count.", "Correct! Total bytes divided by one element's bytes equals `12`.", "`strlen` is only for null-terminated strings.", "`length()` does not exist in C."],
         "double data[12];\nsize_t n = sizeof(data) / sizeof(data[0]); /* 12 */"),
        ("What happens when accessing `arr[5]` on `int arr[5];`?",
         ["IndexOutOfBoundsException", "Wraps to arr[0]", "Undefined behaviour (corruption or crash)", "Returns 0"], 2,
         ["C has no runtime exceptions or bounds checks.", "C arrays never wrap around.", "Correct! Out-of-bounds access is undefined behaviour.", "Garbage or crash occurs, not guaranteed 0."],
         "int arr[5] = {1,2,3,4,5};\nfor (int i = 0; i < 5; i++) { /* Always i < 5, NEVER i <= 5 */ }"),
        ("What does `int a[5] = {7, 8};` store in `a[2]`, `a[3]`, and `a[4]`?",
         ["Random garbage", "0, 0, 0", "7, 8, 7", "Compile error"], 1,
         ["Partial brace initialisation zeroes remaining elements.", "Correct! Omitted elements in `{...}` are zero-initialised.", "Values do not repeat.", "Partial initialisation is valid C."],
         "int a[5] = {7, 8}; /* {7, 8, 0, 0, 0} */")
    ],
    "09": [
        ("How are 2D arrays stored in physical RAM in C?",
         ["Column-major order", "Row-major order", "As separate heap pointers", "Randomly"], 1,
         ["Fortran/MATLAB use column-major; C uses row-major.", "Correct! Row 0 is stored contiguously, followed immediately by Row 1.", "A 2D array `int a[R][C]` is one contiguous block.", "Elements are strictly contiguous."],
         "int m[2][2] = {{1, 2}, {3, 4}}; /* RAM: 1, 2, 3, 4 */"),
        ("If matrix `A` is `3 x 4`, what are the dimensions of its transpose `T`?",
         ["3 x 4", "4 x 3", "3 x 3", "4 x 4"], 1,
         ["Transpose swaps row and column counts.", "Correct! `T[col][row] = A[row][col]`, so `3 x 4` becomes `4 x 3`.", "Only square matrices stay square.", "Rows become 4, columns become 3."],
         "int A[3][4], T[4][3];\n/* T[c][r] = A[r][c]; */"),
        ("When can matrix `A` (`r1 x c1`) multiply matrix `B` (`r2 x c2`)?",
         ["r1 == r2", "c1 == r2", "c1 == c2", "Only square matrices"], 1,
         ["Row counts don't need to match.", "Correct! Inner dimensions must match (`c1 == r2`), yielding `r1 x c2`.", "Column counts don't need to match.", "Non-square `(2x3) * (3x4)` multiplies validly into `(2x4)`."],
         "int A[2][3], B[3][4], C[2][4] = {0}; /* Inner 3 == 3 matches! */"),
        ("Why must `C` be zero-initialised before `C[r][c] += A[r][k] * B[k][c];`?",
         ["Prevent division by zero", "Because `+=` adds onto existing stack garbage if `C` is uninitialised", "Allocate RAM", "C requires zeroed 2D arrays"], 1,
         ["No division occurs.", "Correct! Local automatic arrays contain garbage unless initialised with `= {0}`.", "Stack space is allocated anyway.", "Zeroing is needed specifically because `+=` accumulates."],
         "int C[2][2] = {0}; /* Mandatory before C[r][c] += ... */"),
        ("In `int grid[2][4];`, which element immediately follows `grid[0][3]` in memory?",
         ["grid[0][4]", "grid[1][0]", "grid[1][3]", "NULL"], 1,
         ["Column 4 is out of bounds for 4 columns (`0..3`).", "Correct! Under row-major layout, the end of Row 0 is followed by the start of Row 1 (`grid[1][0]`).", "`grid[1][3]` is the final element.", "No `NULL` separators exist between rows."],
         "int grid[2][4]; /* &grid[0][3] + 1 == &grid[1][0] */")
    ],
    "10": [
        ("How many `char` elements are needed to store `\"BIET\"` as a valid C string?",
         ["4", "5", "6", "3"], 1,
         ["4 bytes leave no room for `'\\0'`.", "Correct! 4 letters + 1 null terminator `'\\0'` = 5 bytes.", "6 is one extra.", "3 truncates the string."],
         "char name[5] = \"BIET\"; /* 'B','I','E','T','\\0' */"),
        ("Why is `if (str1 == str2)` wrong for checking if two C strings have identical text?",
         ["Syntax error", "It compares the memory addresses of the two arrays, not their characters", "Compares first letter only", "Modifies str1"], 1,
         ["Pointer `==` compiles cleanly.", "Correct! Use `strcmp(str1, str2) == 0` to compare string contents.", "No characters are inspected.", "`==` never modifies operands."],
         "if (strcmp(str1, str2) == 0) { /* Equal text! */ }"),
        ("What does `strcmp(\"apple\", \"banana\")` return?",
         ["0", "A negative integer (< 0)", "A positive integer (> 0)", "1"], 1,
         ["0 means identical strings.", "Correct! `'a'` comes before `'b'` in ASCII, so `strcmp` returns `< 0`.", "Positive means the first string comes *after* the second.", "1 would mean `'a' > 'b'`."],
         "if (strcmp(\"apple\", \"banana\") < 0) printf(\"apple comes first\\n\");"),
        ("Why was `gets()` removed from the C11 standard?",
         ["Too slow", "It accepts no buffer size limit and causes buffer overflow bugs", "Cannot read spaces", "Windows-only"], 1,
         ["Speed wasn't the issue.", "Correct! `gets()` can write past the end of your buffer. Always use `fgets()`.", "`gets()` did read spaces.", "`gets()` was standard before C11."],
         "char buf[64];\nfgets(buf, sizeof buf, stdin); /* Safe bounded read */"),
        ("What is the difference between `'0'` and `'\\0'`?",
         ["Identical", "`'0'` is digit zero (ASCII 48); `'\\0'` is the null terminator (ASCII 0)", "`'\\0'` is a space", "`'0'` ends strings"], 1,
         ["They have different numeric values.", "Correct! `'0'` = 48 (printable digit), `'\\0'` = 0 (string terminator).", "Space `' '` is ASCII 32.", "If `'0'` ended strings, `\"100\"` couldn't exist!"],
         "char s[] = \"10\"; /* Bytes: 49 ('1'), 48 ('0'), 0 ('\\0') */")
    ],
    "11": [
        ("What is the strict precondition for using Binary Search?",
         ["Length is a power of 2", "The array must already be sorted", "All positive numbers", "Heap-allocated array"], 1,
         ["Any length works.", "Correct! Halving relies on elements being in sorted order.", "Negative numbers work fine when sorted.", "Stack and heap arrays work identically."],
         "int sorted[] = {5, 12, 19, 27, 41}; /* Sorted precondition met */"),
        ("Why is `mid = low + (high - low) / 2` safer than `mid = (low + high) / 2`?",
         ["Runs faster", "Prevents signed integer overflow when `low + high` exceeds `INT_MAX`", "Rounds up", "Works on unsorted arrays"], 1,
         ["Speed is identical.", "Correct! Subtracting first keeps intermediate values within `int` range.", "Both truncate toward zero.", "Neither works on unsorted data."],
         "int mid = low + (high - low) / 2; /* Overflow-safe midpoint */"),
        ("At most how many comparisons does Binary Search need on 1,024 sorted elements?",
         ["1,024", "512", "11", "1"], 2,
         ["1,024 is worst-case Linear Search.", "512 is average Linear Search.", "Correct! $\\lfloor \\log_2(1024) \\rfloor + 1 = 11$ comparisons max.", "1 happens only if target is at the exact first midpoint."],
         "/* 1024 -> 512 -> 256 -> 128 -> 64 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1 (11 steps) */"),
        ("What should a search function return when `target` is NOT found?",
         ["0", "n", "-1", "Garbage"], 2,
         ["`0` is the first valid array index!", "`n` is out of bounds.", "Correct! `-1` is an invalid index and clear 'not found' sentinel.", "Indeterminate returns are UB."],
         "int idx = linearSearch(arr, n, 999);\nif (idx == -1) printf(\"Not found\\n\");"),
        ("Which search algorithm works on an unsorted array or linked list?",
         ["Binary search", "Linear search", "Interpolation search", "Jump search"], 1,
         ["Binary search requires sorted random-access arrays.", "Correct! Linear search checks elements sequentially regardless of order.", "Requires sorted data.", "Requires sorted arrays."],
         "for (int i = 0; i < n; i++) if (a[i] == target) return i;")
    ],
    "12": [
        ("Which $O(n^2)$ sort runs in $O(n)$ best-case time on an already sorted array without an extra flag?",
         ["Selection Sort", "Insertion Sort", "Heap Sort", "Unflagged Bubble Sort"], 1,
         ["Selection sort always scans the full suffix ($O(n^2)$).", "Correct! Insertion sort checks `a[j] > key` once per element with 0 shifts ($O(n)$).", "Heap sort is $O(n \\log n)$.", "Unflagged bubble sort still runs $n-1$ passes."],
         "while (j >= 0 && a[j] > key) { a[j + 1] = a[j]; j--; }"),
        ("Why does Selection Sort perform at most $n - 1$ swaps?",
         ["Never swaps", "Finds the minimum index across each pass and swaps at most once per outer iteration", "Swaps adjacent pairs", "Uses recursion"], 1,
         ["It swaps the minimum into slot `i`.", "Correct! One swap per outer pass `0 .. n-2` minimizes memory writes.", "Adjacent swaps are Bubble Sort.", "Selection Sort is iterative."],
         "if (minIdx != i) { int t = a[i]; a[i] = a[minIdx]; a[minIdx] = t; }"),
        ("What does **stable sorting** guarantee?",
         ["Never crashes", "Equal-key records preserve their original relative order", "Uses $O(1)$ extra space", "Runs in $O(n \\log n)$"], 1,
         ["Unrelated to stability.", "Correct! Ties keep their original arrival order.", "$O(1)$ space is **in-place**, not stable.", "Describes time complexity."],
         "/* (A, 90) before (B, 90) stays (A, 90) before (B, 90) */"),
        ("In Insertion Sort, why use `a[j] > key` instead of `a[j] >= key`?",
         ["`>=` is out of bounds", "`>=` shifts equal elements past `key`, breaking stability", "Makes it $O(n^3)$", "Illegal syntax"], 1,
         ["`j >= 0` guards bounds.", "Correct! Shifting equal keys reverses their original order.", "Complexity stays $O(n^2)$.", "`>=` is valid syntax."],
         "while (j >= 0 && a[j] > key) /* Strict '>' preserves stability! */"),
        ("What is the worst-case time complexity of Bubble, Selection, and Insertion Sort?",
         ["O(n)", "O(n log n)", "O(n^2)", "O(1)"], 2,
         ["Best case only.", "Applies to Merge/Heap/Quick sort.", "Correct! Nested loops give $O(n^2)$ worst-case comparisons.", "Constant time."],
         "/* For n = 1,000 items, O(n^2) takes ~500,000 comparisons */")
    ],
    "13": [
        ("What is stored inside a pointer variable `int *ptr = &score;`?",
         ["A copy of score's integer", "The RAM memory address where score lives", "sizeof(int)", "The string \"score\""], 1,
         ["Pointers store addresses, not value copies.", "Correct! `ptr` holds the numeric memory address of `score`.", "Compile-time constant.", "Variable names don't exist at runtime."],
         "int score = 20;\nint *ptr = &score; /* ptr holds &score */"),
        ("In `int *p = &x; *p = 50;`, what does `*p` do on the second line?",
         ["Multiplies p by 50", "Dereferences `p` to write `50` into `x`", "Changes the address inside `p` to 50", "Declares a pointer"], 1,
         ["Unary `*` on a pointer is dereferencing.", "Correct! `*p` follows the address in `p` and modifies `x`.", "Changing `p` itself is `p = ...` without `*`.", "Declarations start with a type."],
         "int x = 10, *p = &x;\n*p = 50; /* x is now 50 */"),
        ("In `int* a, b;`, what are the types of `a` and `b`?",
         ["Both are `int *`", "`a` is `int *`, while `b` is a plain `int`", "`a` is `int`, `b` is `int *`", "Syntax error"], 1,
         ["`*` binds to `a`, not `int`!", "Correct! Always write `int *a, *b;` to declare two pointers.", "`a` gets the `*`.", "Valid syntax—classic trap!"],
         "int *a = NULL, *b = NULL; /* Both are pointers */"),
        ("Which format specifier prints a pointer's address in `printf`?",
         ["%d", "%p (with `(void *)ptr`)", "%s", "%f"], 1,
         ["`%d` truncates 64-bit addresses (UB).", "Correct! `%p` with `(void *)ptr` prints addresses portably.", "`%s` expects a C string.", "`%f` expects a `double`."],
         "printf(\"Address = %p\\n\", (void *)ptr);"),
        ("Why does `int *p; *p = 10;` crash?",
         ["`p` is `NULL`", "`p` is uninitialised (wild) and holds a random garbage address", "Sets `p` to 10", "Allocates RAM"], 1,
         ["Local pointers are NOT auto-set to `NULL`.", "Correct! Writing through an indeterminate address causes a Segmentation Fault.", "`*p = 10` writes to the garbage address.", "Only `malloc`/`calloc` allocate heap RAM."],
         "int x = 0, *p = &x;\n*p = 10; /* Safe because p points to x */")
    ],
    "14": [
        ("If `int arr[5];` starts at `0x1000` and `sizeof(int) == 4`, what address is `arr + 3`?",
         ["0x1003", "0x100C (0x1000 + 12 bytes)", "0x1004", "0x1012"], 1,
         ["Pointer math scales by `sizeof(int)`, not 1 byte!", "Correct! `3 * 4 = 12` (`0x0C` in hex) -> `0x100C`.", "`0x1004` is `arr + 1`.", "Would be +18 bytes."],
         "int arr[5]; /* (char *)(arr + 3) - (char *)arr == 3 * sizeof(int) */"),
        ("What is `arr[i]` strictly equivalent to in C?",
         ["*(arr + i)", "&arr + i", "*arr + i", "arr * i"], 0,
         ["Correct! `arr[i]` is syntactic sugar for `*(arr + i)`.", "Advances by whole array sizes.", "Adds `i` to `arr[0]`'s value.", "Illegal syntax."],
         "int a[3] = {10, 20, 30};\nprintf(\"%d == %d\\n\", a[2], *(a + 2)); /* 30 == 30 */"),
        ("What does `const int *p` forbid?",
         ["Reassigning `p` (`p = &other`)", "Modifying the `int` through `*p` (`*p = 20`)", "Reading `*p`", "Passing `p` to functions"], 1,
         ["`p` itself can point elsewhere freely.", "Correct! The pointed-to `int` is read-only through `p`.", "Reading `*p` is allowed.", "Used constantly for read-only function parameters."],
         "void printVal(const int *p) { printf(\"%d\\n\", *p); /* *p = 5 illegal */ }"),
        ("Why can you form `int *end = arr + 5;` for `int arr[5];`, yet never write `*end`?",
         ["`end` is `NULL`", "One-past-the-end pointers are valid for loop comparisons (`p < end`), but dereferencing reads outside the array", "`end` is `void *`", "Wraps to `arr[0]`"], 1,
         ["`arr + 5` is non-null.", "Correct! Comparing `p < end` is legal; dereferencing `*end` is UB.", "`end` is `int *`.", "Never wraps around."],
         "int arr[5] = {1,2,3,4,5}, *end = arr + 5;\nfor (int *p = arr; p < end; p++) printf(\"%d \", *p);"),
        ("Inside `void fn(int data[10])`, what is `sizeof(data)` on a 64-bit system?",
         ["40 bytes", "8 bytes (size of `int *` pointer)", "10 bytes", "4 bytes"], 1,
         ["Array parameters decay to pointers.", "Correct! `int data[10]` in a parameter list adjusts to `int *data`.", "Ignored bracket size.", "32-bit pointer size."],
         "void fn(const int *data, size_t n) { /* Always pass n separately! */ }")
    ],
    "15": [
        ("What is a **dangling pointer**?",
         ["A `NULL` pointer", "A pointer holding the address of memory whose lifetime has already ended", "A `void *` pointer", "A global pointer"], 1,
         ["`NULL` is a safe sentinel.", "Correct! Returning `&localVar` or using a pointer after `free()` creates a dangling pointer.", "Generic data pointer.", "Global pointers start as `NULL`."],
         "/* Never return &localVar; its stack frame dies on return! */"),
        ("Why does `int *bad(void) { int x = 5; return &x; }` fail?",
         ["`&` illegal in return", "`x` is destroyed when `bad()` returns, leaving the caller with a dangling pointer", "Local vars have no address", "Syntax error"], 1,
         ["Compiles with a warning.", "Correct! Automatic stack variables vanish on return.", "They have addresses temporarily.", "Runtime UB."],
         "void good(int *out) { if (out) *out = 5; }"),
        ("How can a function return BOTH minimum and maximum values?",
         ["`return min, max;`", "Accept two output pointers (`int *minOut, int *maxOut`) and write `*minOut = ...; *maxOut = ...;`", "Use local vars", "Use void without pointers"], 1,
         ["Comma operator discards `min` and returns ONLY `max`!", "Correct! Out-pointers write multiple results directly to caller variables.", "Destroyed on return.", "Caller gets nothing."],
         "void bounds(int a, int b, int *lo, int *hi) { *lo = a<b?a:b; *hi = a>b?a:b; }"),
        ("What happens on `int *p = NULL; *p = 1;`?",
         ["Safely ignored", "Undefined behaviour (immediate Segmentation Fault crash)", "Writes to address 0", "Allocates an int"], 1,
         ["C never ignores `NULL` dereferences.", "Correct! Dereferencing `NULL` is undefined behaviour.", "Address 0 is OS-protected.", "Never allocates."],
         "if (p != NULL) { *p = 1; } /* Always guard nullable pointers! */"),
        ("Why set `ptr = NULL;` right after `free(ptr);`?",
         ["`free` needs `NULL` first", "Prevents accidental use-after-free or double-free bugs later", "Frees extra RAM", "Converts to int"], 1,
         ["`free` needs the valid address first.", "Correct! `free(NULL)` is a safe no-op, and `ptr != NULL` checks stay accurate.", "Already freed.", "Type stays unchanged."],
         "free(ptr);\nptr = NULL; /* Safe against accidental second free(ptr) */")
    ],
    "16": [
        ("What distinguishes `malloc` from `calloc`?",
         ["`malloc` zeroes RAM; `calloc` leaves garbage", "`calloc` zero-initialises all bytes; `malloc` leaves indeterminate bytes", "`calloc` uses stack", "`malloc` auto-frees"], 1,
         ["Backwards!", "Correct! `calloc` zeroes the allocated block; `malloc` leaves uninitialised bytes.", "Both use the heap.", "Both require explicit `free()`."],
         "int *z = calloc(5, sizeof *z); /* {0, 0, 0, 0, 0} */"),
        ("Why is `ptr = realloc(ptr, newSize);` dangerous?",
         ["Always leaks", "If `realloc` fails and returns `NULL`, `ptr` is overwritten with `NULL` and the original block is leaked", "Only shrinks", "Frees `ptr` on failure"], 1,
         ["Safe with a temp pointer.", "Correct! Assign `tmp = realloc(ptr, newSize);` and check `tmp != NULL` first.", "Can grow or shrink.", "Original block stays alive on failure—which is why losing `ptr` leaks it!"],
         "int *tmp = realloc(ptr, newBytes);\nif (tmp != NULL) ptr = tmp;"),
        ("What is a **memory leak**?",
         ["Reading past array bounds", "Heap memory allocated with `malloc`/`calloc` that is never `free()`d and has no remaining pointer", "Uninitialised stack var", "Calling `free(NULL)`"], 1,
         ["Buffer over-read, not a leak.", "Correct! Losing all pointers to heap RAM without `free()` leaks it until exit.", "Stack vars auto-clean.", "`free(NULL)` is guaranteed safe."],
         "int *p = malloc(100);\n/* ... use p ... */\nfree(p); /* Prevents memory leak! */"),
        ("Why prefer `int *p = malloc(10 * sizeof *p);` over `malloc(10 * sizeof(int))`?",
         ["Runs faster", "If `p`'s type changes later, `sizeof *p` updates automatically without type-mismatch bugs", "Auto-checks NULL", "`sizeof(int)` is illegal"], 1,
         ["Identical compile-time size.", "Correct! Tying `sizeof *p` to the pointer prevents refactoring size bugs.", "Still check `p == NULL`.", "`sizeof(int)` is legal, just less DRY."],
         "double *arr = malloc(10 * sizeof *arr); /* Automatically 10 * 8 bytes */"),
        ("What is **double-free** undefined behaviour?",
         ["Allocating twice", "Calling `free(p)` twice on the same non-NULL heap block", "Freeing two distinct arrays", "Setting `p = NULL` twice"], 1,
         ["Two `malloc`s make two blocks.", "Correct! Freeing the same block twice corrupts heap allocator metadata.", "Freeing distinct blocks is normal.", "Harmless."],
         "free(p); p = NULL;\nfree(p); /* Safe because p is now NULL! */")
    ],
    "17": [
        ("When do you use `->` instead of `.` on a structure?",
         ["Nested structs", "When accessing a member through a **pointer** to a structure (`ptr->field`)", "Integer fields", "`const` structs"], 1,
         ["Nested struct values use `.` (`s.date.day`).", "Correct! `ptr->field` dereferences the struct pointer (`(*ptr).field`).", "Field type doesn't choose `.` vs `->`.", "`const` doesn't change `.` vs `->`."],
         "struct Student s = {1}, *p = &s;\nprintf(\"%d == %d\\n\", s.id, p->id);"),
        ("Why pass large structs via `const struct Big *p` instead of by value?",
         ["Pass-by-value is illegal", "Avoids copying the whole struct onto the stack while `const` prevents edits", "Makes fields public", "Allows `==`"], 1,
         ["Legal, just slow for big records.", "Correct! Copying an 8-byte pointer is fast and safe with `const`.", "All struct fields are public.", "Structs still don't support `==`."],
         "void show(const struct Big *p) { /* Fast 8-byte pointer pass */ }"),
        ("What does `struct Point p = {.y = 20};` set `p.x` to?",
         ["Garbage", "0", "20", "Compile error"], 1,
         ["Brace initialisers zero omitted fields!", "Correct! Omitted fields become `0` automatically.", "Only `.y` gets `20`.", "Standard since C99."],
         "struct Point { int x, y; } p = {.y = 20}; /* p.x == 0, p.y == 20 */"),
        ("Why can't you compare two structs with `if (s1 == s2)`?",
         ["Structs can contain indeterminate padding bytes, and C forbids `==` on structs", "No addresses", "`==` is int-only", "Immutable"], 0,
         ["Correct! Compare struct fields explicitly (`s1.id == s2.id`).", "Structs have addresses.", "`==` works on floats and pointers too.", "Structs are mutable."],
         "int same = (p1.x == p2.x && p1.y == p2.y);"),
        ("What does `s2 = s1;` do for two structs of the same type?",
         ["Compile error", "Copies all member values from `s1` to `s2`", "Makes `s2` a pointer", "Copies first field only"], 1,
         ["Struct assignment is legal C.", "Correct! Every member is shallow-copied.", "`s2` stays a separate struct.", "All members copy."],
         "struct Point p1 = {3, 4}, p2 = p1; /* p2 is {3, 4} */")
    ],
    "18": [
        ("How much RAM does `union U { char c; int i; double d; };` occupy (8-byte double)?",
         ["13 bytes", "At least 8 bytes (size of largest member `double`)", "1 byte", "24 bytes"], 1,
         ["That would be a `struct`.", "Correct! Union members overlap at offset 0, sized for the largest member.", "Too small for `int`/`double`.", "Only holds one member at a time."],
         "union U { char c; int i; double d; }; /* sizeof(union U) == 8 */"),
        ("Why wrap a `union` inside a `struct` with an `enum` tag?",
         ["Unions won't compile alone", "To track which union member currently holds valid data", "Doubles memory", "Makes it thread-safe"], 1,
         ["Standalone unions compile fine.", "Correct! A **tagged union** prevents reading the wrong member's bits.", "Adds only the tag's size.", "Not a thread primitive."],
         "struct Variant { enum { INT, DBL } tag; union { int i; double d; } u; };"),
        ("What is `GREEN` in `enum Color { RED, YELLOW = 5, GREEN };`?",
         ["0", "2", "6", "5"], 2,
         ["`RED` is `0`.", "Increments by +1 from previous enumerator.", "Correct! `YELLOW` is `5`, so `GREEN` is `5 + 1 = 6`.", "`YELLOW` is `5`."],
         "enum Color { RED, YELLOW = 5, GREEN }; /* GREEN == 6 */"),
        ("Does `typedef unsigned long ulong;` create a brand-new incompatible type?",
         ["Yes", "No, it creates a readable alias for an existing type", "Only in functions", "Only in C23"], 1,
         ["C `typedef` is a synonym, not a distinct type.", "Correct! `ulong` and `unsigned long` are interchangeable.", "Same everywhere.", "True in all C standards."],
         "typedef unsigned long ulong;\nulong a = 5; unsigned long b = a; /* Fully compatible */"),
        ("Why is `typedef int *IntPtr;` discouraged?",
         ["Syntax error", "`const IntPtr p` makes the pointer `const` (`int *const`), NOT the `int` (`const int *`)", "Leaks RAM", "Slower"], 1,
         ["Valid syntax, misleading semantics.", "Correct! `const` applies to the pointer alias itself.", "Zero runtime cost.", "Identical machine code."],
         "/* Prefer writing 'const int *p' explicitly without pointer typedefs */")
    ],
    "19": [
        ("What happens when calling `fopen(\"notes.txt\", \"w\")` on an existing 1,000-line file?",
         ["Appends at line 1,001", "Immediately erases (truncates) the file to 0 bytes", "Returns NULL", "Opens read-only"], 1,
         ["Appending requires `\"a\"`.", "Correct! Mode `\"w\"` truncates existing files immediately.", "Does not protect existing files.", "`\"r\"` is read-only."],
         "FILE *fp = fopen(\"log.txt\", \"a\"); /* Use \"a\" to preserve existing lines! */"),
        ("Why store `fgetc(fp)` in an `int` instead of `char`?",
         ["Reads 4 bytes", "`EOF` (`-1`) cannot be reliably distinguished from valid byte `0xFF` in a `char`", "Syntax error", "Returns file offset"], 1,
         ["Reads 1 byte promoted to `int`.", "Correct! `int` holds all `0..255` byte values plus negative `EOF`.", "Compiles, causing subtle EOF bugs.", "Offsets use `ftell`."],
         "int ch;\nwhile ((ch = fgetc(fp)) != EOF) { putchar(ch); }"),
        ("Why is `while (!feof(fp))` an anti-pattern?",
         ["Not in stdio.h", "`feof()` turns true only AFTER a read fails, causing an extra loop pass on stale data", "Closes the file", "Skips line 1"], 1,
         ["In `<stdio.h>`.", "Correct! Always test the read call (`while (fgets(...) != NULL)`).", "`fclose` closes files.", "Fails at the end, not start."],
         "char line[128];\nwhile (fgets(line, sizeof line, fp) != NULL) { /* Clean loop */ }"),
        ("Why check `fclose(fp)` when writing important files?",
         ["Allocates RAM", "Buffered output is flushed during `fclose`, so disk-full write errors may surface there", "Returns line count", "Decorative"], 1,
         ["Releases resources.", "Correct! `fprintf` buffers in RAM; `fclose` flushes to disk.", "Returns `0` on success, `EOF` on failure.", "Prevents silent data loss."],
         "if (fclose(fp) != 0) { perror(\"Error flushing file\"); }"),
        ("What does `perror(\"open\")` print on failure?",
         ["Only \"open\"", "\"open: \" followed by the OS error description for `errno`", "File contents", "Stack trace"], 1,
         ["Appends OS message automatically.", "Correct! Prints `open: No such file or directory` (etc.) to `stderr`.", "File failed to open.", "Prints `strerror(errno)`."],
         "FILE *fp = fopen(\"nope.txt\", \"r\");\nif (!fp) perror(\"nope.txt\");")
    ],
    "20": [
        ("What does `#define MUL(a, b) a * b` produce for `MUL(2 + 3, 4)`?",
         ["20", "14", "24", "Compile error"], 1,
         ["Only with `((a) * (b))`.", "Correct! Expands textually to `2 + 3 * 4` = `2 + 12` = `14`!", "Unrelated.", "Expands without syntax error."],
         "#define GOOD_MUL(a, b) ((a) * (b)) /* GOOD_MUL(2 + 3, 4) == 20 */"),
        ("What do include guards (`#ifndef H / #define H / #endif`) prevent?",
         ["Encryption", "Duplicate declarations when a header is included multiple times in one translation unit", "Slow linking", "Global vars"], 1,
         ["Purely preprocessor deduplication.", "Correct! Second inclusion sees `H` already defined and skips the body.", "Linking happens later.", "Keep definitions in `.c`."],
         "#ifndef UTILS_H\n#define UTILS_H\nint add(int a, int b);\n#endif"),
        ("Why is `static inline int max(int a, int b)` safer than a macro?",
         ["Evaluates arguments once and enforces type checking", "Macros can't compare", "Works in C89", "Macros crash"], 0,
         ["Correct! `MAX(i++, j++)` increments twice in a macro, whereas `inline` functions evaluate arguments once.", "Macros can compare.", "`inline` is C99+.", "Macros work without side effects."],
         "static inline int maxInt(int a, int b) { return a > b ? a : b; }"),
        ("Why never put `int counter = 0;` inside a `.h` header included by two `.c` files?",
         ["Headers forbid `int`", "Both `.c` files define `counter`, causing a linker 'multiple definition' error", "Makes it `const`", "Preprocessor deletes it"], 1,
         ["Headers allow `extern int counter;`.", "Correct! Declare `extern int counter;` in `.h` and define `int counter = 0;` in ONE `.c` file.", "Causes duplicate symbol errors.", "Passes straight through."],
         "/* header.h: extern int counter;  |  file.c: int counter = 0; */"),
        ("Difference between `#include <stdio.h>` and `#include \"my.h\"`?",
         ["None", "`<...>` searches system include paths; `\"...\"` searches your local project directory first", "C++ only", "Disables warnings"], 1,
         ["Search order differs.", "Correct! Use `<...>` for standard headers and `\"...\"` for local headers.", "Standard C.", "No effect on warnings."],
         "#include <stdio.h>\n#include \"my_module.h\"")
    ],
    "21": [
        ("What does `static` on a variable INSIDE a function do?",
         ["Exports to all files", "Preserves its value across function calls (static lifetime) while keeping block scope", "Makes it `const`", "Allocates on heap"], 1,
         ["Block variables stay private to their block.", "Correct! Initialised once and survives between calls.", "Still mutable unless `const`.", "Stored in static data segment, not heap."],
         "int next(void) { static int n = 0; return ++n; }"),
        ("What does `static` on a global variable or function at FILE scope do?",
         ["Exports to all `.c` files", "Restricts linkage to that single `.c` file (internal linkage)", "Destroys after main starts", "Makes it recursive"], 1,
         ["External linkage is default without `static`.", "Correct! Encapsulates private helpers inside one translation unit.", "Lives for the whole run.", "Unrelated to recursion."],
         "static int privateCounter = 0; /* Invisible to other .c files */"),
        ("What does `extern int total;` in a header do?",
         ["Allocates new storage", "Declares that `total` is defined in another `.c` file so callers can link to it", "Makes it local", "Sets to 0"], 1,
         ["Pure declaration, allocates no RAM.", "Correct! Defined once in one `.c` file, declared via `extern` elsewhere.", "External linkage.", "No initialiser."],
         "extern int total; /* Defined in stats.c as: int total = 0; */"),
        ("What is **variable shadowing**?",
         ["Encrypting RAM", "Declaring an inner-block variable with the same name as an outer variable, hiding the outer one", "Two pointers to one int", "Casting"], 1,
         ["Scoping rule.", "Correct! Inner `{ }` refers to the new variable until `}` closes.", "That's aliasing.", "Type conversion."],
         "int x = 10;\n{ int x = 20; /* Shadows outer x! */ }"),
        ("Are **scope** and **lifetime** identical in C?",
         ["Yes", "No: scope is code visibility; lifetime is how long the object exists in RAM", "Functions only", "Pointers only"], 1,
         ["Block `static` proves they differ!", "Correct! Block `static` has local scope yet program-long lifetime.", "Applies to variables too.", "Every object has a lifetime."],
         "/* Block static: Scope = function only | Lifetime = entire program */")
    ],
    "22": [
        ("Which expression clears bit 3 of `unsigned int flags` without altering other bits?",
         ["flags |= (1u << 3);", "flags &= ~(1u << 3);", "flags ^= (1u << 3);", "flags &= (1u << 3);"], 1,
         ["Sets bit 3.", "Correct! `~(1u << 3)` has 0 at bit 3 and 1s elsewhere.", "Toggles bit 3.", "Clears all OTHER bits!"],
         "flags &= ~(1u << 3); /* Turns OFF bit 3 safely */"),
        ("Why does `if (flags & MASK == MASK)` fail?",
         ["`&` illegal in `if`", "`==` has higher precedence than `&`, evaluating `flags & (MASK == MASK)`", "`MASK` overflows", "`char` only"], 1,
         ["Legal in `if`.", "Correct! Wrap bitwise `&` in parentheses: `if ((flags & MASK) == MASK)`.", "Never overflows.", "Works on all integers."],
         "if ((flags & MASK) == MASK) { /* Parentheses mandatory! */ }"),
        ("What does `n & (n - 1)` do to an unsigned integer `n`?",
         ["Sets all bits to 1", "Clears the lowest (rightmost) set `1` bit", "Doubles `n`", "Reverses bits"], 1,
         ["`n | ~n` sets all 1s.", "Correct! Clears the rightmost `1` bit in $O(1)$ operations.", "`n << 1` doubles.", "`~n` flips all bits."],
         "unsigned n = 12; /* 1100 */\nn &= (n - 1);    /* 1000 (8) */"),
        ("Why perform bit shifts on `unsigned` types instead of signed `int`?",
         ["Syntax error", "Left-shifting into the sign bit or shifting negative values triggers UB / implementation-defined behaviour", "Faster", "Signed ints lack bits"], 1,
         ["Compiles, causing subtle bugs.", "Correct! Unsigned bit shifts have clean, portable semantics.", "Identical CPU speed.", "All ints are binary."],
         "unsigned int mask = 1u << 31; /* Safe on 32-bit unsigned */"),
        ("What is `6 ^ 3` (`0110 ^ 0011`) in decimal?",
         ["2", "7", "5", "0"], 2,
         ["`6 & 3` = 2.", "`6 | 3` = 7.", "Correct! `0110 ^ 0011 = 0101` = `5`.", "XOR is 0 only when operands match."],
         "printf(\"%d\\n\", 6 ^ 3); /* Prints 5 */")
    ],
    "23": [
        ("What does `int (*fn)(double);` declare?",
         ["Function returning `int *`", "Pointer `fn` to a function taking `double` and returning `int`", "Array of functions", "Syntax error"], 1,
         ["Without `(*fn)`, it would be a function returning `int *`.", "Correct! Parentheses make `fn` a function pointer.", "Needs `[]`.", "Valid C."],
         "int roundVal(double d) { return (int)d; }\nint (*fn)(double) = roundVal;"),
        ("Why is `return *(const int *)a - *(const int *)b;` unsafe in `qsort`?",
         ["Forbids subtraction", "Subtracting large negative from large positive overflows signed `int` (UB)", "Random order", "Cannot cast void *"], 1,
         ["Checks sign `< 0`, `0`, `> 0`.", "Correct! Use `(x > y) - (x < y)` for zero overflow risk.", "Deterministic when not overflowing.", "Standard practice."],
         "return (x > y) - (x < y); /* Overflow-free comparator */"),
        ("What is a **callback** in C?",
         ["A `goto` label", "A function pointer passed to another function so the callee can invoke your custom rule", "Recursive base case", "Signal handler only"], 1,
         ["`goto` is local jump.", "Correct! `qsort` uses a comparison callback.", "Terminates recursion.", "Used across libraries and event loops."],
         "qsort(arr, n, sizeof *arr, myCompareCallback);"),
        ("What happens if you call a function through a mismatched function pointer signature?",
         ["Auto-converts args", "Undefined behaviour (ABI stack/register mismatch)", "Returns 0", "Always compile error"], 1,
         ["Cannot convert args when pointer type lies.", "Correct! Calling through an incompatible signature is UB.", "Garbage or crash occurs.", "Forced casts bypass compiler checks and crash at runtime."],
         "/* Always match return type and exact parameter types! */"),
        ("What is a **dispatch table**?",
         ["An array of function pointers indexed for $O(1)$ operation selection", "Linked list of strings", "Header guard", "Leak detector"], 0,
         ["Correct! `ops[idx](a, b)` jumps directly without long `if-else` ladders.", "Stores function pointers.", "Uses `#ifndef`.", "Sanitizer role."],
         "int (*ops[])(int, int) = {add, sub, mul};\nint res = ops[1](10, 4); /* Calls sub(10, 4) -> 6 */")
    ],
    "24": [
        ("When running `./program input.txt 50`, what is `argc`?",
         ["2", "3", "4", "1"], 1,
         ["Include `argv[0]` (`\"./program\"`)!", "Correct! `argv[0]=\"./program\"`, `argv[1]=\"input.txt\"`, `argv[2]=\"50\"` -> `argc == 3`.", "3 tokens total.", "1 means no extra arguments."],
         "/* argc == 3: argv[0], argv[1], argv[2] */"),
        ("Why prefer `strtol` over `atoi` for CLI numbers?",
         ["`atoi` deleted from C", "`strtol` detects non-digits via `endptr` and overflow via `errno`, whereas `atoi(\"xyz\")` silently returns `0`", "Parses floats", "Needs `<math.h>`"], 1,
         ["Exists in `<stdlib.h>`.", "Correct! `strtol` distinguishes valid `\"0\"` from invalid `\"xyz\"`.", "Use `strtod` for floats.", "Both in `<stdlib.h>`."],
         "char *end;\nlong v = strtol(arg, &end, 10);\nif (*end != '\\0') fprintf(stderr, \"Not a clean integer!\\n\");"),
        ("Why print error messages to `stderr` instead of `stdout`?",
         ["`stdout` can't print strings", "Separating errors to `stderr` keeps redirected output files clean while alerting the user on screen", "Auto-exits", "`stdout` unbuffered"], 1,
         ["Prints strings fine.", "Correct! `./app > out.txt` saves `stdout` to `out.txt` while `stderr` still shows on terminal.", "Still `return 1;` manually.", "`stderr` is unbuffered by default."],
         "fprintf(stderr, \"Error: invalid argument\\n\");"),
        ("Why never use `assert()` to validate user input?",
         ["Pointers only", "Compiling with `-DNDEBUG` strips out all `assert()` checks in release builds", "Too slow", "Returns false"], 1,
         ["Accepts any boolean condition.", "Correct! `assert()` is only for catching internal programmer bugs during development.", "Takes nanoseconds.", "Calls `abort()` when enabled."],
         "if (age < 0) { return 1; } /* Always use real 'if' checks for user input! */"),
        ("What does a non-zero return from `main()` signal?",
         ["Success", "Error / abnormal exit", "Line count", "Auto-retry"], 1,
         ["`0` signals success.", "Correct! Non-zero tells the OS/shell that the command failed.", "Exit status code.", "No auto-retry."],
         "int main(void) { return 1; /* Signals failure to shell */ }")
    ],
    "25": [
        ("Time complexity of inserting a node at the **head** of a singly linked list?",
         ["O(n)", "O(1)", "O(log n)", "O(n^2)"], 1,
         ["Tail insertion without a tail pointer is $O(n)$.", "Correct! `newNode->next = head; head = newNode;` takes constant $O(1)$ steps.", "No random access for binary search.", "Never quadratic."],
         "newNode->next = head;\nhead = newNode; /* O(1) constant time! */"),
        ("Why can't you index `list[50]` in $O(1)$ time in a linked list?",
         ["Nodes sit at non-contiguous heap addresses, so you must follow 50 `next` pointers sequentially ($O(n)$)", "No pointers used", "C forbids indexing structs", "Sorted backward"], 0,
         ["Correct! Without contiguous RAM layout, pointer arithmetic cannot jump directly to node 50.", "Built entirely from pointers.", "Arrays of structs allow indexing; linked lists aren't contiguous arrays.", "Unrelated."],
         "for (int i = 0; i < 50 && curr != NULL; i++) curr = curr->next;"),
        ("What is wrong with `for (p = head; p != NULL; p = p->next) free(p);`?",
         ["Frees cleanly", "Use-after-free UB: `p = p->next` reads `p->next` AFTER `free(p)` destroyed `p`", "Leaks head", "Compile error"], 1,
         ["Reads freed RAM!", "Correct! Save `Node *next = p->next;` BEFORE calling `free(p)`.", "Frees head, then crashes on node 2.", "Compiles cleanly—runtime UB!"],
         "while (head != NULL) { Node *nxt = head->next; free(head); head = nxt; }"),
        ("What marks the end of a standard singly linked list?",
         ["`data == -1`", "Final node's `next` pointer set to `NULL`", "Pointing back to `head`", "`EOF`"], 1,
         ["`-1` could be real data.", "Correct! `tail->next = NULL` marks the end cleanly.", "That makes a circular list.", "`EOF` is for files."],
         "tail->next = NULL;"),
        ("Why does `void pushFront(Node *head, int val)` fail to update the caller's `head`?",
         ["Pointers can't be passed", "`head` is passed by value, so `head = newNode` only modifies the local copy", "`malloc` fails in void", "Structs forbid pointers"], 1,
         ["Pointers pass by value every day.", "Correct! Return the new `head` (`Node *`) or accept `Node **headRef`.", "`malloc` works anywhere.", "Self-referential pointers are standard C."],
         "head = pushFront(head, 10); /* Capture returned new head! */")
    ],
    "26": [
        ("Which access rule does a **Stack** follow?",
         ["FIFO", "LIFO (Last-In, First-Out)", "Random Access", "Priority Only"], 1,
         ["FIFO is a Queue.", "Correct! The last item pushed is the first item popped.", "Access is restricted to `top`.", "Priority queues sort by key."],
         "push(&s, 1); push(&s, 2); pop(&s, &x); /* x == 2 (LIFO) */"),
        ("Why write `items[++top] = val` instead of `items[top++] = val` when `top` starts at `-1`?",
         ["Postfix `top++` writes out-of-bounds to `items[-1]` before incrementing `top` to `0`", "Prefix is faster", "Postfix illegal on structs", "Prevents overflow"], 0,
         ["Correct! Indexing `-1` corrupts memory before the array.", "Speed is identical.", "Legal syntax, wrong index.", "`top` is bounded by `CAP`."],
         "int top = -1;\nitems[++top] = 42; /* Writes to items[0] safely */"),
        ("How does a circular array queue avoid shifting elements on `dequeue`?",
         ["Allocates new array", "Advances `front = (front + 1) % CAP` to wrap around in $O(1)$ time", "Deletes array", "Uses recursion"], 1,
         ["Reuses one fixed buffer.", "Correct! Modular wrap-around reuses freed front slots without shifting.", "Buffer stays allocated.", "Iterative."],
         "q->front = (q->front + 1) % Q_CAP;"),
        ("Which structure is ideal for checking balanced brackets `{[()]}`?",
         ["Queue (FIFO)", "Stack (LIFO)", "2D Matrix", "Unsorted array"], 1,
         ["FIFO matches oldest bracket first—backwards!", "Correct! The most recently opened bracket must close first (LIFO).", "Grids only.", "Lacks LIFO tracking."],
         "/* Push '(' onto stack; pop and verify match when ')' arrives */"),
        ("What is **Stack Underflow**?",
         ["Pushing to full stack", "Attempting to `pop` or `peek` from an empty stack (`top == -1`)", "Out of RAM", "Storing negative numbers"], 1,
         ["Pushing to full stack is **Overflow**.", "Correct! Always verify `top >= 0` before popping.", "Memory exhaustion.", "Negative integers are valid data."],
         "if (s->top < 0) { /* Underflow prevented! */ return 0; }")
    ],
    "27": [
        ("Why does `struct S { char c; int x; };` usually have `sizeof(struct S) == 8` instead of `5`?",
         ["`char` is 4 bytes", "Compiler inserts 3 padding bytes after `c` so `int x` aligns on a 4-byte boundary", "Rounds to powers of 2", "Hidden header"], 1,
         ["`sizeof(char)` is always 1.", "Correct! Alignment padding keeps multi-byte fields aligned for fast CPU reads.", "Three `int`s have `sizeof == 12`.", "Zero hidden runtime headers in C."],
         "struct S { char c; int x; }; /* offsetof(struct S, x) == 4 */"),
        ("Does `volatile int flag;` make `flag++` thread-safe across CPU cores?",
         ["Yes", "No—`volatile` prevents compiler caching for hardware I/O, NOT multi-threaded data races", "64-bit only", "If also `static`"], 1,
         ["Emits zero locks or barriers.", "Correct! Use `<stdatomic.h>` or mutexes for thread safety.", "Width doesn't make it atomic.", "`static` only sets linkage/lifetime."],
         "#include <stdatomic.h>\natomic_int safeCounter = 0; /* Thread-safe atomic increment */"),
        ("How do you minimise padding waste in a `struct`?",
         ["Order fields from largest alignment (`double`, pointers, `int`) down to smallest (`char`)", "Use `volatile`", "Use `typedef`", "Put `char` first"], 0,
         ["Correct! Grouping small fields at the end eliminates internal alignment gaps.", "No layout effect.", "Alias only.", "Putting `char` before `int` creates padding gaps!"],
         "struct Compact { double d; int i; char a; char b; };"),
        ("What does `restrict` promise the compiler?",
         ["Never `NULL`", "No other pointer aliases that memory block during that scope", "Read-only", "Stack only"], 1,
         ["Allows `NULL`.", "Correct! Non-aliasing unlocks SIMD vectorisation.", "Read-only is `const`.", "Works on heap/stack/global."],
         "void add(size_t n, int * restrict dst, const int * restrict src);"),
        ("Which header defines `uint32_t` and `int16_t`?",
         ["<stdio.h>", "<stdint.h>", "<stdlib.h>", "<string.h>"], 1,
         ["I/O header.", "Correct! `<stdint.h>` provides portable fixed-width integer types.", "General utilities.", "Strings/memory."],
         "#include <stdint.h>\nuint32_t packetId = 0x12345678u;")
    ],
    "28": [
        ("Why separate calculation logic from `printf` and `scanf`?",
         ["`printf` only works in `main`", "Pure functions taking parameters and returning results can be unit-tested automatically with `assert()`", "Shrinks binary by 90%", "C forbids `scanf` in helpers"], 1,
         ["Works anywhere.", "Correct! Decoupled logic is easy to test and reuse across CLI, files, or GUIs.", "Similar size.", "Legal anywhere."],
         "int add(int a, int b) { return a + b; }\nassert(add(2, 3) == 5);"),
        ("Which GCC command enables C17 plus comprehensive warnings?",
         ["gcc -O0 main.c", "gcc -std=c17 -Wall -Wextra -Wpedantic main.c -o app", "gcc -nostdlib main.c", "gcc -E main.c"], 1,
         ["Disables optimisation only.", "Correct! Catches suspicious conversions, unused variables, and non-standard extensions.", "Omits standard library.", "Stops after preprocessing."],
         "/* Terminal: gcc -std=c17 -Wall -Wextra -Wpedantic main.c -o app */"),
        ("What do `-fsanitize=address,undefined` flags detect during testing?",
         ["Comment typos", "Buffer overflows, use-after-free, memory leaks, and signed overflow at runtime", "Slow $O(n^2)$ loops", "Missing `#endif`"], 1,
         ["Comments are ignored.", "Correct! ASan and UBSan catch memory and UB bugs immediately with exact line numbers.", "Detects memory/UB bugs, not Big-O.", "Compiler catches preprocessor errors directly."],
         "/* Terminal: gcc -std=c17 -g -fsanitize=address,undefined main.c -o test */"),
        ("Best order to build a capstone C application?",
         ["Optimise assembly first, test last", "Core structs/logic -> strict input validation -> file persistence -> automated boundary tests", "Write 2,000 lines before compiling once", "Skip error checks"], 1,
         ["Premature optimisation hides bugs.", "Correct! Incremental working milestones keep bugs isolated and easy to fix.", "Cascading errors overwhelm debugging.", "Error handling must be designed in from the start."],
         "/* Milestone 1: Core CRUD -> 2: Validation -> 3: CSV Save/Load -> 4: Unit Tests */"),
        ("Why test boundary values (`0`, `1`, `n - 1`, `NULL`, empty file)?",
         ["Middle inputs rarely expose off-by-one loops or empty-buffer crashes", "Boundary tests run faster", "Compiler requirement", "Edges never happen"], 0,
         ["Correct! Most C bugs happen right at the boundaries of valid input.", "Similar runtime.", "Engineering best practice.", "Edge cases happen constantly in production."],
         "assert(calcAverage(NULL, 0) == 0.0); /* Empty boundary tested! */")
    ]
}

# ---------------------- SESSION STATE -------------------------

DEFAULTS = {
    "page": "Dashboard",
    "selected_lesson": 0,
    "completed_lessons": [],
    "quiz_attempts": {},
    "latest_quiz_result": {},
    "topic_question_attempts": {},
    "level_exam_level": None,
    "level_questions": None,
    "level_answers": {},
    "level_submitted": False,
    "level_score": None,
    "level_best_scores": {},
    "finale_questions": None,
    "finale_answers": {},
    "finale_submitted": False,
    "finale_score": None,
    "finale_history": [],
    "seen_finale_signatures": []
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, (list, dict)) else value

# -------------------------- HELPERS ---------------------------

def go(page):
    st.session_state.page = page

def lesson_quiz_key(index):
    return LESSONS[index]["id"]

def get_questions(index):
    return QUIZZES.get(lesson_quiz_key(index), [])

def mark_lesson_complete(index):
    lesson_id = LESSONS[index]["id"]
    if lesson_id not in st.session_state.completed_lessons:
        st.session_state.completed_lessons.append(lesson_id)

def get_all_levels():
    levels = []
    for l in LESSONS:
        if l["level"] not in levels:
            levels.append(l["level"])
    return levels

def start_level_exam(level_name):
    """Build a 25-question checkpoint paper focused on `level_name` (plus prerequisite foundation questions if needed)."""
    level_lessons = [l for l in LESSONS if l["level"] == level_name]
    level_idx = get_all_levels().index(level_name)
    earlier_lessons = [l for l in LESSONS if get_all_levels().index(l["level"]) < level_idx]

    primary_pool = []
    for l in level_lessons:
        for q in QUIZZES.get(l["id"], []):
            primary_pool.append((l["id"], l["title"], q))

    prereq_pool = []
    for l in earlier_lessons:
        for q in QUIZZES.get(l["id"], []):
            prereq_pool.append((l["id"], l["title"], q))

    rng = random.Random()
    rng.shuffle(primary_pool)
    rng.shuffle(prereq_pool)

    # Build exactly 25 questions. Use this level first, then prerequisite review.
    # Some early levels contain fewer than 25 unique bank questions, so fill the
    # remaining slots by drawing additional questions from the available pool.
    chosen = primary_pool[:25]
    if len(chosen) < 25:
        chosen.extend(prereq_pool[:25 - len(chosen)])

    available_pool = primary_pool + prereq_pool
    if len(chosen) < 25 and available_pool:
        chosen.extend(rng.choices(available_pool, k=25 - len(chosen)))

    rng.shuffle(chosen)

    st.session_state.level_exam_level = level_name
    st.session_state.level_questions = chosen[:25]
    st.session_state.level_answers = {}
    st.session_state.level_submitted = False
    st.session_state.level_score = None

def start_finale_exam():
    """Generate a fresh 50-question paper with no repeated chapter/type pair."""
    rng = random.Random()
    kinds = ["single", "multiple", "descriptive", "match", "coding"]
    all_pairs = [
        (lesson_index, kind)
        for lesson_index in range(len(LESSONS))
        for kind in kinds
    ]

    selected = None
    # Each paper has 50 unique chapter/type combinations. Across 28 chapters,
    # this gives a large pool for unlimited fresh retakes.
    for _ in range(50):
        candidate_pairs = rng.sample(all_pairs, min(50, len(all_pairs)))
        candidate = build_mixed_exam(candidate_pairs)
        signature = tuple(
            (item["chapter_id"], item["question"]["type"]) for item in candidate
        )
        if signature not in st.session_state.seen_finale_signatures:
            st.session_state.seen_finale_signatures.append(signature)
            selected = candidate
            break

    if selected is None:
        # Extremely unlikely fallback: still create a valid fresh randomized paper.
        candidate_pairs = rng.sample(all_pairs, min(50, len(all_pairs)))
        selected = build_mixed_exam(candidate_pairs)

    st.session_state.finale_questions = selected
    st.session_state.finale_answers = {}
    st.session_state.finale_submitted = False
    st.session_state.finale_score = None
    go("Grand Finale")

def progress_count():
    return len(st.session_state.completed_lessons)

def quiz_passed(index):
    result = st.session_state.quiz_attempts.get(lesson_quiz_key(index))
    return bool(result and result.get("passed"))


# -------------------- MIXED ASSESSMENT ENGINE -----------------

def build_mixed_question(lesson_index, question_type):
    """Create a topic-grounded question while retaining the original MCQ bank."""
    lesson = LESSONS[lesson_index]
    jargon = lesson.get("jargon", [])
    base_questions = get_questions(lesson_index)

    if question_type == "single":
        q = random.choice(base_questions)
        return {
            "type": "single", "title": "Single-choice question",
            "prompt": q[0], "options": q[1], "correct": q[2],
            "explanations": q[3], "code": q[4]
        }

    if question_type == "multiple":
        term, synonyms, meaning, daily_example = random.choice(jargon)
        options = [
            f"Synonyms: {synonyms}",
            f"Meaning: {meaning}",
            f"Daily-life connection: {daily_example}",
            f"{term} is an unrelated C header file."
        ]
        return {
            "type": "multiple", "title": "Multiple-select question",
            "prompt": f"Select ALL statements that correctly describe **{term}**.",
            "options": options, "correct": [0, 1, 2],
            "explanation": f"{term} means: {meaning} Synonyms: {synonyms}.",
            "code": lesson["simple_example"]["code"]
        }

    if question_type == "descriptive":
        term, synonyms, meaning, daily_example = random.choice(jargon)
        # Small, transparent rubric: exact topic terms plus key words from the
        # lesson's own definition. This is partial-credit keyword matching,
        # not a claim of human-level semantic understanding.
        stop = {
            "that", "this", "with", "from", "when", "where", "which", "what",
            "into", "them", "they", "their", "then", "than", "also", "only",
            "such", "like", "your", "used", "uses", "using", "does", "each",
            "kind", "place", "value", "values", "data", "holds", "tells",
            "code", "more", "less", "same", "every", "while", "after",
            "before", "over", "under", "have", "will", "and", "the", "for"
        }
        synonym_words = [
            w for w in re.findall(r"[A-Za-z_]{3,}", synonyms.lower())
            if w not in stop
        ]
        meaning_words = []
        for word in re.findall(r"[A-Za-z_]{4,}", meaning.lower()):
            if word not in stop and word not in meaning_words:
                meaning_words.append(word)
        # Four rubric dimensions allow partial credit for correct paraphrases:
        # naming the concept, giving a synonym, explaining its core meaning,
        # and describing its purpose/action.
        rubric = [
            [term.lower()],
            synonym_words[:8] or [term.lower()],
            meaning_words[:6] or [term.lower()],
            meaning_words[6:12] or meaning_words[:6] or [term.lower()]
        ]
        return {
            "type": "descriptive", "title": "Descriptive answer",
            "prompt": f"Explain **{term}** in your own words. Include its meaning and, if possible, a simple example.",
            "term": term, "meaning": meaning, "synonyms": synonyms,
            "daily_example": daily_example, "rubric": rubric,
            "explanation": f"Expected topic: {term}. {meaning} A useful everyday connection is: {daily_example}",
            "code": lesson["simple_example"]["code"]
        }

    if question_type == "match":
        selected = random.sample(jargon, min(3, len(jargon)))
        pairs = [{"term": item[0], "definition": item[2]} for item in selected]
        definitions = [p["definition"] for p in pairs]
        shuffled = definitions[:]
        random.shuffle(shuffled)
        return {
            "type": "match", "title": "Match the following",
            "prompt": "Match each technical term with its correct meaning.",
            "pairs": pairs, "choices": shuffled,
            "explanation": "Each term must be paired with the definition given in this chapter's Technical Words Decoded section.",
            "code": lesson["simple_example"]["code"]
        }

    # Coding task: use the chapter's existing beginner practice prompt and
    # assess code structure plus chapter-relevant tokens from its worked example.
    if question_type == "coding":
        ex = lesson["simple_example"]
        code_tokens = re.findall(r"[A-Za-z_][A-Za-z_0-9]*|==|!=|<=|>=|\+\+|--|\*|&|\[\]", ex["code"])
        ignore = {
            "include", "stdio", "h", "int", "void", "main", "printf",
            "return", "const", "double", "char", "float", "long", "size_t"
        }
        relevant = []
        for token in code_tokens:
            if token not in ignore and token not in relevant and len(token) > 1:
                relevant.append(token)
        return {
            "type": "coding", "title": "Write a C program",
            "prompt": f"Write a C program for this chapter task: **{lesson['practice']['Easy']}**",
            "hint": f"Your chapter's worked example is: {ex['title']}. Use the concepts taught in this chapter.",
            "rubric": relevant[:5],
            "explanation": f"Your code should solve the task using the chapter concepts. Reference example: {ex['title']}.",
            "code": ex["code"]
        }

    raise ValueError(f"Unknown question type: {question_type}")


def build_topic_paper(lesson_index):
    return [
        build_mixed_question(lesson_index, kind)
        for kind in ("single", "multiple", "descriptive", "match", "coding")
    ]


def build_mixed_exam(question_pairs):
    """Build a mixed-format paper from (chapter_index, question_type) pairs."""
    questions = []
    for lesson_index, kind in question_pairs:
        questions.append({
            "chapter_index": lesson_index,
            "chapter_id": LESSONS[lesson_index]["id"],
            "chapter_title": LESSONS[lesson_index]["title"],
            "question": build_mixed_question(lesson_index, kind)
        })
    return questions


def evaluate_mixed_question(question, answer):
    """Return a score from 0.0 to 1.0 with a topic-specific explanation."""
    kind = question["type"]

    if kind == "single":
        # Streamlit radio returns the selected OPTION TEXT, while the original
        # QUIZZES bank stores the correct answer as an integer option index.
        # Normalize both formats before comparing or reading explanations.
        options = question.get("options", [])
        correct = question.get("correct")
        if isinstance(answer, int):
            chosen_index = answer
        elif answer in options:
            chosen_index = options.index(answer)
        else:
            chosen_index = None

        ok = chosen_index == correct
        explanations = question.get("explanations", [])
        if chosen_index is None:
            feedback = "No answer selected."
        elif isinstance(explanations, (list, tuple)):
            feedback_index = correct if ok else chosen_index
            feedback = (
                explanations[feedback_index]
                if isinstance(feedback_index, int) and 0 <= feedback_index < len(explanations)
                else "Review the explanation for the correct option."
            )
        elif isinstance(explanations, dict):
            feedback_index = correct if ok else chosen_index
            feedback = explanations.get(feedback_index, explanations.get(str(feedback_index), "Review the explanation for the correct option."))
        else:
            feedback = str(explanations) if explanations else "Review the explanation for the correct option."

        correct_text = options[correct] if isinstance(correct, int) and 0 <= correct < len(options) else "Correct option unavailable"
        return float(ok), feedback, correct_text

    if kind == "multiple":
        chosen = set(answer or [])
        correct = set(question["correct"])
        if not chosen:
            return 0.0, "No options selected. Select every correct statement.", [question["options"][i] for i in sorted(correct)]
        # Correct selections earn credit; incorrect selections lose credit.
        raw = len(chosen & correct) - len(chosen - correct)
        score = max(0.0, raw / len(correct))
        return score, question["explanation"], [question["options"][i] for i in sorted(correct)]

    if kind == "descriptive":
        text_answer = (answer or "").strip().lower()
        if not text_answer:
            return 0.0, "No descriptive answer was entered.", question["meaning"]
        answer_words = set(re.findall(r"[a-z_]{3,}", text_answer))
        answer_stems = {word.rstrip("s") for word in answer_words}
        matched = []
        for group_index, keyword_group in enumerate(question["rubric"], start=1):
            if any(
                keyword in answer_words
                or keyword.rstrip("s") in answer_stems
                or keyword in text_answer
                for keyword in keyword_group
            ):
                matched.append(group_index)
        score = len(matched) / max(1, len(question["rubric"]))
        if score == 0:
            feedback = "No topic-specific rubric points were matched. The response does not demonstrate this chapter concept, so it receives 0 marks."
        else:
            feedback = (
                f"Topic match: {len(matched)}/{len(question['rubric'])} rubric points. "
                f"To earn more marks, explain the missing parts of the definition in your own words."
            )
        return score, feedback + " " + question["explanation"], question["meaning"]

    if kind == "match":
        chosen = answer or {}
        correct_count = 0
        correct_pairs = {}
        for pair in question["pairs"]:
            term = pair["term"]
            correct_pairs[term] = pair["definition"]
            if chosen.get(term) == pair["definition"]:
                correct_count += 1
        score = correct_count / max(1, len(question["pairs"]))
        return score, f"You matched {correct_count} of {len(question['pairs'])} pairs correctly.", correct_pairs

    if kind == "coding":
        code = (answer or "").lower()
        if not code.strip():
            return 0.0, "No code was submitted.", question["code"]
        base_tokens = ["#include", "main", "printf"]
        structural = sum(1 for token in base_tokens if token in code)
        rubric = question["rubric"]
        relevant = sum(1 for token in rubric if token.lower() in code)
        total = len(base_tokens) + len(rubric)
        score = min(1.0, (structural + relevant) / max(1, total))
        if structural == 0 and relevant == 0:
            score = 0.0
            feedback = "The submission does not look like a C program or contain chapter-related code. 0 marks."
        else:
            feedback = (
                f"Automated code-structure check: {structural}/3 basic C structure checks and "
                f"{relevant}/{len(rubric)} chapter-token checks matched. "
                "This is a basic rubric check, not a real C compiler or full logic test."
            )
        return score, feedback, question["code"]

    return 0.0, "Unsupported question type.", ""


def render_mixed_question(question, widget_prefix):
    """Render one question; returns the answer in a consistent format."""
    kind = question["type"]
    st.markdown(f"**{question['title']}**")
    st.markdown(question["prompt"])

    if kind == "single":
        return st.radio(
            "Choose one answer", question["options"], index=None,
            key=f"{widget_prefix}_single", label_visibility="collapsed"
        )

    if kind == "multiple":
        selected = []
        for option_index, option in enumerate(question["options"]):
            if st.checkbox(option, key=f"{widget_prefix}_multi_{option_index}"):
                selected.append(option_index)
        return selected

    if kind == "descriptive":
        return st.text_area(
            "Write your explanation in your own words",
            key=f"{widget_prefix}_descriptive", height=120
        )

    if kind == "match":
        result = {}
        for pair_index, pair in enumerate(question["pairs"]):
            result[pair["term"]] = st.selectbox(
                pair["term"], ["-- Select a meaning --"] + question["choices"],
                key=f"{widget_prefix}_match_{pair_index}"
            )
            if result[pair["term"]] == "-- Select a meaning --":
                result[pair["term"]] = None
        return result

    if kind == "coding":
        st.caption(question["hint"])
        return st.text_area(
            "Write your C code here",
            key=f"{widget_prefix}_coding", height=180,
            placeholder="#include <stdio.h>\nint main(void) {\n    // Write your solution\n    return 0;\n}"
        )

    return None


def render_mixed_review(question, answer, result, number):
    score, feedback, correct_answer = result
    st.markdown(f"**Q{number} — {question['title']}**")
    st.markdown(question["prompt"])
    st.write(f"**Marks:** {score:.2f} / 1")
    st.info(feedback)
    st.caption(f"Reference answer: {correct_answer}")
    if question.get("code"):
        with st.expander("View chapter code example"):
            st.code(question["code"], language="c")


# ----------------------------- SIDEBAR ------------------------

with st.sidebar:
    st.title("🎓 LabLens AI")
    st.caption("C17 Mastery Mentor · v5.0")
    st.divider()
    nav_items = [
        "Dashboard",
        "Learn C",
        "Topic Assessments",
        "Level Checkpoints (25 Qs)",
        "Grand Finale",
        "Performance",
        "C Reference"
    ]
    for item in nav_items:
        if st.button(
            item,
            use_container_width=True,
            type="primary" if st.session_state.page == item else "secondary",
            key=f"nav_{item}"
        ):
            go(item)
            st.rerun()

    st.divider()
    st.markdown("**Course Progress**")
    st.progress(progress_count() / len(LESSONS))
    st.caption(f"Chapters studied: {progress_count()} / {len(LESSONS)}")
    passed_quizzes = sum(1 for i in range(len(LESSONS)) if quiz_passed(i))
    st.caption(f"Topic quizzes passed: {passed_quizzes} / {len(LESSONS)}")
    st.caption(f"Level exams passed: {sum(1 for v in st.session_state.level_best_scores.values() if v >= 18)} / 6")
    st.caption(f"Grand Finale runs: {len(st.session_state.finale_history)}")
# ---------------------------- DASHBOARD -----------------------

if st.session_state.page == "Dashboard":
    studied_now = progress_count()
    quizzes_now = sum(1 for i in range(len(LESSONS)) if quiz_passed(i))
    levels_now = sum(1 for v in st.session_state.level_best_scores.values() if v >= 18)
    best_finale = max(st.session_state.finale_history) if st.session_state.finale_history else None
    pct = int((studied_now / len(LESSONS)) * 100)
    rank_title = (
        "Systems Architect" if studied_now >= 24 else
        "Pointer Specialist" if studied_now >= 13 else
        "Control Flow Builder" if studied_now >= 4 else
        "C17 Lab Cadet"
    )

    st.markdown(f"""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">ISO C17 FUTURISTIC LEARNING LAB · RANK: {rank_title}</div>
        <h1 class="academy-title">LabLens AI — C17 Coding Academy</h1>
        <p class="academy-sub">Master C from RAM addresses to data structures. Every technical term decoded with plain-English synonyms, daily-life analogies, memory maps, and 3-tier mixed-format diagnostic exams.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-label">📘 Chapters Studied</div>
            <div class="stat-val">{studied_now} / {len(LESSONS)}</div>
            <div class="stat-sub">{pct}% Curriculum Complete</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🧠 Mixed Topic Quizzes</div>
            <div class="stat-val">{quizzes_now} / {len(LESSONS)}</div>
            <div class="stat-sub">5 Formats / Chapter</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🏅 Level Checkpoints</div>
            <div class="stat-val">{levels_now} / 6</div>
            <div class="stat-sub">25 Qs per Level Exam</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🏆 Grand Finale Best</div>
            <div class="stat-val">{f"{best_finale:.1f} / 50" if best_finale is not None else "Ready"}</div>
            <div class="stat-sub">50 Mixed-Format Qs</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="showcase-grid">
        <div class="panel-3d panel-left">
            <div class="panel-icon">📘</div>
            <div class="panel-title">Structured Courses</div>
            <div class="panel-desc">28 segregated C17 chapters built with zero skipped prerequisites.</div>
            <div class="panel-row"><span>01 · Foundations & I/O</span><span class="tag-cyan">Ch 01–03</span></div>
            <div class="panel-row"><span>02 · Control & Recursion</span><span class="tag-cyan">Ch 04–07</span></div>
            <div class="panel-row"><span>03 · Arrays, Strings & Sort</span><span class="tag-cyan">Ch 08–12</span></div>
            <div class="panel-row"><span>04 · Pointers & Heap RAM</span><span class="tag-violet">Ch 13–16</span></div>
        </div>
        <div class="panel-3d panel-mid">
            <div class="panel-icon">⚡</div>
            <div class="panel-title">Practice & Diagnostics</div>
            <div class="panel-desc">Interactive dry runs, bug labs, and 3-tier mixed testing.</div>
            <div class="panel-row"><span>Worked C17 Dry Runs</span><span class="tag-amber">56 Traces</span></div>
            <div class="panel-row"><span>Hands-On Debugging Labs</span><span class="tag-amber">28 Bugs</span></div>
            <div class="panel-row"><span>Level Checkpoint Exams</span><span class="tag-cyan">6 × 25 Qs</span></div>
            <div class="panel-row"><span>Grand Finale Papers</span><span class="tag-violet">50 Mixed Qs</span></div>
        </div>
        <div class="panel-3d panel-right">
            <div class="panel-icon">🔍</div>
            <div class="panel-title">Quick References</div>
            <div class="panel-desc">Instant plain-English jargon decoder and C17 syntax blueprints.</div>
            <div class="panel-row"><span># Synonyms & Analogies</span><span class="tag-cyan">100+ Terms</span></div>
            <div class="panel-row"><span>Visual Memory Maps</span><span class="tag-cyan">28 Diagrams</span></div>
            <div class="panel-row"><span>GCC Sanitizer Flags</span><span class="tag-violet">C17 Strict</span></div>
            <div class="panel-row"><span>C17 Cheatsheet Snippets</span><span class="tag-cyan">Ready</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(studied_now / len(LESSONS))

    st.markdown("### 6-Level Curriculum & Checkpoint Roadmap")
    for lvl in get_all_levels():
        lvl_best = st.session_state.level_best_scores.get(lvl)
        lvl_badge = f" · 🏆 Level Exam: {lvl_best}/25" if lvl_best is not None else " · 🎯 25-Q Level Exam Ready"
        with st.expander(f"📂 {lvl}{lvl_badge}", expanded=(lvl == "Level 4 · Pointers Mastery")):
            for i, lesson in enumerate(LESSONS):
                if lesson["level"] != lvl:
                    continue
                studied = "✅ Studied" if lesson["id"] in st.session_state.completed_lessons else "📘 Pending"
                q_stat = "🏆 Quiz Passed" if quiz_passed(i) else "📝 Quiz Pending"
                col_a, col_b = st.columns([4, 1])
                with col_a:
                    st.markdown(f"**Ch {lesson['id']} — {lesson['title']}**  \n{lesson['summary']}  \n*{studied} · {q_stat}*")
                with col_b:
                    if st.button("Study", key=f"dash_open_{i}", use_container_width=True):
                        st.session_state.selected_lesson = i
                        go("Learn C")
                        st.rerun()
                st.divider()
            if st.button(f"Take 25-Question Checkpoint for {lvl}", key=f"dash_lvl_{lvl}", type="primary"):
                start_level_exam(lvl)
                go("Level Checkpoints (25 Qs)")
                st.rerun()

# ------------------------------ LEARN -------------------------

elif st.session_state.page == "Learn C":
    lesson_titles = [f"Ch {x['id']} · {x['title']} ({x['level']})" for x in LESSONS]
    current_idx = min(st.session_state.selected_lesson, len(LESSONS) - 1)
    lesson_preview = LESSONS[current_idx]
    is_studied = lesson_preview["id"] in st.session_state.completed_lessons

    st.markdown(f"""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">{lesson_preview['level']} · CHAPTER {lesson_preview['id']} OF {len(LESSONS)} · {'✅ STUDIED' if is_studied else '📘 IN PROGRESS'}</div>
        <h1 class="academy-title">Chapter {lesson_preview['id']}: {lesson_preview['title']}</h1>
        <p class="academy-sub">{lesson_preview['summary']}</p>
    </div>
    """, unsafe_allow_html=True)

    selected_label = st.selectbox(
        "Choose a chapter",
        lesson_titles,
        index=current_idx,
        key=f"lesson_selector_{st.session_state.selected_lesson}"
    )
    idx = lesson_titles.index(selected_label)
    if idx != st.session_state.selected_lesson:
        st.session_state.selected_lesson = idx
        st.rerun()
    lesson = LESSONS[idx]

    st.markdown(f"""
    <div class="showcase-grid">
        <div class="panel-3d panel-left">
            <div class="panel-icon">🔤</div>
            <div class="panel-title">Jargon Decoded</div>
            <div class="panel-desc">{len(lesson['jargon'])} key technical terms translated with plain synonyms.</div>
            <div class="panel-row"><span>Analogies & Synonyms</span><span class="tag-cyan">Included</span></div>
        </div>
        <div class="panel-3d panel-mid">
            <div class="panel-icon">💻</div>
            <div class="panel-title">Worked C17 Labs</div>
            <div class="panel-desc">Simple + Challenging programs with step-by-step dry runs.</div>
            <div class="panel-row"><span>Memory Map + Bug Lab</span><span class="tag-violet">Interactive</span></div>
        </div>
        <div class="panel-3d panel-right">
            <div class="panel-icon">🎯</div>
            <div class="panel-title">Practice & Mastery</div>
            <div class="panel-desc">Easy, Medium & Hard coding tasks + 5-format quiz.</div>
            <div class="panel-row"><span>Chapter Status</span><span class="tag-amber">{'Completed' if is_studied else 'Active'}</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f"""<div class="analogy-box"><strong>🌍 Daily-Life Analogy & Mental Model:</strong><br>{lesson['analogy']}</div>""",
        unsafe_allow_html=True
    )

    st.markdown("### 🔤 Technical Words Decoded (Synonyms, Meaning & Daily-Life Parallel)")
    for term, synonyms, meaning, daily_ex in lesson["jargon"]:
        with st.expander(f"📘 **{term}** — *Synonyms: {synonyms}*", expanded=True):
            st.markdown(f"- **Plain Meaning:** {meaning}\n- **Daily-Life Example:** {daily_ex}")

    st.markdown("### 🗺️ Visual Memory & Execution Map")
    st.code(lesson["visual"], language="text")

    st.markdown("### 📖 Core Concepts (Why, How & When)")
    for heading, explanation in lesson["concepts"]:
        with st.expander(heading, expanded=True):
            st.markdown(explanation)

    st.markdown("### 💻 Worked Code Examples & Step-by-Step Dry Runs")
    tab_simple, tab_hard = st.tabs([
        f"1️⃣ {lesson['simple_example']['title']}",
        f"2️⃣ {lesson['challenging_example']['title']}"
    ])

    with tab_simple:
        ex = lesson["simple_example"]
        st.info(f"**Why this example matters:** {ex['why']}")
        st.code(ex["code"], language="c")
        st.markdown("**Expected Output:**")
        st.code(ex["output"], language="text")
        with st.expander("🔍 Step-by-Step Dry Run (Line-by-Line Memory Trace)", expanded=True):
            for step_num, step_text in enumerate(ex["dry_run"], start=1):
                st.markdown(f"**Step {step_num}:** {step_text}")

    with tab_hard:
        ex = lesson["challenging_example"]
        st.info(f"**Why this example matters:** {ex['why']}")
        st.code(ex["code"], language="c")
        st.markdown("**Expected Output:**")
        st.code(ex["output"], language="text")
        with st.expander("🔍 Step-by-Step Dry Run (Line-by-Line Memory Trace)", expanded=True):
            for step_num, step_text in enumerate(ex["dry_run"], start=1):
                st.markdown(f"**Step {step_num}:** {step_text}")

    st.markdown("### 🛠️ Debugging Lab (Find & Fix the Bug)")
    dbg = lesson["debug_lab"]
    st.warning(f"**Challenge:** {dbg['prompt']}")
    st.code(dbg["buggy_code"], language="c")
    with st.expander("🔓 Reveal Root-Cause Explanation & Fixed C17 Code"):
        st.markdown(f"**Why it fails:**\n{dbg['diagnosis']}")
        st.code(dbg["fixed_code"], language="c")

    col_m, col_p = st.columns(2)
    with col_m:
        st.markdown("### ⚠️ Common Pitfalls")
        for m in lesson["mistakes"]:
            st.markdown(f"- {m}")

    with col_p:
        st.markdown("### 🎯 Progressive Practice Exercises")
        for tier in ["Easy", "Medium", "Hard"]:
            st.markdown(f"**[{tier}]** {lesson['practice'][tier]}")

    st.divider()
    c_prev, c_done, c_next = st.columns([1, 2, 1])
    with c_prev:
        if idx > 0 and st.button("← Previous Chapter", use_container_width=True):
            st.session_state.selected_lesson = idx - 1
            st.rerun()
    with c_done:
        already_done = lesson["id"] in st.session_state.completed_lessons
        btn_label = "✅ Studied — Open Chapter Quiz" if already_done else "Mark Chapter Studied & Unlock Quiz"
        if st.button(btn_label, type="primary", use_container_width=True):
            mark_lesson_complete(idx)
            if already_done:
                go("Topic Assessments")
            st.rerun()
    with c_next:
        if idx < len(LESSONS) - 1 and st.button("Next Chapter →", use_container_width=True):
            st.session_state.selected_lesson = idx + 1
            st.rerun()

# ------------------------ TOPIC ASSESSMENTS -------------------

elif st.session_state.page == "Topic Assessments":
    passed_q_total = sum(1 for i in range(len(LESSONS)) if quiz_passed(i))
    st.markdown(f"""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">TIER 1 MIXED DIAGNOSTIC LAB · {passed_q_total} / {len(LESSONS)} CHAPTERS PASSED</div>
        <h1 class="academy-title">Mixed Chapter Topic Assessments</h1>
        <p class="academy-sub">5 distinct question formats per chapter: Single-Choice, Multiple-Select, Descriptive, Match-the-Following & C Coding with partial-credit rubric grading.</p>
    </div>
    """, unsafe_allow_html=True)

    lesson_labels = [f"Ch {x['id']} · {x['title']}" for x in LESSONS]
    chosen = st.selectbox(
        "Select a chapter", lesson_labels,
        index=min(st.session_state.selected_lesson, len(LESSONS) - 1),
        key="assessment_topic"
    )
    idx = lesson_labels.index(chosen)
    st.session_state.selected_lesson = idx
    lesson = LESSONS[idx]
    prior = st.session_state.quiz_attempts.get(lesson["id"])

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-label">📘 Target Chapter</div>
            <div class="stat-val">Ch {lesson['id']}</div>
            <div class="stat-sub">{lesson['level']}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🎯 Pass Threshold</div>
            <div class="stat-val">4.0 / 5</div>
            <div class="stat-sub">Partial Credit Enabled</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🏅 Best Score</div>
            <div class="stat-val">{f"{prior['score']} / 5" if prior else "—"}</div>
            <div class="stat-sub">{'Passed' if (prior and prior['passed']) else 'Ready to Attempt'}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🧩 Format Mix</div>
            <div class="stat-val">5 Types</div>
            <div class="stat-sub">MCQ · Multi · Desc · Match · Code</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if lesson["id"] not in st.session_state.completed_lessons:
        st.warning(f"Study **Chapter {lesson['id']}: {lesson['title']}** and mark it studied first.")
        if st.button("Go to Chapter in Learn C", type="primary"):
            st.session_state.selected_lesson = idx
            go("Learn C")
            st.rerun()
    else:
        latest = st.session_state.latest_quiz_result.get(lesson["id"])
        attempt = st.session_state.topic_question_attempts.get(lesson["id"], 0)

        if latest is None:
            paper = build_topic_paper(idx)
            with st.form(f"topic_mixed_form_{lesson['id']}_{attempt}"):
                answers = []
                for q_index, question in enumerate(paper):
                    st.divider()
                    answers.append(render_mixed_question(
                        question, f"topic_{lesson['id']}_{attempt}_{q_index}"
                    ))
                submitted = st.form_submit_button(
                    "Submit Mixed Chapter Assessment", type="primary",
                    use_container_width=True
                )

            if submitted:
                results = [
                    evaluate_mixed_question(question, answer)
                    for question, answer in zip(paper, answers)
                ]
                score = round(sum(item[0] for item in results), 2)
                review = []
                for question, answer, result in zip(paper, answers, results):
                    review.append({
                        "question": question, "answer": answer,
                        "score": result[0], "feedback": result[1],
                        "correct_answer": result[2]
                    })

                passed = score >= 4.0
                st.session_state.latest_quiz_result[lesson["id"]] = {
                    "score": score, "passed": passed, "review": review
                }
                old = st.session_state.quiz_attempts.get(lesson["id"])
                if old is None or score >= old["score"]:
                    st.session_state.quiz_attempts[lesson["id"]] = {
                        "score": score, "passed": passed,
                        "attempted_at": datetime.now().strftime("%d %b %Y, %I:%M %p")
                    }
                st.rerun()
        else:
            st.divider()
            if latest["passed"]:
                st.success(f"Passed! You scored **{latest['score']}/5** on Chapter {lesson['id']}.")
            else:
                st.warning(
                    f"You scored **{latest['score']}/5** (4/5 needed). "
                    "Review the feedback and try again."
                )

            for number, item in enumerate(latest["review"], start=1):
                question = item["question"]
                with st.expander(
                    f"{'✅' if item['score'] >= 0.75 else '📝'} Q{number}: {question['title']}",
                    expanded=(item["score"] < 1)
                ):
                    render_mixed_review(
                        question, item["answer"],
                        (item["score"], item["feedback"], item["correct_answer"]),
                        number
                    )

            if st.button("Retake This Chapter Assessment", type="primary", use_container_width=True):
                st.session_state.latest_quiz_result.pop(lesson["id"], None)
                st.session_state.topic_question_attempts[lesson["id"]] = attempt + 1
                st.rerun()

# -------------------- LEVEL CHECKPOINTS (25 Qs) ---------------

elif st.session_state.page == "Level Checkpoints (25 Qs)":
    levels = get_all_levels()
    passed_lvls = sum(1 for v in st.session_state.level_best_scores.values() if v >= 18)

    st.markdown(f"""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">TIER 2 MILESTONE EXAMS · {passed_lvls} / 6 LEVELS CLEARED</div>
        <h1 class="academy-title">Level Checkpoint Exams (25 Questions)</h1>
        <p class="academy-sub">Comprehensive 25-question checkpoint exams for each of the 6 C17 mastery levels, blending current-level concepts with cumulative prerequisites.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="showcase-grid">
        <div class="panel-3d panel-left">
            <div class="panel-icon">🧱</div>
            <div class="panel-title">Levels 1 & 2</div>
            <div class="panel-desc">Foundations, Operators, Branching, Loops & Recursion.</div>
            <div class="panel-row"><span>Level 1 Best</span><span class="tag-cyan">{st.session_state.level_best_scores.get(levels[0], '—')} / 25</span></div>
            <div class="panel-row"><span>Level 2 Best</span><span class="tag-cyan">{st.session_state.level_best_scores.get(levels[1], '—')} / 25</span></div>
        </div>
        <div class="panel-3d panel-mid">
            <div class="panel-icon">🧠</div>
            <div class="panel-title">Levels 3 & 4</div>
            <div class="panel-desc">Arrays, Strings, Sorting & Complete Pointers Mastery.</div>
            <div class="panel-row"><span>Level 3 Best</span><span class="tag-violet">{st.session_state.level_best_scores.get(levels[2], '—')} / 25</span></div>
            <div class="panel-row"><span>Level 4 Best</span><span class="tag-violet">{st.session_state.level_best_scores.get(levels[3], '—')} / 25</span></div>
        </div>
        <div class="panel-3d panel-right">
            <div class="panel-icon">⚙️</div>
            <div class="panel-title">Levels 5 & 6</div>
            <div class="panel-desc">Structs, Unions, Files, Bitwise, Linked Lists & Architecture.</div>
            <div class="panel-row"><span>Level 5 Best</span><span class="tag-amber">{st.session_state.level_best_scores.get(levels[4], '—')} / 25</span></div>
            <div class="panel-row"><span>Level 6 Best</span><span class="tag-amber">{st.session_state.level_best_scores.get(levels[5], '—')} / 25</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    default_lvl_idx = levels.index(st.session_state.level_exam_level) if st.session_state.level_exam_level in levels else 0
    selected_level = st.selectbox("Choose a Level Checkpoint", levels, index=default_lvl_idx)

    if st.button(f"Generate 25-Question Exam for {selected_level}", type="primary"):
        start_level_exam(selected_level)
        st.rerun()

    if st.session_state.level_questions is not None and st.session_state.level_exam_level == selected_level:
        st.divider()
        if st.session_state.level_submitted:
            score = st.session_state.level_score or 0
            st.metric(f"{selected_level} Score", f"{score} / 25", delta="PASSED" if score >= 18 else "NEEDS REVIEW")
            if score >= 18:
                st.success(f"Excellent! You passed the **{selected_level}** 25-question checkpoint!")
            else:
                st.warning("Below 18/25. Study the explanations and C code examples for every missed question below, then retest.")

            for i, (ch_id, ch_title, (question, options, correct, opt_explanations, code_proof)) in enumerate(st.session_state.level_questions):
                sel_idx = st.session_state.level_answers.get(i)
                is_correct = (sel_idx == correct)
                with st.expander(f"{'✅' if is_correct else '❌'} Q{i + 1} [Ch {ch_id} · {ch_title}]: {question}", expanded=(not is_correct)):
                    if sel_idx is not None:
                        st.markdown(f"**Your answer:** `{options[sel_idx]}`")
                        if not is_correct:
                            st.error(f"**Why your choice is wrong:** {opt_explanations[sel_idx]}")
                    st.info(f"**Correct answer:** `{options[correct]}` — {opt_explanations[correct]}")
                    st.markdown("**C Code Example:**")
                    st.code(code_proof, language="c")

            if st.button("Retake This Level Checkpoint (New Shuffle)", type="primary", use_container_width=True):
                start_level_exam(selected_level)
                st.rerun()
        else:
            with st.form("level_checkpoint_form"):
                for i, (ch_id, ch_title, (question, options, correct, opt_explanations, code_proof)) in enumerate(st.session_state.level_questions):
                    st.markdown(f"**Q{i + 1}.** *(Ch {ch_id} · {ch_title})* {question}")
                    chosen = st.radio(
                        f"Level Q{i + 1}",
                        options,
                        index=None,
                        key=f"lvl_q_{selected_level}_{i}",
                        label_visibility="collapsed"
                    )
                    if chosen is not None:
                        st.session_state.level_answers[i] = options.index(chosen)
                submit_lvl = st.form_submit_button("Submit 25-Question Level Exam", type="primary", use_container_width=True)

            if submit_lvl:
                missing = [i + 1 for i in range(len(st.session_state.level_questions)) if i not in st.session_state.level_answers]
                if missing:
                    st.error(f"Please answer all 25 questions before submitting. Unanswered: {missing}")
                else:
                    score = sum(
                        1 for i, (_, _, (_, _, correct, _, _)) in enumerate(st.session_state.level_questions)
                        if st.session_state.level_answers[i] == correct
                    )
                    st.session_state.level_score = score
                    st.session_state.level_submitted = True
                    prev_best = st.session_state.level_best_scores.get(selected_level)
                    if prev_best is None or score > prev_best:
                        st.session_state.level_best_scores[selected_level] = score
                    st.rerun()

# ------------------------ GRAND FINALE ------------------------

elif st.session_state.page == "Grand Finale":
    runs = len(st.session_state.finale_history)
    best_f = max(st.session_state.finale_history) if st.session_state.finale_history else None

    st.markdown(f"""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">TIER 3 INFINITE DIAGNOSTIC ARENA · ATTEMPTS: {runs} · BEST: {f"{best_f:.1f}/50" if best_f is not None else "READY"}</div>
        <h1 class="academy-title">Grand Finale — 50-Question Mixed-Format Exam</h1>
        <p class="academy-sub">Unlimited, non-repeating 50-question diagnostic papers rotating across Single-Choice, Multiple-Select, Descriptive, Match-the-Following & C Coding across all 28 chapters.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.finale_questions is None:
        st.markdown("""
        <div class="showcase-grid">
            <div class="panel-3d panel-left">
                <div class="panel-icon">🔀</div>
                <div class="panel-title">50 Unique Pairs</div>
                <div class="panel-desc">Every retest draws a brand-new 50-question chapter/format mix.</div>
                <div class="panel-row"><span>Deduplication Engine</span><span class="tag-cyan">Active</span></div>
            </div>
            <div class="panel-3d panel-mid">
                <div class="panel-icon">🧩</div>
                <div class="panel-title">5 Assessment Modes</div>
                <div class="panel-desc">MCQ, Multi-Select, Descriptive, Matching & Live C Coding.</div>
                <div class="panel-row"><span>Partial-Credit Rubric</span><span class="tag-violet">Enabled</span></div>
            </div>
            <div class="panel-3d panel-right">
                <div class="panel-icon">💻</div>
                <div class="panel-title">Live C17 Code Proofs</div>
                <div class="panel-desc">Every single question includes a reference C snippet on review.</div>
                <div class="panel-row"><span>Mastery Benchmark</span><span class="tag-amber">36 / 50 (72%)</span></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start Grand Finale Test #1 (50 Mixed Questions)", type="primary", use_container_width=True):
            start_finale_exam()
            st.rerun()

    elif st.session_state.finale_submitted:
        score = st.session_state.finale_score or 0
        st.metric("Grand Finale Score", f"{score:.2f} / 50", delta="MASTERED" if score >= 36 else "KEEP PRACTISING")
        if score >= 36:
            st.success("Excellent! You passed this Grand Finale diagnostic round.")
        else:
            st.warning("Below 36/50. Review the topic feedback and code examples, then generate a fresh paper.")

        for i, item in enumerate(st.session_state.finale_questions):
            question = item["question"]
            answer = st.session_state.finale_answers.get(i)
            result = evaluate_mixed_question(question, answer)
            with st.expander(
                f"{'✅' if result[0] >= 0.75 else '📝'} Q{i + 1} · Ch {item['chapter_id']} — {question['title']}",
                expanded=(result[0] < 1)
            ):
                st.caption(f"Chapter: {item['chapter_title']}")
                render_mixed_review(question, answer, result, i + 1)

        if st.button("Generate Brand-New Grand Finale Test", type="primary", use_container_width=True):
            start_finale_exam()
            st.rerun()

    else:
        attempt_num = len(st.session_state.finale_history) + 1
        st.info(f"Grand Finale Attempt #{attempt_num} — 50 mixed-format questions.")
        with st.form(f"grand_finale_mixed_form_{attempt_num}"):
            answers = {}
            for i, item in enumerate(st.session_state.finale_questions):
                st.divider()
                st.caption(f"Q{i + 1} · Chapter {item['chapter_id']}: {item['chapter_title']}")
                answers[i] = render_mixed_question(
                    item["question"], f"finale_{attempt_num}_{i}"
                )
            submit_fin = st.form_submit_button(
                "Submit Grand Finale Paper", type="primary", use_container_width=True
            )

        if submit_fin:
            results = [
                evaluate_mixed_question(item["question"], answers[i])
                for i, item in enumerate(st.session_state.finale_questions)
            ]
            score = round(sum(result[0] for result in results), 2)
            st.session_state.finale_answers = answers
            st.session_state.finale_score = score
            st.session_state.finale_submitted = True
            st.session_state.finale_history.append(score)
            st.rerun()

# --------------------------- PERFORMANCE ----------------------

elif st.session_state.page == "Performance":
    completed = set(st.session_state.completed_lessons)
    passed_count = sum(1 for i in range(len(LESSONS)) if quiz_passed(i))
    lvl_passed = sum(1 for v in st.session_state.level_best_scores.values() if v >= 18)
    best_fin = max(st.session_state.finale_history) if st.session_state.finale_history else None

    st.markdown("""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">TELEMETRY & DIAGNOSTIC ANALYTICS</div>
        <h1 class="academy-title">Mastery & Performance Telemetry</h1>
        <p class="academy-sub">Track chapter completion, mixed topic quiz scores, 6-level checkpoint results, and 50-question Grand Finale progression.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-label">📘 Chapters Studied</div>
            <div class="stat-val">{len(completed)} / {len(LESSONS)}</div>
            <div class="stat-sub">{int(len(completed)/len(LESSONS)*100)}% Complete</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🧠 Topic Quizzes</div>
            <div class="stat-val">{passed_count} / {len(LESSONS)}</div>
            <div class="stat-sub">4.0/5 Required per Quiz</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🏅 Level Exams</div>
            <div class="stat-val">{lvl_passed} / 6</div>
            <div class="stat-sub">18/25 Required per Level</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🏆 Grand Finale Best</div>
            <div class="stat-val">{f"{best_fin:.1f} / 50" if best_fin is not None else "—"}</div>
            <div class="stat-sub">{len(st.session_state.finale_history)} Total Attempts</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Level Checkpoint Summary (25 Questions Each)")
    lvl_rows = []
    for lvl in get_all_levels():
        sc = st.session_state.level_best_scores.get(lvl)
        lvl_rows.append({
            "Level": lvl,
            "Best Score": f"{sc} / 25" if sc is not None else "Not attempted",
            "Status": "Passed" if (sc is not None and sc >= 18) else ("Needs Retake" if sc is not None else "Pending")
        })
    st.dataframe(lvl_rows, use_container_width=True, hide_index=True)

    st.markdown("### Chapter-by-Chapter Report")
    rows = []
    for i, lesson in enumerate(LESSONS):
        res = st.session_state.quiz_attempts.get(lesson["id"])
        rows.append({
            "Chapter": f"Ch {lesson['id']} · {lesson['title']}",
            "Level": lesson["level"],
            "Studied": "Yes" if lesson["id"] in completed else "No",
            "Topic Quiz": f"{res['score']}/5" if res else "—",
            "Status": "Passed" if (res and res["passed"]) else ("Needs Retake" if res else "Pending")
        })
    st.dataframe(rows, use_container_width=True, hide_index=True)

    if st.button("Reset All Course Progress", type="secondary"):
        for k, v in DEFAULTS.items():
            st.session_state[k] = v.copy() if isinstance(v, (list, dict)) else v
        st.rerun()

# ---------------------------- REFERENCE -----------------------

elif st.session_state.page == "C Reference":
    st.markdown("""
    <div class="academy-banner">
        <div class="geo-orb"></div>
        <div class="geo-prism"></div>
        <div class="academy-pill">ISO C17 SYNTAX & COMPILER VAULT</div>
        <h1 class="academy-title">C17 Plain-English Quick Reference</h1>
        <p class="academy-sub">Production-safe C17 templates, pointer patterns, dynamic memory idioms, and strict GCC sanitizer flags.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="showcase-grid">
        <div class="panel-3d panel-left">
            <div class="panel-icon">🛡️</div>
            <div class="panel-title">Safe I/O & Strings</div>
            <div class="panel-desc">Bounded line input and overflow-proof integer parsing.</div>
            <div class="panel-row"><span>fgets + strcspn</span><span class="tag-cyan">Buffer-Safe</span></div>
            <div class="panel-row"><span>strtol + errno</span><span class="tag-cyan">Strict CLI</span></div>
        </div>
        <div class="panel-3d panel-mid">
            <div class="panel-icon">🧬</div>
            <div class="panel-title">Pointers & Heap</div>
            <div class="panel-desc">Out-parameters and leak-free dynamic allocation idioms.</div>
            <div class="panel-row"><span>sizeof *ptr</span><span class="tag-violet">Type-Safe</span></div>
            <div class="panel-row"><span>tmp = realloc(...)</span><span class="tag-violet">Leak-Free</span></div>
        </div>
        <div class="panel-3d panel-right">
            <div class="panel-icon">⚙️</div>
            <div class="panel-title">GCC Strict Flags</div>
            <div class="panel-desc">Catch warnings and memory bugs at compile and test time.</div>
            <div class="panel-row"><span>-std=c17 -Wall -Wextra</span><span class="tag-amber">Warnings</span></div>
            <div class="panel-row"><span>-fsanitize=address,undefined</span><span class="tag-amber">Sanitizers</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    reference = {
        "1. Program Skeleton": """#include <stdio.h>

int main(void) {
    printf("Hello, C17!\\n");
    return 0;
}""",
        "2. Safe Line Input (fgets)": """char buf[64];
if (fgets(buf, sizeof buf, stdin) != NULL) {
    buf[strcspn(buf, "\\n")] = '\\0';
}""",
        "3. Pointers & Out-Parameters": """void minMax(const int *a, size_t n, int *outMin, int *outMax) {
    *outMin = *outMax = a[0];
    for (size_t i = 1; i < n; i++) {
        if (a[i] < *outMin) *outMin = a[i];
        if (a[i] > *outMax) *outMax = a[i];
    }
}""",
        "4. Dynamic Memory (malloc / realloc / free)": """int *arr = malloc(n * sizeof *arr);
if (arr == NULL) return 1;
int *tmp = realloc(arr, new_n * sizeof *arr);
if (tmp == NULL) { free(arr); return 1; }
arr = tmp;
free(arr);
arr = NULL;""",
        "5. Tagged Union": """typedef enum { KIND_INT, KIND_DBL } Kind;
typedef struct {
    Kind kind;
    union { int i; double d; } as;
} Value;""",
        "6. File I/O with Error Checks": """FILE *fp = fopen("data.txt", "r");
if (fp == NULL) { perror("fopen"); return 1; }
char line[256];
while (fgets(line, sizeof line, fp) != NULL) {
    fputs(line, stdout);
}
fclose(fp);""",
        "7. Strict CLI Integer Parsing (strtol)": """char *end = NULL;
errno = 0;
long v = strtol(argv[1], &end, 10);
if (errno == ERANGE || end == argv[1] || *end != '\\0') {
    fprintf(stderr, "Invalid integer\\n");
}"""
    }
    for title, snippet in reference.items():
        with st.expander(title, expanded=True):
            st.code(snippet, language="c")

    st.markdown("### Recommended GCC / Clang Build Commands")
    st.code(
        "# Strict C17 build:\n"
        "gcc -std=c17 -Wall -Wextra -Wpedantic -Werror main.c -o app\n\n"
        "# Debug build with AddressSanitizer + UndefinedBehaviorSanitizer:\n"
        "gcc -std=c17 -Wall -Wextra -g -fsanitize=address,undefined main.c -o app_debug",
        language="bash"
    )

# ----------------------------- FOOTER --------------------------

st.divider()
st.caption("LabLens AI v5.0 · 28 Chapters · Jargon-Decoded · Mixed Topic Assessments -> Level Checkpoints -> Mixed-Format Grand Finale.")

