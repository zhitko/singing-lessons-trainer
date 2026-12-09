#!/usr/bin/env bash
#
# convert_user_guide.sh — Convert Markdown docs under docs/ to DOCX and PDF
#
# Uses the pandoc/latex Docker image so no local pandoc or LaTeX is needed.
# Mermaid diagrams are rendered with mermaid-cli, then laid out the same way
# for both formats: native Word shapes in DOCX, vector PDF figures in PDF.
#
# Usage:
#   ./scripts/convert_user_guide.sh              # convert all docs/*.md to DOCX + PDF
#   ./scripts/convert_user_guide.sh --docx        # DOCX only
#   ./scripts/convert_user_guide.sh --pdf         # PDF only
#   ./scripts/convert_user_guide.sh docs/a.md     # convert only the named files
#   ./scripts/convert_user_guide.sh --help        # show this message
#
# Output (next to each source file):
#   docs/VocalTrainer_<version>_<name>.docx
#   docs/VocalTrainer_<version>_<name>.pdf
# Version comes from project(vocal-trainer VERSION ...) in CMakeLists.txt.
#
# Requirements:
#   - Docker (or Podman with docker-compatible alias)
#   - Host fonts with Cyrillic coverage for PDF / Mermaid (DejaVu under
#     /usr/share/fonts/truetype/dejavu, typical on Linux)
#   - Host CJK fonts for Chinese examples in PDF (Noto CJK under
#     /usr/share/fonts/opentype/noto, or Droid Sans Fallback). Override
#     with CJK_FONTS_DIR.
#   - The docs/screenshots/ directory may contain PNG files referenced
#     in the markdown; they will be embedded if present.
#
# Notes:
#   - Mermaid blocks become native Word shapes in DOCX (click a box to edit text).
#   - PDF uses the same layout as vector figures (via Inkscape).
#   - screenshots/README.md is skipped (asset index, not a guide).
#   - PDF uses LuaLaTeX so missing Han glyphs fall back to Noto Serif CJK SC.
#   - Pandoc's DOCX --toc is an empty Word field until Word updates it; the
#     script fills it with heading hyperlinks so LibreOffice shows a real TOC.
#   - Russian sources (*_ru.md) use TOC title "Содержание"; others use
#     "Table of Contents".

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

DOCS_DIR="$PROJECT_DIR/docs"
CACHE_ROOT="$DOCS_DIR/.convert_cache"
APP_NAME="VocalTrainer"
VERSION="$(sed -n 's/^project(.*VERSION[[:space:]]\([0-9][.0-9]*\).*/\1/p' "$PROJECT_DIR/CMakeLists.txt" | head -1)"
[[ -n "$VERSION" ]] || VERSION="0"
DOCKER_IMAGE="pandoc/latex:latest"
MERMAID_IMAGE="minlag/mermaid-cli:latest"
# Host DejaVu fonts (Latin + Cyrillic). Override with FONTS_DIR if needed.
HOST_FONTS_DIR="${FONTS_DIR:-/usr/share/fonts/truetype/dejavu}"
# Host CJK fonts (Han). Override with CJK_FONTS_DIR if needed.
HOST_CJK_FONTS_DIR="${CJK_FONTS_DIR:-/usr/share/fonts/opentype/noto}"
HOST_DROID_FONTS_DIR="${DROID_FONTS_DIR:-/usr/share/fonts/truetype/droid}"
MERMAID_CONFIG="$SCRIPT_DIR/mermaid.json"
PREPROCESS_PY="$SCRIPT_DIR/mermaid_preprocess.py"

do_docx=false
do_pdf=false
REQUESTED_FILES=()

usage() {
    sed -n '3,39p' "$0"
    exit 0
}

# --- Parse arguments ---
if [[ $# -eq 0 ]]; then
    do_docx=true
    do_pdf=true
else
    for arg in "$@"; do
        case "$arg" in
            --docx) do_docx=true ;;
            --pdf)  do_pdf=true  ;;
            --help) usage        ;;
            -*)
                echo "Unknown option: $arg"
                usage
                ;;
            *)
                REQUESTED_FILES+=("$arg")
                ;;
        esac
    done
    if ! $do_docx && ! $do_pdf; then
        do_docx=true
        do_pdf=true
    fi
fi

# --- Pre-flight checks ---
if ! command -v docker &>/dev/null; then
    echo "Error: docker is not installed or not in PATH."
    exit 1
fi

if $do_pdf && ! command -v inkscape &>/dev/null; then
    echo "Error: inkscape is required for PDF diagrams (same layout as Word)."
    echo "Install inkscape, or convert with --docx only."
    exit 1
