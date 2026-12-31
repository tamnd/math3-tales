---
title: Chia đôi, rồi lại chia đôi
form: 2
quote: "Nghe nói người ta đã nhốt được tôi giữa hai cây cọc. Tôi ở giữa hai cây cọc suốt từ sáng đến giờ, thoải mái lắm."
by: "Con số"
---

Có tiếng "tõm", và Oliver bảo cậu chỉ định xem một chút thôi.

Quả bóng gỗ đến bằng chuyến thuyền buổi sáng, dày hai đêximét, cầm rất vừa tay. Nó nằm trong tay chẳng được bao lâu. Giờ thì nó thong thả bơi qua hồ, xoay một vòng trước cánh cống đang mở, rồi lọt qua khe và xuôi theo dòng sông.

Bác giữ cống bỏ mũ xuống. Quả bóng ấy để gắn vào đầu một cánh tay sắt, làm nhiệm vụ khóa đường nước vào. Khi hồ đầy, bóng đã nổi lên theo nước, cánh tay nằm ngang và vòi đóng lại. Muốn thế, cánh tay phải được gắn đúng độ cao, cao bằng tâm của quả bóng đang nổi. Vậy phải biết quả bóng chìm sâu bao nhiêu, mà bóng thì trôi mất rồi, còn đâu mà đo. Trưa nay thuyền sẽ chở đến một quả khác. Nhưng lỗ gắn cánh tay phải khoan trước lúc ấy, vì buổi chiều bác thợ rèn còn việc ở nơi khác.

![Hình 1. Quả bóng khi hồ đầy. Bóng chìm đến độ sâu d, và cánh tay được gắn cao bằng tâm bóng.](figs/01-vi.svg)

## Phương trình của một quả bóng

May mà tờ nhãn vẫn còn: bán kính 1 đêximét, nặng bằng 0,6 lần nước.

Có một định luật cổ giúp được ở đây, đó là định luật Archimedes. Vật nổi chiếm chỗ của một lượng nước nặng đúng bằng chính vật ấy. Đây là chuyện của vật lý, và ta tin mà không chứng minh. Nếu quả bóng nặng bằng 0,6 lần một quả cầu nước cùng cỡ thì phần chìm phải bằng 0,6 cả quả bóng.

Khi bóng chìm đến độ sâu $d$, phần chìm lớn bao nhiêu? Giáo sư Abel viết ra một công thức và nói thẳng rằng hôm nay ông không giải thích: với bán kính 1, phần chìm có thể tích $\frac{\pi}{3}d^2(3-d)$. Ít ra ta cũng thử được. Với $d=0$, công thức cho 0. Với $d=2$, bóng chìm hẳn, và công thức cho $\frac43\pi$, đúng là thể tích quả bóng. Với $d=1$, công thức cho một nửa số ấy.

Cả quả bóng là $\frac{\pi}3\cdot4$, và 0,6 của nó là $\frac{\pi}3\cdot2{,}4$. Hai bên có cùng thừa số đứng trước, bỏ đi thì còn lại

$$d^2(3-d)=2{,}4$$

Oliver tìm cách đưa riêng $d$ sang một vế. Có công thức cho loại phương trình này, nhưng trong nhà không ai thuộc. "Thế thì chịu rồi," cậu nói, và nhìn ra cánh cống, chỗ quả bóng vừa đi mất.

## Chưa đủ và quá tay

Alice muốn thử một con số. Với $d=1$, vế trái là $1\cdot2=2$, chưa đủ. Nếu bóng mới chìm đến ngang tâm, nó chiếm chỗ của quá ít nước, và nó sẽ chìm thêm. Với $d=2$ cô được $4\cdot1=4$, quá tay.

Vậy độ sâu đúng nằm giữa 1 và 2. Khi $d$ đi từ 1 đến 2, vế trái đi từ 2 đến 4 mà không nhảy bậc, nên dọc đường thế nào cũng có lúc bằng 2,4. (Vì sao thì truyện 6.1 đã kể.) Hai số kẹp độ sâu ở giữa như thế, ta gọi là hai **cây cọc**, như thể chúng được đóng xuống đất ở bên trái và bên phải nó.

