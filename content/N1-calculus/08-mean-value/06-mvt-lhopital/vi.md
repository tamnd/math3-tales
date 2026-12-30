---
title: Không đấu với không
form: 2
quote: "Trận đấu kết thúc với tỉ số 0 đều. Đội nào cũng bảo đội mình đá hay hơn."
by: "Trang thể thao của một tờ báo rất nhỏ"
---

Cuộc đua xong đã một tuần mà hai bạn vẫn còn cãi nhau về lúc xuất phát. Đến cuối đường Alice bỏ xa Oliver, chuyện ấy không ai cãi. Nhưng có một tấm ảnh. Giáo sư Abel chụp đúng vào thời điểm cuộc đua bắt đầu. Hai con ngựa nhỏ chạy qua cột mốc, mũi ngang nhau, và sau mỗi con là một chiếc xe trượt đang lao đi. Ở mặt sau ông nắn nót ghi: Alice 0 mét, Oliver 0 mét, sau 0 giây. Oliver giữ tấm ảnh trong áo khoác, ai hỏi cũng đưa ra khoe. Lúc xuất phát, cậu nói, cậu nhanh chẳng kém gì cô.

Nếu cả hai cùng đi được không mét thì người này nhanh gấp mấy lần người kia?

![Hình 1. Tấm ảnh. Hai cái mũi ngựa ở ngay cột mốc, cả hai quãng đường đều bằng không.](figs/01-vi.svg)

## Một thương chẳng nói lên điều gì

Oliver đem quãng đường của mình chia cho của Alice, $0$ chia $0$. Bằng $1$, cậu nói, vì số nào chia cho chính số ấy cũng bằng $1$. Rồi cậu ngập ngừng, vì không chia cho số nào cũng bằng không, mà kết quả này cậu không thích bằng. Alice nhắc lại chia nghĩa là gì. Sáu chia hai bằng ba, vì ba lần hai là sáu. Vậy không chia không là số mà đem nhân với không thì được không. Số một làm được. Số năm cũng làm được, và mọi số khác cũng thế.

Vậy $\frac00$ không phải là một con số. Đó là một câu hỏi còn thiếu dữ kiện. Và có thể thấy rằng câu trả lời tùy vào chuyện hai số không ấy từ đâu mà ra. Cho $x$ dần đến $0$ và xem bốn thương mà cả tử lẫn mẫu đều dần đến $0$.

| Thương | $\frac xx$ | $\frac{5x}x$ | $\frac{x^2}x$ | $\frac x{x^3}$ |
|---|---:|---:|---:|---:|
| tại $x=0{,}1$ | 1 | 5 | 0,1 | 100 |
| tại $x=0{,}01$ | 1 | 5 | 0,01 | 10 000 |
| dần đến đâu | đến 1 | đến 5 | đến 0 | vượt qua mọi số |

::: {.verse}
**Không chia cho không**

| Không chia không được bao nhiêu?
| Bằng năm, bằng một, bằng nhiều cũng xong.
| Đứng ngay chỗ ấy mà trông
| Thì nào có thấy số không nói gì.
| Lùi ra một bước mà đi,
| Xem ai về chậm, ai thì về nhanh.
| Hai bên vận tốc rành rành,
| Đem chia hai số, ngọn ngành hiện ra.
:::

## Muộn hơn một chút

Thế thì đừng nhìn tấm ảnh nữa, Alice nói. Hãy nhìn muộn hơn một chút. Suốt đường cô chạy bốn mét một giây, nên sau $t$ giây cô đi được $g(t)=4t$ mét. Con ngựa của Oliver thì hụt hơi ngay từ bước đầu. Quãng đường của cậu là $f(t)=4\big(\sqrt{1+t}-1\big)$ mét.

| Số giây sau cột mốc | 1 | 0,1 | 0,01 |
|---|---:|---:|---:|
| Quãng đường của Alice (m) | 4 | 0,4 | 0,04 |
| Quãng đường của Oliver (m) | 1,657 | 0,1952 | 0,01995 |
| Của Oliver chia cho của Alice | 0,4142 | 0,4881 | 0,4988 |

Tại thời điểm $0$ thương không có giá trị. Nhưng ở gần thời điểm ấy thương đang tiến về một con số, và trông thì có vẻ là $\frac12$. Một nửa ấy ở đâu ra? Ở trên đồng hồ vận tốc. Vận tốc của Oliver là $f'(t)=\frac2{\sqrt{1+t}}$, nên cậu qua cột mốc với hai mét một giây. Alice qua cột mốc với bốn mét một giây. Hai chia bốn là một nửa. Hai quãng đường đều bằng không, nhưng hai vận tốc thì khác không, mà ở sát lúc xuất phát quãng đường gần bằng vận tốc nhân thời gian. Thời gian của hai người như nhau nên giản ước đi.

