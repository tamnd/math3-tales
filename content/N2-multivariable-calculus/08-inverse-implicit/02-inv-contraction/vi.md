---
title: Tấm bản đồ trên sàn nhà
form: 2
quote: "Tôi đã được thấy cả vùng, mà chưa hề bước ra khỏi nhà."
by: "Tấm thảm chùi chân, nói về tấm bản đồ trải trên lưng mình"
---

Oliver đứng hẳn hai chân lên bếp lò mà không bị bỏng, vì bếp lò được vẽ bằng bút chì.

Lúc đầu cô Sevlumma, người vẽ bản đồ, trải ra tấm bản đồ của cả vùng. Nó nằm trên sàn nhà gỗ, nhà gỗ nằm trong vùng, và cô bé Alice đã hỏi có điểm nào của tờ giấy nằm đúng vào chỗ của mình không. Nhưng trên tờ ấy, nhà gỗ còn nhỏ hơn một hạt cát, chẳng ai nhìn được vào trong. Thế là cô Sevlumma cuộn bản đồ lại và lấy ra bản vẽ mặt sàn. Cô không thích bỏ sót thứ gì, nên cô vẽ mỗi chiều dài bằng nửa chiều thật. Sàn dài $6$ mét, rộng $4$ mét, bản vẽ dài $3$ mét, rộng $2$ mét. Cô quăng nó xuống, và nó nằm xoay đi một phần tư vòng. Giờ thì bếp lò trên giấy ở cạnh cái bàn thật, còn cửa sổ của bức tường phía bắc thì trên giấy lại ở phía tây.

Oliver nhìn cảnh lộn xộn dưới chân và chắc chắn một điều. Nét chì nào cũng nằm sai chỗ, nên nếu có một điểm nằm đúng chỗ thì quả là may lạ lùng. Có phải nhờ may không? Và làm sao tìm ra điểm ấy, khi điểm nào trông cũng như điểm nào?

## Nhìn, đi tới, rồi nhìn lại

![Hình 1. Sàn nhà gỗ nhìn từ trên xuống, trên sàn là bản vẽ, mỗi chiều bằng nửa, nằm xoay đi một phần tư vòng. Trong bản vẽ ta gặp lại bếp lò, cái bàn và cửa sổ. Điểm nào của tờ giấy nằm đúng chỗ mà nó vẽ?](figs/01-vi.svg)

Ta đo từ góc dưới bên trái, bằng mét, về phía đông và phía bắc. Với bản vẽ đang nằm như thế, góc này được vẽ tại $(4;\ 0{,}5)$. Trên sàn đi một mét về đông thì trên giấy đi nửa mét về bắc. Trên sàn đi một mét về bắc thì trên giấy đi nửa mét về tây. Vậy chỗ $(x;\ y)$ của sàn được vẽ tại

$$g(x,y)=\Bigl(4-\frac y2;\ \frac12+\frac x2\Bigr).$$

Alice không có cách nào để tìm điểm ấy, nên cô làm việc dễ nghĩ ra nhất. Cô chui xuống gầm bàn, vào tận góc $(0;\ 0)$, rồi hỏi: góc này ở đâu trên giấy? Ở $(4;\ 0{,}5)$. Cô đi tới đó. Bây giờ cô đứng tại $(4;\ 0{,}5)$, và cô lại hỏi chỗ này ở đâu trên giấy, rồi lại đi tới. Cứ thế mãi.

| Lượt đi | Alice tới | Quãng đi, bằng mét |
|---|---|---|
| 1 | $(4;\ 0{,}5)$ | khoảng $4{,}03$ |
| 2 | $(3{,}75;\ 2{,}5)$ | khoảng $2{,}02$ |
| 3 | $(2{,}75;\ 2{,}375)$ | khoảng $1{,}01$ |
| 4 | $(2{,}8125;\ 1{,}875)$ | khoảng $0{,}50$ |
| 5 | $(3{,}0625;\ 1{,}90625)$ | khoảng $0{,}25$ |

Lượt sau dài bằng nửa lượt trước. Sau lượt thứ mười, cô chỉ còn nhích mấy ngón chân, và cô đứng sát chỗ $(3;\ 2)$. Có phải điểm ấy đây không? Chỗ nào được vẽ ngay tại chính nó thì phải có $x=4-\frac y2$ và $y=\frac12+\frac x2$. Thế dòng sau vào dòng trước: $x=\frac{15}4-\frac x4$, vậy $x=3$ và $y=2$. Alice đánh một dấu thập ở đó. Chỗ $(3;\ 2)$ của sàn được vẽ ngay tại $(3;\ 2)$. Chỗ mà một quy tắc đưa về chính nó gọi là **điểm bất động** của quy tắc ấy.

