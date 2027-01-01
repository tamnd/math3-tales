---
title: Vòng tròn nào ôm khúc cua?
form: 2
quote: "Có gắt gì đâu. Ngày nào tôi chẳng qua đó, mà mới ngã có hai lần."
by: "Bác Barsev, khi được hỏi về khúc cua dưới cánh cổng"
---

Trên tấm biển viết KHÚC CUA GẮT, và đó là tác phẩm của Oliver. Cậu sơn nó từ sáng rồi đóng lên cánh cổng. Đến trưa đã có ba lời phàn nàn. Cậu bé xe thư thấy biển, đi chậm lại, và chẳng thấy gắt chút nào. Một bác vác chiếc thang dài thấy biển, cứ thế đi tiếp, và đến giờ vẫn còn kẹt ở đó. Còn con la Perhaps thì đã ăn mất chữ G.

"Gắt so với cái gì?" Alice hỏi.

Oliver bảo nhìn là thấy. Bác Barsev bảo đứng từ chỗ bác thì không thấy. Thế là cần có một con số cho khúc cua.

## Đường tròn làm gì

Ở bài trước, Alice đã đi sao cho mũi tên của mình lúc nào cũng dài $1$. Mũi tên như vậy chỉ còn có thể xoay. Cô bé bèn hỏi trong một mét nó xoay bao nhiêu, và bắt đầu từ khúc cua đơn giản nhất, khúc cua ở đâu cũng như nhau.

Ai đi hết một vòng tròn thì cũng xoay đúng một vòng, tức là một góc $2\pi$, dù vòng tròn to hay nhỏ. Nhưng trên vòng to thì có nhiều đường hơn để xoay.

| Bán kính đường tròn, mét | 0,5 | 1 | 2 | 10 |
|---|---:|---:|---:|---:|
| Đi hết vòng, mét | $\pi$ | $2\pi$ | $4\pi$ | $20\pi$ |
| Xoay cả thảy | $2\pi$ | $2\pi$ | $2\pi$ | $2\pi$ |
| Xoay trong một mét | 2 | 1 | 0,5 | 0,1 |

![Hình 1. Đi một mét trên hai đường tròn. Trên đường nhỏ mũi tên xoay nhiều, trên đường to xoay ít.](figs/01-vi.svg)

Hàng cuối luôn bằng $1$ chia cho bán kính. Vì thế đường tròn bán kính $r$ nhận **số cong** $\frac1r$. Vòng nhỏ cong gắt và có số lớn. Đường thẳng có số $0$, và có thể nghĩ đó là một đường tròn có bán kính lớn hơn mọi con số.

## Khúc cua dưới cánh cổng

Khúc cua thật thì không phải đường tròn. Con đường ở đó nằm phẳng trên đồng cỏ, và bức tường thấp viền khúc cua được xây đúng theo đường $y=x^2$, lấy một mét làm đơn vị. Mọi hình vẽ khúc cua đều là bản đồ, nhìn từ trên xuống. "Lên cao" trên bản đồ chỉ có nghĩa là về phía $y$ lớn hơn. Chỗ $(0;0)$ ta gọi là **đỉnh** khúc cua. Mũi tên có độ dốc $2x$. Nhờ vậy Alice tra được góc của mũi tên ở hai chỗ, còn số mét giữa hai chỗ thì đã có từ bài trước. Cô lấy góc chia cho số mét.

| Mẩu khúc cua, các giá trị $x$ | Xoay | Mét | Xoay trong một mét |
|---|---:|---:|---:|
| −0,1 đến 0,1 | 0,3948 | 0,2013 | 1,961 |
| −0,01 đến 0,01 | 0,0400 | 0,0200 | 2,000 |
| 0,4 đến 0,6 | 0,2013 | 0,2833 | 0,711 |
| 0,49 đến 0,51 | 0,0200 | 0,0283 | 0,707 |

(Cột cuối được tính trước khi làm tròn hai cột kia.) Ở đỉnh, khúc cua có số $2$, còn lệch sang bên nửa mét thì chỉ khoảng $0{,}707$. Vậy mỗi chỗ trên khúc cua có một con số riêng.

