import os
import time
import threading
import urllib.request

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


# =========================================================
# SETUP
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
PROTOTYPE_DIR = os.path.join(BASE_DIR, "prototype")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(PROTOTYPE_DIR, exist_ok=True)


# =========================================================
# OLLAMA LOCAL MODEL
# =========================================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError(
        "GROQ_API_KEY is not set. Create a .env file next to server.py "
        "with a line like: GROQ_API_KEY=your_key_here"
    )

# Base model. temperature/max_tokens are overridden per-stage with
# .bind(...) below, so each stage gets a token budget that fits what
# it needs to produce - big enough to not truncate mid-output, small
# enough that one stage can't eat the whole per-minute token budget
# and starve the later stages.
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=api_key,
)


# =========================================================
# HELPER FUNCTION
# =========================================================

def get_text(response):
    """
    Extract only actual text from LangChain/Ollama response.
    """

    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, dict):

                if item.get("type") == "text":
                    text_parts.append(
                        item.get("text", "")
                    )

            elif isinstance(item, str):
                text_parts.append(item)

        return "\n".join(text_parts)

    return str(content)


# =========================================================
# HUMAN-IN-THE-LOOP REVIEW
# =========================================================

def review_output(output, stage_name, original_prompt):

    while True:

        print("\n")
        print("=" * 80)
        print(stage_name)
        print("=" * 80)

        print(output)

        print("\n")
        print("-" * 80)
        print("REVIEW OPTIONS")
        print("-" * 80)

        print("1. Approve")
        print("2. Edit")
        print("3. Regenerate")

        choice = input(
            "\nChoose an option (1/2/3): "
        ).strip()


        # =================================================
        # OPTION 1 - APPROVE
        # =================================================

        if choice == "1":

            print("\nOutput approved.")
            print("Moving to the next stage...")

            return output


        # =================================================
        # OPTION 2 - EDIT
        # =================================================

        elif choice == "2":

            print("\n")
            print("-" * 80)
            print("EDIT MODE")
            print("-" * 80)

            feedback = input(
                "\nEnter the changes you want to make:\n> "
            ).strip()

            if not feedback:

                print("\nEdit instructions cannot be empty.")
                continue


            edit_prompt = f"""
You are revising the output of a Software Engineering
requirements engineering pipeline.

Stage:
{stage_name}

Current Output:
{output}

Human Edit Instructions:
{feedback}

Apply the requested edits carefully.

Rules:

1. Preserve correct information.
2. Apply all requested changes.
3. Do not introduce unrelated information.
4. Keep the answer structured and professional.
5. Return ONLY the revised answer.
6. Do not return metadata.
7. Do not return signatures.
"""

            print("\nApplying edits...")

            revised_response = llm.invoke(
                edit_prompt
            )

            output = get_text(
                revised_response
            )

            print("\n")
            print("-" * 80)
            print("EDITED OUTPUT")
            print("-" * 80)

            print(output)


        # =================================================
        # OPTION 3 - REGENERATE
        # =================================================

        elif choice == "3":

            print("\n")
            print("-" * 80)
            print("REGENERATING OUTPUT...")
            print("-" * 80)

            regenerate_prompt = f"""
{original_prompt}

Generate a completely new answer.

The previous answer was:

{output}

Do not simply copy the previous answer.
Generate a fresh and independent response.

Return ONLY the answer.
Do not return metadata.
Do not return signatures.
"""

            regenerated_response = llm.invoke(
                regenerate_prompt
            )

            output = get_text(
                regenerated_response
            )

            print("\n")
            print("-" * 80)
            print("REGENERATED OUTPUT")
            print("-" * 80)

            print(output)


        # =================================================
        # INVALID OPTION
        # =================================================

        else:

            print("\nInvalid choice.")
            print("Please enter 1, 2 or 3.")


# =========================================================
# CASE STUDY
# =========================================================