![Hình 2. Các lượt đi của Alice từ góc (0; 0). Chúng vòng quanh dấu thập ở (3; 2) và mỗi lúc một gần hơn.](figs/02-vi.svg)

Oliver ngờ rằng đó là nhờ cái góc. Cậu xuất phát từ $(6;\ 0)$. Còn con mèo Euclid đang ngủ ở $(5;\ 4)$ thì được bế đi hết chỗ này đến chỗ khác. Cả ba đều về đến cùng một dấu thập.

![Hình 3. Ba chỗ xuất phát, một chỗ đến. Ở mỗi chấm lại có người tìm xem chỗ mình đứng được vẽ ở đâu trên giấy.](figs/03-vi.svg)

## Vì sao không có hai điểm

Vì sao lại như vậy? Với độ dài, bản vẽ chỉ làm một việc: chia đôi. Lấy hai chỗ trên sàn cách nhau $d$ mét. Hình vẽ của chúng cách nhau $d/2$, dù tờ giấy nằm xoay thế nào.

Giả sử có hai điểm khác nhau đều nằm đúng chỗ. Trên sàn chúng cách nhau $d$. Hình vẽ của chúng nằm ngay trên chúng, nên cũng cách nhau $d$. Thế nhưng hình vẽ thì phải cách nhau $d/2$. Vậy $d=d/2$, mà điều này chỉ đúng khi $d=0$. Do đó có nhiều nhất một điểm nằm đúng chỗ.

Hệ số không nhất thiết là $\frac12$. Giả sử quy tắc $g$ có một số cố định $L<1$ sao cho khoảng cách mới của hai chỗ bất kỳ luôn không quá $L$ lần khoảng cách cũ. Khi đó $g$ được gọi là **ánh xạ co**. Cũng với lý do trên, một ánh xạ co có nhiều nhất một điểm bất động.

## Vì sao có một điểm

Các lượt đi ngắn dần. Như thế đã đủ để chúng dừng lại ở đâu đó chưa? Ta cộng mọi lượt đi của Alice, cả những lượt cô chưa đi:

$$4{,}03+2{,}02+1{,}01+0{,}50+\cdots\approx4{,}03\cdot\Bigl(1+\frac12+\frac14+\frac18+\cdots\Bigr)=8{,}06.$$

Cộng thêm bao nhiêu lượt nữa cũng không vượt quá số này. Vì vậy, từ một lượt nào đó trở đi, tất cả những lượt còn lại gộp vào cũng ngắn hơn bề dày một sợi tóc. Từ đó các chấm nằm gọn trong một vết nhỏ bằng sợi tóc, về sau thì trong một vết còn nhỏ hơn. Thế nên chúng tiến sát mãi đến một chỗ $p$. Muốn vậy, sàn nhà không được thiếu điểm nào. Mặt phẳng không có kẽ hở, điều ấy ta đã biết từ Chương 2, khi nói về những hàng rào trong sương.

![Hình 4. Các lượt đi đặt nối đuôi nhau. Mỗi lượt lấp đầy một nửa phần còn trống, và gộp cả lại chúng không bao giờ vượt quá 8,06 mét.](figs/04-vi.svg)

Thế $p$ có nằm đúng trên hình vẽ của nó không? Khi Alice đứng rất gần $p$, chấm tiếp theo rất gần hình vẽ của $p$, vì bản vẽ chia đôi khoảng cách. Nhưng chấm tiếp theo cũng rất gần chính $p$. Thế thì $p$ và hình vẽ của nó gần nhau đến mức nào cũng được, mà điều đó chỉ xảy ra khi hai điểm ấy là một.

Tổng ấy còn cho biết Alice có thể cách đích bao xa, dù cô chưa biết đích ở đâu. Sau $k$ lượt, phần còn lại nhiều nhất là

$$\frac{L^k}{1-L}\cdot(\text{độ dài lượt đầu}).$$

Với $L=\frac12$, lượt đầu $4{,}03$ mét và $k=10$, ta được $0{,}0079$ mét, khoảng $8$ milimét. Thật ra cô cách đích chừng $3{,}5$ milimét. Số chặn trên này tính được ngay sau lượt đầu tiên.

