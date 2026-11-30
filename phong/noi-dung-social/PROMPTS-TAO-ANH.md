# 🖼️ PROMPTS TẠO ẢNH — bản 2.1 (1.3b · 24/11/2026, mọi ngành)
> Thay cho `lenh-prompts-tao-anh-bang-chatgpt.txt` (bản 1, giữ làm gốc).
> Dùng cho công cụ sinh ảnh (ChatGPT, Gemini, Midjourney…). Rút từ các lượt làm ảnh thật của khung gốc. Luật ảnh của phòng (cấm bịa bằng hình, nhãn AI): `AGENTS.md` mục 4 — đứng trên tệp này.
> Sản phẩm, bối cảnh, màu riêng của doanh nghiệp: lấy từ `HO-SO-DOANH-NGHIEP.md` (ô `san_pham_dich_vu`, `nganh`, `khu_vuc`) — không tự nghĩ ra.

## 0. Đọc trước — 5 điều quan trọng hơn mọi câu lệnh
1. **"/360view", "/xray"… KHÔNG phải lệnh có sẵn của ChatGPT.** Gõ chữ đó trống không thì AI chỉ đoán. Phải dán **nguyên câu prompt** ở mục 3 (lệnh tắt chỉ là tên gọi cho dễ nhớ). Muốn gõ tắt thật: dán khối "CÀI LỆNH TẮT" ở mục 4 vào đầu cuộc chat (hoặc Custom Instructions) một lần.
2. **Viết prompt bằng TIẾNG ANH** — mô hình ảnh hiểu tiếng Anh sát hơn. Chữ Việt chỉ để ghi chú cho người.
3. **Bộ "fix ảnh" bản 1 (5500K, bóng mềm, màu đạm) chỉ hợp ẢNH SẢN PHẨM thương mại.** Áp nó cho ảnh đời thường/nghệ thuật sẽ ra đúng cái bệnh đã gặp ở một lượt làm ảnh thật: *trời râm, ánh phẳng, ngang tầm mắt ⇒ "bình thường, bị AI"*. Nên tách 2 bộ: **A = sản phẩm sạch**, **B = đời thường có hồn** (mục 1).
4. **Chữ trong ảnh AI là rác** (bảng hiệu, menu, biển số, nhãn). Luôn có câu cấm chữ đọc được. Logo/nhãn thật: ghép sau bằng tay, ⛔ nhờ AI vẽ.
5. **Sinh dư rồi chọn:** mỗi ảnh ≥3 ứng viên, mở ra nhìn toàn màn điện thoại, hỏi *"đóng băng ở đây có đáng đăng như poster không"*. Lưu tờ ứng viên để người duyệt thấy đã bỏ gì.

6. 🔴 **TRA ẢNH THẬT CỦA NGÁCH TRƯỚC, RỒI MỚI VIẾT PROMPT** *(bài học 10/2026)*: 2 lượt prompt tự nghĩ ra đều bị bác (AI vẽ một tiệm theo khuôn điện ảnh của nó: tối, ám vàng, cũ kỹ); lượt đạt là lượt tra ~150 ảnh thật của đúng ngành đó, rút 8 nguyên tắc rồi mới viết. Và luôn **chạy 2–3 ảnh mẫu, chờ chủ duyệt** trước khi sinh cả loạt. Người do AI sinh xuất hiện ở nhiều ảnh: sinh **chân dung tham chiếu** trước, mọi ảnh sau nạp lại chân dung đó.

## 1. Hai bộ "khoá chống mùi AI" — dán vào CUỐI mọi prompt

### Bộ A — ẢNH SẢN PHẨM SẠCH (catalogue, shop, sàn TMĐT)
```
Shot as a real photograph, not CGI or 3D render. Full-frame camera, 50mm lens at f/1.8, gentle background blur, product tack-sharp. Natural daylight, neutral white balance around 5500K, no yellow or magenta cast. Soft, physically correct shadows with a visible contact shadow under the object. Real material texture: fine dust, tiny scratches, fabric weave, paper grain. Muted, true-to-life colours, not oversaturated. Clean uncluttered set, nothing extra in frame. No readable text, no logos, no watermark.
```

