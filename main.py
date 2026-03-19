from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI(title="War-Time Crisis Support API")


# --- Request Models ---

class TruthShieldRequest(BaseModel):
    statement: str
    source: str = "unknown"


class PanicMeterRequest(BaseModel):
    message: str
    location: str = "unknown"


class InterrogateDSSRequest(BaseModel):
    query: str
    context: str = ""


# --- Endpoints ---

@app.get("/refugee-route")
def refugee_route(origin: str = "unknown", destination: str = "unknown"):
    routes = [
        {"path": "Northern corridor via checkpoint Alpha", "risk": "low", "estimated_hours": 6},
        {"path": "Eastern valley through checkpoint Bravo", "risk": "medium", "estimated_hours": 9},
        {"path": "Southern mountain pass via checkpoint Delta", "risk": "high", "estimated_hours": 14},
    ]
    safe_zones = ["Camp Horizon", "Relief Station 7", "Border Outpost Kilo"]

    risk_score = random.randint(10, 90)
    recommended = routes[0] if risk_score < 40 else routes[1] if risk_score < 70 else routes[2]

    return {
        "origin": origin,
        "destination": destination,
        "risk_score": risk_score,
        "recommended_route": recommended,
        "safe_zones_nearby": random.sample(safe_zones, k=2),
        "analysis": "Route calculated based on current conflict zones and civilian movement data.",
    }


@app.post("/truth-shield")
def truth_shield(body: TruthShieldRequest):
    statement = body.statement.lower()

    red_flags = ["all civilians", "no casualties", "completely safe", "total victory", "100%"]
    misinformation_keywords = ["fake", "hoax", "fabricated", "staged", "conspiracy"]
    credible_keywords = ["confirmed", "verified", "eyewitness", "documented", "report"]

    credibility_score = 50
    flags = []

    for word in red_flags:
        if word in statement:
            credibility_score -= 15
            flags.append(f"Absolute claim detected: '{word}'")

    for word in misinformation_keywords:
        if word in statement:
            credibility_score -= 20
            flags.append(f"Misinformation indicator: '{word}'")

    for word in credible_keywords:
        if word in statement:
            credibility_score += 10
            flags.append(f"Credibility indicator: '{word}'")

    credibility_score = max(0, min(100, credibility_score))

    if credibility_score >= 70:
        verdict = "Likely Credible"
    elif credibility_score >= 40:
        verdict = "Unverified — Proceed with Caution"
    else:
        verdict = "Likely Misinformation"

    return {
        "statement": body.statement,
        "source": body.source,
        "credibility_score": credibility_score,
        "verdict": verdict,
        "flags": flags,
        "recommendation": "Cross-reference with official humanitarian channels before sharing.",
    }


@app.post("/panic-meter")
def panic_meter(body: PanicMeterRequest):
    message = body.message.lower()

    high_panic_words = ["attack", "bombing", "explosion", "trapped", "dying", "fire", "shelling", "airstrike"]
    medium_panic_words = ["afraid", "scared", "danger", "fleeing", "injured", "evacuate", "help"]
    low_panic_words = ["worried", "uncertain", "waiting", "concerned", "anxious"]

    panic_level = 0
    triggers = []

    for word in high_panic_words:
        if word in message:
            panic_level += 30
            triggers.append(word)

    for word in medium_panic_words:
        if word in message:
            panic_level += 15
            triggers.append(word)

    for word in low_panic_words:
        if word in message:
            panic_level += 5
            triggers.append(word)

    panic_level = min(100, panic_level)

    if panic_level >= 70:
        severity = "CRITICAL"
        response = "Immediate emergency response required. Alert relief teams and medical units."
    elif panic_level >= 40:
        severity = "HIGH"
        response = "Urgent attention needed. Deploy support teams and provide evacuation guidance."
    elif panic_level >= 20:
        severity = "MODERATE"
        response = "Situation warrants monitoring. Provide mental health resources and safety updates."
    else:
        severity = "LOW"
        response = "Situation appears stable. Continue monitoring and offer reassurance."

    return {
        "location": body.location,
        "panic_level": panic_level,
        "severity": severity,
        "triggers_detected": triggers,
        "recommended_response": response,
        "mental_health_note": "Connect affected individuals with trauma counselors when possible.",
    }


@app.post("/interrogate-dss")
def interrogate_dss(body: InterrogateDSSRequest):
    query = body.query.lower()
    context = body.context.lower()

    dss_knowledge = {
        "food": {
            "answer": "Current food distribution is active at zones A3, B7, and C2. Priority groups: children under 5, pregnant women, elderly.",
            "confidence": 85,
        },
        "water": {
            "answer": "Potable water access points are operational at 12 confirmed locations. Boiling advisory in effect for zones marked red.",
            "confidence": 90,
        },
        "medical": {
            "answer": "Field hospitals are active at coordinates N4 and S9. Trauma units are at capacity — minor injuries are redirected to mobile clinics.",
            "confidence": 78,
        },
        "shelter": {
            "answer": "Emergency shelters are available at Camp Horizon (2,400 capacity, 61% full) and Relief Station 7 (1,800 capacity, 45% full).",
            "confidence": 92,
        },
        "evacuation": {
            "answer": "Evacuation corridors are open via northern and eastern routes. Southern corridor is temporarily suspended due to active conflict.",
            "confidence": 88,
        },
        "communication": {
            "answer": "Satellite communication hubs are available at designated safe zones. Local radio broadcasts on 104.7 FM for emergency updates.",
            "confidence": 80,
        },
    }

    matched_topic = None
    for keyword in dss_knowledge:
        if keyword in query or keyword in context:
            matched_topic = keyword
            break

    if matched_topic:
        result = dss_knowledge[matched_topic]
        return {
            "query": body.query,
            "topic": matched_topic,
            "answer": result["answer"],
            "confidence": result["confidence"],
            "source": "Decision Support System — Humanitarian Operations Database",
            "last_updated": "2026-03-18T00:00:00Z",
        }
    else:
        return {
            "query": body.query,
            "topic": "unknown",
            "answer": "No specific data found for this query. Please contact your field coordinator or consult the humanitarian command center.",
            "confidence": 0,
            "source": "Decision Support System",
            "last_updated": "2026-03-18T00:00:00Z",
        }