Giờ thì tấm bản đồ của cả vùng trở nên dễ. Nó vẽ một vùng $4$ kilômét nhân $4$ kilômét trên tờ giấy vuông cạnh $40$ xentimét, nên hệ số là $\frac1{10\,000}$. Dù xuất phát từ góc xa nhất của vùng, nhìn một lần là ta đã đến một chỗ trên tờ giấy, mà đường chéo tờ giấy chỉ dài $57$ xentimét. Nhìn lần thứ hai thì sai số không đến một phần mười milimét, chẳng đầu bút chì nào nhọn đến thế.

## Ba cách làm mất điểm ấy

Bản vẽ cho ta một ánh xạ co từ sàn nhà vào chính sàn nhà. Cô Sevlumma thử bỏ đi từng chữ một.

**Hệ số phải cố định.** Đặt ngón tay lên thước, ở vạch $x\ge1$, rồi đi tới $x+\frac1x$. Nếu đặt hai ngón ở hai vạch khác nhau thì chúng bao giờ cũng lại gần nhau, vì ngón ở xa hơn bước ngắn hơn. Từ $1$ ta tới $2$, rồi $2{,}5$, $2{,}9$ và $3{,}24$. Bước cứ ngắn mãi, nhưng ngón tay không bao giờ nghỉ, vì mỗi bước là $\frac1x$, khác $0$. Nó còn trượt khỏi mọi cây thước, bởi sau mỗi bước, bình phương tăng hơn $2$: $(x+\frac1x)^2=x^2+2+\frac1{x^2}$. Ở quãng xa, hai ngón tay gần như không lại gần nhau nữa, và không có số $L<1$ nào dùng được cho mọi chỗ.

**Không được thiếu điểm nào.** Ban đêm, một con chuột gặm thủng sàn, và lỗ thủng chỉ là một điểm, đúng ngay $(3;\ 2)$. Các lượt đi vẫn tiến về đó như trước. Nhưng đích đến không còn thuộc về sàn nữa. Vì thế tập hợp phải đóng: chỗ nào mà các điểm của nó tiến sát tới thì chỗ ấy cũng phải thuộc về nó.

**Quy tắc phải ở lại trong nhà.** Nếu bản vẽ thò một nửa ra ngoài cửa, có thể Alice bị đưa ra bãi cỏ ướt, mà ngoài ấy thì sàn nhà không biết gì hết. Làm sao thấy trước là không ai bị đưa ra ngoài? Hãy vẽ một hình tròn tâm $c$, bán kính $r$. Quy tắc đưa $c$ đến $g(c)$, và đưa mọi điểm khác của hình tròn đến những chỗ cách $g(c)$ nhiều nhất $L\cdot r$. Nếu bản thân $c$ chỉ dời đi nhiều nhất $(1-L)\cdot r$ thì tất cả vẫn cách $c$ không quá $(1-L)r+Lr=r$. Với $L=\frac12$, điều đó có nghĩa là tâm được phép dời đi nửa bán kính.

![Hình 5. Bên trái: những bước trên thước ngắn dần mà không bao giờ hết. Ở giữa: đích đến là một lỗ thủng. Bên phải: hình tròn nhỏ nằm gọn trong hình tròn lớn nếu tâm không dời quá xa.](figs/05-vi.svg)

## Những phương trình chỉ chỗ mà nhìn

Nhưng có ai ném bản vẽ xuống sàn đâu, vậy tất cả chuyện này để làm gì? Đây là hai phương trình mà $x$ và $y$ nằm ở cả hai vế, lại chui cả vào trong sin và cosin:

$$x=\tfrac12\sin(x+y),\qquad y=\tfrac12\cos(x-y).$$

Ta không gỡ các chữ ấy ra được. Nhưng ta có thể đọc hai dòng này như một quy tắc đi: ai đứng ở $(x;\ y)$ thì nhìn vế phải rồi đi tới đó. Nghiệm là chỗ mà từ đó ta không bị đưa đi đâu nữa, tức là một điểm bất động.

Quy tắc này có phải ánh xạ co không? Lấy hai chỗ lệch nhau $h$ về phía đông và $k$ về phía bắc. Khi đó $x+y$ lệch $h+k$, còn $x-y$ lệch $h-k$. Sin hay cosin không bao giờ thay đổi nhiều hơn con số nằm bên trong nó. Vậy hai chỗ mới lệch nhau nhiều nhất $\frac12\lvert h+k\rvert$ và $\frac12\lvert h-k\rvert$, và theo định lý Pythagoras, bình phương khoảng cách của chúng nhiều nhất là