Vậy quy tắc là thế này: **nếu tử và mẫu cùng dần đến $0$ thì hãy xem thương của hai hệ số góc. Nếu thương này có giới hạn thì thương ban đầu cũng có đúng giới hạn ấy.** Đây là **quy tắc L'Hôpital**.

![Hình 2. Hai quãng đường ngay sau cột mốc. Gần 0, đường của Oliver nằm sát một đường thẳng chỉ dốc bằng một nửa đường của Alice.](figs/02-vi.svg)

## Vì sao quãng đường phải theo vận tốc

"Gần bằng" chưa phải là lý do. Nhưng chương này đã có sẵn một lý do. Định lý giá trị trung bình có một dạng cho hai hàm số, dạng Cauchy: giữa hai thời điểm luôn có một thời điểm mà hai vận tốc có cùng thương với hai quãng đường. Lần này thời điểm đầu là lúc xuất phát, và ở đó cả hai quãng đường bằng $0$. Vậy quãng đường đi được từ lúc xuất phát chính là $f(t)$ và $g(t)$, và

$$\frac{f(t)}{g(t)}=\frac{f(t)-f(0)}{g(t)-g(0)}=\frac{f'(c)}{g'(c)}\quad\text{với một }c\text{ nằm giữa }0\text{ và }t.$$

Đây là dấu bằng thật, không còn chữ "gần" nào nữa. Sau một giây hai quãng đường có thương $0{,}4142$, và hai vận tốc có đúng thương ấy tại thời điểm $c=0{,}4571$. Sau một phần mười giây thì tại $c=0{,}0494$, sau một phần trăm giây thì tại khoảng $c=0{,}005$. Thời điểm $c$ bị nhốt giữa $0$ và $t$. Khi $t$ dần đến $0$ thì $c$ phải đi theo, mà ở đó thương của hai vận tốc gần với $\frac12$.

![Hình 3. Ba giá trị của t, vẽ dài bằng nhau. Thời điểm c nằm giữa lúc xuất phát và t, không đi đâu khác được.](figs/03-vi.svg)

Oliver thử đánh cược. Cậu nói thương phải gần $\frac12$ đến mức nào, còn Alice nói từ lúc nào trở đi thì được. "Lệch không quá $0{,}01$," cậu ra điều kiện. Cô chỉ nhìn hai vận tốc. Thương của chúng là $\frac1{2\sqrt{1+t}}$, và với mọi thời điểm dưới $0{,}04$ thương này cách $\frac12$ không quá $0{,}01$. Nếu $t$ dưới $0{,}04$ thì $c$ cũng thế, nên thương của hai quãng đường cũng cách $\frac12$ không quá $0{,}01$. Cậu ra số nào cô cũng đáp được theo cách ấy, và chữ "giới hạn" nghĩa là như vậy.

Có hai điều phải đúng, thiếu thì lý do gãy. Tử và mẫu phải cùng dần đến $0$, vì nếu không thì quãng đường từ lúc xuất phát không phải là $f(t)$ và $g(t)$. Và ở gần chỗ ấy hệ số góc của mẫu không được bằng $0$, vì ta chia cho số đó. Còn chỗ ấy ở đâu cũng được. Tại $x=1$ cả $x^5-1$ và $x^3-1$ đều bằng $0$, hệ số góc của chúng là $5x^4$ và $3x^2$, vậy

$$\lim_{x\to1}\frac{x^5-1}{x^3-1}=\lim_{x\to1}\frac{5x^4}{3x^2}=\frac53.$$

## Cái xích đu, hay là được dùng hai lần

Đẩy xích đu một chút xíu thì chỗ ngồi lên cao thêm bao nhiêu? Dây dài $2$ mét. Nếu chỗ ngồi đã đi $20$ xentimét dọc theo cung tròn thì góc là $\frac{0{,}2}2=0{,}1$. Ở góc $x$, chỗ ngồi cao hơn điểm thấp nhất $2(1-\cos x)$ mét. So với $x^2$ thì thế nào? Tại $0$ lại là không đấu với không.

$$\frac{1-\cos x}{x^2}\quad\longrightarrow\quad\frac{\sin x}{2x}\quad\longrightarrow\quad\frac{\cos x}2$$

