import os

ENTRY = "SARAH DONT TELL YOUR BROTHER I PUT $50 IN YOUR COAT FOR FIXING MY PHONE, HE GOT $20. WAIT CAN HE SEE THIS? MOM"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
