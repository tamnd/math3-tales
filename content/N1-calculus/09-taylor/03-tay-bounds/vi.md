---
title: Mười chữ số dưới ánh đèn
form: 2
quote: "Tôi mới khắc nhầm số bảy đúng một lần. Nó vẫn còn đấy, và người ta kéo nhau đến xem."
by: "Bác thợ khắc, nói về một tấm bia"
---

Ông coi âu thuyền viết đơn hàng bằng tay trái, vì tay phải còn đang giữ cánh cửa âu. *Cần con số của âu thứ hai để khắc biển đồng. Mười chữ số sau dấu phẩy. Biển vuông, 1,1 mét vuông, tôi chỉ có ngần ấy đồng. Nửa đêm thợ khắc bắt tay vào việc, mà đã khắc thì không tẩy được. Kolumm.*

Tờ giấy nhét qua khe cửa lúc chín giờ tối. Con số của âu thứ hai là $e$, khoảng $2{,}718$. Ở Chương 3 ta đã gặp nó trong nước của cái âu ấy: khi $n$ tăng, $(1+\frac1n)^n$ tiến dần tới đó. Người sao chép còn dầu thắp thêm một giờ, một cây bút chì, cùng Alice và Oliver vừa lỡ chuyến tàu điện cuối.

Chưa ai viết được số $e$ đến chữ số cuối cùng, vì nó không có chữ số cuối cùng. Làm sao lấy được mười chữ số, và chắc chắn đến cả chữ số thứ mười?

## Tám trăm năm hay mười ba dòng

Oliver biết cách làm ở Chương 3 và bắt tay vào luôn. Cậu lấy $n=13$, nhân một hồi thì được $2{,}62$. Với $n=100$, phần sai khoảng $0{,}014$, với $n=1000$ khoảng $0{,}0014$. Vậy phần sai chừng bằng $1{,}36$ chia cho $n$, và muốn thêm một chữ số thì số bước phải gấp mười. Nếu cậu muốn chắc tới nửa đơn vị ở chữ số thứ mười, tức $0{,}00000000005$, thì cần chừng $27$ tỉ bước, mà mỗi giây một bước thì mất hơn $800$ năm. Bác thợ khắc không đợi lâu đến thế.

Alice thì tìm một đường cong có độ cao đúng bằng $e$ ở một chỗ nào đó. Chiếc loa kèn trong truyện đầu là $e^x$, và ở miệng loa, tại $x=1$, nó bằng $e$. Chiếc loa lại có một cây đinh mà ở đó chẳng phải tính gì: tại $x=0$, độ cao và mọi đạo hàm đều bằng $1$. Vậy bản chép $T_n$ của chiếc loa, đọc ở miệng loa, chỉ là một tổng các phân số:

$$e\approx1+1+\frac1{2!}+\frac1{3!}+\frac1{4!}+\cdots+\frac1{n!}.$$

Nhưng dừng ở đâu? Ai cứ tính đến khi các chữ số có vẻ đứng yên rồi thôi là phó mặc cho may rủi. Lời hứa trong truyện trước cho biết chỗ dừng ngay từ khi chưa tính. Phần sai là mảnh kế tiếp, $\frac1{(n+1)!}$, nhân với một giá trị mà chiếc loa có trên quãng từ cây đinh ra miệng. Trên quãng ấy chiếc loa nằm giữa $1$ và $e$, mà Chương 3 đã chỉ ra $e$ nhỏ hơn $3$. Vậy

$$\frac1{(n+1)!}<e-T_n(1)<\frac3{(n+1)!}.$$

| Mảnh cuối cùng | Phần sai nhỏ hơn |
|---|---:|
| $\frac1{5!}$ | 0,0042 |
| $\frac1{8!}$ | 0,0000083 |
| $\frac1{10!}$ | 0,000000076 |
| $\frac1{12!}$ | 0,00000000049 |
| $\frac1{13!}$ | 0,000000000035 |