Nhưng ở đâu giữa hai cọc? Ta nhìn vào điểm chính giữa, tức là trung điểm. Đó là 1,5, và ở đó vế trái là 3,375. Quá tay. Thế thì chỗ chuyển từ "chưa đủ" sang "quá tay" nằm giữa 1 và 1,5, còn nửa từ 1,5 đến 2 có thể quên đi. Ta lại có đúng bài toán cũ, trên một đoạn ngắn bằng nửa. Cách này gọi là **phương pháp chia đôi**.

Nhân thì để máy lo, mỗi điểm giữa mất chừng ba phút. Alice ghi các cây cọc lên giấy, đủ mọi chữ số, vì chia đôi một con số thì không cần máy. Cột thứ tư ghi đúng những gì hiện trong các ô cửa. Ở đó kết quả nào cũng đã bị làm tròn dọc đường, nên máy tính bỏ túi có thể cho chữ số cuối khác đi.

| Bước | Nằm giữa | Điểm giữa | $d^2(3-d)$ trong các ô cửa | Điểm giữa ấy |
|---:|---|---:|---:|---|
| 1 | 1 và 2 | 1,5 | 3,375 | sâu quá |
| 2 | 1 và 1,5 | 1,25 | 2,734 | sâu quá |
| 3 | 1 và 1,25 | 1,125 | 2,374 | chưa đủ sâu |
| 4 | 1,125 và 1,25 | 1,1875 | 2,557 | sâu quá |
| 5 | 1,125 và 1,1875 | 1,15625 | 2,464 | sâu quá |
| 6 | 1,125 và 1,15625 | 1,140625 | 2,420 | sâu quá |

![Hình 2. Đường cong của d²(3 − d) trừ 2,4. Dưới 0 thì bóng còn chìm thêm, trên 0 thì bóng nổi lên. Các cây cọc khép dần quanh chỗ đổi dấu, nằm trong vòng tròn đen. Cọc 1,125 đã lọt vào trong vòng ấy.](figs/02-vi.svg)

Bước nào bác giữ cống cũng cầm mũi khoan đứng sau lưng hai bạn. "Vậy là 1,5 hả?" bác hỏi ở bước đầu, rồi ở bước thứ hai: "Vậy là 1,25 hả?" Alice giải thích rằng không phải số nào trong đó cả. Cả hai mới chỉ biết độ sâu nằm giữa hai số nào.

::: {.verse}
**Cây cọc thứ ba**

| Độ sâu nấp giữa hai cây,
| Gọi hoài chẳng biết mặt mày ra sao.
| Cọc ba ta đóng thêm vào,
| Nửa nào đổi dấu, nửa nào thì không?
| Nửa không, ta thả theo sông,
| Nửa kia lại cắt, vừa xong một lần.
| Cắt mười lượt, ngắn dần dần,
| Một nghìn phần cũ, một phần còn đây.
:::

## Bao giờ thì xong?

Bác thợ rèn hỏi khi nào thì khoan được. Thường thì chẳng ai trả lời nổi câu hỏi như thế. Ở đây thì trả lời được, ngay cả khi chưa làm bước nào.

Lúc đầu đoạn dài 1. Sau một bước, đoạn dài $\frac12$, sau hai bước $\frac14$, sau ba bước $\frac18$, và sau $n$ bước $\frac1{2^n}$. Bây giờ nếu bạn nêu điểm giữa của đoạn cuối cùng thì độ sâu thật nằm bên trái hoặc bên phải điểm ấy, cách nhiều nhất nửa đoạn. Vậy điểm giữa nêu ra sau $n$ bước có sai số nhiều nhất là $\frac1{2^{n+1}}$.

Bác thợ rèn khoan chính xác đến milimét, tức là 0,01 đêximét. Sau sáu bước, ta đưa cho bác điểm giữa của đoạn còn lại, sai số nhiều nhất là $\frac1{128}$, nhỏ hơn 0,01. Sáu bước, mỗi bước ba phút, là mười tám phút. Cứ thêm mười bước thì đoạn ngắn đi 1024 lần, tức là được thêm chừng ba chữ số.

