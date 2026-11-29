# Kịch Bản Quay Video Demo: Hồ Sơ Logic — Griductive (~5 Phút)

> **Phong cách:** Tự nhiên, cuốn hút như một video review & chơi thử game thực tế, đồng thời vẫn lồng ghép trọn vẹn các tính năng AI/SAT của đồ án.

---

## Chuẩn bị trước khi bấm quay

1. Mở terminal tại thư mục gốc `AI_Project2`, chuẩn bị sẵn lệnh `python Source/main.py`.
2. Nếu muốn đặt lại tiến độ về `0/6 vụ án chuẩn` và cấp bậc `THÁM TỬ TẬP SỰ`, mở DevTools Console trong trình duyệt và chạy `localStorage.clear(); location.reload()`.
3. Bật âm thanh hệ thống vừa phải để thu được tiếng lật giấy, gõ phím và đóng dấu.
4. Thu gọn thanh bookmark/tab thừa để khung hình trình duyệt gọn đẹp.

---

## Phần 1: Mở đầu & Không gian phòng Thám tử (00:00 – 00:45)

### Thao tác trên màn hình
- Chạy lệnh `python Source/main.py` để tự động mở giao diện Web tại `http://127.0.0.1:8080`.
- Ở **Màn hình 1 (Trạm Chỉ Huy Trinh Thám)**: rê chuột nhẹ quanh màn hình để thấy hiệu ứng đèn bàn và hạt bụi, bấm thử **Đổi giao diện** qua lại giữa *Đêm Trinh Thám* và *Hồ Sơ Cổ Điển*.
- Bấm mở hộp thoại **Luật chơi & SAT**.

### Lời thuyết minh
> Xin chào thầy và các bạn. Hôm nay mình sẽ dẫn mọi người trải nghiệm sản phẩm Đồ án 2 môn Cơ sở Trí tuệ Nhân tạo của nhóm: **Hồ Sơ Logic — Griductive** — một tựa game phá án suy luận logic theo phong cách trinh thám cổ điển, được vận hành hoàn toàn bằng phép phản chứng và bộ giải DPLL SAT do nhóm tự xây dựng.
>
> Toàn bộ phần lõi thuật toán lẫn giao diện Web Tiếng Việt đều viết thuần bằng thư viện chuẩn Python 3.11+, không dùng thêm thư viện giải SAT nào từ bên ngoài. Khi khởi chạy chương trình, game sẽ tự động bật lên ngay trên trình duyệt.
>
> Vừa vào màn hình chính là mình đã thấy ngay không khí văn phòng thám tử với ánh đèn bàn và hiệu ứng âm thanh tổng hợp khá bắt tai. Ở đây mình có thể đổi qua lại giữa hai giao diện là *Đêm Trinh Thám* và *Hồ Sơ Cổ Điển*, cũng như theo dõi cấp bậc thám tử của mình tăng dần khi phá xong từng vụ án trong 6 án lệ chuẩn.
>
> Trước khi vào game, mình mở nhanh phần **Luật chơi và SAT** cho mọi người dễ hình dung cách trò chơi hoạt động. Luật rất gọn: mỗi ô nhân vật trên bàn cờ sẽ mang hai khả năng là Thủ phạm hoặc Vô tội. Tất cả lời khai đã lộ đều là sự thật chắc chắn. Hệ thống sẽ biến các lời khai đó thành dữ kiện logic, và muốn khẳng định một người là Thủ phạm hay Vô tội thì phải chứng minh được rằng giả sử ngược lại sẽ gây ra mâu thuẫn với những gì ta đang có trong tay.

---

## Phần 2: Khám phá Kho Hồ Sơ Vụ Án (00:45 – 01:30)

### Thao tác trên màn hình
- Đóng hộp thoại Luật chơi, bấm **KHO LƯU TRỮ HỒ SƠ VỤ ÁN** để vào **Màn hình 2**.
- Lướt chuột qua các tab lọc: *6 Hồ Sơ Chuẩn*, *Cấp độ 3×3*, *4×4*, *5×5*, và *Kiểm thử biên AI*. Chỉ nhẹ chuột vào nút **Tải File JSON**.
- Bấm mở **HỒ SƠ #01: Đêm Gala Thượng Lưu (3×3)**.

### Lời thuyết minh
> Bây giờ mình sẽ ghé qua **Kho Lưu Trữ Hồ Sơ Vụ Án**. Trong này nhóm chuẩn bị sẵn 10 màn chơi: có 6 vụ án chính thức đi từ bàn 3×3 khởi động, lên 4×4 rồi tới đại án 5×5 với tận 25 nghi phạm; cộng thêm 4 màn kiểm thử đặc biệt để test những tình huống oái oăm như thiếu dữ kiện, đa nghiệm hay lời khai tự mâu thuẫn.
>
> Điểm làm cho bộ 6 hồ sơ này khá "khoai" và thú vị là mỗi ván đều chỉ mở sẵn **duy nhất 1 người ban đầu**, không cho sẵn những câu chỉ điểm quá dễ. Thay vào đó, người chơi sẽ phải xâu chuỗi 8 kiểu manh mối khác nhau như nói hai người cùng phe, khác phe, đếm đúng số thủ phạm, nhiều nhất, ít nhất, tính chẵn lẻ, hay thậm chí so sánh số thủ phạm giữa hai khu vực như hàng, cột hoặc các ô xung quanh.
>
> Ngoài ra, nếu muốn tự chế màn chơi hoặc nạp bộ đề mới, mọi người chỉ cần bấm **Tải File JSON** hoặc kéo thả thẳng file vào màn hình là chơi được luôn. Giờ mình sẽ mở thử **Án lệ #01: Đêm Gala Thượng Lưu** để vào việc nhé.

