import os
import sys
import papermill as pm

# -----------------------------
# 1. Thiết lập đường dẫn src
# -----------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_PATH = os.path.join(PROJECT_ROOT, "src")
sys.path.append(SRC_PATH)

# -----------------------------
# 2. Danh sách notebook pipeline
# -----------------------------
NOTEBOOKS = [
    "01_eda.ipynb",
    "02_preprocess_feature.ipynb",
    "03_mining_or_clustering.ipynb",
    "04_modeling.ipynb",
    "04b_semi_supervised.ipynb",
    "05_evaluation_report.ipynb",
]

INPUT_DIR = os.path.join(PROJECT_ROOT, "notebooks")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "outputs", "notebooks")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -----------------------------
# 3. Thực thi tuần tự bằng Papermill
# -----------------------------
for nb in NOTEBOOKS:
    input_path = os.path.join(INPUT_DIR, nb)
    output_path = os.path.join(OUTPUT_DIR, f"executed_{nb}")
    print(f"▶️ Running {nb} ...")
    pm.execute_notebook(
        input_path,
        output_path,
        kernel_name="tmdo_project"  # tên kernel conda bạn đang dùng
    )

print("🎉 Pipeline hoàn tất. Kết quả notebook đã lưu trong outputs/notebooks/")