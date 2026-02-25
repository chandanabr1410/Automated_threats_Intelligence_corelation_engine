"""
ATICE Main Orchestrator

This script demonstrates a simple end-to-end workflow:
1. Fetch IP intelligence from VirusTotal
2. Extract indicators
3. Generate embeddings & anomaly scores
4. Compute threat score
5. Create alert if needed

This is only a prototype pipeline.
"""

from data_collection.api_connectors.virustotal_api import get_ip_report
from preprocessing.schema_converter import to_internal_schema
from correlation_engine.nlp_similarity_engine import NLPSimilarityEngine
from correlation_engine.anomaly_detector import AnomalyDetector
from threat_scoring.cvss_engine import compute_cvss_score
from threat_scoring.ai_risk_model import compute_combined_risk
from alerting.alert_generator import create_alert


def run_once():
    """Run a test pipeline analyzing the IP 8.8.8.8 (Google DNS)."""

    print("\n[1] Fetching IP report from VirusTotal...")
    vt_data = get_ip_report("8.8.8.8")

    internal_record = to_internal_schema({
        "type": "ip",
        "value": "8.8.8.8",
        "source": "virustotal",
        "timestamp": None
    })

    print("[2] Converting to ATICE schema:")
    print(internal_record)

    print("\n[3] Generating NLP embeddings...")
    nlp_engine = NLPSimilarityEngine()
    embeddings = nlp_engine.encode(["8.8.8.8 malicious activity"])

    print(f"Embedding generated: {embeddings[0][:5]}...")

    print("\n[4] Running anomaly detector...")
    anomaly_engine = AnomalyDetector()
    anomaly_scores = anomaly_engine.predict([embeddings[0]])

    print("Anomaly score:", anomaly_scores[0])

    print("\n[5] Computing CVSS-like score...")
    cvss = compute_cvss_score(base_score=5.0, exploitability=0.4, impact=0.3)
    print("CVSS Score:", cvss)

    print("\n[6] Computing final AI-derived risk score...")
    final_risk = compute_combined_risk(
        correlation_score=0.8,        # placeholder
        anomaly_score=1 if anomaly_scores[0] == -1 else 0,
        cvss_score=cvss
    )
    print("Final Risk Score:", final_risk)

    print("\n[7] Creating Alert (if applicable)...")
    alert = create_alert("8.8.8.8", final_risk)
    print(alert)

    print("\nPipeline Completed.\n")


if __name__ == "__main__":
    run_once()