---

## Phần 3: Chơi thử bằng tay & Test "nhân phẩm" (01:30 – 02:55)

### Thao tác trên màn hình
- Rê chuột lên thước **CỘT A** và **HÀNG 1** để thấy hiệu ứng soi trục.
- Bấm **Soi vùng lời khai** trên thẻ **Hải (B2 — Thủ phạm)**.
- Nhấp chuột phải lên 1 thẻ chưa mở để minh họa **Ghi chú nháp (`? Vô tội` / `? Thủ phạm`)**, rồi nhấp phải tiếp để xóa.
- Thử bấm liều nút **Thủ phạm** ở ô **An (A1)** khi chưa đủ dữ kiện -> thẻ rung đỏ từ chối.
- Quay sang ô **Châu (C1)**: thử bấm nhầm **Thủ phạm** -> báo mâu thuẫn; sau đó bấm đúng **Vô tội** -> thẻ lật mở kèm lời khai mới.

### Lời thuyết minh
> Đây là bàn điều tra chính của game. Bên trái là lưới các nghi phạm kèm thước tọa độ hàng và cột — rê chuột lên chữ A hay số 1 là nó sáng rực cả dãy để mình đỡ nhìn nhầm. Bên phải là cuốn **Sổ tay suy luận** ghi lại mọi bước phá án theo thời gian thực.
>
> Toàn bộ đáp án ẩn và lời khai chưa mở đều được giữ kín ở tầng lõi, nên cả người chơi lẫn AI chỉ được nhìn thấy đúng những gì đang lật trên bàn thôi.
>
> Mở màn vụ này mình chỉ biết mỗi **Hải ở B2** là Thủ phạm. Bấm nút **Soi vùng lời khai** trên thẻ của Hải, game khoanh sáng ngay ba người là **Châu (C1)**, **Gia (A2)** và **Hải (B2)** kèm câu khai: *"Trong số Châu, Gia và Hải có nhiều nhất 1 thủ phạm"*. Nếu muốn tính nháp trước cho đỡ quên, mình có thể chuột phải vào mấy thẻ úp để đánh dấu tạm như thế này.
>
> Khoan, giờ mình thử "test nhân phẩm" bấm đại vào **An ở A1** chọn là Thủ phạm xem game phản ứng sao nhé. À, mặc dù trong kịch bản thật của vụ án này An đúng là thủ phạm luôn đấy, nhưng game vẫn lập tức rung thẻ từ chối ngay, vì tới lúc này chưa hề có dữ kiện nào ràng buộc tới An cả — trò này không cho ăn may đâu!
>
> Quay lại suy luận đàng hoàng: trong bộ ba C1, A2, B2 có tối đa 1 thủ phạm mà Hải ở B2 đã nhận tội rồi, thì chắc chắn **Châu ở C1** phải Vô tội. Nếu mình cố tình bấm nhầm Châu là Thủ phạm, hệ thống cũng cảnh báo ngay là mâu thuẫn trực tiếp với lời khai. Còn khi chọn đúng **Vô tội**, thẻ sẽ lật mở cái cạch rất đã tai và hé lộ thêm manh mối mới từ Châu để mình lần tiếp.

---

## Phần 4: Trải nghiệm trợ thủ AI & Phá đại án 5×5 (02:55 – 04:15)

### Thao tác trên màn hình
- Dùng menu chọn nhanh vụ án ở góc trên bên trái để chuyển sang **HỒ SƠ #02: Chuyến Tàu Đêm Phương Đông (3×3)**.
- Bấm nút **Gợi ý** -> ô đầu tiên đủ chứng cứ sáng huy hiệu **AI GỢI Ý**.
- Bấm **Giải 1 bước**, sau đó bấm **Tự động phá án** (để tốc độ *Vừa*).
- Khi bảng tổng kết hiện lên, bấm **Xem lại bàn cờ**.
- Bấm **Soi vùng lời khai** trên thẻ **A1 (Bình)** để minh họa lời khai so sánh 2 vùng tô 3 màu: **Vế trái**, **Vế phải** và **Giao nhau** tại B1.
- Mở mục **Xem chứng minh công thức & số liệu DPLL** trong Sổ tay suy luận, bấm tua qua 1–2 bước hoặc bấm **Phát lại**.
- Bấm nút **`... CNF`** ở góc trên bên phải để mở **Bảng Thống Kê Thực Nghiệm**, lướt nhanh các chỉ số rồi đóng lại.
- Chọn **HỒ SƠ #06: Mạng Lưới Sòng Bạc Ngầm (5×5)**, đổi tốc độ sang **Nhanh** và bấm **Tự động phá án** để AI tự phá án 25 ô.

