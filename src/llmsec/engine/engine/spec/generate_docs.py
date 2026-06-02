from engine.db.store import get_all
from engine.analytics.trends import compute_trends
from engine.analytics.insights import generate_insights

def generate_spec_report():
    trends = compute_trends()
    insights = generate_insights()

    report = f"""
# LLMSEC Framework Specification Report

## System Overview
This framework performs security + behavior evaluation of LLM outputs.

## Current System State
- Total Runs: {trends.get('runs',0)}
- Average Risk: {trends.get('avg_risk_overall',0)}
- Trend Direction: {trends.get('trend_direction')}

## Behavioral Insights
- Dominant Risk Type: {insights.get('dominant_risk')}
- Severity Distribution: {insights.get('severity_mix')}

## Evaluation Model
- Input → Analysis → Plugin Layer → Risk Scoring → Experiment Logging → Analytics
"""

    return report