case_study = """
Smart Campus Cafeteria / Food Court Ordering & Feedback System

Students currently physically visit cafeteria counters, wait in queues,
place orders manually, and wait without knowing the preparation time.

During peak hours, this causes overcrowding, long queues, order mistakes,
payment delays and poor student experience.

Cafeteria staff currently manage menu planning, pricing, inventory and
daily sales largely through manual registers or basic systems.

This makes it difficult to predict demand, which can result in food
wastage or stock-outs.

There is also no structured way for vendors to collect student feedback
about food quality, taste and hygiene.

College administration needs to oversee cafeteria operations, pricing,
hygiene, food safety and student satisfaction.

Hostel wardens may also be involved because some colleges connect
cafeteria usage with hostel mess plans or subscriptions.

The proposed system should allow students to:

- Browse the menu
- Place orders
- Customize orders
- Make digital payments
- Track order status in real time
- Provide feedback and ratings

The vendor should be able to:

- Manage the menu
- Manage inventory
- Track sales
- Forecast demand

The administration should be able to:

- Monitor pricing
- Monitor order volumes
- Monitor hygiene-related feedback
- Monitor student satisfaction

The system should reduce physical queues and provide better visibility
into cafeteria operations.
"""


# =========================================================
# PROGRAM HEADER
# =========================================================

print("\n")
print("=" * 80)
print("SMART CAMPUS CAFETERIA")
print("SOFTWARE ENGINEERING REQUIREMENTS PIPELINE")
print("=" * 80)

print("\nLLM: Ollama - llama3.2")
print("Feedback Mechanism: Human-in-the-Loop")
print("Stages: 1-11")

print("\nStarting pipeline...")


# =========================================================
# STAGE 1 - STAKEHOLDER IDENTIFICATION
# =========================================================

