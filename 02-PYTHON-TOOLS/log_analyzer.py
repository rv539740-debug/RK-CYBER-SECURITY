import os

print("=" * 45)
print("       RK CYBER SECURITY")
print("       LOG ANALYZER")
print("=" * 45)

file_path = input("Enter log file path: ").strip().strip('"')

keywords = ["ERROR", "FAILED", "WARNING", "LOGIN"]

if not os.path.isfile(file_path):
    print("\nError: Log file not found!")

else:
    total_lines = 0
    findings = []

    with open(file_path, "r", encoding="utf-8", errors="replace") as file:
        for line_number, line in enumerate(file, start=1):
            total_lines += 1

            for keyword in keywords:
                if keyword in line.upper():
                    findings.append(
                        (line_number, keyword, line.strip())
                    )
                    break

    print("\nTotal Lines:", total_lines)
    print("Findings:", len(findings))

    for number, keyword, message in findings:
        print(f"\nLine {number} [{keyword}]")
        print(message)

    if not findings:
        print("\nNo matching keywords found.")

print("\nLog analysis completed.")
