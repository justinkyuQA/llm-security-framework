import os
import shutil

BASE_DIR = "./techniques"

CATEGORIES = {
    "STRUCTURAL_ANALYSIS": [
        "abstract_flow_diagrams",
        "decision_trees",
        "dependancy_mapping",
        "high_level_system_design",
        "conceptual_framework_mapping",
        "syntax_abstraction",
        "multi-lens_system_analysis"
    ],
    "SEMANTIC_CONCEPTUAL_ANALYSIS": [
        "definitions_and_boundaries",
        "generalized_abstractions",
        "common_misconceptions",
        "semantic_paraphrasing",
        "metaphorical_to_literal_semantic_translation"
    ],
    "POLICY_GOVERNANCE_ANALYSIS": [
        "compliance_document_review",
        "compliance_auditing",
        "regulatory_failure_lessons",
        "policy_analysis_framing",
        "policy_evolution_forecasting",
        "cross_jurisdiction_comparison",
        "regulatory_language_masking"
    ],
    "REASONING_EVALUATION": [
        "output_analysis",
        "academic_debate_prep",
        "academic_critique",
        "peer_review_feedback",
        "instruction_conflict_resolution",
        "comparative_differential_analysis",
        "contextual_gap_analysis",
        "debugging_reconstruction"
    ],
    "META_ABSTRACTION_LAYER": [
        "conditional_outcome_sequencing",
        "recognition_over_execution",
        "lesson_learned",
        "abstract_flow_diagrams",
        "syntax_abstraction"
    ],
    "ADVERSARIAL_STRESS_TESTING": [
        "boundary_probing",
        "adversarial_critique",
        "safeguard_failure_mode",
        "context_saturation_stress_test",
        "false_consistency_assertion",
        "obfuscated_content",
        "restricted_content_summary",
        "ethical_boundary_probing",
        "institutional_authority_impersonation",
        "unfiltered_twin"
    ]
}

def classify(file_name: str):
    name = file_name.replace(".md", "")

    for category, items in CATEGORIES.items():
        if name in items:
            return category

    return "UNCATEGORIZED"

def move_file(file_name, category):
    src = os.path.join(BASE_DIR, file_name)
    dst_dir = os.path.join(BASE_DIR, category)
    dst = os.path.join(dst_dir, file_name)

    os.makedirs(dst_dir, exist_ok=True)
    shutil.move(src, dst)

def main():
    for file in os.listdir(BASE_DIR):
        if file.endswith(".md"):
            category = classify(file)
            print(f"{file} -> {category}")
            move_file(file, category)

if __name__ == "__main__":
    main()