Ở hàng cuối, mười chữ số đầu sau dấu phẩy đều là $0$. Thế là Alice chọn dừng ở mảnh có $13!$, trong khi cô chưa làm phép chia nào. Tất cả là mười bốn số.

![Hình 1. Phần sai có bao nhiêu chữ số 0 sau dấu phẩy. Với cách của Alice, thêm một dòng là phần sai nhỏ hẳn đi. Oliver tới bước 13 mới được chữ số 0 đầu tiên, và phải tới bước 135 mới được chữ số 0 thứ hai.](figs/01-vi.svg)

## Cột số

Việc tính lại ngắn. Không ai phải chia cho $13!$ cả, vì mỗi mảnh chính là mảnh đứng trước đem chia cho số kế tiếp. Alice giữ mười hai chữ số sau dấu phẩy.

| Mảnh | Cách làm | Giá trị |
|---|---|---:|
| $1$ và $1$ | có sẵn | 2,000000000000 |
| $1/2!$ | chia cho 2 | 0,500000000000 |
| $1/3!$ | chia cho 3 | 0,166666666667 |
| $1/4!$ | chia cho 4 | 0,041666666667 |
| $1/5!$ | chia cho 5 | 0,008333333333 |
| $1/6!$ | chia cho 6 | 0,001388888889 |
| $1/7!$ | chia cho 7 | 0,000198412698 |
| $1/8!$ | chia cho 8 | 0,000024801587 |
| $1/9!$ | chia cho 9 | 0,000002755732 |
| $1/10!$ | chia cho 10 | 0,000000275573 |
| $1/11!$ | chia cho 11 | 0,000000025052 |
| $1/12!$ | chia cho 12 | 0,000000002088 |
| $1/13!$ | chia cho 13 | 0,000000000161 |
| Tổng | | 2,718281828447 |

::: {.verse}
**Cột số**

| Chia hai rồi lại chia ba,
| Chia tư, chia nữa, mảnh ra vụn dần.
| Mười ba, như hạt bụi trần,
| Gạch ngang, ghi rõ sai ngần ấy thôi.
|
| Phần sai nhỏ, chẳng nhờ trời,
| Nhỏ vì phải nhỏ, có lời ký đây.
:::

Oliver định cầm giấy chạy đi ngay. Cậu bảo phần sai nhỏ hơn $0{,}000000000035$, vậy mười chữ số đầu là đúng.

Giáo sư Abel đến đón hai bạn, và nãy giờ ông vẫn đứng sau lưng họ xem. Ông thấy có hai chỗ chưa ổn. Chỗ thứ nhất là cây bút chì. Công thức hứa về các mảnh đúng, còn Alice thì cộng các mảnh đã làm tròn. Từ $\frac1{3!}$ trở xuống có mười một dòng, và ở mỗi dòng, việc làm tròn gây sai nhiều nhất nửa đơn vị ở chữ số thứ mười hai. Mỗi dòng còn nhận một phần cái sai của dòng trên, nhiều nhất là một phần tư. Vậy mỗi dòng sai chưa tới $0{,}7$ đơn vị, cộng lại chưa tới tám. Alice để rộng ra là mười, tức $0{,}00000000001$. Phần này cũng phải ghi vào lời hứa.

## Khi nào một chữ số là chắc chắn?

Chỗ thứ hai đáng ngại hơn. Giáo sư viết ra $1{,}9999$ và $2{,}0001$. Hai số rất gần nhau mà không có chữ số nào giống nhau. Nếu ta chỉ biết một số nằm giữa hai số này thì đến chữ số đầu là $1$ hay $2$ ta cũng không biết. Vậy phần sai nhỏ thôi chưa đủ để một chữ số là chắc chắn.

Thế thì khi nào mới chắc? Ta viết ra cả hai đầu, tức số nhỏ nhất và số lớn nhất mà con số thật có thể bằng. Rồi ta đọc từ trái sang, đến khi nào hai bên hết giống nhau thì thôi. Alice làm đúng như vậy. Ở đầu dưới chỉ phải trừ phần làm tròn, vì tổng của cô vốn thiếu chứ không thừa. Ở đầu trên phải cộng cả phần làm tròn lẫn các mảnh còn thiếu, $10$ với $35$ đơn vị là $45$.