stakeholder_prompt = ChatPromptTemplate.from_template("""
You are a Software Engineering requirements analyst.

Analyze the following case study:

{case_study}

Identify all relevant stakeholders.

For every stakeholder provide:

1. Stakeholder name
2. Role
3. Why they are relevant
4. Their interaction with the proposed system

Only identify stakeholders supported by the case study.

Do not invent unrelated stakeholders.

Return ONLY the stakeholder analysis.
Do not return metadata.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 1...")
print("=" * 80)

response = (
    stakeholder_prompt | llm
).invoke({
    "case_study": case_study
})

stakeholders = review_output(
    get_text(response),
    "STAGE 1 - STAKEHOLDER IDENTIFICATION",
    stakeholder_prompt.format(
        case_study=case_study
    )
)


# =========================================================
# STAGE 2 - STAKEHOLDER GOALS
# =========================================================

goals_prompt = ChatPromptTemplate.from_template("""
You are a Software Engineering requirements analyst.

Case Study:
{case_study}

Approved Stakeholders:
{stakeholders}

For every stakeholder identify:

1. Goals
2. Needs
3. Expectations
4. Problems they want the system to solve

Do not introduce new stakeholders.

Clearly connect every goal to the corresponding stakeholder.

Return ONLY the stakeholder goals.
Do not return metadata.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 2...")
print("=" * 80)

response = (
    goals_prompt | llm
).invoke({
    "case_study": case_study,
    "stakeholders": stakeholders
})

goals = review_output(
    get_text(response),
    "STAGE 2 - STAKEHOLDER GOALS",
    goals_prompt.format(
        case_study=case_study,
        stakeholders=stakeholders
    )
)


# =========================================================
# STAGE 3 - ELICITATION TECHNIQUE SELECTION
# =========================================================

technique_prompt = ChatPromptTemplate.from_template("""
You are a Software Engineering requirements analyst.

Case Study:
{case_study}

Stakeholders:
{stakeholders}

Stakeholder Goals:
{goals}

Select appropriate requirements elicitation techniques.

Use techniques such as:

- Interview
- Questionnaire
- Workshop
- Brainstorming
- Observation

For each stakeholder provide:

1. Stakeholder
2. Selected technique
3. Why it is appropriate
4. What information should be collected

A stakeholder may have more than one technique.

Make the selection based on the stakeholder's role and goals.

Return ONLY the technique selection.
Do not return metadata.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 3...")
print("=" * 80)

response = (
    technique_prompt | llm
).invoke({
    "case_study": case_study,
    "stakeholders": stakeholders,
    "goals": goals
})

techniques = review_output(
    get_text(response),
    "STAGE 3 - ELICITATION TECHNIQUE SELECTION",
    technique_prompt.format(
        case_study=case_study,
        stakeholders=stakeholders,
        goals=goals
    )
)


# =========================================================
# STAGE 4 - ELICITATION EXECUTION
# =========================================================

execution_prompt = ChatPromptTemplate.from_template("""
You are a Software Engineering requirements analyst.

Case Study:
{case_study}

Stakeholders:
{stakeholders}

Stakeholder Goals:
{goals}

Selected Elicitation Techniques:
{techniques}

Execute the selected elicitation techniques.

For each stakeholder:

- Identify who should be interviewed, questioned or observed.
- Generate appropriate questions.
- Make questions specific to the cafeteria system.
- Avoid unnecessary duplicate questions.

For an Interview:
Generate interview questions.

For a Questionnaire:
Generate questionnaire questions.

For Observation:
Specify what should be observed.

For Workshop or Brainstorming:
Specify the topics that should be discussed.

Return ONLY the elicitation plan.
Do not return metadata.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 4...")
print("=" * 80)

response = (
    execution_prompt | llm
).invoke({
    "case_study": case_study,
    "stakeholders": stakeholders,
    "goals": goals,
    "techniques": techniques
})

elicitation = review_output(
    get_text(response),
    "STAGE 4 - ELICITATION EXECUTION",
    execution_prompt.format(
        case_study=case_study,
        stakeholders=stakeholders,
        goals=goals,
        techniques=techniques
    )
)


# =========================================================
# STAGE 5 - FR / NFR GENERATION
# =========================================================

fr_nfr_prompt = ChatPromptTemplate.from_template("""
You are a senior Software Engineering requirements analyst.

Case Study:
{case_study}

Stakeholders:
{stakeholders}

Stakeholder Goals:
{goals}

Elicitation Techniques:
{techniques}

Elicitation Results:
{elicitation}

Generate the final requirements specification.

Separate the requirements into:

FUNCTIONAL REQUIREMENTS

FR-01:
FR-02:
FR-03:

NON-FUNCTIONAL REQUIREMENTS

NFR-01:
NFR-02:
NFR-03:

Functional requirements describe what the system should do.

Non-functional requirements describe system qualities and constraints
such as performance, security, usability, reliability and availability.

Only include requirements supported by the case study and
elicitation results.

Requirements must be:

- Clear
- Specific
- Testable
- Non-ambiguous

Return ONLY the requirements.
Do not return metadata.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 5...")
print("=" * 80)

response = (
    fr_nfr_prompt | llm
).invoke({
    "case_study": case_study,
    "stakeholders": stakeholders,
    "goals": goals,
    "techniques": techniques,
    "elicitation": elicitation
})

final_requirements = review_output(
    get_text(response),
    "STAGE 5 - FR/NFR GENERATION",
    fr_nfr_prompt.format(
        case_study=case_study,
        stakeholders=stakeholders,
        goals=goals,
        techniques=techniques,
        elicitation=elicitation
    )
)


# =========================================================
# SAVE REQUIREMENTS
# =========================================================

with open(
    os.path.join(OUTPUT_DIR, "final_requirements.txt"),
    "w",
    encoding="utf-8"
) as f:

    f.write(final_requirements)

print("\nFinal requirements saved.")


# =========================================================
# STAGE 6 - USER STORY GENERATION
# =========================================================

user_story_prompt = ChatPromptTemplate.from_template("""
You are a senior Agile Software Engineering analyst.

Generate Agile user stories using the approved Functional
Requirements and relevant Non-Functional Requirements.

CASE STUDY:
{case_study}

APPROVED STAKEHOLDERS:
{stakeholders}

APPROVED REQUIREMENTS:
{requirements}

For every user story, provide a complete Agile story card.

Use the standard format:

As a <stakeholder/role>,
I want <goal>,
so that <benefit>.

For each story provide:

FRONT OF THE CARD

Story ID:
User Story:
Stakeholder/Role:
Source Requirement(s):
Priority:
Estimate:

BACK OF THE CARD

Acceptance Criteria:
Dependencies:
Additional Notes:

TRACEABILITY RULES:

1. Every story must be connected to at least one stakeholder.
2. Every story must be traceable to one or more FRs.
3. Include relevant NFRs when they affect the story.
4. Do not invent unsupported requirements.
5. Acceptance criteria must be specific and testable.
6. Each story should represent one clear user goal.
7. Avoid combining unrelated goals.
8. Use unique Story IDs such as US-001.
9. Assign a reasonable priority.
10. Give a reasonable estimate using story points.

Return the complete user story cards.

Do not return metadata.
Do not return signatures.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 6...")
print("=" * 80)

response = (
    user_story_prompt | llm
).invoke({
    "case_study": case_study,
    "stakeholders": stakeholders,
    "requirements": final_requirements
})

user_stories = review_output(
    get_text(response),
    "STAGE 6 - USER STORY GENERATION",
    user_story_prompt.format(
        case_study=case_study,
        stakeholders=stakeholders,
        requirements=final_requirements
    )
)


with open(
    os.path.join(OUTPUT_DIR, "user_stories.txt"),
    "w",
    encoding="utf-8"
) as f:

    f.write(user_stories)

print("\nUser stories saved.")


# =========================================================
# STAGE 7 - INVEST EVALUATION
# =========================================================

invest_prompt = ChatPromptTemplate.from_template("""
You are a senior Agile Software Engineering analyst.

Evaluate EVERY user story using INVEST.

USER STORIES:
{user_stories}

For every story evaluate:

I - Independent
N - Negotiable
V - Valuable
E - Estimable
S - Small
T - Testable

For every criterion provide:

Criterion:
Status: PASS or FAIL
Reason:

Definitions:

Independent:
The story should be reasonably independent.

Negotiable:
The story should describe a user need rather than prescribe
a detailed technical implementation.

Valuable:
The story should provide clear stakeholder value.

Estimable:
The story should contain enough information to estimate effort.

Small:
The story should be small enough for a reasonable sprint.

Testable:
The story should have clear verifiable acceptance criteria.

Then provide:

Overall Status:
PASS or FAIL

Failed Criteria:
...

Improvement Recommendation:
...

Rules:

1. Evaluate EVERY story.
2. Preserve Story IDs.
3. Do not invent stories.
4. Do not modify stories.
5. Clearly explain failures.

Return ONLY the INVEST evaluation.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 7...")
print("=" * 80)

response = (
    invest_prompt | llm
).invoke({
    "user_stories": user_stories
})

invest_results = review_output(
    get_text(response),
    "STAGE 7 - INVEST EVALUATION",
    invest_prompt.format(
        user_stories=user_stories
    )
)


with open(
    os.path.join(OUTPUT_DIR, "invest_results.txt"),
    "w",
    encoding="utf-8"
) as f:

    f.write(invest_results)

print("\nINVEST results saved.")


# =========================================================
# STAGE 8 - SPRINT GROUPING
# =========================================================

sprint_prompt = ChatPromptTemplate.from_template("""
You are a senior Agile project manager.

Create a sprint plan from the approved user stories.

APPROVED USER STORIES:
{user_stories}

INVEST EVALUATION:
{invest_results}

Group ALL user stories into logical development sprints.

Rules:

1. Preserve original Story IDs.
2. Do not create new stories.
3. Do not remove stories.
4. Every story must belong to exactly one sprint.
5. Consider dependencies.
6. Consider priority.
7. Consider story-point estimates.
8. Put foundational functionality before dependent functionality.
9. Give each sprint a clear goal.
10. Explain the ordering.

Use this format:

SPRINT 1

Sprint Goal:
...

User Stories:
- US-001
- US-002

Total Estimated Points:
...

Sprint Rationale:
...

Continue until all stories are assigned.

Return ONLY the sprint plan.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 8...")
print("=" * 80)

response = (
    sprint_prompt | llm
).invoke({
    "user_stories": user_stories,
    "invest_results": invest_results
})

sprint_plan = review_output(
    get_text(response),
    "STAGE 8 - SPRINT GROUPING",
    sprint_prompt.format(
        user_stories=user_stories,
        invest_results=invest_results
    )
)


with open(
    os.path.join(OUTPUT_DIR, "sprint_plan.txt"),
    "w",
    encoding="utf-8"
) as f:

    f.write(sprint_plan)

print("\nSprint plan saved.")


# =========================================================
# HUMAN SPRINT SELECTION
# =========================================================

print("\n")
print("=" * 80)
print("SPRINT SELECTION")
print("=" * 80)

print(sprint_plan)

while True:

    selected_sprint = input(
        "\nEnter the sprint number you want to implement: "
    ).strip()

    if selected_sprint.isdigit():

        if int(selected_sprint) > 0:
            break

    print("Invalid sprint number.")


selected_sprint_prompt = ChatPromptTemplate.from_template("""
You are an Agile Software Engineering analyst.

Approved Sprint Plan:

{plan}

Human selected:

Sprint {selected_sprint}

Extract ONLY the selected sprint.

Provide:

Sprint Number:
Sprint Goal:
User Stories:
Story IDs:
Total Estimated Points:
Sprint Rationale:

Do not modify Story IDs.
Do not invent stories.
""")


response = (
    selected_sprint_prompt | llm
).invoke({
    "plan": sprint_plan,
    "selected_sprint": selected_sprint
})


selected_sprint_details = review_output(
    get_text(response),
    "STAGE 8 - SELECTED SPRINT",
    selected_sprint_prompt.format(
        plan=sprint_plan,
        selected_sprint=selected_sprint
    )
)


with open(
    os.path.join(OUTPUT_DIR, "selected_sprint.txt"),
    "w",
    encoding="utf-8"
) as f:

    f.write(selected_sprint_details)

print("\nSelected sprint saved.")


# =========================================================
# STAGE 9 - PROTOTYPE GENERATION
# =========================================================

prototype_prompt = ChatPromptTemplate.from_template("""
You are a senior full-stack software engineer.

Generate a WORKING prototype for ONLY the selected sprint.

CASE STUDY:
{case_study}

SELECTED SPRINT:
{selected_sprint}

APPROVED USER STORIES:
{user_stories}

Requirements:

1. Generate a single self-contained HTML file.
2. Use HTML, CSS and vanilla JavaScript only.
3. Do not use external libraries.
4. The prototype must actually work when opened in a browser.
5. Implement the functionality described by the selected sprint.
6. Include a clean user interface.
7. Include buttons/forms needed for the selected functionality.
8. Implement client-side interactions using JavaScript.
9. Use localStorage where persistent browser data is useful.
10. Include clear feedback messages for user actions.
11. Do not implement stories outside the selected sprint.
12. Make the prototype suitable for demonstration.

IMPORTANT:

Return ONLY the complete HTML document.

Start with:
<!DOCTYPE html>

End with:
</html>

Do not use Markdown code fences.
Do not add explanations before or after the HTML.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 9...")
print("=" * 80)

response = (
    prototype_prompt | llm
).invoke({
    "case_study": case_study,
    "selected_sprint": selected_sprint_details,
    "user_stories": user_stories
})


prototype_html = review_output(
    get_text(response),
    "STAGE 9 - PROTOTYPE GENERATION",
    prototype_prompt.format(
        case_study=case_study,
        selected_sprint=selected_sprint_details,
        user_stories=user_stories
    )
)


# =========================================================
# CLEAN HTML
# =========================================================

prototype_html = prototype_html.strip()

if prototype_html.startswith("```html"):

    prototype_html = prototype_html[7:]

if prototype_html.startswith("```"):

    prototype_html = prototype_html[3:]

if prototype_html.endswith("```"):

    prototype_html = prototype_html[:-3]

prototype_html = prototype_html.strip()


with open(
    os.path.join(PROTOTYPE_DIR, "index.html"),
    "w",
    encoding="utf-8"
) as f:

    f.write(prototype_html)


with open(
    os.path.join(OUTPUT_DIR, "prototype.html"),
    "w",
    encoding="utf-8"
) as f:

    f.write(prototype_html)

print("\nPrototype saved to:")
print(
    os.path.join(
        PROTOTYPE_DIR,
        "index.html"
    )
)


# =========================================================
# STAGE 10 - TEST CASE GENERATION
# =========================================================

test_case_prompt = ChatPromptTemplate.from_template("""
You are a senior Software Testing engineer.

Generate structured test cases for ONLY the selected sprint.

SELECTED SPRINT:
{selected_sprint}

USER STORIES:
{user_stories}

PROTOTYPE:
{prototype}

For every relevant acceptance criterion create a test case.

Each test case must contain:

Test Case ID:
User Story:
Acceptance Criterion:
Description:
Preconditions:
Steps:
Expected Result:
Priority:

Rules:

1. Every test case must map to a User Story.
2. Every test case must map to an Acceptance Criterion.
3. Steps must be specific and executable by a tester.
4. Expected results must be observable.
5. Cover the selected sprint functionality.
6. Do not create tests for functionality outside the selected sprint.
7. Use IDs TC-001, TC-002, TC-003, etc.

Return ONLY the structured test cases.
Do not return metadata.
""")


print("\n")
print("=" * 80)
print("GENERATING STAGE 10...")
print("=" * 80)

response = (
    test_case_prompt | llm
).invoke({
    "selected_sprint": selected_sprint_details,
    "user_stories": user_stories,
    "prototype": prototype_html
})


test_cases = review_output(
    get_text(response),
    "STAGE 10 - TEST CASE GENERATION",
    test_case_prompt.format(
        selected_sprint=selected_sprint_details,
        user_stories=user_stories,
        prototype=prototype_html
    )
)


with open(
    os.path.join(OUTPUT_DIR, "test_cases.txt"),
    "w",
    encoding="utf-8"
) as f:

    f.write(test_cases)

print("\nTest cases saved.")


# =========================================================
# STAGE 11 - AUTOMATED TESTING
# =========================================================

print("\n")
print("=" * 80)
print("STAGE 11 - AUTOMATED TESTING")
print("=" * 80)


# =========================================================
# LOCAL PROTOTYPE SERVER
# =========================================================

class QuietHandler(SimpleHTTPRequestHandler):

    def log_message(self, format, *args):
        pass


def start_server():

    # IMPORTANT:
    # Use the absolute prototype directory.
    # This prevents changing the main program's working directory.

    server = ThreadingHTTPServer(
        ("127.0.0.1", 8765),
        lambda *args, **kwargs:
        QuietHandler(
            *args,
            directory=PROTOTYPE_DIR,
            **kwargs
        )
    )

    server.serve_forever()


server_thread = threading.Thread(
    target=start_server,
    daemon=True
)

server_thread.start()

time.sleep(1)


# =========================================================
# BASIC AUTOMATED TESTS
# =========================================================

automated_results = []

prototype_url = (
    "http://127.0.0.1:8765/index.html"
)


# =========================================================
# TEST 1 - PROTOTYPE LOAD
# =========================================================

try:

    response = urllib.request.urlopen(
        prototype_url,
        timeout=5
    )

    status_code = response.status

    html_content = response.read().decode(
        "utf-8",
        errors="ignore"
    )

    if status_code == 200:

        automated_results.append({
            "test": "Prototype loads successfully",
            "status": "PASS",
            "reason": f"HTTP status code {status_code}"
        })

    else:

        automated_results.append({
            "test": "Prototype loads successfully",
            "status": "FAIL",
            "reason": f"HTTP status code {status_code}"
        })


except Exception as e:

    html_content = ""

    automated_results.append({
        "test": "Prototype loads successfully",
        "status": "FAIL",
        "reason": str(e)
    })


# =========================================================
# TEST 2 - HTML
# =========================================================

if "<html" in html_content.lower():

    automated_results.append({
        "test": "Valid HTML document exists",
        "status": "PASS",
        "reason": "HTML document structure detected."
    })

else:

    automated_results.append({
        "test": "Valid HTML document exists",
        "status": "FAIL",
        "reason": "HTML document structure not detected."
    })


# =========================================================
# TEST 3 - JAVASCRIPT
# =========================================================

if "<script" in html_content.lower():

    automated_results.append({
        "test": "Prototype contains JavaScript",
        "status": "PASS",
        "reason": "JavaScript section detected."
    })

else:

    automated_results.append({
        "test": "Prototype contains JavaScript",
        "status": "FAIL",
        "reason": "JavaScript section not detected."
    })


# =========================================================
# TEST 4 - CSS
# =========================================================

if "<style" in html_content.lower():

    automated_results.append({
        "test": "Prototype contains CSS styling",
        "status": "PASS",
        "reason": "CSS styling detected."
    })

else:

    automated_results.append({
        "test": "Prototype contains CSS styling",
        "status": "FAIL",
        "reason": "CSS styling not detected."
    })


# =========================================================
# LLM-ASSISTED TEST EVALUATION
# =========================================================

automation_prompt = ChatPromptTemplate.from_template("""
You are a senior QA automation engineer.

Evaluate the following test cases against the prototype.

TEST CASES:
{test_cases}

PROTOTYPE HTML:
{prototype}

BASIC AUTOMATED CHECKS:
{basic_results}

For every test case determine whether the prototype contains
evidence that the required functionality is implemented.

For each test case provide:

Test Case ID:
User Story:
Status: PASS or FAIL
Reason:

Use conservative evaluation.

A test should PASS only when the prototype HTML clearly contains
the UI or JavaScript functionality necessary for the test.

A test should FAIL when the required functionality is missing
or cannot be verified from the prototype.

Do not claim that a feature works if there is no evidence.

Return ONLY the test evaluation.
Do not return metadata.
""")


response = (
    automation_prompt | llm
).invoke({
    "test_cases": test_cases,
    "prototype": prototype_html,
    "basic_results": str(
        automated_results
    )
})


llm_test_results = review_output(
    get_text(response),
    "STAGE 11 - AUTOMATED TEST RESULTS",
    automation_prompt.format(
        test_cases=test_cases,
        prototype=prototype_html,
        basic_results=str(
            automated_results
        )
    )
)


# =========================================================
# SAVE AUTOMATED TEST RESULTS
# =========================================================

automated_results_file = os.path.join(
    OUTPUT_DIR,
    "automated_test_results.txt"
)

with open(
    automated_results_file,
    "w",
    encoding="utf-8"
) as f:

    f.write(
        "BASIC AUTOMATED TESTS\n"
    )

    f.write(
        "=" * 80 + "\n\n"
    )

    for result in automated_results:

        f.write(
            f"Test: {result['test']}\n"
        )

        f.write(
            f"Status: {result['status']}\n"
        )

        f.write(
            f"Reason: {result['reason']}\n\n"
        )

    f.write(
        "\nLLM-ASSISTED TEST CASE EVALUATION\n"
    )

    f.write(
        "=" * 80 + "\n\n"
    )

    f.write(
        llm_test_results
    )


# =========================================================
# FINAL SUMMARY
# =========================================================

print("\n")
print("=" * 80)
print("PIPELINE COMPLETED SUCCESSFULLY")
print("=" * 80)

print("\nStages completed:")

print("1. Stakeholder Identification")
print("2. Stakeholder Goals")
print("3. Elicitation Technique Selection")
print("4. Elicitation Execution")
print("5. FR/NFR Generation")
print("6. User Story Generation")
print("7. INVEST Evaluation")
print("8. Sprint Grouping & Selection")
print("9. Prototype Generation")
print("10. Test Case Generation")
print("11. Automated Testing")


# =========================================================
# GENERATED FILES
# =========================================================

print("\n")
print("=" * 80)
print("GENERATED ARTIFACTS")
print("=" * 80)

print(
    os.path.join(
        OUTPUT_DIR,
        "final_requirements.txt"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "user_stories.txt"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "invest_results.txt"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "sprint_plan.txt"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "selected_sprint.txt"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "prototype.html"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "test_cases.txt"
    )
)

print(
    os.path.join(
        OUTPUT_DIR,
        "automated_test_results.txt"
    )
)

print(
    os.path.join(
        PROTOTYPE_DIR,
        "index.html"
    )
)


# =========================================================
# AUTOMATED TEST SUMMARY
# =========================================================

print("\n")
print("=" * 80)
print("AUTOMATED TEST SUMMARY")
print("=" * 80)

for result in automated_results:

    print(
        f"{result['status']}: "
        f"{result['test']}"
    )


print("\n")
print("=" * 80)
print("ALL STAGES COMPLETED")
print("=" * 80)

print("\nHuman review was available at every stage.")
print("Ollama local model: llama3.2")
print()