### Bộ B — ẢNH ĐỜI THƯỜNG CÓ HỒN (quán, tiệm, phố, đời thường)
```
Candid smartphone photo taken by one person walking through a Vietnamese street, 28mm phone lens look, slight natural noise. Directional light with real deep shadows (raking sun, a single lamp, light through a gap) — not flat overcast light. Camera NOT at eye level: low near the ground, or looking down from above, or through a door gap or rain-covered glass. One clear subject placed off-centre with breathing room. Imperfect real-world details: worn plaster, puddles, stray leaves. True blacks in the shadows. No readable text anywhere (signs, menus, plates), no recognisable faces, no logos, no watermark.
```
🎓 Đo được ở lượt làm ảnh thật: ảnh qua bộ B có phân vị 5% độ sáng 1–3/255 (có bóng thật) — bản L1 không có bộ này là ~69/255 (ảnh phẳng).

## 2. Khung một câu prompt — điền theo thứ tự
```
[CHỦ THỂ: vật gì, chất liệu, trạng thái] + [BỐI CẢNH: ở đâu, giờ nào trong ngày] + [GÓC MÁY] + [ÁNH SÁNG: nguồn, hướng] + [BỐ CỤC: chủ thể đặt đâu, khoảng trống] + [MÀU / KHÔNG KHÍ] + [BỘ KHOÁ A hoặc B] + [TỈ LỆ KHUNG]
```
- **Tỉ lệ:** ChatGPT chỉ có 3 cỡ: vuông 1024×1024 · dọc 1024×1536 · ngang 1536×1024 → ghi rõ *"vertical 2:3 (1024×1536)"*. Cần to hơn ⇒ phóng bằng công cụ phóng ảnh sau, ⛔ tin con số AI tự khai (đã gặp: xin 1536×2048, nhận 1086×1448).
- **Bộ ảnh cùng một người chụp:** thêm *"same photographer, same phone, same colour mood as the previous image"* và nạp ảnh trước vào làm tham chiếu.
- **Chừa chỗ đặt chữ cho web/quảng cáo:** *"leave clean negative space in the upper third for a headline"*.
- **Người thật:** chỉ bối cảnh nhỏ, *"seen from behind or out of focus, no recognisable face"*; ⛔ người nổi tiếng.

## 3. Bảy lệnh — câu prompt đầy đủ (thay `<SẢN PHẨM>` rồi dán; nên nạp ảnh sản phẩm thật kèm theo)

**/360view — 360 độ sản phẩm**
```
Create a product turnaround sheet of <SẢN PHẨM>: 8 views on one clean light-grey seamless background, evenly spaced in a 4×2 grid — front, front-right 45°, right, back-right 45°, back, back-left 45°, left, front-left 45°. Identical scale, identical lighting and camera height in every view so they read as one rotating object. Keep every detail consistent with the reference photo (shape, colour, stitching, parts). Soft studio light, small contact shadow under each view. [Bộ khoá A]. Horizontal 3:2.
```
⚠️ AI hay làm lệch chi tiết giữa các góc ⇒ luôn nạp ảnh thật, soát từng góc. Cần xoay thật trên web ⇒ dùng model 3D (việc của phòng Web), không dùng ảnh AI.

**/xray — minh hoạ X-quang**
```
X-ray style illustration of <SẢN PHẨM>: dark navy-black background, the outer shell rendered as a translucent cool-blue glow, internal components visible as brighter white-cyan structures with soft bloom, like a medical radiograph. Centred, straight-on view, generous margin. Only plausible internal parts for this kind of product, no invented mechanisms. No labels, no text, no watermark. Square 1:1.
```

**/explodedview — tách bộ phận**
```
Exploded-view technical product photo of <SẢN PHẨM>: every main component separated along one vertical axis, floating in order with even gaps, perfectly aligned so it is obvious how they fit back together. Realistic materials (not cartoon), clean off-white background, soft overhead studio light, faint drop shadows beneath each part. Only parts this product really has. No arrows, no labels, no text — leave space at the sides for labels to be added later. Vertical 2:3.
```