$$\tfrac14(h+k)^2+\tfrac14(h-k)^2=\tfrac12(h^2+k^2).$$

Vậy khoảng cách mới không quá $\sqrt{1/2}\approx0{,}71$ lần khoảng cách cũ, và đó là số $L$ của ta. Cả mặt phẳng không có kẽ hở, cũng chẳng có cửa ra, nên có đúng một nghiệm. Ta bắt đầu từ $(0;\ 0)$:

| Lượt đi | $x$ | $y$ |
|---|---|---|
| 1 | $0$ | $0{,}5$ |
| 2 | $0{,}240$ | $0{,}439$ |
| 3 | $0{,}314$ | $0{,}490$ |
| 4 | $0{,}360$ | $0{,}492$ |
| 5 | $0{,}376$ | $0{,}496$ |
| sau nhiều lượt | $0{,}386$ | $0{,}497$ |

Đem dòng cuối thay vào vế phải thì được lại chính dòng cuối. Nhiều phương trình không ai gỡ nổi vẫn giải được theo cách này.

## Con đường đã đi

![Hình 6. Lời chứng minh cần đến những gì, từng bước một.](figs/06-vi.svg)

::: {.verse}
**Tìm chỗ đang đứng**

| Mình đang đứng ở chỗ nào,
| Tìm ra trên giấy, bước vào đứng ngay.
| Đứng rồi lại ngó tờ này,
| Lại tìm, bước tới, mỗi giây mỗi gần.
|
| Nửa, rồi nửa nữa bàn chân,
| Sau cùng chỉ nhích một phần ngón thôi.
| Bước đầu dẫu tít xa xôi,
| Cộng muôn quãng ngắn, tới nơi cần tìm.
:::

Họ đang cuộn bản vẽ thì nghe tiếng gọi ngoài kia. Oliver đã quay lại bãi đá tìm cái khăn quàng, mà sương mù cũng quay lại. "Ở đây!" cậu gọi. "$0{,}8$ và $1{,}1$!" Đó là hai số ghi bằng phấn trên hòn đá nhỏ cạnh cậu, và hòn đá ấy không thể xa tảng đá có cái mũ hôm trước. Từ hai số gọi vọng về, liệu có làm được một quy tắc "nhìn, rồi đi tới" mà đi mãi thì gặp Oliver không?

## Bí mật toán học

> **Ánh xạ co:** ánh xạ $\mathbf g\colon E\to\mathbb R^n$ trên tập $E\subseteq\mathbb R^n$ là ánh xạ co nếu có số $L$ với $0\le L<1$ và $\lVert\mathbf g(\mathbf x)-\mathbf g(\mathbf y)\rVert\le L\,\lVert\mathbf x-\mathbf y\rVert$ với mọi $\mathbf x,\mathbf y$ thuộc $E$.
>
> **Nguyên lý ánh xạ co:** cho $E$ là tập đóng, khác rỗng, và $\mathbf g$ là ánh xạ co đưa $E$ vào $E$. Khi đó có đúng một $\mathbf p$ thuộc $E$ với $\mathbf g(\mathbf p)=\mathbf p$. Xuất phát từ bất kỳ $\mathbf x_0$ nào của $E$, dãy $\mathbf x_{k+1}=\mathbf g(\mathbf x_k)$ đều hội tụ về $\mathbf p$.
>
> **Còn cách bao xa:** $\lVert\mathbf x_k-\mathbf p\rVert\le\dfrac{L^k}{1-L}\,\lVert\mathbf x_1-\mathbf x_0\rVert$.
>
> **Một cách kiểm tra:** nếu $\lVert D\mathbf g\rVert\le L<1$ trên hình cầu đóng tâm $\mathbf c$, bán kính $r$, và $\lVert\mathbf g(\mathbf c)-\mathbf c\rVert\le(1-L)\,r$, thì $\mathbf g$ là ánh xạ co từ hình cầu ấy vào chính nó.

