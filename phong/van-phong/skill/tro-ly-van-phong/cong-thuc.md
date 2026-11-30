# Bảng công thức hay dùng — chạy được trên Excel 2016 trở lên, WPS, Google Sheets

Viết bằng dấu `;` (máy cài vùng Việt Nam). Excel báo lỗi công thức ⇒ thay `;` bằng `,`. Ghi vào file bằng code ⇒ dùng `,`.
⛔ Không dùng khi người dùng chưa nói có Excel 365/2021: XLOOKUP, FILTER, UNIQUE, SORT, LET, XMATCH, SEQUENCE, TEXTJOIN, CONCAT, IFS, MAXIFS, MINIFS, SWITCH.

## Cộng, đếm theo điều kiện
| Cần | Công thức |
|---|---|
| Tổng theo mã | `=SUMIFS(NHAP!$D:$D;NHAP!$B:$B;A2)` |
| Tổng theo mã trong khoảng ngày | `=SUMIFS(NHAP!$D:$D;NHAP!$B:$B;A2;NHAP!$A:$A;">="&$F$1;NHAP!$A:$A;"<="&$G$1)` |
| Tổng theo tháng (cột ngày là ngày thật) | `=SUMPRODUCT((MONTH(NHAP!$A$2:$A$5000)=11)*(YEAR(NHAP!$A$2:$A$5000)=2026)*NHAP!$D$2:$D$5000)` |
| Đếm số dòng theo mã | `=COUNTIFS(NHAP!$B:$B;A2)` |
| Tổng bỏ dòng "Cộng…" chen giữa | `=SUMIFS(NHAP!$D:$D;NHAP!$C:$C;"<>Cộng*")` |
| Tổng chỉ dòng đang lọc | `=SUBTOTAL(9;D2:D5000)` |

## Tra cứu (thay XLOOKUP)
| Cần | Công thức |
|---|---|
| Lấy tên theo mã (mã ở cột đầu) | `=IFERROR(VLOOKUP(A2;DM!$A:$C;2;0);"không thấy")` |
| Lấy theo mã ở cột bất kỳ | `=IFERROR(INDEX(DM!$C:$C;MATCH(A2;DM!$A:$A;0));"không thấy")` |
| Có trong danh sách kia không | `=IF(COUNTIF(DS2!$A:$A;A2)>0;"có";"THIẾU")` |

## Làm sạch
| Cần | Công thức |
|---|---|
| Bỏ khoảng trắng thừa | `=TRIM(A2)` (khoảng trắng cứng từ web: `=TRIM(SUBSTITUTE(A2;CHAR(160);" "))`) |
| Ngày dạng chữ `dd/mm/yyyy` → ngày thật | `=IF(ISNUMBER(A2);A2;DATE(RIGHT(A2;4);MID(A2;4;2);LEFT(A2;2)))` (chỉ đúng khi ngày, tháng đủ 2 chữ số) |
| Số dạng chữ `1.000.000` → số | `=IF(ISNUMBER(D2);D2;VALUE(SUBSTITUTE(SUBSTITUTE(D2;".";"");" ";"")))` |
| Số có phần lẻ kiểu `1.234,5` | `=VALUE(SUBSTITUTE(SUBSTITUTE(D2;".";"");",";"."))` trên máy dấu thập phân là `.`; máy vùng VN thì bỏ SUBSTITUTE thứ hai |
| Viết hoa chữ đầu | `=PROPER(TRIM(A2))` |
| Ghép chữ | `=A2&" - "&B2` (thay CONCAT/TEXTJOIN) |

## Công nợ, hạn, tuổi nợ
| Cần | Công thức |
|---|---|
| Hạn trả | `=A2+$D$3` (ngày chứng từ + số ngày hạn) |
| Số ngày quá hạn (0 nếu chưa tới hạn) | `=MAX(0;$D$4-G2)` (D4 = ngày chốt) |
| Tiền quá hạn của dòng | `=IF(H2>0;F2;0)` |
| Tổng quá hạn theo khách | `=SUMIFS(NHAP!$F:$F;NHAP!$B:$B;A2;NHAP!$H:$H;">0")` |
| Nhóm tuổi nợ | `=IF(H2=0;"Trong hạn";IF(H2<=30;"1-30 ngày";IF(H2<=60;"31-60 ngày";"Trên 60 ngày")))` |

## Đối chiếu hai nguồn
| Cần | Công thức |
|---|---|
| Chênh lệch theo mã | `=SUMIFS(A!$D:$D;A!$B:$B;A2)-SUMIFS(B!$D:$D;B!$B:$B;A2)` |
| Báo khớp/lệch (bỏ sai số làm tròn) | `=IF(ABS(C2)<1;"KHỚP";"LỆCH")` |

## Hàm cũ có thể gặp trong file người dùng (vẫn dùng được, đừng bắt sửa)
`SUMIF`, `IF` lồng nhiều tầng, `HYPERLINK`, `INDIRECT` (chậm, vỡ khi đổi tên sheet), `TODAY()`/`NOW()` (báo cáo đổi số mỗi ngày mở — nhắc thay bằng ô "ngày chốt" gõ tay).
