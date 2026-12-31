---
title: Số 0 đấu với số 0
form: 2
quote: "Trận đấu kết thúc với tỉ số 0 đều. Đội nào cũng bảo đội mình đá hay hơn."
by: "Trang thể thao của một tờ báo rất nhỏ"
---

Cuộc đua xong đã một tuần mà hai bạn vẫn còn cãi nhau về lúc xuất phát. Đến cuối đường Alice bỏ xa Oliver, chuyện ấy không ai cãi. Nhưng có một tấm ảnh. Giáo sư Abel chụp đúng vào thời điểm cuộc đua bắt đầu. Hai con ngựa nhỏ chạy qua cột mốc, mũi ngang nhau, và sau mỗi con là một chiếc xe trượt đang lao đi. Ở mặt sau ông nắn nót ghi: Alice 0 mét, Oliver 0 mét, sau 0 giây. Oliver giữ tấm ảnh trong áo khoác, ai hỏi cũng đưa ra khoe. Lúc xuất phát, cậu nói, cậu nhanh chẳng kém gì cô.

Nếu cả hai cùng đi được $0$ mét thì người này nhanh gấp mấy lần người kia?

![Hình 1. Tấm ảnh. Hai cái mũi ngựa ở ngay cột mốc, cả hai quãng đường đều bằng 0.](figs/01-vi.svg)

## Một thương chẳng nói lên điều gì

Oliver đem quãng đường của mình chia cho của Alice, $0$ chia $0$. Bằng $1$, cậu nói, vì số nào chia cho chính số ấy cũng bằng $1$. Rồi cậu ngập ngừng, vì $0$ chia cho số nào cũng bằng $0$, mà kết quả này thì cậu không thích. Alice nhắc lại chia nghĩa là gì. Sáu chia hai bằng ba, vì ba lần hai là sáu. Vậy $0$ chia $0$ là số nào mà đem nhân với $0$ thì được $0$. Số một làm được. Số năm cũng làm được, và mọi số khác cũng thế.

Vậy $\frac00$ không phải là một con số. Người ta gọi đó là **dạng vô định**: chỉ nhìn hai số $0$ thì không ai biết được đáp số. Đáp số tùy vào chuyện hai số $0$ ấy từ đâu mà ra. Cho $x$ dần đến $0$ và xem bốn thương mà cả tử lẫn mẫu đều dần đến $0$.

| Thương | $\frac xx$ | $\frac{5x}x$ | $\frac{x^2}x$ | $\frac x{x^3}$ |
|---|---:|---:|---:|---:|
| tại $x=0{,}1$ | 1 | 5 | 0,1 | 100 |
| tại $x=0{,}01$ | 1 | 5 | 0,01 | 10 000 |
| dần đến đâu | đến 1 | đến 5 | đến 0 | vượt qua mọi số |

::: {.verse}
**Số 0 chia cho số 0**

| 0 chia 0, hỏi bao nhiêu?
| Bằng năm, bằng một, bằng nhiều cũng xong.
| Đứng ngay chỗ ấy mà trông
| Thì nào có thấy số 0 nói gì.
| Lùi ra một chút, xem đi:
| Hai xe, hai vận tốc ghi rành rành.
| Lấy hai vận tốc chia nhanh,
| Ra ngay đáp số, ngọn ngành là đây.
:::

## Muộn hơn một chút

Thế thì đừng nhìn tấm ảnh nữa, Alice nói. Hãy nhìn muộn hơn một chút. Suốt đường cô chạy bốn mét một giây, nên sau $t$ giây cô đi được $g(t)=4t$ mét. Con ngựa của Oliver thì hụt hơi ngay từ bước đầu. Quãng đường của cậu là $f(t)=4\big(\sqrt{1+t}-1\big)$ mét.

| Số giây sau cột mốc | 1 | 0,1 | 0,01 |
|---|---:|---:|---:|
| Quãng đường của Alice (m) | 4 | 0,4 | 0,04 |
| Quãng đường của Oliver (m) | 1,657 | 0,1952 | 0,01995 |
| Của Oliver chia cho của Alice | 0,4142 | 0,4881 | 0,4988 |

Tại thời điểm $0$ thương không có giá trị. Nhưng ở gần thời điểm ấy thương dần đến một con số, trông có vẻ là $\frac12$. Một nửa ấy ở đâu ra? Ở trên đồng hồ vận tốc. Đạo hàm của căn là một chia cho hai lần căn, như ở Chương 7. Vậy vận tốc của Oliver là $f'(t)=4\cdot\frac1{2\sqrt{1+t}}=\frac2{\sqrt{1+t}}$, và tại $t=0$ thì bằng $2$. Cậu qua cột mốc với hai mét một giây. Alice qua cột mốc với bốn mét một giây. Hai chia bốn là một nửa. Hai quãng đường đều bằng $0$, nhưng hai vận tốc thì khác $0$, mà ở sát lúc xuất phát quãng đường gần bằng vận tốc nhân thời gian. Thời gian của hai người như nhau nên giản ước đi.

