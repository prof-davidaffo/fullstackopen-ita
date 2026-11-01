#!/bin/sh
# Merge English course Markdown without requiring Node.js or a site build.
set -eu

usage() {
  printf 'Usage: %s [output.md]\n' "$0"
  printf 'Default: fullstackopen-en.md in the repository root.\n'
}

if [ "${1:-}" = '--help' ] || [ "${1:-}" = '-h' ]; then
  usage
  exit 0
fi
if [ "$#" -gt 1 ]; then
  usage >&2
  exit 1
fi

repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
output=${1:-"$repo_dir/fullstackopen-en.md"}
# Resolve the destination before switching to the repository directory.
output_dir=$(CDPATH= cd -- "$(dirname -- "$output")" && pwd)
output="$output_dir/$(basename -- "$output")"
case "$output" in
  "$repo_dir/src/content/"*)
    printf 'Error: choose an output outside src/content.\n' >&2
    exit 1
    ;;
esac
if [ -d "$output" ]; then
  printf 'Error: output is a directory: %s\n' "$output" >&2
  exit 1
fi

cd -- "$repo_dir"
temp_dir=$(mktemp -d "$output_dir/.export-ai-source.XXXXXX")
trap 'rm -rf -- "$temp_dir"' 0
trap 'exit 1' HUP INT TERM

find src/content -type f -path '*/en/*.md' ! -path 'src/content/sqlite/*' > "$temp_dir/unsorted"
# Numeric part ordering (0, 1, ..., 14), followed by SQLite variants.
LC_ALL=C sort -t / -k3,3n -k3,3 -k5,5 "$temp_dir/unsorted" > "$temp_dir/files"
if [ -d src/content/sqlite ]; then
  find src/content/sqlite -type f -path '*/en/*.md' > "$temp_dir/sqlite"
  LC_ALL=C sort "$temp_dir/sqlite" >> "$temp_dir/files"
fi
if [ ! -s "$temp_dir/files" ]; then
  printf 'Error: no English Markdown files found.\n' >&2
  exit 1
fi

count=$(wc -l < "$temp_dir/files" | tr -d ' ')
{
  printf '# Full Stack Open — English source material\n\n'
  printf 'Combined English Markdown files: %s.\n\n' "$count"
  printf 'Source: https://github.com/prof-davidaffo/fullstackopen-ita\n\n'
  printf 'Based on the University of Helsinki Full Stack Open course by Matti Luukkainen and contributors.\n'
  printf 'License: Creative Commons BY-NC-SA 3.0; see LICENSE in the source repository.\n\n'
  printf 'Includes all English Markdown under src/content, including original and SQLite variants.\n'
  printf 'Source paths identify each document; original frontmatter, code and HTML are preserved.\n'
  printf 'Images, linked resources and pages stored in other formats are not embedded.\n'
  while IFS= read -r file; do
    printf '\n\n---\n\n# Source: %s\n\n' "$file"
    cat -- "$file"
    printf '\n'
  done < "$temp_dir/files"
} > "$temp_dir/combined.md"

mv -- "$temp_dir/combined.md" "$output"
printf 'Exported %s Markdown files to %s\n' "$count" "$output"