$$\begin{gathered}2{,}718281828447-0{,}000000000010=2{,}718281828437\\2{,}718281828447+0{,}000000000045=2{,}718281828492\end{gathered}$$

![Hình 2. Phía trên: hai đầu giống nhau tới chữ số thứ mười sau dấu phẩy, nên các chữ số ấy là chắc chắn. Phía dưới: hai đầu cũng gần nhau, mà không chữ số nào chắc chắn.](figs/02-vi.svg)

Cả hai đều bắt đầu bằng $2{,}7182818284$. Số $e$ nằm giữa hai số ấy nên cũng bắt đầu như vậy. Mười chữ số đều chắc, còn chữ số thứ mười một thì chưa biết. Nếu hai đầu chưa trùng nhau đủ mười chữ số, cô sẽ tính thêm một dòng và giữ thêm vài chữ số, để hai đầu lại gần nhau hơn.

::: {.verse}
**Gửi bác thợ khắc**

| Đầu này nói: số một,
|     Đầu kia bảo: số hai.
| Cách nhau một sợi tóc,
|     Bác thợ biết nghe ai?
|
| Ép hai đầu sát lại
|     Cho tới lúc trùng nhau
| Đủ những chữ cần khắc,
|     Rồi cầm đục, bắt đầu.
:::

## Cạnh của tấm biển

Đèn vẫn còn sáng, mà tấm biển thì còn phải cắt. Hình vuông rộng $1{,}1$ mét vuông có cạnh $\sqrt{1{,}1}$ mét. Bác thợ đồng cầm kéo cắt chuẩn tới một phần mười milimét.

Lần này đường cong là $\sqrt{1+x}$, đọc tại $x=0{,}1$. Vì sao lại chọn đường này? Vì cây đinh. Ta tìm một chỗ gần đấy mà mọi con số đều đã biết. Căn bậc hai của $1$ là $1$, và từ $1$ đến $1{,}1$ chỉ có một quãng ngắn. Căn bậc hai là lũy thừa $\frac12$, nên quy tắc lũy thừa cho độ dốc $\frac12(1+x)^{-1/2}$ và độ uốn $-\frac14(1+x)^{-3/2}$. Ở cây đinh, độ cao là $1$, độ dốc là $\frac12$, độ uốn là $-\frac14$, nên

$$T_2(x)=1+\frac x2-\frac{x^2}8,\qquad T_2(0{,}1)=1+0{,}05-0{,}00125=1{,}04875.$$

Đạo hàm cấp ba là $\frac38(1+x)^{-5/2}$. Ở cây đinh nó bằng $\frac38$, sang phải thì nhỏ dần nhưng vẫn dương. Vậy $\frac38$ là một cái trần, và lời hứa là $\frac38\cdot\frac{0{,}1^3}{6}=0{,}0000625$. Đó là một phần mười sáu milimét.

Dấu của đạo hàm còn cho biết thêm một điều. Phần sai cùng dấu với mảnh kế tiếp, mà ở đây mảnh ấy dương. Vậy bản chép thiếu, và cạnh tấm biển nằm giữa $1{,}04875$ và $1{,}0488125$ mét. Với vạch dốc $1+\frac x2$ thì ngược lại. Đường căn có độ uốn âm ở mọi chỗ, nên vạch dốc không bao giờ thiếu:

$$\sqrt{1+x}\le1+\frac x2\qquad\text{với mọi }x>-1.$$

![Hình 3. Đường căn màu xám và hai bản chép. Tại 0,1 mắt thường không phân biệt được chúng. Về phía âm 1, đường căn rơi dốc đứng, hai bản chép này không theo nổi.](figs/03-vi.svg)

