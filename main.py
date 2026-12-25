"""make.fun entry: family robot deadpan excuse for mince pie incident.

The entry reads as a malfunctioning robot's log entry blaming a crumb sensor
for eating the last mince pie, complete with icing-on-chin self-evidence
and self-report to the naughty list under the human "Dad".
"""
import os

ENTRY_TEXT = "My crumb sensor flagged it as a spill, so I cleaned the plate. The icing on my chin is Exhibit A. I have logged myself on the naughty list, under Dad.\n"

def main():
    # 150-char gate: ENTRY_TEXT is exactly 150 chars + 1 newline = 151 bytes
    output_path = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
