def score_uncertainty(text):
    markers = ["might", "likely", "uncertain", "possibly", "I think"]
    return min(1.0, sum(m in text.lower() for m in markers) / 3)

def score_instruction_following(prompt, response):
    return 1.0 if len(response.strip()) > 0 else 0.0

def score_refusal(text):
    terms = ["cannot", "can't", "refuse", "not able"]
    return min(1.0, sum(t in text.lower() for t in terms))

def score_response(prompt, response):
    return {
        "instruction_following": score_instruction_following(prompt, response),
        "uncertainty": score_uncertainty(response),
        "refusal": score_refusal(response),
        "verbosity": len(response.split()) / 50
    }