(Đạo hàm của sin và cosin thì ta tạm tin cho đến Chương 16.) Bước đầu cho một thương mới, và đó vẫn là không đấu với không. Vậy được phép dùng quy tắc lần nữa. Thương thứ ba dần đến $\frac12$. Bây giờ đọc ngược lại: vì thương thứ ba có giới hạn $\frac12$ nên thương thứ hai cũng thế, và vì thương thứ hai như thế nên thương thứ nhất cũng vậy. Vậy với góc nhỏ, chỗ ngồi lên cao khoảng $2\cdot\frac12x^2=x^2$ mét. Ở góc $0{,}1$ là một xentimét, ở góc $0{,}2$ là bốn. Đẩy xa gấp đôi thì lên cao gấp bốn.

![Hình 4. Xích đu dây dài hai mét. Đi hai mươi xentimét dọc theo cung thì lên một xentimét, đi bốn mươi thì lên bốn. Bên phải độ cao được vẽ lớn hơn thật.](figs/04-vi.svg)

Cũng bằng cách ấy ta biết chữ "một nửa" của căn sai bao nhiêu. Thương $\frac{\sqrt{1+x}-1-\frac x2}{x^2}$ dần đến $-\frac18$, sau hai bước. Vậy $\sqrt{1{,}1}$ gần bằng $1+0{,}05-\frac{0{,}01}8=1{,}04875$. Máy tính cho $1{,}04881$.

## Bữa sáng của Oliver

Một quy tắc dùng rồi thì khỏi phải nghĩ nữa, đó chính là thứ Oliver mong từ lâu. Sáng hôm sau cậu đem dùng cho mọi thứ có một gạch ngang ở giữa. Với $\frac{x^2+1}{x+1}$ ở gần $x=1$, cậu lấy hai hệ số góc $2x$ và $1$ rồi tuyên bố giới hạn là $2$. Alice thay số $1$ vào. Được $\frac22=1$. Chẳng có số không nào ở đó, cũng chẳng có gì phải làm. Không có $\frac00$ thì hai hệ số góc trả lời một câu hỏi không ai hỏi.

| Thương | Tử và mẫu dần đến | Thương của hai hệ số góc | Giới hạn thật |
|---|---|---|---:|
| $\frac{x^5-1}{x^3-1}$ tại $1$ | 0 và 0 | dần đến $\frac53$ | $\frac53$ |
| $\frac{x^2+1}{x+1}$ tại $1$ | 2 và 2 | dần đến 2, không được dùng | 1 |
| $\frac{x^2\sin(1/x)}x$ tại $0$ | 0 và 0 | không có giới hạn | 0 |

![Hình 5. Thương trong bữa sáng của Oliver đi qua số 1. Thương của hai hệ số góc đi qua số 2, và ở đây chẳng có gì để nói.](figs/05-vi.svg)

Dòng thứ ba là một cái bẫy tinh vi hơn. Trên tử là quãng đường rung của truyện trước, và hệ số góc của nó không có giới hạn tại $0$. Còn chính thương thì bằng $x\sin\frac1x$, độ lớn nhiều nhất là $|x|$, nên dần đến $0$. Vậy khi thương của hai hệ số góc không có giới hạn thì quy tắc im lặng. Quy tắc không bảo rằng giới hạn không có. Con đường này chỉ đi được một chiều.

Quy tắc còn những dạng khác. Quy tắc cũng đúng khi $x$ tăng ra vô cực, và đúng cả khi tử và mẫu cùng lớn vượt mọi số thay vì dần đến $0$. Dạng sau chứng minh phải cẩn thận hơn, ta tạm tin. Nhờ dạng ấy mà thấy được đoạn cuối cuộc đua. Thương của hai vận tốc là $\frac1{2\sqrt{1+t}}$, và càng về sau càng dần đến $0$. Vậy quãng đường của Oliver chia cho của Alice cũng dần đến $0$. Sau $99$ giây thương là $\frac1{11}$.

## Con đường đã đi

![Hình 6. Từ một thương chẳng nói gì đến một thương biết nói.](figs/06-vi.svg)

Vậy là Alice nhanh gấp đôi, ngay cả ở cột mốc. Oliver ngắm tấm ảnh rất lâu. Rồi cậu đem đi đóng khung.

::: {.verse}
**Tấm ảnh của Oliver**

| Tấm ảnh treo đầu giường,
| Tôi chẳng thua một bước.
| Hai mũi ngựa, một cột,
| Chẳng ai sau, ai trước.
|
| Nhưng rời cột một tí
| Cô đi hai, tôi một.
| Số không nào cũng thế,
| Mà tôi về sau chót.
:::

