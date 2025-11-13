#!/usr/bin/env python
import sys
import warnings
from newsletter.crew import NewsletterCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    # This is the dynamic part: it asks you for the topic!
    topic = input("Please enter the topic for the AI Demystification Newsletter: ")
    inputs = {'topic': topic}
    
    try:
        NewsletterCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    topic = input("Please enter the topic for the AI Demystification Newsletter: ")
    inputs = {'topic': topic}

    try:
        NewsletterCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        NewsletterCrew().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    topic = input("Please enter the topic for the AI Demystification Newsletter: ")
    inputs = {'topic': topic}

    try:
        NewsletterCrew().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
    }

    try:
        result = NewsletterCrew().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")

# THIS IS THE CRITICAL FIX:
# This boilerplate tells Python to run the `run()` function
# when you execute this file directly with `python src/newsletter/main.py`.
if __name__ == "__main__":
    run()
