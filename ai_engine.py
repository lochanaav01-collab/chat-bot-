session_data = {}

def chatbot_response(user_input, session_id):
    text = user_input.lower().strip()

    # ---------------- GREETINGS ----------------
    if text in ["hi", "hello", "hey", "hai"]:
        session_data[session_id] = {"step": 1}
        return (
            "Hello! I’m MEDSURE, your medication safety assistant.\n"
            "Please tell me which medicine you are taking."
        )

    # ---------------- EXIT HANDLING ----------------
    if text in ["thank you", "thanks", "bye", "goodbye"]:
        session_data.pop(session_id, None)
        return (
            "You’re welcome 😊 Stay safe and take care.\n"
            "I’m always here if you need medication guidance."
        )

    # ---------------- SESSION INIT ----------------
    if session_id not in session_data:
        session_data[session_id] = {"step": 1}

    state = session_data[session_id]

    # ---------------- STEP 1: MEDICINE ----------------
    if state["step"] == 1:
        state["medicine"] = user_input
        state["step"] = 2
        return "How often are you taking this medicine?"

    # ---------------- STEP 2: FREQUENCY ----------------
    if state["step"] == 2:
        state["frequency"] = user_input
        state["step"] = 3
        return "Do you take it with food or alcohol?"

    # ---------------- STEP 3: CONTEXT + AI REASONING ----------------
    if state["step"] == 3:
        state["context"] = user_input
        full_text = f"{state['medicine']} {state['frequency']} {state['context']}".lower()

        # ---------- RISK + SEVERITY + DOCTOR ----------
        if "alcohol" in full_text:
            reply = (
                "⚠️ HIGH RISK (Severity: 5/5)\n"
                "Reason: Alcohol–drug interaction detected.\n"
                "Recommended Doctor: General Physician\n"
                "Advice: Stop usage and consult a doctor immediately."
            )

        elif "empty" in full_text or "pain" in full_text or "stomach" in full_text:
            reply = (
                "⚠️ MEDIUM RISK (Severity: 3/5)\n"
                "Reason: Possible gastric irritation.\n"
                "Recommended Doctor: Gastroenterologist\n"
                "Advice: Take medicine after food and monitor symptoms."
            )

        else:
            reply = (
                "✅ LOW RISK (Severity: 1/5)\n"
                "Reason: No immediate safety issues detected.\n"
                "Advice: Continue medication as prescribed."
            )

        session_data.pop(session_id)
        return reply