Vậy quy tắc là thế này: **nếu tử và mẫu cùng dần đến $0$, và ở gần chỗ ấy độ dốc của mẫu khác $0$, thì hãy xem tỉ số hai độ dốc. Nếu tỉ số này có giới hạn thì thương ban đầu cũng có đúng giới hạn ấy.** Đây là **quy tắc L'Hôpital**.

![Hình 2. Hai quãng đường ngay sau cột mốc. Gần 0, đường của Oliver nằm sát một đường thẳng chỉ dốc bằng một nửa đường của Alice.](figs/02-vi.svg)

## Vì sao quãng đường phải theo vận tốc

"Gần bằng" chưa phải là lý do. Nhưng chương này đã có sẵn một lý do. Định lý giá trị trung bình có một dạng cho hai hàm số, dạng Cauchy. Nếu giữa hai thời điểm xe này chỉ đi được một nửa quãng đường của xe kia, thì ở giữa có một lúc xe này chạy chậm đúng bằng một nửa xe kia. Với tỉ số nào khác cũng vậy: có một thời điểm mà tỉ số hai vận tốc đúng bằng tỉ số hai quãng đường. Lần này thời điểm đầu là lúc xuất phát, và ở đó cả hai quãng đường bằng $0$. Vậy quãng đường đi được từ lúc xuất phát chính là $f(t)$ và $g(t)$, và

$$\frac{f(t)}{g(t)}=\frac{f(t)-f(0)}{g(t)-g(0)}=\frac{f'(c)}{g'(c)}\quad\text{với một }c\text{ nằm giữa }0\text{ và }t.$$

Đây là dấu bằng thật, không còn chữ "gần" nào nữa. Sau một giây tỉ số hai quãng đường là $0{,}4142$, và tỉ số hai vận tốc đúng bằng số ấy tại thời điểm $c=0{,}4571$. Sau một phần mười giây thì tại $c=0{,}0494$, sau một phần trăm giây thì tại khoảng $c=0{,}005$. Thời điểm $c$ bị nhốt giữa $0$ và $t$. Vậy khi $t$ dần đến $0$ thì $c$ cũng dần đến $0$, mà ở đó tỉ số hai vận tốc gần với $\frac12$.

![Hình 3. Ba giá trị của t, vẽ dài bằng nhau. Thời điểm c nằm giữa lúc xuất phát và t, không đi đâu khác được.](figs/03-vi.svg)

Oliver thử đánh cược. Cậu nói thương phải gần $\frac12$ đến mức nào, còn Alice nói từ lúc nào trở đi thì được. "Lệch không quá $0{,}01$," cậu ra điều kiện. Cô chỉ nhìn hai vận tốc. Tỉ số của chúng là $\frac1{2\sqrt{1+t}}$, và với mọi thời điểm dưới $0{,}04$ tỉ số này cách $\frac12$ không quá $0{,}01$. Nếu $t$ dưới $0{,}04$ thì $c$ cũng thế, nên tỉ số hai quãng đường cũng cách $\frac12$ không quá $0{,}01$. Cậu ra số nào cô cũng đáp được theo cách ấy, và chữ "giới hạn" nghĩa là như vậy.

Có hai điều phải đúng, thiếu một là lập luận hỏng. Tử và mẫu phải cùng dần đến $0$, vì nếu không thì quãng đường từ lúc xuất phát không phải là $f(t)$ và $g(t)$. Và ở gần chỗ ấy độ dốc của mẫu không được bằng $0$, vì ta chia cho số đó. Còn chỗ ấy ở đâu cũng được. Tại $x=1$ cả $x^5-1$ và $x^3-1$ đều bằng $0$, đạo hàm của chúng là $5x^4$ và $3x^2$, vậy

$$\lim_{x\to1}\frac{x^5-1}{x^3-1}=\lim_{x\to1}\frac{5x^4}{3x^2}=\frac53.$$

## Cái xích đu, và chuyện dùng quy tắc hai lần

Đẩy xích đu một chút xíu thì chỗ ngồi lên cao thêm bao nhiêu? Dây dài $2$ mét. Ta đo góc bằng quãng đường dọc theo cung tròn chia cho độ dài sợi dây. Nếu chỗ ngồi đã đi $20$ xentimét thì góc là $\frac{0{,}2}2=0{,}1$, tức là gần sáu độ. Ở góc $x$, chỗ ngồi ở dưới cành cây $2\cos x$ mét, vì cosin cho ta biết đúng điều ấy. Lúc đứng yên thì chỗ ngồi ở dưới cành cây trọn $2$ mét, nên $\cos0=1$. Vậy chỗ ngồi đã lên cao thêm phần chênh lệch, $2-2\cos x=2(1-\cos x)$ mét.

