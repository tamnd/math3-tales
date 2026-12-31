---
title: Tổng vệ sinh kho lưu trữ
form: 2
quote: "Tôi đã lau bụi cả hai phòng. Hóa ra vẫn là một thứ bụi."
by: "Ông giữ sổ, trong bản báo cáo gửi chính mình"
---

Đến trưa thứ Bảy, ngăn kéo nào cũng sạch bóng, và ngăn nào cũng rỗng. Các trang giấy nằm thành một đống ngoài hành lang, đúng giữa phòng phía đông và phòng phía tây, còn ông giữ sổ đi vòng quanh đống giấy, mỗi tay cầm một chiếc mũ. Trên bàn bày những thứ tìm được sau tủ: một cái ca đong, một tập giấy kẻ ô và một cây bút chì. Bạn được dùng tất cả. Nhưng trước hết hãy giúp ông xếp lại đống giấy.

## Phòng thí nghiệm

### 1. Bốn trang và bốn trang

Trên cùng đống giấy là bốn trang của sổ Nhanh, đánh số từ 1 đến 4, và bốn trang của sổ Nhiều, mang các chữ A, B, C, D. Mỗi trang ghi bốn ngày, từ ngày 0 đến ngày 4. Lúc lau bụi, nhãn bị bong mất, nên không ai còn biết trang nào đi với trang nào.

