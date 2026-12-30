---
title: Ngày cối nghỉ
form: 2
quote: "Ai cũng bảo cái góc không đáng kể. Thử bỏ tôi ra xem khối còn vuông vắn không."
by: "Một viên đường, ngồi ở góc"
---

Chủ nhật, cửa nước đóng, bánh xe đứng yên. Trên bàn bếp có chiếc gương bỏ túi của bà thợ xay, một tờ giấy kẻ ô, một máy tính cầm tay và một hộp đường viên bà đã đếm sẵn. Có $331$ viên. Ai vào bếp cũng được dùng mọi thứ. Chỉ có điều đến tối đường phải còn đủ.

## Phòng thí nghiệm

### 1. Hai phía của một khoảnh khắc

Đạo hàm phải được hỏi từ cả hai phía. Ta lấy một $h$ nhỏ, từ điểm của mình kẻ một đường tới chỗ sớm hơn $h$, một đường tới chỗ muộn hơn $h$, rồi đọc hai độ dốc. Sau đó cho $h$ nhỏ dần. Đây là bốn người quen của chương này:

- **nút bấc** ở tiếng đếm thứ mười, với quãng đường $\frac{t^2}{10}$,
- **bánh xe mới** ở tiếng đếm thứ mười, đang đứng yên rồi đi $2$ mét mỗi giây,
- **vết nứt** trên chiếc đĩa, $\sqrt[3]x$, tại $0$,
- **tốc độ** của xe trượt ở thùng thư thứ tư, trước $0$ là $2t$, sau $0$ là $3t^2$.

Đoán trước đã: với hình nào trong bốn hình, hai độ dốc cùng khép về một số?