So với $x^2$ thì $1-\cos x$ thế nào? Tại $0$ lại là số $0$ đấu với số $0$, nên ta lấy đạo hàm của tử và của mẫu. Kết quả vẫn là số $0$ đấu với số $0$, nên ta lấy đạo hàm lần nữa.

$$\text{đầu tiên: }\frac{1-\cos x}{x^2}\qquad\text{lần một: }\frac{\sin x}{2x}\qquad\text{lần hai: }\frac{\cos x}2$$

(Đạo hàm của sin và cosin thì ta tạm tin cho đến Chương 16.) Thương thứ ba dần đến $\frac{\cos0}2=\frac12$. Bây giờ đọc ngược lại: vì thương thứ ba có giới hạn $\frac12$ nên thương thứ hai cũng thế, và vì thương thứ hai như thế nên thương thứ nhất cũng vậy. Vậy với góc nhỏ, chỗ ngồi lên cao khoảng $2\cdot\frac12x^2=x^2$ mét. Ở góc $0{,}1$ là một xentimét, ở góc $0{,}2$ là bốn. Đẩy xa gấp đôi thì lên cao gấp bốn.

![Hình 4. Xích đu dây dài hai mét. Đi hai mươi xentimét dọc theo cung thì lên một xentimét, đi bốn mươi thì lên bốn. Bên phải là đúng hai chỗ ấy, với độ cao được vẽ lớn hơn thật.](figs/04-vi.svg)

Cách này cũng giúp ta tính căn. Trong cuộc đua ta đã thấy khi $x$ nhỏ thì $\sqrt{1+x}$ gần bằng $1+\frac x2$. Lấy như thế thì sai chừng bao nhiêu? Ta đem phần sai so với $x^2$. Lấy đạo hàm hai lần của $\sqrt{1+x}-1-\frac x2$ và của $x^2$ thì được $-\frac1{4(1+x)\sqrt{1+x}}$ và $2$, tại $0$ là $-\frac14$ chia cho $2$. Vậy thương dần đến $-\frac18$, và phần sai gần bằng $-\frac18x^2$. Với $\sqrt{1{,}1}$ thì được $1+0{,}05-0{,}00125=1{,}04875$. Máy tính cho $1{,}04881$.

## Bữa sáng của Oliver

Một quy tắc dùng rồi thì khỏi phải nghĩ nữa, đó chính là thứ Oliver mong từ lâu. Sáng hôm sau cậu đem dùng cho mọi thứ có một gạch ngang ở giữa. Với $\frac{x^2+1}{x+1}$ ở gần $x=1$, cậu lấy hai độ dốc $2x$ và $1$ rồi tuyên bố giới hạn là $2$. Alice thay số $1$ vào. Được $\frac22=1$. Có số $0$ nào đâu, nên có gì phải làm. Không có $\frac00$ thì lý do của quy tắc cũng mất, và hai độ dốc đã cho một con số sai.

| Thương | Tử và mẫu dần đến | Tỉ số hai độ dốc | Giới hạn thật |
|---|---|---|---:|
| $\frac{x^5-1}{x^3-1}$ tại $1$ | 0 và 0 | dần đến $\frac53$ | $\frac53$ |
| $\frac{x^2+1}{x+1}$ tại $1$ | 2 và 2 | dần đến 2, không được dùng | 1 |
| $\frac{x^2\sin(1/x)}x$ tại $0$ | 0 và 0 | không có giới hạn | 0 |

![Hình 5. Thương trong bữa sáng của Oliver đi qua số 1. Tỉ số hai độ dốc đi qua số 2, mà đó không phải là giới hạn.](figs/05-vi.svg)

Dòng thứ ba là một cái bẫy tinh vi hơn. Trên tử là quãng đường $w(x)$ có cái kim đu mãi trong truyện trước, và độ dốc của quãng đường ấy không có giới hạn tại $0$. Còn chính thương thì bằng $x\sin\frac1x$, độ lớn nhiều nhất là $|x|$, nên dần đến $0$. Vậy khi tỉ số hai độ dốc không có giới hạn thì quy tắc im lặng. Quy tắc không bảo rằng thương không có giới hạn. Quy tắc này chỉ dùng được theo một chiều.

Quy tắc còn hai dạng khác: vẫn đúng khi $x$ tăng ra vô cực, và vẫn đúng khi tử và mẫu cùng lớn vượt mọi số thay vì dần đến $0$. Dạng sau chứng minh phải cẩn thận hơn, ta tạm tin. Nhờ dạng ấy mà thấy được đoạn cuối cuộc đua. Tỉ số hai vận tốc là $\frac1{2\sqrt{1+t}}$, và càng về sau càng dần đến $0$. Vậy quãng đường của Oliver chia cho của Alice cũng dần đến $0$. Sau $99$ giây thương là $\frac1{11}$.