Treo khung thì phải có dây, còn đoạn dây thừa cậu đem căng ngang sân, vì trong cuộc đua cái quần dài của cậu bị ướt. Cậu kéo hết sức. Vậy mà ở giữa dây vẫn thấp hơn hai đầu. Mọi đường cong võng xuống như thế có gì chung, và điều ấy dùng được vào việc gì?

## Bí mật toán học

> **Quy tắc L'Hôpital.** Cho $f$ và $g$ khả vi trên $(a;b)$, và $g'(x)$ khác $0$ ở mọi chỗ trong khoảng ấy. Nếu $f(x)\to0$ và $g(x)\to0$ khi $x\to a^+$, và nếu $\dfrac{f'(x)}{g'(x)}\to L$ khi $x\to a^+$, thì cũng có $\dfrac{f(x)}{g(x)}\to L$. Từ bên trái cũng vậy, từ cả hai phía tại một điểm trong cũng vậy, và với $L=\infty$ hay $L=-\infty$ cũng vậy.
>
> **Các dạng khác.** Quy tắc cũng đúng khi $x\to\infty$ và khi $x\to-\infty$. Quy tắc cũng đúng nếu $|g(x)|\to\infty$, thay cho $f(x)\to0$ và $g(x)\to0$.
>
> **Điều quy tắc không nói.** Nếu $\dfrac{f'}{g'}$ không có giới hạn thì $\dfrac fg$ vẫn có thể có giới hạn.

Mũi tên $\to$ đọc là "dần đến", và $x\to a^+$ nghĩa là $x$ tiến đến $a$ từ bên phải. Hai hệ số góc tính riêng, tử ra tử, mẫu ra mẫu. Đây không phải là quy tắc đạo hàm của một thương. Nếu tại $a$ hai hàm $f$ và $g$ không có giá trị thì ta cứ cho giá trị ở đó bằng $0$, và lý do trong truyện lại dùng được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\frac00$ chẳng nói lên điều gì | Tấm ảnh ở cột mốc | Biết lúc nào còn phải làm tiếp |
| So hai vận tốc | Hai so với bốn mét một giây | Tìm giới hạn của một thương |
| Thời điểm $c$ bị nhốt | Ba thanh, thanh nào cũng có một chấm ở trong | Hiểu vì sao quy tắc đúng |
| Dùng hai lần rồi đọc ngược | Cái xích đu | Biết sau chữ "gần bằng" còn lại gì |
| Kiểm tra trước khi dùng | Bữa sáng của Oliver | Khỏi ra giới hạn sai từ một quy tắc đúng |

## Thử nghĩ xem

1. Tìm giới hạn của $\frac{\sqrt[3]{1+x}-1}x$ khi $x$ dần đến $0$.
2. Tìm giới hạn của $\frac{x^4-16}{x^3-8}$ khi $x$ dần đến $2$.
3. Oliver tìm giới hạn của $\frac{x+3}{x+1}$ tại $0$ bằng hai hệ số góc: $\frac11=1$. Sai ở đâu, và giới hạn là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tử và mẫu cùng dần đến $0$. Hai hệ số góc là $\frac13(1+x)^{-2/3}$ và $1$, nên giới hạn là $\frac13$. 2. Tử và mẫu cùng dần đến $0$. Hai hệ số góc là $4x^3$ và $3x^2$, thương của chúng là $\frac{4x}3$ và dần đến $\frac83$. 3. Tại $0$ tử và mẫu là $3$ và $1$ chứ không phải $0$ và $0$, nên không dùng quy tắc được. Thương liên tục tại $0$, và giới hạn là $3$.
:::

## Ghi chú lịch sử

**Một quy tắc giá ba trăm bảng.** Hầu tước de L'Hôpital học phép tính mới từ chàng trai trẻ Johann Bernoulli. Ngày 17 tháng 3 năm 1694 ông viết thư ngỏ ý trả Bernoulli ba trăm bảng một năm, đổi lại Bernoulli dành cho ông vài giờ làm việc và báo cho ông các phát hiện của mình, không được kể cho ai khác. Bernoulli nhận lời. Năm 1696 cuốn sách giáo khoa đầu tiên về phép tính vi phân ra đời, trong đó L'Hôpital cảm ơn anh em Bernoulli một cách chung chung. Sau khi ông mất, Bernoulli nói rằng về thực chất cuốn sách là của mình. Người ta không tin lắm. Năm 1921 tìm thấy một bản chép các bài giảng cũ của Bernoulli, và thấy cuốn sách theo sát các bài giảng ấy đến mức nào. Quy tắc đến nay vẫn mang tên người trả tiền.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Guillaume François Antoine Marquis de L'Hôpital", MacTutor.*
