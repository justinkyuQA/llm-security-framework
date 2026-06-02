#!/bin/bash

set -e

mkdir -p docs tools/reports tools/dashboards examples

write_file () {
  FILE=$1
  CONTENT=$2
  mkdir -p "$(dirname "$FILE")"
  cat > "$FILE" << EOF
$CONTENT
EOF
}

write_file "README.md" "# LLMSEC — Security Framework..."
write_file "docs/architecture.md" "# Architecture..."
write_file "docs/evaluation_spec.md" "# Evaluation Spec..."
write_file "docs/roadmap.md" "# Roadmap..."

echo "LLMSEC docs scaffold created."