## Con đường đã đi

![Hình 6. Từ một thương chẳng nói gì đến một thương biết nói.](figs/06-vi.svg)

Vậy là ở cột mốc Alice nhanh đúng gấp đôi. Oliver ngắm tấm ảnh rất lâu. Rồi cậu đem đi đóng khung.

::: {.verse}
**Tấm ảnh của Oliver**

| Tấm ảnh treo đầu giường,
| Tôi chẳng thua một bước.
| Hai mũi ngựa, một cột,
| Chẳng ai sau, ai trước.
|
| Nhưng rời cột chút xíu
| Cô đã đi gấp đôi.
| Hai số 0 giống hệt,
| Vận tốc khác xa rồi.
:::

Treo khung thì phải có dây, còn đoạn dây thừa cậu đem căng ngang sân, để phơi cái quần dài mới giặt. Cậu kéo hết sức. Vậy mà ở giữa dây vẫn thấp hơn hai đầu. Mọi đường cong võng xuống như thế có gì chung, và điều ấy dùng được vào việc gì?

## Bí mật toán học

> **Quy tắc L'Hôpital.** Cho $f$ và $g$ khả vi trên $(a;b)$, và $g'(x)$ khác $0$ ở mọi chỗ trong khoảng ấy. Nếu $f(x)\to0$ và $g(x)\to0$ khi $x\to a^+$, và nếu $\dfrac{f'(x)}{g'(x)}\to L$ khi $x\to a^+$, thì cũng có $\dfrac{f(x)}{g(x)}\to L$. Từ bên trái cũng vậy, từ cả hai phía tại một điểm trong cũng vậy, và với $L=\infty$ hay $L=-\infty$ cũng vậy.
>
> **Các dạng khác.** Quy tắc cũng đúng khi $x\to\infty$ và khi $x\to-\infty$. Quy tắc cũng đúng nếu $|g(x)|\to\infty$, thay cho $f(x)\to0$ và $g(x)\to0$.
>
> **Điều quy tắc không nói.** Nếu $\dfrac{f'}{g'}$ không có giới hạn thì $\dfrac fg$ vẫn có thể có giới hạn.

Mũi tên $\to$ đọc là "dần đến", và $x\to a^+$ nghĩa là $x$ dần đến $a$ từ bên phải. Đạo hàm của tử và của mẫu tính riêng từng cái. Đây không phải là quy tắc đạo hàm của một thương. Nếu tại $a$ hai hàm $f$ và $g$ không có giá trị thì ta cứ cho giá trị ở đó bằng $0$, và lý do trong truyện lại dùng được.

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
3. Oliver tìm giới hạn của $\frac{x+3}{x+1}$ tại $0$ bằng hai độ dốc: $\frac11=1$. Sai ở đâu, và giới hạn là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tử và mẫu cùng dần đến $0$. Hai độ dốc là $\frac13(1+x)^{-2/3}$ và $1$, nên giới hạn là $\frac13$. 2. Tử và mẫu cùng dần đến $0$. Hai độ dốc là $4x^3$ và $3x^2$, thương của chúng là $\frac{4x}3$ và dần đến $\frac83$. 3. Tại $0$ tử và mẫu là $3$ và $1$ chứ không phải $0$ và $0$, nên không dùng quy tắc được. Thương liên tục tại $0$, và giới hạn là $3$.
:::

## Ghi chú lịch sử

**Một quy tắc giá ba trăm livre.** Hầu tước de L'Hôpital học phép tính mới từ chàng trai trẻ Johann Bernoulli. Ngày 17 tháng 3 năm 1694 ông viết thư ngỏ ý trả Bernoulli ba trăm livre một năm (livre là tiền Pháp thời ấy), đổi lại Bernoulli dành cho ông vài giờ làm việc và báo cho ông các phát hiện của mình, không được kể cho ai khác. Bernoulli nhận lời. Năm 1696 cuốn sách giáo khoa đầu tiên về phép tính vi phân ra đời, trong đó L'Hôpital chỉ cảm ơn chung chung anh em Bernoulli. Sau khi ông mất, Bernoulli nói rằng về thực chất cuốn sách là của mình. Người ta không tin lắm. Năm 1921 tìm thấy một bản chép các bài giảng cũ của Bernoulli, và thấy cuốn sách theo sát các bài giảng ấy đến mức nào. Quy tắc đến nay vẫn mang tên người trả tiền.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Guillaume François Antoine Marquis de L'Hôpital", MacTutor.*