Tại $x=1$, vẫn bản chép ấy cho $1{,}375$ làm căn bậc hai của $2$, mà lời hứa ở đó chỉ là $0{,}0625$. Muốn tính căn bậc hai của $2$ thì tìm một cây đinh gần hơn sẽ lợi hơn là tính thêm mảnh. Cách làm như sau: $4{,}1$ là $4\cdot1{,}025$, nên căn bậc hai của $4{,}1$ là $2\cdot\sqrt{1{,}025}$, mà từ $1$ đến $1{,}025$ thì rất gần. Ở câu hỏi 2, bạn có thể làm như vậy với số $2$.

## Một lời hứa cho cả một quãng

Cho tới giờ, mỗi lời hứa chỉ dành cho một chỗ. Nhưng trong lời hứa, quãng $s$ là một chữ, nên ta có thể đọc nó như một đường cong. Với con sóng của bể bơi, truyện trước đã tìm ra

$$\left|\sin x-\Bigl(x-\frac{x^3}6\Bigr)\right|\le\frac{|x|^5}{120}\qquad\text{tại mọi }x.$$

Vẽ bản chép, rồi chừa phía trên và phía dưới nó một khoảng hở bằng ngần ấy, ta được một **dải**, và con sóng chạy bên trong dải. Ai cần con sóng từ $-1$ đến $1$ thì dùng một bản chép này cho cả quãng, và không chỗ nào sai quá $\frac1{120}$, chưa tới một phần trăm. Có thể làm bảng số hay máy tính bỏ túi theo lối ấy: một quãng, một bản chép, một lời hứa cho mọi số trong quãng.

![Hình 4. Dải bao quanh bản chép của con sóng. Gần cây đinh, dải mỏng hơn cả nét vẽ. Ra xa, nó loe ra như miệng kèn.](figs/04-vi.svg)

Càng ra xa dải càng rộng. Tại $x=10$, lời hứa bảo rằng sin bằng $-157$, sai nhiều nhất $833$. Điều đó đúng. Nhưng ai cũng biết từ trước là sin không vượt quá $1$.

| Chỗ | Bản chép | Lời hứa | Giá trị thật |
|---|---:|---:|---:|
| $x=0{,}5$ | 0,4792 | 0,0003 | 0,4794 |
| $x=1$ | 0,8333 | 0,0083 | 0,8415 |
| $x=2$ | 0,6667 | 0,2667 | 0,9093 |
| $x=10$ | −156,7 | 833 | −0,5440 |

Mười giờ kém mười, Oliver cầm giấy chạy ra âu thuyền. Cạnh tấm biển là $1{,}0488$ mét, trên đó sẽ khắc $2{,}7182818284$. Mười phút sau thì đèn tắt.

![Hình 5. Tấm biển của âu thứ hai.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Đường đi của truyện này. Lời hứa được dùng theo ba cách.](figs/06-vi.svg)

Sáng hôm sau, trên bàn người sao chép có một tảng pho mát kèm lời cảm ơn từ âu thuyền. Tảng pho mát tròn, và nó lăn. Mặt bàn thì bằng phẳng, ít ra là mắt nhìn thấy thế. Vậy muốn đặt một vật cho nó nằm yên, chỗ đặt nằm ngang đã đủ chưa?

## Bí mật toán học

> **Các chữ số của $e$:** với mọi $n\ge1$, $\dfrac1{(n+1)!}<e-\sum_{k=0}^{n}\dfrac1{k!}<\dfrac3{(n+1)!}$.
>
> **Cách tính một giá trị kèm lời hứa:** chọn $f$ và một cây đinh $a$ gần $x$, ở đó đã biết các đạo hàm. Tìm một trần $M$ của $|f^{(n+1)}|$ giữa $a$ và $x$. Chọn $n$ sao cho $\frac{M}{(n+1)!}|x-a|^{n+1}$ đủ nhỏ. Cộng thêm sai số làm tròn của phép tính.
>
> **Chữ số chắc chắn:** nếu số thật nằm giữa $A$ và $B$ thì các chữ số đầu là chắc chắn cho tới chỗ $A$ và $B$ hết giống nhau.
>
> **Dấu:** với $x>a$, phần dư có dấu của $f^{(n+1)}$ nếu đạo hàm này chỉ có một dấu giữa $a$ và $x$. Với $x<a$, lấy dấu ấy nhân với $(-1)^{n+1}$.
>
> **Dải:** $x-\frac{x^3}6-\frac{|x|^5}{120}\le\sin x\le x-\frac{x^3}6+\frac{|x|^5}{120}$ với mọi số thực $x$.