![Hình 3. Đoạn chứa độ sâu, qua từng bước. Thanh nào cũng dài bằng nửa thanh ngay trên nó. Điểm giữa chỉ được vẽ ở năm bước đầu, về sau thanh ngắn quá.](figs/03-vi.svg)

Giữa hai cây cọc, đường cong trông thế nào cũng được. Cong cũng được, gợn sóng cũng được: miễn là không nhảy bậc, các nửa vẫn dài như thế và thời gian vẫn bằng ấy. Nhưng cũng vì thế mà phương pháp này chẳng học được gì từ đường cong. Chỗ đường cong bằng 0 gọi là **nghiệm**. Dù đường cong cho thấy rành rành rằng nghiệm ở sát cọc trái, phương pháp chia đôi vẫn đi vào chính giữa.

## Lời hứa chỉ nói: nhiều nhất là bao nhiêu

Oliver thấy trong bảng có một chỗ không vừa ý. Điểm giữa ở bước 3 là 1,125, vậy mà sau đó các điểm giữa lại sang 1,1875 rồi 1,15625. "Lúc trước còn tốt hơn," cậu nói.

Cậu nói đúng. Đến thứ Năm ta sẽ tìm được cách lấy nhiều chữ số của độ sâu này, và nó bắt đầu bằng 1,13414. Có số ấy rồi, ta nhìn lại các sai số:

| Bước | Điểm giữa | Sai số thật | Đã hứa: nhiều nhất |
|---:|---:|---:|---:|
| 1 | 1,5 | 0,366 | 0,5 |
| 2 | 1,25 | 0,116 | 0,25 |
| 3 | 1,125 | 0,009 | 0,125 |
| 4 | 1,1875 | 0,053 | 0,0625 |
| 5 | 1,15625 | 0,022 | 0,03125 |
| 6 | 1,140625 | 0,006 | 0,015625 |

Điểm giữa thứ ba ở gần là nhờ may, và lúc ấy không ai nhìn ra cái may đó. Thứ nhỏ đi sau mỗi bước là lời hứa ở cột cuối. Bảng này nói về điểm giữa mà bước ấy cắt vào. Điểm giữa thứ sáu nằm trong một đoạn dài $\frac1{32}$, nên lời hứa cho nó là $\frac1{64}$, tức 0,015625. Con số $\frac1{128}$ dành cho bác thợ rèn là của điểm giữa kế tiếp, sau nhát cắt thứ sáu.

![Hình 4. Các chấm là sai số thật của những điểm giữa, đường thẳng là lời hứa. Không chấm nào vượt lên cao hơn đường, nhưng các chấm nhảy lên nhảy xuống.](figs/04-vi.svg)

Còn thời gian, nên hai bạn làm tiếp quá bước thứ sáu. Ở bước thứ mười, điểm giữa là 1,1337890625. Máy làm tròn thành 1,134, tính vế trái và hiện 2,400. Thế là quá tay hay chưa đủ? Các ô cửa không nói. Với 1,134, giá trị thật là 2,3996, thiếu một chút, nhưng các ô cửa chỉ hiện được 2,399 hoặc 2,400, và 2,400 gần hơn. Từ đây làm thêm bước nào cũng vô ích, vì cộng hay trừ bây giờ chỉ do làm tròn mà ra. Chín nhát cắt trước đó thì dùng được. Chúng để lại một đoạn dài $\frac1{512}$, và điểm giữa của đoạn, chính là số 1,134 ấy, sai nhiều nhất chừng một phần nghìn đêximét, tức là một phần mười milimét.

## Nơi chia đôi không tìm được gì

Phương pháp này cần hai điều: ở hai cây cọc, dấu phải khác nhau, và ở giữa không được có chỗ nhảy bậc. Hãy xem chuyện gì xảy ra khi thiếu.

Hàm số $(x-1)^2$ bằng 0 tại 1, còn ở mọi chỗ khác đều lớn hơn 0. Đường cong đi xuống, chạm vào vạch, rồi lại đi lên. Bên nào bạn cũng gặp dấu cộng, dấu không đổi, và phương pháp chia đôi không bắt đầu được.

