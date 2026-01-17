
import os

input_path = r"d:\git\quranai\quran_corpus.txt"
output_path = r"d:\git\quranai\quran_morphology.tsv"

print(f"Reading from {input_path}")
print(f"Writing to {output_path}")

try:
    with open(input_path, 'r', encoding='utf-8') as fin, open(output_path, 'w', encoding='utf-8', newline='\n') as fout:
        p = False
        count = 0
        for line in fin:
            if not p and line.startswith("LOCATION\t"):
                p = True
            
            if p:
                fout.write(line)
                count += 1
                
    print(f"Successfully wrote {count} lines to {output_path}")

except Exception as e:
    print(f"Error: {e}")