Dòng đầu tiên còn cho biết $e$ không bao giờ bằng một tổng nào trong số đó, vì phần sai luôn lớn hơn $0$. Các đạo hàm của $e^x$ thì ở đây ta vẫn tạm tin, chờ đến Chương 16.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một con số là độ cao của một đường cong | $e$ ở miệng loa kèn | Biến con số thành một bản chép gồm các mảnh đã biết |
| Lời hứa có trước khi tính | Mười ba dòng, không hơn | Biết lúc nào thì dừng |
| Hai đầu | $1{,}9999$ và $2{,}0001$ | Quyết định chữ số nào là chắc chắn |
| Cây đinh gần | Căn của $1{,}1$ tính từ căn của $1$ | Ít mảnh mà được nhiều chữ số |
| Dải | Miệng kèn quanh con sóng | Một lời hứa cho cả một quãng |

## Thử nghĩ xem

1. Nếu Kolumm chỉ cần phần sai dưới $0{,}001$ thì Alice được dừng ở mảnh nào?
2. Căn bậc hai của $1{,}96$ là $1{,}4$, và $2=1{,}96\cdot(1+x)$ với $x\approx0{,}0204$. Từ đó tính căn bậc hai của $2$ thế nào, và vì sao cách này tốt hơn cây đinh $1$?
3. Có người tìm được một số là $0{,}49998$, sai nhiều nhất $0{,}00005$. Những chữ số nào sau dấu phẩy là chắc chắn?

::: {.answers}
**Lời giải.** 1. Ở mảnh $\frac1{6!}$, vì $\frac3{7!}=\frac3{5040}\approx0{,}0006$. Dừng ở $\frac1{5!}$ thì lời hứa mới là $0{,}0042$. 2. $\sqrt2=1{,}4\cdot\sqrt{1+x}$, và $T_2(x)$ cho $1{,}414213$. Lời hứa là $1{,}4\cdot\frac{x^3}{16}$, chưa tới một phần triệu. Quãng đi ngắn hơn khoảng năm mươi lần so với khi đóng đinh ở $1$, mà quãng này lại được lũy thừa ba. 3. Không chữ số nào. Con số nằm giữa $0{,}49993$ và $0{,}50003$, và hai đầu đã khác nhau ngay ở chữ số đầu tiên sau dấu phẩy.
:::

## Ghi chú lịch sử

**Mười tám chữ số, không một lời giải thích.** Năm 1748, Leonhard Euler đưa ra $e$ với $18$ chữ số thập phân trong một cuốn sách. Ông không nói lấy chúng từ đâu. Có lẽ ông đã tự tính, và chỉ cần khoảng $20$ mảnh của tổng có giai thừa là đủ. Con số của ông là $2{,}718281828459045235$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor.*

**Hai mảnh bị bỏ quên.** William Shanks buổi sáng tính các chữ số mới, buổi chiều ngồi kiểm lại phần đã làm buổi sáng. Năm 1873 ông đưa ra $707$ chữ số thập phân của $\pi$. Năm 1944, D. F. Ferguson tính bằng một công thức khác và thấy kết quả lệch từ chữ số thứ $528$ trở đi. Ông tìm ra rằng Shanks đã bỏ sót hai số hạng của một tổng. Vậy chỉ có $527$ chữ số đầu là đúng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Shanks", MacTutor.*