fi

if [[ ! -d "$DOCS_DIR" ]]; then
    echo "Error: docs directory not found: $DOCS_DIR"
    exit 1
fi

if [[ ${#REQUESTED_FILES[@]} -gt 0 ]]; then
    MD_FILES=()
    for f in "${REQUESTED_FILES[@]}"; do
        if [[ -f "$f" ]]; then
            MD_FILES+=("$(cd "$(dirname "$f")" && pwd)/$(basename "$f")")
        elif [[ -f "$DOCS_DIR/$f" ]]; then
            MD_FILES+=("$DOCS_DIR/$f")
        else
            echo "Error: Markdown file not found: $f"
            exit 1
        fi
    done
else
    mapfile -t MD_FILES < <(
        find "$DOCS_DIR" -type f -name '*.md' ! -path '*/screenshots/*' ! -path '*/.convert_cache/*' | sort
    )
fi

if [[ ${#MD_FILES[@]} -eq 0 ]]; then
    echo "Error: no Markdown files found under $DOCS_DIR"
    exit 1
fi

ensure_image() {
    local image="$1"
    if ! docker image inspect "$image" &>/dev/null; then
        echo "Pulling Docker image $image ..."
        docker pull "$image"
    fi
}

ensure_image "$DOCKER_IMAGE"
ensure_image "$MERMAID_IMAGE"

if [[ ! -d "$HOST_FONTS_DIR" ]]; then
    echo "Error: DejaVu fonts not found: $HOST_FONTS_DIR"
    echo "Install fonts-dejavu-core (Debian/Ubuntu) or set FONTS_DIR to a DejaVu folder."
    exit 1
fi

# Title from the first AT1, otherwise the file stem.
doc_title() {
    local md="$1"
    local title
    title="$(grep -m1 -E '^# ' "$md" | sed 's/^# //')" || true
    if [[ -z "${title:-}" ]]; then
        title="$(basename "$md" .md)"
    fi
    printf '%s' "$title"
}

# Extra docker -v mounts for PDF fonts (also reused so DOCX sees same fonts if needed).
DOCKER_FONT_MOUNTS=( -v "$HOST_FONTS_DIR:/usr/share/fonts/truetype/dejavu:ro" )
if [[ -d "$HOST_CJK_FONTS_DIR" ]]; then
    DOCKER_FONT_MOUNTS+=( -v "$HOST_CJK_FONTS_DIR:/usr/share/fonts/opentype/noto:ro" )
fi
if [[ -d "$HOST_DROID_FONTS_DIR" ]]; then
    DOCKER_FONT_MOUNTS+=( -v "$HOST_DROID_FONTS_DIR:/usr/share/fonts/truetype/droid:ro" )
fi

# Preprocess Mermaid → images; prints path to processed markdown.
preprocess_md() {
    local md_abs="$1"
    local stem="$2"
    local fmt="$3"
    local out_dir="$CACHE_ROOT/$stem-$fmt"

    rm -rf "$out_dir"
    mkdir -p "$out_dir"

    if ! grep -q '^```mermaid' "$md_abs"; then
        # No diagrams: point pandoc at the original file via a thin wrapper dir.
        cp "$md_abs" "$out_dir/input.md"
        printf '%s' "$out_dir/input.md"
        return
    fi

    python3 "$PREPROCESS_PY" "$md_abs" \
        --out-dir "$out_dir" \
        --format "$fmt" \
        --config "$MERMAID_CONFIG" \
        --fonts-dir "$HOST_FONTS_DIR"
}

# systemd's cgroup driver sometimes drops the dbus call when many containers
# start at once ("Message recipient disconnected from message bus"). Retry
# only that failure; a real pandoc error should surface immediately.
docker_run() {
    local attempt=1
    local max=4
    local delay=3
    local status log

    while true; do
        log="$(mktemp)"
        if docker "$@" 2> >(tee "$log" >&2); then
            rm -f "$log"
            return 0
        else
            status=$?
        fi
        if (( attempt >= max )) || ! grep -qE 'Message recipient disconnected|unable to apply cgroup|failed to create shim' "$log"; then
            rm -f "$log"
            return "$status"
        fi
        rm -f "$log"
        echo "  Docker cgroup setup failed; retrying in ${delay}s (attempt $((attempt + 1))/$max) ..." >&2
        sleep "$delay"
        attempt=$((attempt + 1))
        delay=$((delay * 2))
    done
}

# --- Helper: run pandoc inside the container ---
# md_abs: processed markdown (often under .convert_cache)
# cache_dir: directory containing that markdown + diagram images
run_pandoc() {
    local md_abs="$1"
    local cache_dir="$2"
    local outfile_rel="$3"
    local title="$4"
    local toc_title="$5"
    shift 5

    local md_name
    md_name="$(basename "$md_abs")"

    docker_run run --rm \
        --user "$(id -u):$(id -g)" \
        -e HOME=/tmp \
        -e XDG_CACHE_HOME=/tmp/.cache \
        -v "$DOCS_DIR:/data:rw" \
        -v "$cache_dir:/cache:ro" \
        -v "$SCRIPT_DIR:/scripts:ro" \
        "${DOCKER_FONT_MOUNTS[@]}" \
        --entrypoint sh \
        "$DOCKER_IMAGE" \
        -c 'mkdir -p /tmp/.cache/fontconfig && fc-cache -f >/dev/null 2>&1; exec pandoc "$@"' \
        -- \
        "/cache/$md_name" \
            --from markdown \
            --resource-path "/cache:/data" \
            --lua-filter "/scripts/scale_images.lua" \
            --lua-filter "/scripts/wrap_tables.lua" \
            --toc \
            --toc-depth=3 \
            --metadata "title=$title" \
            --metadata "toc-title=$toc_title" \
            -o "/data/$outfile_rel" \
            "$@"
}

# docs/quick_guide_ru.md -> VocalTrainer_0.1.0_quick_guide_ru.pdf
output_rel() {
    local stem="$1"
    local ext="$2"
    local dir base
    dir="$(dirname "$stem")"
    base="$(basename "$stem")"
    if [[ "$dir" == "." ]]; then
        printf '%s' "${APP_NAME}_${VERSION}_${base}.${ext}"
    else
        printf '%s' "${dir}/${APP_NAME}_${VERSION}_${base}.${ext}"
    fi
}

echo "Found ${#MD_FILES[@]} Markdown file(s) under docs/"
echo "Output prefix: ${APP_NAME}_${VERSION}_"

for md in "${MD_FILES[@]}"; do
    rel="${md#"$DOCS_DIR"/}"
    stem="${rel%.md}"
    # Flatten nested paths for cache dir names
    stem_safe="${stem//\//__}"
    title="$(doc_title "$md")"
    toc_title="Table of Contents"
    if [[ "$rel" == *_ru.md ]]; then
        toc_title="Содержание"
    fi
    docx_rel="$(output_rel "$stem" docx)"
    pdf_rel="$(output_rel "$stem" pdf)"

    echo ""
    echo "==> $rel"

    if $do_docx; then
        echo "  Preparing Mermaid diagrams (SVG for Word) ..."
        docx_md="$(preprocess_md "$md" "$stem_safe" svg)"
        docx_cache="$(dirname "$docx_md")"
        echo "  Converting to DOCX ..."
        run_pandoc "$docx_md" "$docx_cache" "$docx_rel" "$title" "$toc_title" --to docx
        echo "  Converting diagrams to native Word shapes ..."
        python3 "$SCRIPT_DIR/mermaid_to_word.py" "$DOCS_DIR/$docx_rel" --svg-dir "$docx_cache"
        echo "  Filling table of contents ..."
        python3 "$SCRIPT_DIR/populate_docx_toc.py" "$DOCS_DIR/$docx_rel" --toc-depth 3 --toc-title "$toc_title"
        if [[ "$docx_rel" != "${stem}.docx" ]]; then
            rm -f "$DOCS_DIR/${stem}.docx"
        fi
        echo "  -> $DOCS_DIR/$docx_rel"
    fi

    if $do_pdf; then
        echo "  Preparing diagrams (same layout as Word, vector PDF) ..."
        pdf_md="$(preprocess_md "$md" "$stem_safe" pdf)"
        pdf_cache="$(dirname "$pdf_md")"
        echo "  Converting to PDF ..."
        run_pandoc "$pdf_md" "$pdf_cache" "$pdf_rel" "$title" "$toc_title" \
            --to pdf \
            --pdf-engine=lualatex \
            -V mainfont="DejaVu Serif" \
            -V sansfont="DejaVu Sans" \
            -V monofont="DejaVu Sans Mono" \
            -V fontsize=11pt \
            -V geometry:margin=1in \
            -V colorlinks=true \
            -V linkcolor=blue \
            --include-in-header="/scripts/pdf_header.tex"
        if [[ "$pdf_rel" != "${stem}.pdf" ]]; then
            rm -f "$DOCS_DIR/${stem}.pdf"
        fi
        echo "  -> $DOCS_DIR/$pdf_rel"
    fi
done

echo ""
echo "Done."
echo "Tip: In Word, click a diagram box to edit its text; ungroup to move nodes."