**/droneview — góc nhìn từ trên cao**
```
Top-down aerial view looking straight down at <SẢN PHẨM> placed in a real setting (<bối cảnh: bàn gỗ quán cà phê / sân gạch / bãi cát>), shot from directly above like a drone or overhead rig. Strong graphic composition with long directional shadows from low sun at one side, the product off-centre with open space around it. Real textures on the ground. [Bộ khoá B]. Vertical 4:5.
```

**/anatomy — mặt cắt cấu trúc**
```
Cutaway cross-section of <SẢN PHẨM>: the object sliced cleanly in half along its length, revealing each internal layer and material in true colour and texture, like a museum display specimen. Side-on view on a neutral warm-grey background, crisp even light, every layer distinguishable. Only realistic layers for this product. No labels or text — leave clean space on the right for annotations. Horizontal 3:2.
```

**/premiumshowcase — ảnh trưng bày cao cấp**
```
Premium editorial product photograph of <SẢN PHẨM> on a single natural material pedestal (stone, raw wood or linen), dark matte backdrop. One hard key light from the side creating a sculpted highlight and a deep shadow side, plus a faint rim light separating it from the background. Product placed slightly off-centre, lots of negative space, calm and expensive mood like a luxury magazine still life. [Bộ khoá A, bỏ câu "5500K neutral" nếu muốn ấm hơn]. Vertical 4:5.
```

**/adcreative — ấn phẩm quảng cáo**
```
Advertising key visual for <SẢN PHẨM>, for a Vietnamese small shop. Show the product in use in an everyday moment (<tình huống: tay cầm ly trên phố / đặt trên bàn học>), shot candidly, warm late-afternoon side light. Product is the clear hero but not dead-centre. Leave clean empty space in the upper third for a headline and price to be added later in design software. No text, no logo, no price written in the image. [Bộ khoá B]. Vertical 4:5 (feed) — làm thêm bản 9:16 cho TikTok/Reels.
```
⚠️ Tiêu đề, giá, logo: thêm bằng phần mềm thiết kế sau (Canva/Figma). Chữ AI vẽ sai dấu tiếng Việt gần như 100%.

## 4. CÀI LỆNH TẮT — dán một lần vào đầu cuộc chat ChatGPT (hoặc Custom Instructions)
```
From now on, when I type one of these commands followed by a product name or with a product photo attached, expand it into a full image prompt and generate the image:
/360view = 8-view turnaround sheet, 4×2 grid, identical scale and lighting, light-grey seamless background
/xray = translucent blue X-ray radiograph style, dark background, plausible internal parts only
/explodedview = realistic exploded view along one vertical axis, off-white background, room left for labels
/droneview = straight top-down view in a real setting, long low-sun shadows, subject off-centre
/anatomy = clean cutaway cross-section, true materials, neutral background, room for annotations
/premiumshowcase = luxury still life, natural pedestal, dark matte backdrop, side key light, negative space
/adcreative = candid in-use ad visual, warm side light, empty upper third for headline
Always: real photograph look (not CGI), real material texture, physically correct shadows, no readable text, no logos, no watermark, no recognisable faces. For product shots use neutral 5500K daylight; for lifestyle shots use directional light with real deep shadows and a non-eye-level camera. Keep every product detail faithful to my reference photo. Ask me the aspect ratio only if I don't give one.
```

## 5. Soát sau khi sinh — 6 câu, ảnh nào trượt một câu là sinh lại
1. Có chữ/số đọc được, logo, mặt người rõ không? (có ⇒ bỏ)
2. Chi tiết sản phẩm có khớp ảnh thật (số nút, đường may, ngón tay 5 ngón)?
3. Bóng đổ có cùng hướng với nguồn sáng? Có bóng tiếp xúc dưới vật?
4. Ảnh đời thường: có vùng tối thật không, hay xám đều cả khung?
5. Chủ thể có lệch tâm, có chỗ trống cho chữ nếu cần?
6. Phóng toàn màn điện thoại: đáng đăng như poster không?
Ảnh AI dùng cho bài/trang: ghi nguồn + prompt cạnh bài (một dòng), ghi nhãn "Ảnh minh hoạ AI" khi ảnh trông như thật; ⛔ ảnh AI có người đặt cạnh chữ về khách (`AGENTS.md` mục 4).