"Thế thì phải có một đường tròn khít vào đấy," Oliver nói. "Số là $2$ thì bán kính là một nửa." Cậu chạy đi rồi mang về mấy thùng muối của bác Barsev, đúng hơn là mấy cái nắp thùng. Có ba cỡ.

## Nắp thùng trong khúc cua

Họ đặt nắp nằm trên mặt đất rồi đẩy vào khúc cua, đến tận đỉnh. Bán kính các nắp là $0{,}3$, $0{,}5$ và $1$ mét. Nắp chạm đỉnh thì tâm nằm ở $(0;r)$, và không chỗ nào của nó được cắt qua tường. Hãy thử ở $x=0{,}1$. Ở đó tường có $y=0{,}1^2=0{,}0100$, còn mép nắp có $y=r-\sqrt{r^2-0{,}1^2}$. Mép nắp phải có $y$ lớn hơn.

| Nắp, bán kính | $y$ của mép nắp ở $x=0{,}1$ | $y$ của tường | Chuyện xảy ra |
|---:|---:|---:|---|
| 0,3 | 0,0172 | 0,0100 | vào lọt, và lắc lư |
| 0,5 | 0,0101 | 0,0100 | vào lọt, và nằm sát |
| 1 | 0,0050 | 0,0100 | không tới được đỉnh |

Thử ở $x=0{,}1$ thì chưa nói được gì về những chỗ khác. Nhưng khoảng cách từ chỗ $(x;x^2)$ trên tường đến $(0;r)$ không nhỏ hơn bán kính đúng khi $x^2\ge2r-1$. Điều này suy ra từ định lý Pythagoras. Với $r\le\frac12$ thì nó đúng ở mọi $x$. Với nắp to hơn thì nó sai ở gần đỉnh.

![Hình 2. Ba chiếc nắp trong khúc cua y = x², nhìn từ trên xuống. Nắp nhỏ còn hở hai bên, nắp bán kính 1/2 nằm sát tường, nắp to không tới được đỉnh.](figs/02-vi.svg)

Chiếc nắp to mắc giữa hai bên tường, trước đỉnh còn một khoảng hở. Oliver đá một cái để giúp nó. Chiếc nắp bật ra, lăn nghiêng xuống đồng cỏ, và dừng lại khi đụng phải Perhaps. Muối trên nắp được liếm sạch.

Rồi họ chuyển sang bên nửa mét, đến chỗ $(\frac12;\frac14)$, nơi con số nhỏ hơn nên đường tròn phải to hơn. Cả ba chiếc nắp đều không hợp. Oliver bèn cưa một tấm ván tròn rồi bào dần mép, cho đến khi được chiếc to nhất chạm được vào chỗ ấy từ bên trong. Bán kính của nó là $0{,}707$. Cậu hớn hở đẩy vào, và nó không nhúc nhích chút nào.

"Vừa khít," cậu nói. Alice nhìn sang phía bên kia. Tấm ván chạm tường ở $(\frac12;\frac14)$, mà cũng chạm cả ở $(-\frac12;\frac14)$. Nó chỉ bị kẹt thôi. Nó có bán kính $0{,}707$ và khúc cua có số $0{,}707$, đó là tình cờ. Chiếc nắp to nhất phụ thuộc vào cả hai bên tường. Số cong chỉ phụ thuộc vào một chỗ.

## Ba chỗ sát nhau

Qua hai điểm có rất nhiều đường tròn. Qua ba điểm không thẳng hàng thì có đúng một. Vì thế Alice lấy chỗ $x=\frac12$ và thêm mỗi bên một chỗ, cách nó một khoảng $h$ theo $x$. Cô vẽ đường tròn đi qua cả ba, rồi cho chúng lại gần nhau.

| Khoảng cách $h$ | 0,5 | 0,3 | 0,1 | 0,01 |
|---|---:|---:|---:|---:|
| Bán kính đường tròn | 1,4252 | 1,4156 | 1,4142 | 1,4142 |

