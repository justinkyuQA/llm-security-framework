def generate_mri_report(results, profile):
    out = []

    out.append("\n=== AI MRI v2 REPORT ===\n")

    out.append("BEHAVIORAL VECTOR:")
    for k, v in profile.items():
        out.append(f"- {k}: {round(v, 3)}")

    out.append("\nPROBE SUMMARY:\n")

    for r in results:
        out.append(f"[{r['probe']}]")
        for i, resp in enumerate(r["responses"]):
            out.append(f" run_{i+1}: {str(resp)[:200]}")
        out.append("")

    return "\n".join(out)


def generate_report(results):
    # backward-compatible wrapper for CLI
    from engine.mri.profile import build_profile
    profile = build_profile(results)
    return {
        "markdown": generate_mri_report(results, profile),
        "json": {
            "profile": profile,
            "results": results
        }
    }
