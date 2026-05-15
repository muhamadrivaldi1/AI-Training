import os
import shutil
import pandas as pd

# =========================
# PATH DATASET
# =========================
BASE_PATH = "dataset/Fruits by YOLO/Fruits by YOLO"

SPLITS = ["train", "valid", "test"]

for split in SPLITS:

    print(f"\nProcessing {split}...")

    split_path = os.path.join(BASE_PATH, split)

    # cari file csv
    csv_file = None

    for file in os.listdir(split_path):
        if file.endswith(".csv"):
            csv_file = os.path.join(split_path, file)
            break

    if csv_file is None:
        print(f"CSV not found in {split}")
        continue

    # baca csv
    df = pd.read_csv(csv_file)

    print(df.head())

    # ambil nama kolom
    columns = df.columns.tolist()

    print("Columns:", columns)

    # GANTI sesuai nama kolom CSV Anda
    image_col = columns[0]
    label_col = columns[1]

    # proses tiap row
    for _, row in df.iterrows():

        image_name = str(row[image_col])
        label = str(row[label_col])

        source_image = os.path.join(split_path, image_name)

        # folder class
        class_dir = os.path.join(split_path, label)

        os.makedirs(class_dir, exist_ok=True)

        destination_image = os.path.join(class_dir, image_name)

        # pindahkan gambar
        if os.path.exists(source_image):
            shutil.move(source_image, destination_image)

    print(f"{split} selesai.")