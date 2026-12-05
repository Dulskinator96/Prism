# Prism: Building a Rule-Based AI System in Python

---

## Part 1: Initial Project Ideas

### 1. Project Idea 1: Sentinel

- **Description:** A computer diagnostic assistant that provides troubleshooting recommendations based on reported symptoms.
- **Rule-Based Approach:** IF a computer reports overheating, THEN recommend inspecting cooling and ventilation. IF a device cannot connect to the internet, THEN recommend checking its network configuration.

### 2. Project Idea 2: Vanguard

- **Description:** A video game decision-making system that controls the behavior of non-player characters.
- **Rule-Based Approach:** IF health is low, THEN retreat. IF an enemy is nearby and health is sufficient, THEN engage. Otherwise, continue patrolling.

### 3. Project Idea 3: Prism

- **Description:** A task classification system that identifies technical requests and recommends appropriate actions.
- **Rule-Based Approach:** Evaluate predefined keywords and phrases, determine which category has the most matches, and return a corresponding recommendation.

### **Chosen Idea:** Prism

**Justification:** I selected Prism because I am interested in how artificial intelligence interprets human intent and determines appropriate actions. This project allows me to explore how predefined rules and logical conditions can perform basic classification without machine learning. It also provides a foundation for understanding the differences between traditional rule-based systems and modern AI models.

---

## Part 2: Rules/Logic for the Chosen System

Prism evaluates user requests using six predefined categories.

| Category | Keywords | Recommended Action |
| --- | --- | --- |
| Software Development | python, programming, debugging, function, code | Review the code and identify implementation issues. |
| Database Systems | sql, database, query, table, mysql | Review the database structure and query logic. |
| Graphics and Design | graphics, rendering, texture, animation | Review visual requirements and rendering settings. |
| Networking | network, wifi, wi-fi, router, connectivity | Check network configuration and connectivity. |
| Computer Hardware | hardware, gpu, ram, processor, cpu | Inspect hardware specifications and performance. |
| Artificial Intelligence | ai, neural network, llm, machine learning | Identify the appropriate AI technique. |

### Decision Rules

1. IF software development keywords match, THEN increase the Software Development score.
2. IF database keywords match, THEN increase the Database Systems score.
3. IF graphics keywords match, THEN increase the Graphics and Design score.
4. IF networking keywords match, THEN increase the Networking score.
5. IF hardware keywords match, THEN increase the Computer Hardware score.
6. IF artificial intelligence keywords match, THEN increase the Artificial Intelligence score.
7. IF multiple categories share the highest positive score, THEN request clarification.
8. IF no keywords match, THEN request additional information.
9. IF the input is empty or contains only whitespace, THEN request valid input.
10. IF the user enters exit, THEN terminate the program.

### Supporting Logic

- Convert input to lowercase and remove surrounding whitespace.
- Normalize predefined plural variations into canonical keywords.
- Match complete words rather than arbitrary substrings.
- Evaluate longer phrases before overlapping individual words.
- Count each distinct canonical keyword only once.
- Return the recommendation associated with the highest-scoring category when there is a unique winner.

---

## Part 3: Coding and Test Results

Prism was implemented in Python 3.14.4 using functions, dictionaries, regular expressions, conditional statements, and an interactive input loop.

### Test Case 1: Software Development

**Input:** Help me debug Python code.

**Expected Category:** Software Development

**Actual Output:**

    Category: Software Development
    Recommendation: Review the code and identify implementation issues.

**Result:** PASS

### Test Case 2: Database Systems

**Input:** I work with databases.

**Expected Category:** Database Systems

**Actual Output:**

    Category: Database Systems
    Recommendation: Review the database structure and query logic.

**Result:** PASS after keyword normalization.

### Test Case 3: Artificial Intelligence

**Input:** Explain neural networks.

**Expected Category:** Artificial Intelligence

**Actual Output:**

    Category: Artificial Intelligence
    Recommendation: Identify the appropriate AI technique.

**Result:** PASS after keyword normalization and phrase precedence.

### Test Case 4: Conflicting Rules

**Input:** Python SQL

**Expected Category:** Ambiguous

**Actual Output:**

    Category: Ambiguous
    Recommendation: Please clarify: Software Development, Database Systems

**Result:** PASS

### Test Case 5: Unknown Request

**Input:** What should I do today?

**Expected Category:** Unknown

**Actual Output:**

    Category: Unknown
    Recommendation: Please provide additional information.

**Result:** PASS

### Development and Refinement

| Evaluation | Passed | Total |
| --- | ---: | ---: |
| Initial implementation | 12 | 12 |
| Extended evaluation | 7 | 10 |
| First correction candidate | 26 | 28 |
| Final correction candidate | 34 | 34 |

The extended evaluation identified failures involving plural keywords. The first correction introduced keyword normalization but exposed an overlapping rule involving neural network terminology. That candidate was rejected without replacing the original source.

The final correction introduced phrase precedence while preserving independent keyword matches. All 34 classification tests passed, and the refined source was saved. The final interactive execution also verified the five documented examples and program termination.

These results demonstrate performance on the selected test cases rather than general language understanding.

---

## Part 4: Reflection

Developing Prism helped me understand how artificial intelligence can perform classification and decision-making without machine learning. Prism uses predefined keywords, conditional statements, and a scoring mechanism to classify technical requests. Each category contains keywords associated with a particular subject and a corresponding recommendation. The program evaluates user input, determines which category has the highest score, and returns an appropriate response. When categories have equal scores or no keywords match, the program requests clarification or additional information.

One challenge during development was translating my intended functionality into precise rules that the AI assistant could implement consistently. Although the initial implementation passed twelve tests, additional testing revealed that plural words such as databases and textures were not recognized. This demonstrated how a rule-based system depends on the completeness of its predefined knowledge.

The first correction introduced keyword normalization, but further testing revealed another problem. The phrase neural network also contained the keyword network, causing two categories to match incorrectly. We addressed this by prioritizing longer phrases and preventing overlapping keywords from being counted independently. The final implementation passed all thirty-four classification tests while preserving the previously successful cases.

This process demonstrated the importance of providing clear instructions, testing assumptions, and evaluating actual program behavior rather than accepting generated code as automatically correct. Collaborating with an AI assistant helped identify limitations and refine the implementation through observable results.

Unlike modern machine learning systems, Prism does not learn from training data or automatically discover relationships between words. Its behavior is explicitly programmed, making its decisions relatively transparent and predictable. Machine learning models can recognize more complex patterns and generalize beyond predefined keywords, but their decisions may be more difficult to explain. This project illustrated both the advantages and limitations of deterministic artificial intelligence and reinforced the importance of systematic testing when developing intelligent systems.

---

## Running the Program

Python 3 is required. No third-party packages are necessary.

Run:

    python rule_based_ai.py

Enter a technical request or type exit to terminate the program.

### Interactive User Guide

Prism displays its supported categories, keywords, operating
instructions and available commands when launched.

| Command | Purpose |
| --- | --- |
| `help` | Display supported categories and instructions. |
| `examples` | Display sample requests and expected results. |
| `exit` | Terminate the program. |

Users can test all six supported categories, conflicting rules,
unknown requests and empty input without prior knowledge of
the source code.

The usability refinement preserved the classification engine
and passed all 34 existing classification regression tests.
