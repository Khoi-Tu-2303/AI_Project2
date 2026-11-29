# Griductive Solver — Mã nguồn dự án (Source)

Hệ thống giải bài toán suy luận logic **Griductive** bằng logic mệnh đề, mã hóa chuẩn hội (CNF) và bộ giải DPLL SAT tự cài đặt (CSC14003 - Cơ sở Trí tuệ Nhân tạo).

---

## 1. Yêu cầu môi trường

- **Ngôn ngữ:** Python >= 3.11 (chỉ sử dụng thư viện chuẩn cho toàn bộ phần lõi và giao diện; không yêu cầu thư viện cài đặt ngoài lúc chạy).
- **Hệ điều hành:** Windows, Linux, macOS.
- **Kiểm thử (tùy chọn):** `pytest>=8.0.0` (được liệt kê trong `requirements-dev.txt`).

```bash
# Tạo và kích hoạt môi trường ảo (khuyến nghị)
python -m venv .venv
.\.venv\Scripts\Activate.ps1       # Windows PowerShell
# source .venv/bin/activate        # Linux / macOS

# Cài đặt công cụ kiểm thử (nếu chạy pytest)
pip install -r Source/requirements-dev.txt
```

---

## 2. Cấu trúc thư mục mã nguồn

```text
Source/
├── main.py                      # Điểm khởi chạy chính (Web UI mặc định, hỗ trợ --desktop)
├── requirements.txt             # Thư viện phụ thuộc lúc chạy (trống — thuần thư viện chuẩn)
├── requirements-dev.txt         # Thư viện phục vụ chạy kiểm thử (pytest)
├── README.md                    # Tài liệu hướng dẫn cài đặt, khởi chạy và kiểm thử
├── common/                      # Kiểu dữ liệu bất biến, ngoại lệ, giao thức, vùng hình học và đọc/kiểm định JSON
│   ├── errors.py
│   ├── manifest_io.py
│   ├── protocols.py
│   ├── puzzle_io.py
│   ├── regions.py
│   ├── types.py
│   └── validation.py
├── engine/                      # Lõi xử lý trò chơi và cổng giao tiếp công khai bảo vệ dữ liệu ẩn
│   ├── game_engine.py
│   └── public_port.py
├── logic/                       # Ánh xạ biến, mã hóa CNF, đánh giá ngữ nghĩa, bộ giải DPLL và phân loại hệ quả
│   ├── dpll.py
│   ├── encoder.py
│   ├── entailment.py
│   ├── evaluator.py
│   └── varmap.py
├── agent/                       # Tác tử suy luận logic không đoán mò và kiểm tra tính duy nhất của nghiệm
│   ├── logic_agent.py
│   └── uniqueness.py
├── gui/                         # Giao diện Web Tiếng Việt, giao diện Desktop Tkinter và trình dịch lời khai
│   ├── app.py
│   ├── clue_formatter.py
│   ├── controller.py
│   ├── theme.py
│   ├── web_server.py
│   └── web/
│       ├── index.html
│       ├── styles.css
│       ├── app.js
│       └── assets/images/
├── puzzles/                     # Danh mục index.json và 10 hồ sơ câu đố chuẩn (JSON Schema v2)
│   ├── index.json
│   └── examples/
│       ├── 3x3_chain.json
│       ├── 3x3_classic.json
│       ├── 3x3_extensions.json
│       ├── 3x3_stuck.json
│       ├── 3x3_multi.json
│       ├── 3x3_inconsistent.json
│       ├── 4x4_detective.json
│       ├── 4x4_crossfire.json
│       ├── 5x5_mastermind.json
│       └── 5x5_syndicate.json
├── experiments/                 # Kịch bản đo kiểm tự động 6 chỉ số và kết quả thực nghiệm
│   ├── run_experiments.py
│   ├── benchmark_results.json
│   └── benchmark_table.md
├── tests/                       # Bộ kiểm thử đơn vị và kiểm thử tích hợp (pytest)
│   ├── conftest.py
│   ├── oracles.py
│   └── test_*.py
└── tools/                       # Công cụ chạy nghiệm thu toàn hệ thống
    ├── integration_runner.py
    └── verify_project.py
```

---

## 3. Hướng dẫn khởi chạy ứng dụng

Từ thư mục gốc dự án hoặc từ bên trong `Source/`:

```bash
# Khởi chạy Giao diện Web Tiếng Việt (tự động mở trình duyệt tại http://127.0.0.1:8080)
python Source/main.py

# Hoặc chạy từ bên trong thư mục Source/
cd Source
python main.py

# Các tùy chọn dòng lệnh khác:
python main.py --port 8080                                   # Đổi cổng Web Server
python main.py --puzzle puzzles/examples/4x4_detective.json  # Mở sẵn một hồ sơ cụ thể
python main.py --desktop                                     # Mở giao diện Tkinter Desktop
```

---

## 4. Chạy kiểm thử và thực nghiệm

Tất cả các lệnh bên dưới được chạy từ bên trong thư mục `Source/`:

```bash
cd Source

# 1. Chạy toàn bộ bộ kiểm thử tự động
python -m pytest tests -v

# 2. Chạy bộ kiểm tra nghiệm thu tích hợp toàn hệ thống
python -m tools.verify_project --scope all --require-real --output ../verification

# 3. Chạy lại kịch bản đo đạc thực nghiệm trên 10 hồ sơ câu đố
python -m experiments.run_experiments
```