Hàm số $\dfrac1{x-1}$ nhỏ hơn 0 ở bên trái số 1 và lớn hơn 0 ở bên phải. Nếu bắt đầu với 0 và 3, việc chia đôi chạy ngon lành và khép dần về số 1. Nhưng ở đó làm gì có nghiệm. Hàm số nhảy vọt qua, từ rất thấp lên rất cao.

![Hình 5. Bên trái: đường cong chỉ chạm vào vạch, dấu không đổi. Bên phải: dấu có đổi, nhưng đường cong nhảy bậc và không có nghiệm.](figs/05-vi.svg)

Còn nếu giữa hai cọc có ba nghiệm, phương pháp chia đôi tìm ra một nghiệm và không hề nhắc đến hai nghiệm kia.

## Con đường đã đi

![Hình 6. Vòng lặp của phương pháp chia đôi. Chưa bắt đầu đã biết bao giờ xong: số bước được chọn ngay từ đầu.](figs/06-vi.svg)

Mười hai giờ kém mười lăm, bác thợ rèn khoan. Quả bóng chìm 1,134 đêximét, vậy khi hồ đầy, tâm bóng nằm dưới mặt nước 0,134 đêximét, tức 1,3 xentimét. Cánh tay được gắn vào đúng đó. Quả bóng thứ hai đến theo chuyến thuyền trưa. Oliver được phép xem, đứng cách hai mét.

Bóng nổi đúng như đã tính. Bác giữ cống để nó dập dềnh một lúc, tra dầu vào khớp nối, rồi ra chỗ cánh cống lớn, vì ở đó bác có một mối phiền cùng loại, mà lâu năm hơn. Cánh cống trượt sang ngang, và phải mở rộng đúng bằng độ sâu của nước. Nhưng hễ bác dời cánh cống thì nước cũng đổi, và cánh cống lại sai. Cứ chạy theo như thế có bắt được con số không?

## Bí mật toán học

> **Phương pháp chia đôi.** Cho $f$ liên tục trên $[a,b]$ với $f(a)<0<f(b)$. Lấy điểm giữa $m$ của đoạn. Nếu $f(m)>0$ thì đi tiếp với nửa trái, nếu $f(m)<0$ thì đi tiếp với nửa phải, còn nếu $f(m)=0$ thì dừng.
>
> **Lời hứa.** Sau $n$ bước, đoạn còn dài $\dfrac{b-a}{2^n}$ và chứa một nghiệm của $f$. Điểm giữa của đoạn cách nghiệm ấy nhiều nhất $\dfrac{b-a}{2^{n+1}}$.
>
> **Cần bao nhiêu bước.** Muốn sai số nhiều nhất là $\varepsilon$, chỉ cần $2^{n+1}\ge\dfrac{b-a}{\varepsilon}$.

Cách đọc các ký hiệu: $[a,b]$ là đoạn từ $a$ đến $b$, kể cả hai đầu mút. "Liên tục" nghĩa là không nhảy bậc. Ký hiệu $\varepsilon$ là sai số mà ta chấp nhận. Nếu $f(a)$ lớn hơn 0 còn $f(b)$ nhỏ hơn 0 thì đổi chỗ hai chữ trái và phải.

Vì sao các đoạn khép về một nghiệm? Đầu trái chỉ có thể dời sang phải, đầu phải chỉ có thể dời sang trái, và các đoạn ngắn đến mức nào cũng được. Theo các đoạn lồng nhau ở Chương 3, có đúng một điểm $p$ thuộc mọi đoạn. Các đầu trái tiến đến $p$, và tại mỗi đầu trái $f$ nhỏ hơn 0. Vì $f$ không nhảy bậc nên $f(p)$ không lớn hơn 0. Các đầu phải cũng cho ta biết theo cách ấy rằng $f(p)$ không nhỏ hơn 0. Vậy $f(p)=0$.