Hai gạch đứng đôi chỉ độ dài, nên $\lVert\mathbf x-\mathbf y\rVert$ là khoảng cách giữa hai chỗ. $\lVert D\mathbf g\rVert$ là chuẩn của bảng độ dốc, tức hệ số lớn nhất mà bảng ấy kéo dài một mũi tên (Chương 1). Giả sử tại mọi chỗ của hình cầu, hệ số này không quá $L$. Đoạn thẳng nối hai chỗ trong hình cầu cũng nằm trong hình cầu, và mỗi khúc nhỏ của nó biến thành một khúc dài không quá $L$ lần. Vậy khoảng cách mới không quá $L$ lần khoảng cách cũ. Chương 5 đã chứng minh điều này.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điểm bất động | Dấu thập nằm ngay trên hình vẽ của nó | Viết một nghiệm thành chỗ mà từ đó ta không bị đưa đi nữa |
| Ánh xạ co | Bản vẽ, mỗi chiều bằng nửa cái sàn | Chắc chắn rằng chỉ có một |
| Lặp lại | Nhìn, đi tới, rồi nhìn lại | Tìm ra chỗ ấy mà không cần biết trước |
| $\frac{L^k}{1-L}$ nhân với độ dài lượt đầu | Mọi lượt đi còn lại, đặt nối đuôi nhau | Biết trước lúc nào dừng được |
| Tập đóng, và đưa vào chính nó | Lỗ chuột gặm, và bãi cỏ ướt | Nhận ra lúc nào nguyên lý không nói gì |

## Thử nghĩ xem

1. Một ánh xạ co có $L=\frac12$, và lượt đi đầu dài $2$ mét. Sau bao nhiêu lượt thì chắc chắn sai số nhỏ hơn một milimét?
2. Có người vo viên bản vẽ rồi đặt xuống sàn. Mỗi điểm của tờ giấy ở phía trên một điểm nào đó của sàn. Vo viên không làm hai điểm nào của tờ giấy xa nhau thêm. Có còn điểm nào ở ngay phía trên chỗ của mình không?
3. Oliver để máy tính bỏ túi ở chế độ radian, bấm một số bất kỳ rồi bấm phím cosin hết lần này đến lần khác. Cuối cùng màn hình đứng yên ở $0{,}739$ và vài chữ số nữa. Cậu đã giải phương trình nào?

::: {.answers}
**Lời giải.** 1. Sau $12$ lượt. Phần còn lại nhiều nhất là $4\cdot(\frac12)^k$ mét. Với $k=11$ là $0{,}00195$, với $k=12$ là $0{,}00098$. 2. Có, đúng một điểm, nếu cả viên giấy nằm trong nhà. Bản vẽ chia đôi các khoảng cách. Vo viên lại hay nhìn thẳng xuống sàn đều không làm chúng lớn trở lại, nên quy tắc vẫn là ánh xạ co với $L=\frac12$. 3. Phương trình $x=\cos x$. Sau hai lần bấm đầu, các số nằm giữa $0$ và $1$, mà ở đó qua cosin, khoảng cách nào cũng chỉ còn không quá $0{,}85$ lần.
:::

## Ghi chú lịch sử

**Luận án của người thiếu bằng cấp.** Năm 1920, Stefan Banach là trợ giảng ở trường Đại học Kỹ thuật Lwów, nay là Lviv thuộc Ukraina. Ông muốn lấy bằng tiến sĩ, nhưng lại không có bằng đại học về toán. Người ta cho ông một ngoại lệ, để ông được nộp công trình *Về các phép toán trên những tập hợp trừu tượng và ứng dụng vào phương trình tích phân*. Có người nói giải tích hàm ra đời từ đó. Ngày nay nhiều định lý mang tên ông, trong đó có định lý điểm bất động Banach. Đó chính là câu chuyện bản vẽ của chúng ta, chỉ khác là các điểm có thể là cả những hàm số, chứ không phải những chỗ trên sàn nhà.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Stefan Banach", MacTutor.*

**Từng bước đến đường cong.** Émile Picard dùng phép xấp xỉ liên tiếp để chứng tỏ các phương trình vi phân có nghiệm: đặt một phỏng đoán vào phương trình, nhận lại một phỏng đoán tốt hơn, rồi lại đặt vào. Năm 1903, Édouard Goursat viết rằng cách ấy cũng dùng được cho những phương trình như $y-y_0=f(x,y)$, trong đó $y$ nằm ở cả hai vế. Điều kiện của ông là độ lệch của $y$ phải nhỏ đi theo một hệ số $K$, và $K$ nhỏ hơn một. Khi đó có một nghiệm, và chỉ một, tiến đến $y_0$ khi $x$ tiến đến giá trị ban đầu của nó. Đó cũng là điều kiện đặt ra cho bản vẽ: hệ số phải cố định và phải nhỏ hơn $1$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Charles Émile Picard", MacTutor. É. Goursat, "Sur la théorie des fonctions implicites", Bulletin de la Société Mathématique de France 31 (1903), 184-192.*