::: {.play #two-books}
![Hình 1. Bốn trang của sổ Nhanh ở trên, bốn trang của sổ Nhiều ở dưới. Mỗi trang ở hàng trên đi với một trang ở hàng dưới.](figs/01-vi.svg)

**Trang nào của sổ Nhiều đi với trang nào của sổ Nhanh?** Hãy viết ra bốn cặp trước đã. Sau đó đặt hai trang cạnh nhau, đi từng ngày một, và so lưu lượng với độ dốc.

Muốn đọc độ dốc, hãy đặt thước dọc theo đường cong tại ngày đã chọn. Đi theo mép thước sang phải một ngày và đếm xem mép thước đã lên cao thêm bao nhiêu. Số ấy là độ dốc. Ở trang A, tại ngày 1, mép thước lên thêm 2 trong một ngày, vậy độ dốc là 2. Nếu mép thước đi xuống thì độ dốc có dấu trừ.

Trên giấy, đây là trò chơi cho hai người. Viết tên tám trang lên tám mẩu giấy rồi bày ra bàn. Hai người lần lượt chơi. Đến lượt mình, bạn chọn mỗi sổ một mẩu giấy và chọn một ngày. Đọc lưu lượng, dùng thước đọc độ dốc, rồi nói to cả hai số. Nếu hai số khác nhau thì hết lượt. Nếu bằng nhau thì bạn thử tiếp ngày sau với chính cặp ấy. Cặp nào qua được cả năm ngày thì bạn được giữ hai mẩu giấy. Ai giữ nhiều hơn là thắng. Chỗ nào lưu lượng nhảy bậc thì trang của sổ Nhiều phải gãy góc, với đúng hai độ dốc ấy.
:::

Dưới đây là các độ cao trên cả hai loại trang. Vào ngày 2, lưu lượng của trang 4 nhảy từ 3 xuống $-1$.

| Trang | Ngày 0 | Ngày 1 | Ngày 2 | Ngày 3 | Ngày 4 |
|---|---:|---:|---:|---:|---:|
| Sổ Nhanh 1 | 2 | 2 | 2 | 2 | 2 |
| Sổ Nhanh 2 | 4 | 3 | 2 | 1 | 0 |
| Sổ Nhanh 3 | 4 | 2 | 0 | −2 | −4 |
| Sổ Nhanh 4 | 3 | 3 | nhảy | −1 | −1 |
| Sổ Nhiều A | 0 | 3 | 4 | 3 | 0 |
| Sổ Nhiều B | 1 | 3 | 5 | 7 | 9 |
| Sổ Nhiều C | 0 | 3 | 6 | 5 | 4 |
| Sổ Nhiều D | 0 | 3,5 | 6 | 7,5 | 8 |

::: {.answers}
**Lời giải.** Đây là kết quả khi thử đủ mười sáu cặp. Mỗi ô ghi ngày đầu tiên mà độ dốc và lưu lượng khác nhau.

| | A | B | C | D |
|---|---|---|---|---|
| Sổ Nhanh 1 | ngày 0 | **khớp** | ngày 0 | ngày 0 |
| Sổ Nhanh 2 | ngày 1 | ngày 0 | ngày 0 | **khớp** |
| Sổ Nhanh 3 | **khớp** | ngày 0 | ngày 0 | ngày 1 |
| Sổ Nhanh 4 | ngày 0 | ngày 0 | **khớp** | ngày 0 |

Vào ngày 1, cả ba trang A, B và C đều ở độ cao 3. Vậy chỉ một độ cao thì chưa quyết định được gì. (Độ cao thay đổi bao nhiêu từ ngày này sang ngày kia thì lại có ích: đó là lưu lượng trung bình của ngày ấy.) Trang B bắt đầu từ 1 chứ không từ 0 mà vẫn khớp: đó là một máy đếm đã chạy từ trước. Trang A lên cao nhất vào ngày 2, đúng lúc lưu lượng của trang 3 bằng 0. Cũng ngày ấy trang C bị gãy góc, vì lưu lượng của trang 4 nhảy bậc, và ở góc gãy thì không có độ dốc. Trang 2 và trang 3 cùng bắt đầu với lưu lượng 4, nên ở ngày 0 cả A lẫn D đều qua được bài kiểm tra. Xem một ngày thì chưa đủ.
:::

### 2. Ca đong dưới vòi nước

Bạn cần một ca đong có vạch, một chiếc đồng hồ có kim giây và một vòi nước. Đong xong thì lấy nước ấy tưới cây. Hãy mở vòi nhỏ thôi, rồi vặn to dần, chậm và đều tay, trong lúc nước dâng lên. Một người khác cứ năm giây hô một lần, và bạn ghi lại mực nước lúc ấy. Đó là một trang của sổ Nhiều. Trong bếp nhà chúng tôi, trang ấy như sau:

| Thời gian | 0 s | 5 s | 10 s | 15 s | 20 s |
|---|---:|---:|---:|---:|---:|
| Nước trong ca, mi-li-lít | 0 | 100 | 250 | 450 | 700 |
| Chênh so với lần đọc trước | | 100 | 150 | 200 | 250 |
| Lưu lượng trung bình, mi-li-lít mỗi giây | | 20 | 30 | 40 | 50 |

![Hình 2. Bên trái: các lần đọc ca đong. Bên phải: các hiệu số chia cho năm giây. Các bậc lên đều vì tay vặn vòi đều.](figs/02-vi.svg)

Lấy hiệu số chia cho thời gian, ta được một trang của sổ Nhanh, có dạng bậc thang. Đem mỗi bậc nhân với năm giây của nó rồi cộng lại thì các lần đọc ở giữa triệt tiêu hết, chỉ còn lần cuối trừ lần đầu, tức là 700. Thế là chỉ với một ca đong và một chiếc đồng hồ, bạn đã dùng cả hai phần của định lý.

Bây giờ hãy thử làm kỹ hơn và đọc từng giây một. Kết quả lại tệ đi! Ca đong chỉ đọc được chính xác đến chừng 10 mi-li-lít. Vậy hiệu của hai lần đọc có thể sai đến 20. Chia cho năm giây thì sai 4 mi-li-lít mỗi giây, còn chia cho một giây thì sai những 20. Khi tính đạo hàm, thời gian được phép co về 0, vì công thức không bao giờ đọc sai. Ca đong thì có.

### 3. Đếm ô trên thửa ruộng

Lấy giấy kẻ ô, cho mười ô là độ dài 1, trên cả hai trục. Chấm các điểm của $\frac1x$ tại 1, 1,25, 1,5, 2, 2,5, 3 và 4, rồi nối lại bằng một đường trơn. Hình vuông từ 0 đến 1 theo cả hai chiều có 100 ô nhỏ, nên đếm rất tiện: 100 ô là diện tích 1.

Hãy đếm những ô nằm hẳn dưới đường cong, rồi đếm thêm cả những ô bị đường cong chạm vào.

| Phần | Nằm hẳn dưới đường cong | Tính cả ô bị chạm |
|---|---:|---:|
| Từ 1 đến 2 | 63 | 77 |
| Từ 2 đến 4 | 58 | 79 |

Thật ra mỗi phần có khoảng 69 ô, và lần nào 69 cũng nằm giữa hai số đếm được. Phần thứ hai đếm kém chính xác hơn, vì ở đó đường cong đi qua nhiều ô hơn. Nếu mỗi ô bị chạm tính là nửa ô thì ta được 70 và 68,5.

![Hình 3. Thửa ruộng trên giấy kẻ ô. Ô sẫm nằm hẳn dưới đường cong, ô nhạt bị đường cong chạm vào.](figs/03-vi.svg)

Bằng cách này bạn còn bắt được cả $e$. Bắt đầu từ 1, đếm hết cột này sang cột khác, ô bị chạm tính nửa ô, và dừng ngay khi vượt quá 100. Sau cột kết thúc ở 2,7 có 99,5 ô, sau cột tiếp theo có 103. Vậy số 100 đạt được ở quá 2,7 một chút. Bút chì chỉ cho ta biết được đến thế.

## Câu đố

Mấy câu đầu chỉ cần một dòng. Mấy câu cuối thì cần cả hai cuốn sổ.

1. Lưu lượng là $3+2t$ từ ngày 0 đến ngày 5. Lúc đầu máy đếm chỉ 100. Lúc cuối nó chỉ bao nhiêu?
2. Độ dốc của $\int_0^x\sqrt{1+t^4}\,dt$ tại $x=2$ là bao nhiêu? Còn độ dốc của $\int_0^{x^2}\sqrt{1+t^4}\,dt$ tại $x=1$?
3. Tính $\int_0^1x(1-x)^{20}\,dx$ và $\int_0^1x^3(1+x^4)^2\,dx$. Một cái thì đổi việc (từng phần), cái kia có đồng hồ (đổi biến).
4. Có lưu lượng liên tục $f$ nào mà $\int_0^xf(t)\,dt=x^2+x$ với mọi $x$ không? Còn $\int_0^xf(t)\,dt=x^2+1$ thì sao?
5. Có người tính $\int_{-1}^2\frac{dx}{x^2}=\bigl[-\frac1x\bigr]_{-1}^2=-\frac32$. Làm sao thấy ngay là sai, và sai ở chỗ nào?
6. Dùng $\ell(2)\approx0{,}693$ và $\ell(3)\approx1{,}099$ để tìm $\ell(72)$. Phải gấp đôi bao nhiêu lần thì có 20 đơn vị đất?
7. Lưu lượng không lúc nào dưới 0, mà rốt cuộc chẳng có chút nước nào trôi qua. Có phải lúc nào lưu lượng cũng bằng 0 không? Hãy nghĩ đến một lưu lượng được phép nhảy bậc, rồi đến một lưu lượng liên tục.

::: {.answers}
**Lời giải.**

1. Một trang là $3t+t^2$, và có $15+25=40$ trôi qua. Máy đếm chỉ 140.
2. Theo phần thứ nhất, độ dốc là $\sqrt{1+16}=\sqrt{17}$. Trong trường hợp sau, cận trên là một chiếc đồng hồ, $u=x^2$ với tốc độ $2x$. Quy tắc đạo hàm của hàm hợp cho $\sqrt{1+x^8}\cdot2x$, tại 1 thì bằng $2\sqrt2$.
3. Đổi việc thì được $\int_0^1\frac{(1-x)^{21}}{21}\,dx=\frac1{21\cdot22}=\frac1{462}$. Đồng hồ $u=1+x^4$ với tốc độ $4x^3$ cho $\frac14\int_1^2u^2\,du=\frac14\cdot\frac73=\frac7{12}$.
4. Có, $f(x)=2x+1$: đó là độ dốc của vế phải, và tại $x=0$ cả hai vế đều bằng 0. Câu sau thì không. Tại $x=0$ vế trái bằng 0, vì chưa có chút thời gian nào trôi qua, còn vế phải bằng 1.
5. Hàm số này ở đâu cũng lớn hơn 0, nên phần đất của nó không thể nhỏ hơn 0. Tại $x=0$ hàm số không có giá trị, và gần 0 thì nó vượt qua mọi con số. Trên đoạn ấy nó không có tích phân, nên truyện 11.3 không dùng được.
6. $72=2\cdot2\cdot2\cdot3\cdot3$, nên $\ell(72)\approx3\cdot0{,}693+2\cdot1{,}099=4{,}277$. Để có 20 thì phải gấp đôi 29 lần, vì $28\cdot0{,}693=19{,}4$ còn thiếu, và $29\cdot0{,}693=20{,}1$ thì đủ.
7. Nếu lưu lượng được phép nhảy bậc thì không nhất thiết. Nó có thể bằng 5 vào đúng một thời điểm và bằng 0 vào mọi lúc khác, mà tích phân thì không thấy một thời điểm lẻ loi. Nếu lưu lượng liên tục thì đúng: lúc nào nó cũng bằng 0. Giả sử vào lúc nào đó nó có giá trị $c$ lớn hơn 0. Khi ấy trong một quãng ngắn quanh lúc đó nó lớn hơn $\frac c2$, và trong quãng ấy đã có nước trôi qua. Số nước này không quay lại được, vì lưu lượng không lúc nào dưới 0.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Tới giờ đã trôi qua bao nhiêu? | Phần đất đến $x$ là một hàm số của cận trên $x$ | Cận trên $x$ và biến chạy $t$ cần hai tên khác nhau |
| Lượng nước tăng nhanh bao nhiêu? | Nhanh đúng bằng dòng sông chảy vào lúc này | Ở chỗ ấy lưu lượng phải liên tục |
| Từ $a$ đến $b$ có bao nhiêu trôi qua? | Trang nào có đúng độ dốc ấy cũng được, lấy cuối trừ đầu | Giữa $a$ và $b$ không được có chỗ đứt |
| Có được đổi tích phân khó lấy tích phân dễ không? | Được, bằng tích phân từng phần. Hai cái gộp lại là một phép trừ | Trước hết hãy hỏi cái gì đơn giản đi |
| Có được dùng đồng hồ khác không? | Được: đổi chữ, đổi bề rộng, đổi cận | Lúc nào đồng hồ cũng phải có giờ để chỉ |
| Trang của $\frac1x$ là gì? | Phần đất từ 1 đến $x$. Nó biến nhân thành cộng | Không được đi qua số 0 |

::: {.verse}
**Cùng một thứ bụi**

| Sổ Nhanh nằm ở phía đông,
| Sổ Nhiều phòng nọ, cùng trông một dòng.
| Trang đầu, trang cuối là xong,
| Những trang ở giữa thong dong thả thuyền.
| Đổi giờ, đổi dải cho liền,
| Hai phòng lau hết, bụi nguyên một màu.
:::

## Cánh cửa tiếp theo

Đến tối, các ngăn kéo lại đầy. Ngoài hành lang chỉ còn sót một tờ, mà tờ ấy không phải từ trong tủ ra. Đó là một đơn đặt hàng. Có người muốn biết phần đất dưới $\sqrt{1+x^2}$ từ 0 đến 2.

Ông giữ sổ tìm trong những ngăn gần đó. Với $x\sqrt{1+x^2}$ thì từ hôm tiệc trà ông đã có một trang: nhờ đồng hồ $u=1+x^2$, trang ấy là $\frac13(1+x^2)\sqrt{1+x^2}$. Nhưng không có chữ $x$ đứng trước thì đồng hồ thiếu mất tốc độ, không chạy được. Các lũy thừa thì không hợp. Ông thử đổi việc, với $u=\sqrt{1+x^2}$, $v'=1$ và $v=x$. Tích phân nhận về là của $\frac{x^2}{\sqrt{1+x^2}}$, mà hàm số này ông cũng không có trang.

| Hàm số | Trang của nó |
|---|---|
| $x^2$ | $\frac{x^3}3$ |
| $\frac1x$, với $x>0$ | $\ell(x)$ |
| $x\sqrt{1+x^2}$ | $\frac13(1+x^2)\sqrt{1+x^2}$ |
| $\sqrt{1+x^2}$ | ? |

Phần đất thì vẫn nằm đấy, không ai nghi ngờ. Với bốn dải, ván cho 2,67 còn vải cho 3,29, và càng nhiều dải thì ván và vải càng khép lại gần 2,958. Theo truyện 11.2 thì trang cũng có. Nhưng cả kho lưu trữ không ai viết nó ra được.

![Hình 4. Đơn đặt hàng còn sót lại. Phần đất nằm giữa ván và vải, còn trang của nó thì thiếu.](figs/04-vi.svg)

Ông giữ sổ đội cả hai chiếc mũ cùng một lúc, chiếc nọ chồng lên chiếc kia, việc trước nay chưa từng có. Lật hết sổ mà không trang nào có hàm số ta cần thì biết làm thế nào?
