import json
import argparse

def read_json(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)
        return data
    

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple JSON Reader CLI")

    parser.add_argument("--file", required=True, help="Path to JSON file")

    args = parser.parse_args()

    result = read_json(args.file)

    print("JSON Data:")
    print(result)    