# infinisense-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần) các
con số trong abstract [arXiv:2612.44183](https://arxiv.org/abs/2612.44183)
— *InfiniSense: Delivering the Visual Evidence a Question Names in
Long-Term Multimodal Memory* (Suozhao Ji và 8 đồng tác giả; nộp
28/12/2026). Chỉ đọc abstract; không tái lập thí nghiệm gốc. Mô hình đồ
chơi ghi rõ là đồ chơi.

## Abstract công bố gì

- Bộ nhớ đa phương thức dài hạn phải mang bằng chứng thị giác. Ngân sách
  bằng chứng cố định có thể đầy khung gần trùng của đúng phiên trước khi
  tới ảnh câu hỏi nêu tên, và ảnh giao có thể quá nhỏ để đọc chi tiết.
- InfiniSense coi ảnh đã lưu là bằng chứng địa chỉ hóa được: khóa truy
  xuất lập chỉ mục ảnh mà không giao, mỗi ảnh tính **1.024 token**, và
  **2 trong 12 slot ảnh** dành cho ảnh phiên đã rerank.
- Hai subagent con trỏ: **Locator** phân giải mỗi mục câu hỏi nêu tên tới
  tối đa một ảnh đã lưu và nối những ảnh chưa giao; **Zoomer** khoanh vùng
  chứa chi tiết, hệ thống nối bản crop phóng to từ pixel gốc. Cả hai chỉ
  trả định danh trong tập ứng viên đã cho hoặc box trên ảnh đã giao, nên
  mọi bổ sung kiểm được với pixel đã lưu.
- Cùng một model trả lời và judge cho mọi hệ: InfiniSense đạt **89,0 exact
  match** và **79,8 judged accuracy** trên MemEye, hơn **7,5** và **7,2
  điểm** so với baseline tốt nhất trong **8 baseline**; giữ hạng nhất dưới
  backbone thứ hai (**91,3** và **78,6**); đạt **89,7** trên Mem-Gallery.

Abstract không nêu: cỡ mẫu MemEye/Mem-Gallery, điểm từng baseline, biên
hạng nhất dưới backbone thứ hai, metric của 89,7 trên Mem-Gallery, crop
của Zoomer có tính slot/token không, hay khoảng tin cậy nào.

## Phát hiện kiểm chứng (Fraction chính xác)

1. **Ngân sách bằng chứng là 12.288 token, 1/6 bị khóa trước.** 12 slot ×
   1.024 = 12.288 token; 2 slot rerank dự trữ = đúng 1/6 ngân sách
   (2.048 token), còn 10 slot tự do (10.240 token). Abstract không nói
   crop Zoomer nối thêm có tính slot/token hay không — đồ chơi: nếu tính,
   3 crop ăn 1/4 ngân sách, 6 crop ăn một nửa, nên chi phí thật của cơ chế
   phóng to không suy được từ abstract.
2. **Baseline tốt nhất hàm ý là 81,5 EM / 72,6 judged.** 89,0 − 7,5 = 81,5;
   79,8 − 7,2 = 72,6. Đọc theo lỗi: EM cắt đúng 15/37 ≈ 40,54% lỗi của
   baseline (18,5% → 11,0%), judged cắt 36/137 ≈ 26,28% (27,4% → 20,2%).
   Hai mức tăng điểm gần nhau (7,5 vs 7,2) nhưng cắt lỗi chênh nhau rõ vì
   nền judged thấp hơn — điểm phần trăm che mất điều đó.
3. **Backbone thứ hai đi hai hướng ngược nhau.** EM tăng +2,3 điểm
   (89,0 → 91,3) nhưng judged giảm −1,2 điểm (79,8 → 78,6); khoảng cách
   EM − judged nới từ 9,2 lên 12,7 điểm (baseline hàm ý: 8,9). "Giữ hạng
   nhất" không kèm biên nên không biết hạng nhất dưới backbone hai mỏng
   tới đâu, và hai metric không đồng ý về việc backbone hai tốt hơn.
4. **89,7 trên Mem-Gallery là con số mồ côi.** Không baseline, không nêu
   metric (EM hay judged), không cỡ mẫu — nó nằm giữa 89,0 và 91,3 của
   MemEye nhưng so sánh chéo benchmark/mầm metric thì vô nghĩa. Đây là
   khẳng định duy nhất trong abstract không kiểm được bằng bất cứ phép
   trừ nào.
5. **Làm tròn và mẫu số giấu ý nghĩa thống kê.** Hiệu in 7,5 điểm nghĩa là
   hiệu thật trong [7,4; 7,6) điểm. Không có n: đồ chơi Wilson 95% cho
   89,0 vs 81,5 chồng nhau ở n=100 ([81,4; 93,7] vs [72,8; 87,9]) và
   n=200, tách từ n=500 ([86,0; 91,5] vs [77,9; 84,7]). Abstract không cho
   biết đang ở chế độ nào; "tốt nhất trong 8 baseline" còn là max trên 8
   hệ nên biên so với baseline điển hình lớn hơn 7,5 điểm một lượng không
   nêu.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/bench.py
```

## English summary

Exact-arithmetic (`Fraction`, standard library only) audit of the numbers
in the abstract of arXiv:2612.44183 (InfiniSense). Abstract-only; the
original experiments are not reproduced. Findings: the evidence budget is
12 × 1,024 = 12,288 tokens with exactly 1/6 reserved for reranked session
images, and whether Zoomer crops are charged against it is unstated (toy:
3 charged crops would eat 1/4 of the budget); the implied best baseline is
81.5 EM / 72.6 judged, so the +7.5/+7.2-point gains cut baseline error by
15/37 ≈ 40.5% (EM) but only 36/137 ≈ 26.3% (judged); the second backbone
moves the metrics in opposite directions (EM +2.3, judged −1.2, gap widening
9.2 → 12.7 points) with no stated first-place margin; the 89.7 on
Mem-Gallery has no baseline, metric, or sample size; rounding puts the true
EM gain in [7.4, 7.6) points and toy Wilson intervals for 89.0 vs 81.5
overlap up to n=200, separating at n=500.
