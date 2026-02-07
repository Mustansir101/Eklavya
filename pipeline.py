from generator import generator_agent
from reviewer import reviewer_agent

def run_pipeline(grade, topic):
    gen_output = generator_agent(grade, topic)
    review_output = reviewer_agent(grade, topic, gen_output)


    refined_output = None

    if review_output["status"] == "fail":
        feedback_text = "; ".join(review_output["feedback"])
        refined_output = generator_agent(grade, topic, feedback_text)

    return {
        "generated": gen_output,
        "review": review_output,
        "refined": refined_output
    }