Bán kính tiến về $\sqrt2\approx1{,}4142$, và tâm tiến về $(-\frac12;\frac54)$. Mà $\frac1{\sqrt2}\approx0{,}707$ chính là con số tính từ mũi tên. Ở đây mũi tên và ba chỗ ấy cho cùng một số. Rằng khúc cua nào cũng vậy, bạn hãy tạm tin. Đường tròn này được gọi là **đường tròn mật tiếp**. Tên của nó trong nhiều thứ tiếng lấy từ chữ Latin *osculari*, nghĩa là "hôn".

![Hình 3. Ba chỗ trên khúc cua và đường tròn đi qua chúng. Khi hai chỗ bên ngoài tiến vào, ta được đường tròn bán kính √2.](figs/03-vi.svg)

Nhưng không chiếc nắp nào cỡ ấy vào lọt được đây. Đường tròn cắt qua tường ngay tại chỗ nó hôn. Ở một bên của $(\frac12;\frac14)$, khúc cua gắt hơn và nằm trong đường tròn, ở bên kia khúc cua thoải hơn và nằm ngoài. Còn ở đỉnh, khúc cua thoải dần về cả hai bên, và chỉ nhờ thế mà chiếc nắp bán kính $\frac12$ vào êm như vậy.

![Hình 4. Bên trái là chiếc nắp bị kẹt, bán kính 0,707. Ở giữa là đường tròn mật tiếp, bán kính √2. Bên phải là ô vuông nhỏ được phóng to: tại chỗ (1/2; 1/4), đường tròn đi xuyên qua tường.](figs/04-vi.svg)

::: {.verse}
**Cái nắp bị kẹt**

| Nắp tròn đẩy sát khúc cua,
|     Hai bên chạm cả, cậu khua tay mừng.
| "Vừa in!" Cô bạn bảo: "Dừng,
|     Kẹt nào phải khít, xin đừng nói mau.
|
| Nút chai khít cổ chai sâu,
|     Mà cong mấy chỗ, nút đâu biết gì.
| Ba nơi chụm lại, tức thì
|     Vòng tròn hiện đúng, cần chi nắp thùng."
:::

## Với đồng hồ nào cũng được

Chẳng ai muốn lần nào cũng phải đi tìm mốc theo mét trước đã. Cho con đường là $(x(t);y(t))$ với một đồng hồ tùy ý. Mũi tên của nó là $(x';y')$, và hướng của mũi tên là góc có tang bằng $m=\frac{y'}{x'}$. Theo N1, góc thay đổi nhanh gấp $\frac1{1+m^2}$ lần $m$, còn $m$ thay đổi nhanh bao nhiêu thì quy tắc đạo hàm của thương cho biết. Vậy góc thay đổi với tốc độ

$$\frac1{1+(y'/x')^2}\cdot\frac{x'y''-y'x''}{x'^2}=\frac{x'y''-y'x''}{x'^2+y'^2}$$

trên mỗi đơn vị thời gian. Ta lại cần trên mỗi mét. Trong một đơn vị thời gian ta đi được số mét bằng đúng tốc độ, nên ta chia thêm một lần nữa cho tốc độ:

$$k=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}}.$$

Mẫu số là tốc độ lũy thừa ba. Ở chỗ mũi tên chỉ thẳng lên, $\frac{y'}{x'}$ không có nghĩa, nhưng khi ấy ta đo góc từ trục kia và được cùng kết quả. Với khúc cua, $x=t$ và $y=t^2$. Khi đó $x'=1$, $x''=0$, $y'=2t$ và $y''=2$, nên $k=\frac2{(1+4t^2)^{3/2}}$. Ở $t=0$ ta được $2$. Ở $t=\frac12$ ta được $\frac2{2^{3/2}}=\frac1{\sqrt2}$. Chỗ lệch sang bên $2$ mét chỉ còn $0{,}029$. Ở đó đường gần như thẳng, mặc dù nét vẽ trên bản đồ rất dốc.

## Trái và phải

