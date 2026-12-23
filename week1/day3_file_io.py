import csv
import json
import logging

logging.basicConfig(
    filename="week1/day3_data/pipeline.log",
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def clean_student_csv(filepath):
    clean_records = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as f:
        reader =csv.DictReader(f)
        for row in reader:
            try:
                age = int(row["age"])
                gpa = float(row["gpa"])
                if not (15<= age <= 100):
                    raise ValueError(f"Age {age} out of range")
                if not (0.0 <= gpa <= 4.0):
                    raise ValueError(f"GPA {gpa} out of range")
                clean_records.append({
                    "name" : row["name"],
                    "age" : age,
                    "gpa" : gpa,
                    "city" : row["city"]
                })
            except ValueError as e:
                logging.warning(f"skipping invalid row :{row} | Reason: {e}")    
                
            
    return clean_records    
def save_to_json(clean_data, output_path):
    with open(output_path, mode="w", encoding="utf-8") as f:
        json.dump(clean_data, f, indent=4)  
records = clean_student_csv("week1/day3_data/raw_students.csv") 
save_to_json(records, "week1/day3_data/clean_students.json")
print(records) 