### Lời thuyết minh
> Bây giờ mình đổi gió sang **Hồ sơ #02: Chuyến Tàu Đêm Phương Đông**, màn này có mấy câu đố nâng cao như đếm chẵn lẻ và so sánh hai vùng khá hack não.
>
> Lúc bí ý tưởng, mình có thể bấm **Gợi ý** ở thanh công cụ phía trên. AI sẽ tính nhanh xem người nào đã đủ chứng cứ để kết luận rồi gắn nhẹ một thẻ **AI GỢI Ý** lên đó, nhường quyền lật thẻ lại cho mình.
>
> Còn nếu muốn xem AI tự chơi thì bấm **Giải 1 bước**, hoặc bật luôn **Tự động phá án**. Mỗi lượt AI đều tự kiểm chứng logic rồi mới đóng dấu lật bài. Sau khi phá án xong, bấm **Xem lại bàn cờ** để soi kỹ hơn: ví dụ ở lời khai của Bình tại ô A1 so sánh số thủ phạm giữa Hàng 1 và Cột B, khi mình bấm soi vùng, game tự chia ba màu cực kỳ dễ nhìn cho **Vế trái**, **Vế phải** và ô **Giao nhau** ở B1.
>
> Nhìn sang **Sổ tay suy luận** bên phải, từng bước đều được giải thích bằng tiếng Việt tự nhiên, chỉ rõ dựa trên lời khai nào, và mình có thể tua từng bước hoặc bấm **Phát lại** để xem lại toàn bộ màn phá án. Ai tò mò phần thuật toán bên dưới chỉ cần mở mục **Xem chứng minh công thức và số liệu DPLL** là thấy ngay phép phản chứng, số lần lan truyền đơn vị, phân nhánh và quay lui.
>
> Mở thêm **Bảng Thống Kê Thực Nghiệm** ở góc phải thì có trọn bộ 6 nhóm chỉ số theo đúng yêu cầu đồ án, từ số biến chính, biến phụ, số mệnh đề CNF, số bước suy diễn cho tới thời gian chạy và nhật ký từng lượt.
>
> Giờ mình thử quất luôn màn trùm cuối **5×5: Mạng Lưới Sòng Bạc Ngầm** xem bộ giải chạy nhanh cỡ nào nhé. Vẫn là 25 nghi phạm và chỉ mở sẵn đúng 1 người ở D2. Mình chỉnh tốc độ **Nhanh** rồi bấm **Tự động phá án** — AI xử lý 24 bước lật liên hoàn qua hơn một nghìn mệnh đề mà tổng thời gian tính toán chỉ loanh quanh đâu đó khoảng một giây là sạch bóng bàn cờ.

---

## Phần 5: Thử các ca "oái oăm" & Kết thúc (04:15 – 05:00)

### Thao tác trên màn hình
- Từ menu chọn hồ sơ, mở mục *Bộ kiểm thử biên AI*: chọn **KIỂM THỬ #07: Manh Mối Bỏ Ngỏ (`3x3_stuck`)** -> bấm **Tự động phá án**.
- Tiếp tục chọn **KIỂM THỬ #09: Lời Khai Ngụy Tạo (`3x3_inconsistent`)** -> bấm **Gợi ý** (hoặc **Giải 1 bước**).
- Giữ màn hình gọn gàng để kết thúc.

### Lời thuyết minh
> Trước khi kết thúc, mình test nhanh hai màn kiểm thử đặc biệt trong kho để xem bộ giải xử lý tình huống bất thường ra sao.
>
> Đầu tiên là màn **Manh mối bỏ ngỏ**: AI giải được ngay ô B1 từ gợi ý mở đầu, nhưng tới đây thì các lời khai còn lại không đủ để khẳng định thêm ai nữa. Thay vì đánh liều chọn đại, hệ thống tự động dừng lại và báo **Tạm dừng suy diễn**.
>
> Còn ở màn **Lời khai ngụy tạo**: vừa mở màn lên đã thấy Hàng 1 có hai thủ phạm nhưng lời khai lại bảo Hàng 1 có tối đa 1 thủ phạm. Ngay lập tức hệ thống phát hiện dữ kiện bị đá nhau và cảnh báo **Lời khai mâu thuẫn** liền, không để chạy tiếp sai lệch.
>
> Ngoài trải nghiệm trên giao diện này, bên dưới hệ thống còn có công cụ tự kiểm tra xem một màn chơi có đúng một nghiệm duy nhất hay không, kèm bộ đo đạc hiệu năng tự động trên cả 10 hồ sơ.
>
> Vậy là mình đã đi hết một vòng trải nghiệm tựa game **Hồ Sơ Logic: Griductive** cùng các tính năng giải đố tự động của nhóm. Cảm ơn thầy và các bạn đã theo dõi đến hết video!