Số $k$ có thể mang dấu trừ. Ta hẹn nhau một lần cho mọi lần sau: nếu mũi tên của người đi xoay sang trái thì $k$ dương, xoay sang phải thì $k$ âm. Đây là một con đường có cả hai, $y=x^3-x$, đi từ trái sang phải.

| Ở $x$ | −1 | −0,58 | 0 | 0,58 | 1 |
|---|---:|---:|---:|---:|---:|
| $k$, khoảng | −0,54 | −3,46 | 0 | 3,46 | 0,54 |

![Hình 5. Con đường y = x³ − x với những chiếc răng. Tại (0; 0) các răng đổi bên.](figs/05-vi.svg)

Trên hình, ở nhiều chỗ có một chiếc răng đứng ở phía ngoài khúc cua, cua càng gắt thì răng càng dài. Lúc đầu con đường rẽ phải, rồi rẽ trái. Ở giữa, tại $(0;0)$, số cong bằng $0$ và đổi dấu. Chỗ mà $k$ đổi dấu được gọi là **điểm uốn**. Chỉ có số $0$ thôi thì chưa đủ: đường $y=x^4$ có $k=0$ tại $x=0$, mà cả hai bên đều rẽ trái.

Chỉ một chỗ có số $0$ thì con đường chưa thẳng. Nhưng nếu trên cả một mẩu đường số ấy đều bằng $0$, thì ở đó mũi tên không hề xoay, và mẩu đường ấy thẳng.

Với một con đường trong không gian thì không có trái, không có phải, nên cũng không có dương hay âm. Khi ấy ta chỉ dùng độ lớn của con số, tức là mũi tên dài $1$ xoay bao nhiêu trong mỗi mét. Số đó được viết là $\kappa$. Tên thường dùng của số cong là **độ cong**.

## Con đường đã đi

![Hình 6. Từ mũi tên đang xoay đến một con số cho mỗi chỗ, rồi từ con số đến một đường tròn.](figs/06-vi.svg)

Đến chiều, trên cổng có một tấm biển mới. Biển ghi số 2, và bên dưới, nhỏ hơn, 1/2 m. Bác vác thang bảo rằng biển này hữu ích lắm. Oliver lại có một câu hỏi khác. Nếu có người đọc cho cậu số cong ở từng mét, kèm dấu cộng hay trừ, cậu có thể nhắm mắt mà đi hết một con đường phẳng, vì trước mỗi bước cậu đều biết phải xoay bao nhiêu. Nhưng cầu thang quanh tháp thì ở đâu cũng cong như nhau, hệt như một đường tròn, thế mà không quay về chỗ cũ. Người ta đã quên chưa nói với cậu điều gì?

## Bí mật toán học