Cỗ máy làm hỏng bao nhiêu? Nếu giá trị của $f$ có thể lệch một lượng $e$, và gần nghiệm đường cong có độ dốc $s$, thì nghiệm có thể lệch chừng $\dfrac e{\lvert s\rvert}$. Ở đây độ dốc vào khoảng 2,9, thế là đủ dốc. Đường cong nào cắt vạch mà gần như nằm ngang thì cũng cỗ máy ấy sẽ cho ít chữ số hơn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai dấu khác nhau, không nhảy bậc | Ở 1 chưa đủ, ở 2 quá tay | Biết chắc là có cái để tìm |
| Chia đôi | Cây cọc thứ ba ở chính giữa | Bỏ một nửa, giữ nửa có đổi dấu |
| Biết trước số bước | Bác thợ rèn hỏi khi nào khoan được | Sắp xếp công việc trước khi làm |
| Lời hứa và cái may | 1,125 tốt hơn cả hai điểm sau | Tin vào chặn trên, đừng tin một điểm giữa riêng lẻ |
| Máy hết sức trước | 2,400 và không có câu trả lời | Dừng khi dấu chỉ còn là sai số làm tròn |
| Chạm và nhảy | Bên thì không tìm được gì, bên thì tìm nhầm chỗ | Kiểm tra điều kiện trước đã |

## Thử nghĩ xem

1. Tìm $\sqrt2$ bằng ba bước chia đôi. Dùng $f(x)=x^2-2$ giữa 1 và 2. Sau đó bạn biết được gì?
2. Hai cây cọc cách nhau 3, và sai số phải nhiều nhất là 0,001. Bao nhiêu bước thì đủ?
3. Một hàm số bằng $-1$ tại 0, bằng 5 tại 4 và không nhảy bậc. Giữa hai chỗ ấy hàm số có đúng ba nghiệm. Ngay ở bước đầu, có thể mất một nghiệm không? Có thể mất hết không?

::: {.answers}
**Lời giải.** 1. $f(1)=-1$, $f(2)=2$. Ở chính giữa, $f(1{,}5)=0{,}25$, quá tay. $f(1{,}25)=-0{,}4375$, chưa đủ. $f(1{,}375)=-0{,}109375$, chưa đủ. Vậy $\sqrt2$ nằm giữa 1,375 và 1,5, và điểm giữa 1,4375 sai nhiều nhất 0,0625. 2. Cần $2^{n+1}\ge3000$. Số $2^{11}=2048$ chưa đủ, còn $2^{12}=4096$ thì đủ, vậy 11 bước. 3. Nửa bị bỏ đi có hai đầu cùng dấu. Nếu ở cả ba nghiệm đường cong đều cắt vạch 0 thì qua mỗi nghiệm dấu đổi một lần, nên nửa ấy không chứa nghiệm nào hoặc chứa đúng hai. Chỉ mất đúng một nghiệm khi ở đó đường cong chỉ chạm vào vạch 0, như ở Hình 5 bên trái. Không thể mất hết cả ba, vì ở hai đầu của nửa được giữ lại, hai dấu khác nhau, mà hàm số thì không nhảy bậc.
:::

## Ghi chú lịch sử

**Mười sáu năm cho một điểm giữa.** Cắt đôi cũng là cách tìm một từ trong danh sách đã xếp thứ tự, và ở đó người ta gọi là tìm kiếm nhị phân. Trong cuốn *Programming Pearls*, Jon Bentley viết rằng chương trình tìm kiếm nhị phân đầu tiên được công bố năm 1946, còn chương trình đầu tiên chạy đúng với mọi độ dài của danh sách mãi đến năm 1962 mới có. Năm 2006, Joshua Bloch ở Google kể tiếp chuyện về sau. Chương trình ông viết cho Java có một lỗi, sau chừng chín năm mới làm hỏng việc của một người dùng, và chương trình mà Bentley đã chứng minh là đúng cũng có lỗi ấy. Điểm giữa được tính bằng (low + high) / 2. Với danh sách khoảng một tỉ mục, tổng này có thể quá lớn đối với máy.

*Nguồn: J. Bloch, "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", blog Google Research, ngày 2 tháng 6 năm 2006.*
