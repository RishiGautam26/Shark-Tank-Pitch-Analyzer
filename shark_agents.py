# ---------------------------------------
# Persona Feedback Generator
# ---------------------------------------

def persona_feedback(transcript, tone_data, biz_data):
    """
    Produces qualitative feedback from multiple investor personas:
    Visionary, Finance, Customer Advocate, and Skeptic.
    """

    tone_val = tone_data.get("tone_score", 0)
    biz_val = biz_data.get("business_score", 0)
    deck_map = biz_data.get("structure", {})

    persona_notes = {}

    # ---------------- Visionary ----------------
    visionary_parts = []

    if biz_val >= 70:
        visionary_parts.append("The opportunity shows solid market promise with clear value creation.")
    else:
        visionary_parts.append("The concept is intriguing, but stronger proof of differentiation and market scale is needed.")

    if deck_map.get("solution", False):
        visionary_parts.append("Your solution is understandable; outlining growth targets would strengthen the story.")

    persona_notes["Visionary"] = " ".join(visionary_parts)

    # ---------------- Finance ----------------
    finance_parts = []

    has_revenue_signals = biz_data.get("revenue_signals", 0) > 0

    if biz_val >= 60 and has_revenue_signals:
        finance_parts.append("Revenue indicators exist; detail margins, CAC, and LTV assumptions.")
    else:
        finance_parts.append("Monetization strategy lacks clarity — pricing, CAC, and LTV must be addressed.")

    if tone_val < 40:
        finance_parts.append("Presentation confidence was low, weakening the financial narrative.")

    persona_notes["Finance"] = " ".join(finance_parts)

    # ---------------- Customer Advocate ----------------
    customer_parts = []

    if deck_map.get("problem", False):
        customer_parts.append("Customer pain is identified; add real examples and measurable impact.")
    else:
        customer_parts.append("Customer pain is not yet convincing — testimonials or usage data would help.")

    persona_notes["Customer Advocate"] = " ".join(customer_parts)

    # ---------------- Skeptic ----------------
    skeptical_parts = [
        "Major risks remain unclear, especially regarding competition and execution challenges."
    ]

    if tone_val < 50:
        skeptical_parts.append("Speech hesitations were noticeable — more practice would improve delivery flow.")

    persona_notes["Skeptic"] = " ".join(skeptical_parts)

    # ---------------- Final Recommendation ----------------
    final_decision = "Need More Info"

    if biz_val >= 75 and tone_val >= 60:
        final_decision = "Invest"
    elif biz_val < 40 or tone_val < 30:
        final_decision = "Not Invest"

    return persona_notes, final_decision


# ---------------------------------------
# Demo execution
# ---------------------------------------
if __name__ == "__main__":

    demo_feedback, demo_reco = persona_feedback(
        transcript="demo",
        tone_data={"tone_score": 55},
        biz_data={"business_score": 45, "structure": {}}
    )

    print(demo_feedback)
    print("Recommendation:", demo_reco)
