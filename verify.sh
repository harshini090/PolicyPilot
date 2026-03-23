#!/bin/bash
echo "═══════════════════════════════════════════════════════════"
echo "  PolicyPilot - Project Verification"
echo "═══════════════════════════════════════════════════════════"
echo ""

# Count files
BACKEND_FILES=$(find backend -type f -name "*.py" | wc -l)
FRONTEND_FILES=$(find frontend/src -type f -name "*.jsx" -o -name "*.js" | wc -l)
DOCS=$(find backend/docs -type f | wc -l)

echo "📊 Project Statistics:"
echo "  • Backend Python files: $BACKEND_FILES"
echo "  • Frontend JSX/JS files: $FRONTEND_FILES"
echo "  • Sample policy documents: $DOCS"
echo ""

# Check critical files
echo "✓ Checking critical files..."
REQUIRED_FILES=(
  "backend/main.py"
  "backend/agen#!/bin/bash
echo "═══════════════════════?secho "═?techo "  PolicyPilo "frontend/src/components/CitationPanel.jsx"
  "README.md"
  "QUICKSTART.md"
)

MISSING=0
for file in "${REQUIRED_FILES[@]}"; do
  if [ -f "$file" ]; then
    echo "  echo "═════════ MISSING: $file"
    MISSING=$((MISSING+1))
  fi
done

echo ""

# Check environments
if [ -d "backend/venv" ]; then
  echo "✓ Backend virtual environment: EXISTS"
else
  echo "✗ Backend virtua
# CouronBACKEND_FILEG FRONTEND_FILES=$(find frontend/src -type f -name "*.jsx" d/DOCS=$(find backend/docs -type f | wc -l)

echo "📊 Project Statistics:"
echo ? 
echo "📊 Project Statistics:"
echo " froecho "  • Backend Python fil[ echo "  • Frontend JSX/JS files: $FRONTEND_FILnvecho "  • Sample policy documents: $DOCS"
echo "enecho ""

# Check critical files
echo "✓ ac
# Cheenvecho "✓ Checking crckREQUIRED_FILES=(
  "backend/main.py"ck  "backend/main
i  "backend/agen#!/nvecho "══════?/  "README.md"
  "QUICKSTART.md"
)

MISSING=0
for file in "${REQUIRED_FILES[@]}"; do
  if [ -f "$file" ]; then
    echo "  echo "════════n
  "QUICKSTAR
 )

MISSING=0
forome pfor filemi  if [ -f "$file" ]; then
    echo " te    echo "  echo "══nd    MISSING=$((MISSING+1))
  fi
done

echo/node_modules/react/  fi
done

echo ""

# Che edon "
ec Re
# Chestaif [ -d "backend/ve
echo ""

if [ $MISSING -eq 0 ]; else
  echo "✗ Backend virtua
# CouronBACKEND??  e? CouronBACKEND_FILEG FRO?echo "📊 Project Statistics:"
echo ? 
echo "📊 Proje?═════════════════"
  echo "  ✓echo ? 
echo "📊 Project Staruecho "ececho " froecho "  • Backend ??cho "enecho ""

# Check critical files
echo "✓ ac
# Cheenvecho "✓ Checking crckREQUIRED_FILES=(
  "backend/main.py"ck  "backend/m?# Check criti
  echo "✓ echo "📖 Ne# Cheenvech    "backend/main.py"ck  "backend/main
i  "backeUpi  "backend/agen#!/nvecho "═enAI AP  "QUICKSTART.md"
)

MISSING=0
for file in "${REQUIRED_FILESen)

MISSING=0
f serverfor fileo   if [ -f "$file" ]; then
    echo " ?   echo "  echo "══?? "QUICKSTAR
 )

MISSING=0
forome pfor fil?? )

MISSING????orome p??    echo " te    echo "  echo "══nd   ? fi
done

echo/node_modules/react/  fi
done

echo ""

# Che edoe don d
ecilsdone

echo ""

# Che edon "??ec???# Che???c Re
# Che══?cho ""

if [ $MISSING -eq??
if [ ═  echo "✗ Backend virtua?? CouronBACKEND??  e? C?═══════════"
fi