::: {.play #two-sides}
![](figs/01-vi.svg)

**Hai độ dốc có gặp nhau không?** Chọn một đường cong rồi cho $h$ nhỏ dần. Hai chấm luôn đứng cách điểm ấy $h$ về bên trái và bên phải, và hình được phóng to để lúc nào cũng thấy cả hai, như nhìn qua một tấm kính lúp mỗi lúc một mạnh. Hình ở đây là nút bấc với $h=1$ và bánh xe mới với $h=1$.

Trên giấy thì làm như sau. Lấy máy tính, với mỗi đường trong bốn đường hãy tính $\frac{f(a)-f(a-h)}h$ và $\frac{f(a+h)-f(a)}h$, trước hết với $h=1$, rồi với $h=0{,}1$ và $h=0{,}01$. Với nút bấc, $a=10$, nên số đầu tiên là $\frac{10-8{,}1}1=1{,}9$.
:::

Kết quả đây. Hãy đoán xong rồi mới đọc. Trong mỗi ô, độ dốc bên trái viết trước, độ dốc bên phải viết sau.

| Đường cong | $h=1$ | $h=0{,}1$ | $h=0{,}01$ | Đạo hàm |
|---|---:|---:|---:|---|
| Nút bấc | 1,9 và 2,1 | 1,99 và 2,01 | 1,999 và 2,001 | 2 |
| Bánh xe mới | 0 và 2 | 0 và 2 | 0 và 2 | không có, chỗ gãy |
| Vết nứt | 1 và 1 | 4,6 và 4,6 | 21,5 và 21,5 | không có, dựng đứng |
| Tốc độ ở thùng thư bốn | 2 và 3 | 2 và 0,3 | 2 và 0,03 | không có, chỗ gãy |

Đáng nghĩ nhất là vết nứt. Hai độ dốc lúc nào cũng bằng nhau, thế mà vẫn không có đạo hàm, vì cả hai cứ lớn mãi, vượt qua mọi số. Hai phía đồng ý với nhau thì chưa đủ. Hai phía phải cùng đồng ý về một con số.

Bạn hãy nhìn cả hình vẽ trong lúc $h$ nhỏ dần. Dưới tấm kính, đường của nút bấc thành đường thẳng. Chỗ gãy của bánh xe không đổi chút nào. Còn vết nứt mỗi lúc một dựng lên.

### 2. Chiếc gương đặt trên đường cong

Vẽ đường cong $y=\frac{x^2}{10}$ trên giấy kẻ ô, mỗi đơn vị một xentimét. Đường này đi qua $(2;0{,}4)$, $(4;1{,}6)$, $(5;2{,}5)$, $(6;3{,}6)$ và $(8;6{,}4)$. Vẽ cả trục đứng, lên tới $12$. Giờ dựng chiếc gương thẳng đứng trên giấy, chắn ngang đường cong tại điểm $(5;2{,}5)$. Trong gương có một đoạn của đường cong, và thường thì đoạn ấy gãy góc với đoạn thật. Xoay gương cho tới khi *chỗ gãy biến mất* và đường cong chạy liền vào ảnh của chính mình. Kẻ một đường dọc theo mép gương.

![Hình 1. Gương chắn ngang đường cong. Khi chỗ gãy biến mất, mép gương vuông góc với tiếp tuyến và gặp trục ở 7,5.](figs/02-vi.svg)

Vì sao cách này tìm được tiếp tuyến? Gương lật hướng đi, nên đường cong và ảnh chỉ nối liền không gãy khi đường cong gặp gương theo một góc vuông. Vậy tiếp tuyến vuông góc với đường bạn vừa kẻ. Bạn đã tìm được tiếp tuyến mà không tính gì cả.

Bây giờ kéo dài đường kẻ tới trục rồi đo. Sau đó làm lại ở các điểm khác.

| Gương đặt tại $x$ | Độ cao của đường cong | Đường kẻ gặp trục ở | Hiệu |
|---:|---:|---:|---:|
| 2 | 0,4 | 5,4 | 5 |
| 4 | 1,6 | 6,6 | 5 |
| 5 | 2,5 | 7,5 | 5 |
| 8 | 6,4 | 11,4 | 5 |

Lúc nào cũng cao hơn điểm ấy năm xentimét! Làm bằng gương, bạn sẽ lệch vài milimét, còn đạo hàm thì cho đúng hẳn. Tại $x$, đường cong có độ dốc $\frac{2x}{10}=\frac x5$. Đường vuông góc với tiếp tuyến có độ dốc $-\frac5x$. Theo đường ấy lùi $x$ về tới trục thì lên cao $\frac5x\cdot x=5$. Chữ $x$ đã biến mất.

### 3. Đường viên cho quy tắc lũy thừa

Thí nghiệm này lấy từ trong bếp. Xếp một khối lập phương bằng đường viên, dài $4$, rộng $4$, cao $4$, rồi đếm xem cần thêm bao nhiêu viên để thành khối $5$ nhân $5$ nhân $5$. Đừng xếp cả lớp vỏ ngay. Đặt một hình vuông $4\cdot4$ lên trên, một hình bên phải, một hình phía trước. Rồi xem còn hở những chỗ nào.

![Hình 2. Phần khối đường có thêm: ba hình vuông, ba hàng và một viên ở góc.](figs/03-vi.svg)

| Cạnh $n$ | Ba hình vuông, $3n^2$ | Ba hàng, $3n$ | Góc | Tổng | Phần của ba hình vuông |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 1 | 7 | 43% |
| 4 | 48 | 12 | 1 | 61 | 79% |
| 10 | 300 | 30 | 1 | 331 | 91% |
| 100 | 30000 | 300 | 1 | 30301 | 99% |

Ba hình vuông chính là đạo hàm $3n^2$ của $n^3$. Ba hàng và viên ở góc là sai số, và so với ba hình vuông thì phần này càng lúc càng nhỏ khi khối lớn lên. Với $n=10$, phải dùng hết $331$ viên của bà thợ xay. Nếu có ít đường, bạn hãy bắt đầu với $n=2$, khi ấy cả khối lớn chỉ cần $27$ viên.

Với đường viên, ta chỉ thêm được từng lớp dày $1$. Nếu lớp dày $h$ thì các phần là $3n^2h$, $3nh^2$ và $h^3$. Chia cho $h$ rồi cho $h$ dần tới $0$. Lúc ấy các hàng và cái góc biến mất, dù khối có nhỏ.

## Câu đố

Mấy câu đầu dễ. Mấy câu cuối thì nên đi dạo một vòng dọc bờ sông.

1. Đồ thị của $x^3-6x^2$ có tiếp tuyến nằm ngang ở những chỗ nào?
2. Một đường là $x^2$ cho tới $x=1$, từ đó trở đi là đường thẳng $mx+c$. Phải chọn $m$ và $c$ thế nào để tại $1$ có đạo hàm?
3. Một khối bột dài, rộng, cao $10$, $20$ và $30$ xentimét, mỗi cạnh mỗi giây thêm một xentimét. Lúc này thể tích tăng nhanh đến mức nào?
4. Từ điểm $(0;-4)$ có hai đường thẳng tiếp xúc với đường cong $x^2$. Chúng tiếp xúc ở đâu?
5. Cho $g$ là hàm ngược của $f(x)=x^3+2x$. Tìm $g'(3)$ và $g'(12)$.
6. Đúng hay sai? (a) Nếu $f$ và $g$ đều không có đạo hàm tại $0$ thì $f+g$ cũng không có. (b) Nếu $f$ có đạo hàm tại $0$ còn $g$ thì không, thì $f+g$ không có.
7. Oliver muốn đỡ mất thời gian. Cậu chỉ lấy một tỉ số, $\frac{f(a+h)-f(a-h)}{2h}$, với một chỗ ở trước và một chỗ ở sau. Với $x^2$ thì cách này có ổn không? Còn với $|x|$ tại $a=0$?
8. Hàm số gọi là *chẵn* nếu $f(-x)=f(x)$ với mọi $x$, như $x^2$. Hãy chứng tỏ đạo hàm thỏa mãn $f'(-x)=-f'(x)$. $f'(0)$ bằng bao nhiêu?
9. Tìm mọi đạo hàm cấp cao của $\frac1{1-x}$. Tại $0$, đạo hàm cấp $n$ bằng bao nhiêu?

*Gợi ý.* 4: Viết tiếp tuyến tại $(a;a^2)$ rồi xem đường ấy gặp trục ở đâu. 6: Thử với $|x|$. Với câu (b), hãy trừ. 8: Coi $f(-x)$ là hàm số nằm trong hàm số. 9: Hàm bên trong $1-x$ có đạo hàm $-1$.

::: {.answers}
**Lời giải.**

1. Đạo hàm là $3x^2-12x=3x(x-4)$. Đạo hàm bằng $0$ tại $0$ và tại $4$.
2. Không được có bước nhảy, nên $m+c=1$. Hai độ dốc phải bằng nhau, nên $m=2$ và $c=-1$. Đường thẳng ấy chính là tiếp tuyến của $x^2$ tại $1$.
3. Với ba thừa số, mỗi thừa số lớn lên một lần trong khi hai thừa số kia đứng yên: $20\cdot30+10\cdot30+10\cdot20=1100$ xentimét khối mỗi giây. Sau trọn một giây, thể tích thêm $1161$. Phần chênh $61$ là các hàng và cái góc.
4. Tiếp tuyến tại $(a;a^2)$ có độ dốc $2a$. Lùi về $0$, độ cao là $a^2-2a\cdot a=-a^2$. Số này bằng $-4$ khi $a=2$ và $a=-2$. Vậy hai điểm tiếp xúc là $(2;4)$ và $(-2;4)$.
5. $f(1)=3$ và $f'(1)=5$, nên $g'(3)=\frac15$. Còn $f(2)=12$ và $f'(2)=14$, nên $g'(12)=\frac1{14}$.
6. (a) Sai: $|x|$ và $-|x|$ đều không có, nhưng tổng của chúng là $0$. (b) Đúng. Nếu $f+g$ có đạo hàm thì $g=(f+g)-f$ cũng có.
7. Với $x^2$ thì tuyệt đối đúng: tỉ số là $\frac{4ah}{2h}=2a$ với mỗi $h$. Với $|x|$ tại $0$, tỉ số là $\frac{h-h}{2h}=0$, trông như có đạo hàm trong khi ở đó là chỗ gãy. Hai phía đã bị trộn vào nhau. Nếu có đạo hàm thì tỉ số của cậu tìm ra. Nhưng tỉ số ấy không cho biết có đạo hàm hay không.
8. Vế trái $f(-x)$ có đạo hàm $f'(-x)\cdot(-1)$ theo quy tắc của hàm hợp. Vế phải có đạo hàm $f'(x)$. Vậy $f'(-x)=-f'(x)$. Với $x=0$, ta có $f'(0)=-f'(0)$, nên $f'(0)=0$.
9. Đạo hàm cấp một là $\frac1{(1-x)^2}$, vì dấu trừ của lũy thừa và dấu trừ của hàm bên trong khử nhau. Tiếp theo là $\frac2{(1-x)^3}$, $\frac6{(1-x)^4}$, và nói chung là $\frac{n!}{(1-x)^{n+1}}$. Tại $0$, giá trị là $n!$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Ở một khoảnh khắc thì nhanh bao nhiêu? | Giới hạn của các tỉ sai phân | Hỏi từ cả hai phía, và phải ra một con số |
| Tin được bao lâu? | Chừng nào sai số còn nhỏ so với $h$ | Tiếp tuyến không biết gì về chỗ ở xa |
| Có bước nhảy mà vẫn có đạo hàm được không? | Không. Chỗ có đạo hàm thì không có bước nhảy | Không có bước nhảy vẫn có thể có chỗ gãy |
| Tính bằng cách nào? | Tổng, tích, thương, lũy thừa, hàm hợp | Mỗi thừa số của hàm hợp ở đúng chỗ của mình |
| Còn đọc ngược? | Một chia cho độ dốc | Quay về $a$ trước, và $f'(a)$ phải khác $0$ |
| Tốc độ thay đổi nhanh đến mức nào? | Đạo hàm cấp hai, rồi các cấp sau | Ở chỗ nối, mỗi cấp kiểm tra một lần |

::: {.verse}
**Khi cối đứng yên**

| Trước sau hai tốc độ gần,
| Khép chung một số mười phân rõ ràng.
| Gãy thì hai số lệch hàng,
| Nhảy thì tỉ số chạy sang tận trời.
| Bột thêm hai dải, góc rơi,
| Bánh răng nhân nhịp, chén phơi nắng rồi.
:::

## Cánh cửa tiếp theo

Buổi tối, người thư kí ở cây cột thứ hai đến mua một bao bột. Ông ta cắp cuốn sổ dưới nách. "Xe trượt của bà," ông ta nói với bà thợ xay, "đi qua cột thứ nhất đúng ba giờ. Qua cột của tôi là $200$ giây sau." Hai cột cách nhau một kilômét.

![Hình 3. Hai cây cột, hai con số chỉ giờ, và một khu rừng ở giữa.](figs/04-vi.svg)

Oliver chia ngay. $1000$ mét trong $200$ giây, trung bình là $5$ mét mỗi giây. "Trung bình thôi," Alice nói, "mà trung bình thì đáng tin đến đâu, bọn mình biết rồi." Con la có thể đã chạy, hoặc đã dừng lại gặm một bụi cây.

Nhưng người thư kí gập sổ lại và nói một điều lạ. "Ít nhất ở một khoảnh khắc," ông ta nói, "xe chạy đúng $5$ mét mỗi giây. Không phải gần bằng. Đúng bằng." Và ông ta bảo có thể thề điều ấy trước tòa. Chẳng ai nhìn thấy xe trượt ở giữa hai cây cột. Liệu ta vẫn biết được xe đã chạy nhanh bao nhiêu không?