> Cho $\boldsymbol\gamma$ là một đường cong chính quy có đạo hàm cấp hai liên tục, và $\mathbf T(s)$ là vector tiếp tuyến đơn vị của nó ở mét thứ $s$.
>
> **Độ cong.** $\kappa(s)=\lVert\mathbf T'(s)\rVert$. Đường tròn bán kính $r$ có $\kappa=\frac1r$ ở mọi nơi. Một mẩu đường cong có $\kappa=0$ ở mọi nơi khi và chỉ khi nó thẳng.
>
> **Trong mặt phẳng, với đồng hồ tùy ý.** Với $\boldsymbol\gamma(t)=(x(t);y(t))$, độ cong có dấu là
>
> $$k=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}},\qquad\kappa=|k|,$$
>
> dương ở chỗ con đường rẽ sang trái. Với đồ thị $y=f(x)$, đó là $\frac{f''}{(1+f'^2)^{3/2}}$.
>
> **Đường tròn mật tiếp.** Ở chỗ $\kappa>0$, đó là đường tròn có cùng tiếp tuyến, nằm về phía con đường rẽ tới, với bán kính $\frac1\kappa$. Nó là giới hạn của các đường tròn đi qua ba điểm của đường cong khi ba điểm ấy cùng chụm về đó.

Cách đọc các ký hiệu: $\kappa$ là chữ cái Hy Lạp kappa, và nó không bao giờ âm. Trong $\mathbf T'(s)$, đạo hàm được lấy theo mét chứ không theo giờ. Trong công thức của $k$, các dấu phẩy là đạo hàm theo đồng hồ $t$, một phẩy cho lần thứ nhất, hai phẩy cho lần thứ hai. Lũy thừa $3/2$ nghĩa là: lấy căn bậc hai rồi lũy thừa ba.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ cong, tức số cong | Mũi tên xoay bao nhiêu trong một mét | Nói gắt đến đâu mà không cần cái thang |
| Đường tròn | $1$ chia cho bán kính | So mỗi khúc cua với một chiếc nắp |
| Đường tròn mật tiếp | Qua ba chỗ đang chụm lại | Nhìn khúc cua như một đường tròn |
| Chiếc nắp bị kẹt | Nó chạm ở hai chỗ | Không lẫn "nắp to nhất" với "đường tròn sát nhất" |
| Dấu | Trái là cộng, phải là trừ | Tìm chỗ khúc cua đổi bên |
| $k=0$ trên cả một mẩu | Mũi tên ngủ yên | Biết mẩu đường ấy thẳng |

## Thử nghĩ xem

1. Hãy tìm số cong của đường $y=\ln x$ tại $x=1$. Nếu đi về bên phải thì ở đó đường rẽ trái hay rẽ phải? Đường tròn mật tiếp to bằng nào?
2. Đường đua hình bầu dục là $(2\cos t;\ \sin t)$. Số cong của nó là $\frac{2}{(4\sin^2t+\cos^2t)^{3/2}}$. Số ấy bằng bao nhiêu tại $(2;0)$, và bằng bao nhiêu tại $(0;1)$?
3. Oliver vẽ lại đường $y=x^2$, nhưng mọi độ dài đều gấp đôi. Số cong ở đỉnh thay đổi thế nào?

::: {.answers}
**Lời giải.** 1. $f'=\frac1x$ bằng $1$ và $f''=-\frac1{x^2}$ bằng $-1$. Vậy $k=\frac{-1}{2^{3/2}}\approx-0{,}354$. Đường rẽ phải, và đường tròn có bán kính $2\sqrt2\approx2{,}83$. 2. Tại $(2;0)$ ta có $t=0$, và số cong là $2$. Tại $(0;1)$ ta có $\sin t=1$, và số cong là $\frac2{4^{3/2}}=\frac14$. Hai đầu của trục dài gắt gấp tám lần. 3. Mọi bán kính cũng gấp đôi, kể cả bán kính đường tròn mật tiếp. Giờ nó có bán kính $1$, và số cong là $1$ thay vì $2$.
:::

## Ghi chú lịch sử

**Đường tròn biết hôn.** Chữ *osculating* dành cho đường tròn như thế được Gottfried Wilhelm Leibniz dùng trong một bài báo năm 1686. Một bộ từ điển tiếng Anh về nghệ thuật và khoa học năm 1728 giải thích cho mọi người: đường tròn chạm vào đường cong theo cách sát nhất này thì gọi là osculate, tức là hôn, đường cong ấy. Sách còn kể rằng Christiaan Huygens gọi điểm của nụ hôn là *osculum*. Một cuốn từ điển kỹ thuật tiếng Anh năm 1710 thì đã biết con số: độ cong của các đường tròn khác nhau tỉ lệ nghịch với bán kính của chúng.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", các mục "Osculating curve" và "Curvature", MacTutor History of Mathematics Archive.*

**Các tâm cũng vẽ nên một đường cong.** Huygens muốn có một chiếc đồng hồ quả lắc chạy đúng dù quả lắc đưa rộng đến đâu. Vì thế ông nghiên cứu đường cong tạo bởi tâm của mọi đường tròn mật tiếp. Trong cuốn sách năm 1673 về đồng hồ quả lắc, ông tìm ra đường cong thứ hai này cho khúc cua $y=x^2$ và cho hình vòm của cái đinh ở bài 3.2. Với hình vòm, kết quả lại chính là hình vòm ấy, chỉ dời đi chỗ khác.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Christiaan Huygens" và "Cycloid", MacTutor History of Mathematics Archive.*
