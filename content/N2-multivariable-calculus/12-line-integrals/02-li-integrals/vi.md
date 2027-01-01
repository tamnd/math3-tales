---
title: Gió cho và gió lấy
form: 2
quote: "Tôi đẩy lưng cho ông ấy suốt quãng đường về, thế mà ông ấy đi cảm ơn đôi giày."
by: "Gió nam, đến giờ vẫn đợi một lá thư"
---

Giáo sư Abel vừa mua được một cánh cửa dưới làng. Cửa tốt, tay nắm bằng đồng, mà rẻ lạ lùng, vì chung quanh nó không có ngôi nhà nào. Bây giờ ông phải vác nó về, và đường về đi ngang qua sườn núi có bốn mươi chín chiếc chong chóng.

Cánh cửa là một cánh buồm có tay nắm. Gió đến từ phía nào, giáo sư cũng xoay cửa cho hứng trọn, vì ông thích nhìn thấy cái gì đang đẩy mình. Có lúc ông bị đẩy đi nhanh đến nỗi đôi giày theo không kịp. Có lúc ông tì cả người vào cửa mà vẫn đứng yên một chỗ.

Với những người như thế, bác đọc chong chóng có riêng một cuốn sổ hai cột. Một cột ghi gió đã cho bao nhiêu trên đường đi, cột kia ghi gió đã lấy bao nhiêu. "Ông cứ đi đi, rồi tôi tính cho," bác nói và gọt lại bút chì.

Gió lúc thì đẩy tới, lúc thì cản lại, vậy cộng thế nào đây?

## Phần gió dọc đường

Từ hôm nay, mũi tên trên bản đồ mang một nghĩa khác. Hôm qua mũi tên cho biết sau một phút chiếc lông đi được bao xa. Hôm nay nó cho biết gió đẩy cánh cửa mạnh đến đâu, và đẩy về hướng nào.

Ngày thứ nhất, gió ở mọi chỗ như nhau: $(2;\ 1)$, tức là đẩy 2 về đông và đẩy 1 về bắc. Oliver lấy thước đo, được độ dài $\sqrt5$, khoảng $2{,}24$. Cậu đề nghị cứ đem $2{,}24$ nhân với quãng đường, vì gió mạnh thì giúp được nhiều.

Nhưng giáo sư đâu phải lúc nào cũng đi theo hướng gió. Khi ông đi về đông, chỉ phần đẩy 2 đưa ông đi tới. Phần đẩy 1 về bắc ép ông sang một bên, và đôi giày của ông bấm xuống đất mà giữ. Vậy trên 400 mét về đông, tức bốn lần một trăm mét, ông được $2\cdot4=8$. Đơn vị trong sổ là thế này: gió đẩy mạnh 1 trên quãng 100 mét thì ghi 1.

| Đoạn đường, theo trăm mét | Gió cho | Vì sao |
|---|---:|---|
| $(4;\ 0)$ | $+8$ | phần đẩy 2 cùng hướng với ông |
| $(0;\ 4)$ | $+4$ | chỉ phần đẩy 1 cùng hướng |
| $(-4;\ 0)$ | $-8$ | phần đẩy 2 ngược hướng với ông |
| $(-1;\ 2)$ | $0$ | $-2$ khi sang tây, $+2$ khi lên bắc |

![Hình 1. Cùng một ngọn gió (xanh) và bốn đoạn đường (cam). Con số cho biết gió cho bao nhiêu trên đoạn đường ấy.](figs/01-vi.svg)

Bốn đoạn đường gặp cùng một ngọn gió, mà mỗi đoạn được một số khác. Ở đoạn cuối, gió thổi đúng ngang đường. Gió vẫn mạnh như trước, nhưng chẳng cho gì cả.

Còn một đoạn đường chéo thì sao? Đoạn $(4;\ 3)$ dài 500 mét. Alice cho giáo sư đi 400 mét về đông rồi 300 mét về bắc, và ghi $8+3=11$. Đi chéo thẳng một mạch, ông cũng được đúng chừng ấy. Cứ để mũi tên gió đổ bóng thẳng góc xuống đường đi: cái bóng chính là phần gió đẩy dọc đường. Bóng dài bao nhiêu? Trên đường này, một bước dài 1 là $(\frac45;\ \frac35)$, tức một phần năm của $(4;\ 3)$, và dọc theo bước ấy gió đẩy $2\cdot\frac45+1\cdot\frac35=2{,}2$. Đó là độ dài cái bóng, mà $2{,}2\cdot5=11$.

![Hình 2. Đoạn đường (4; 3). Chỉ tính phần gió dọc đường, tức là bóng của mũi tên xanh. Phần ngang đường chẳng cho gì.](figs/02-vi.svg)

Phép nhân này ta đã gặp. Đó là tích vô hướng ở Chương 1, lấy độ dài một mũi tên nhân với bóng của mũi tên kia đổ lên nó. Với gió đều $F$ và một bước thẳng $d$, gió cho

$$F\cdot d=2\cdot4+1\cdot3=11.$$

::: {.verse}
**Hai cột trong sổ**

| Gió sau lưng, cộng vào ngay,
| Gió ngăn trước mặt, sổ này trừ đi.
| Gió ngang dù mạnh kể chi,
| Chẳng cho, chẳng lấy chút gì của ta.
:::

## Ngọn gió mỗi chỗ một khác

Ngày thứ hai, gió tại $(x;\ y)$ là $(y^2;\ x)$. Giáo sư vác cửa từ cột ở $(0;\ 0)$ đi thẳng tới chiếc chong chóng ở $(1;\ 1)$. Oliver đã rút được bài học, bèn đem gió nhân với đoạn đường $(1;\ 1)$. Nhưng lấy gió nào? Ở chân cột lặng gió, tích là 0. Ở chỗ chong chóng, gió là $(1;\ 1)$, tích là 2. Thế là một cánh cửa mà có tới hai đáp số, lại còn cách nhau khá xa.

Alice lấy gió ở chính giữa, tại $(\frac12;\ \frac12)$. Gió ở đó là $(\frac14;\ \frac12)$ và cho $\frac14+\frac12=0{,}75$. Rồi cô cắt đường làm đôi, mỗi nửa lấy gió ở chính giữa của nửa ấy:

| Khúc | Chính giữa | Gió ở đó | Bước đi | Gió cho |
|---|---|---|---|---:|
| nửa đầu | $(\frac14;\ \frac14)$ | $(\frac1{16};\ \frac14)$ | $(\frac12;\ \frac12)$ | 0,15625 |
| nửa sau | $(\frac34;\ \frac34)$ | $(\frac9{16};\ \frac34)$ | $(\frac12;\ \frac12)$ | 0,65625 |

Cộng lại được $0{,}8125$. Cắt làm bốn khúc thì tổng là $0{,}828125$, cắt mười khúc thì $0{,}8325$. Tổng vẫn tăng, nhưng mỗi lần tăng một ít hơn.

![Hình 3. Con đường cắt làm bốn khúc. Ở giữa mỗi khúc là ngọn gió dùng để tính cho khúc ấy, vẽ bằng một phần tư độ dài thật.](figs/03-vi.svg)

Vì sao được phép coi gió trên mỗi khúc là đều? Vì ta giữ được sai số ở mức nhỏ. Giả sử trên khúc nào gió thật cũng chỉ lệch gió đã ghi một lực đẩy nhiều nhất là $0{,}01$. Khi ấy sai số trên một khúc nhiều nhất là $0{,}01$ nhân với độ dài khúc đó. Mọi khúc gộp lại thì dài bằng cả con đường, nên sai số tổng cộng nhiều nhất là $0{,}01$ nhân với độ dài con đường, dù cắt làm bao nhiêu khúc. Còn nếu gió không thay đổi đột ngột ở đâu cả, tức là liên tục, thì chỉ cần các khúc đủ ngắn là đạt được $0{,}01$, hay một số nhỏ hơn nữa tùy ý.

Vậy các tổng tiến tới một số. Có đồng hồ thì tìm được số ấy mà chẳng phải cắt. Cho giáo sư đi từ lúc 0 đến lúc 1, và ở thời điểm $t$ ông ở chỗ $\mathbf r(t)=(t;\ t)$. Vận tốc của ông là $\mathbf r'(t)=(1;\ 1)$, nên trong khoảng ngắn $\Delta t$ ông đi được bước $\mathbf r'(t)\,\Delta t$. Gió chỗ ông đứng là $(t^2;\ t)$, vậy bước ấy được $(t^2+t)\,\Delta t$. Đó là một thanh ván mỏng rộng $\Delta t$, cao $t^2+t$. Cộng những thanh ván như thế là việc của tích phân ở N1.

$$\int_0^1(t^2+t)\,dt=\tfrac13+\tfrac12=\tfrac56\approx0{,}833.$$

Số này gọi là **tích phân đường** của gió dọc theo đường đi. Người ta viết $\int F\cdot d\mathbf r$, trong đó $d\mathbf r$ nhắc ta nhớ đến bước đi nhỏ. Nếu $F$ là một lực, như lực đẩy vào cánh cửa, thì số ấy gọi là **công** của lực. Công này chẳng phải tiền công, cũng chẳng đo nỗi vất vả của giáo sư. Ông có thể mồ hôi nhễ nhại mà công của gió vẫn bằng 0.

## Đường cong được nhiều hơn

Từ cột đến đúng chiếc chong chóng ấy còn một lối mòn. Lối này theo đường cong $y=x^2$, lúc đầu thoải, về sau dốc ngược lên bắc. Oliver đi lối đó, tay cầm cái tay nắm vừa rơi khỏi cửa. Trong sổ, người nào đi cũng được tính như đang vác cả cánh cửa, và cả hai đường đều tính theo cùng bốn bước.

| Bước | Đường thẳng | Đường cong |
|---|---|---|
| 1. Viết đường đi | $(t;\ t)$ | $(t;\ t^2)$ |
| 2. Vận tốc | $(1;\ 1)$ | $(1;\ 2t)$ |
| 3. Gió tại chỗ nhân vận tốc | $(t^2;\ t)\cdot(1;\ 1)=t^2+t$ | $(t^4;\ t)\cdot(1;\ 2t)=t^4+2t^2$ |
| 4. Cộng từ 0 đến 1 | $\frac13+\frac12=\frac56$ | $\frac15+\frac23=\frac{13}{15}$ |

Mà $\frac56=\frac{25}{30}$, còn $\frac{13}{15}=\frac{26}{30}$. Đường cong được nhiều hơn $\frac1{30}$, tuy hai đầu vẫn là hai đầu ấy, và vẫn ngọn gió ấy thổi trên sườn núi ấy. Alice xem thử vài thời điểm để biết chỗ hơn kém từ đâu ra.

| Thời điểm $t$ | 0 | $\frac14$ | $\frac12$ | $\frac34$ | 1 |
|---|---:|---:|---:|---:|---:|
| thẳng, $t^2+t$ | 0 | 0,31 | 0,75 | 1,31 | 2 |
| cong, $t^4+2t^2$ | 0 | 0,13 | 0,56 | 1,44 | 3 |

So ở cùng một thời điểm thì lúc đầu đường thẳng được nhiều hơn, về sau đường cong được nhiều hơn. Muốn biết vì sao, hãy so hai đường khi chúng đã lên bắc được cùng một quãng $y$. Khi ấy đường thẳng có $x=y$, còn đường cong có $x=\sqrt y$, tức là nằm xa hơn về phía đông. Phần gió đẩy về bắc bằng $x$, nên với $y$ nào đường cong cũng được đẩy mạnh hơn: tại $y=\frac14$ là $\frac12$ so với $\frac14$. Tính riêng phần đi về bắc, đường cong được $\frac23$, đường thẳng chỉ được $\frac12$. Phần gió đẩy về đông là $y^2$, và ở đây đường cong nằm lệch về nam nên được ít hơn: $\frac15$ so với $\frac13$. Hơn $\frac16$, kém $\frac2{15}$, còn lại $\frac1{30}$.

![Hình 4. Hai đường từ cột đến chong chóng, cùng ngọn gió ở vài chỗ, vẽ bằng một phần tư độ dài thật.](figs/04-vi.svg)

![Hình 5. Ở mỗi thời điểm, mỗi đường được bao nhiêu. Diện tích phía dưới hai đường đồ thị là 5/6 và 13/15.](figs/05-vi.svg)

Nếu đường đi có góc gãy, ở góc ấy không có vận tốc. Ta tính riêng từng đoạn trơn rồi cộng lại, như Alice đã làm với $8+3$.

Cũng có thể đi một vòng rồi về chỗ cũ. Trong ngọn gió tròn $(-y;\ x)$, hãy vác cửa đi một vòng quanh cột, cách cột 1, ngược chiều kim đồng hồ. Ở khoảng cách ấy mũi tên nào cũng dài 1 và nằm dọc theo đường tròn. Đường dài $2\pi$, nên gió cho $1\cdot2\pi$. Trong ngọn gió $(x;\ y)$ thổi thẳng ra xa cột, cũng vòng ấy chỉ được 0. Dọc đường lúc nào cũng có gió, nhưng gió lúc nào cũng vuông góc với bước chân.

Tổng lớn nhất có thể là bao nhiêu thì chẳng cần tính tích phân nào cũng biết. Trên đường thẳng, gió mạnh nhất ở chỗ chong chóng, mạnh $\sqrt2$, và đường dài $\sqrt2$. Vậy tổng không thể lớn hơn $\sqrt2\cdot\sqrt2=2$, cũng không thể nhỏ hơn $-2$.

## Hàng rào thì không có hướng

Chiều tối, bác đọc chong chóng ngồi sơn hàng rào quanh vườn. Ở đây các số tính bằng mét. Hàng rào đứng trên một phần tư đường tròn bán kính 2, từ $(2;\ 0)$ đến $(0;\ 2)$, và tại chỗ $(x;\ y)$ nó cao $1+\frac{xy}4$ mét. Muốn biết cần bao nhiêu sơn, bác cũng cắt đường thành khúc rồi cộng. Nhưng ở đây mỗi khúc được tính bằng chiều cao nhân với chiều dài, chẳng ai hỏi khúc ấy quay về hướng nào.

Lấy $(2\cos t;\ 2\sin t)$ với $t$ từ 0 đến $\frac\pi2$. Tốc độ là 2, nên khoảng thời gian $\Delta t$ ứng với $2\,\Delta t$ hàng rào, và chiều cao là $1+\cos t\sin t$. Diện tích tính bằng mét vuông là

$$\int_0^{\pi/2}(1+\cos t\sin t)\cdot2\,dt=\pi+1\approx4{,}14.$$

![Hình 6. Hàng rào trên bản đồ, và cũng hàng rào ấy trải phẳng ra. Diện tích là π + 1 mét vuông, sơn từ đầu nào cũng vậy.](figs/06-vi.svg)

Độ dài nhỏ ở đây viết là $ds$, còn tổng là $\int f\,ds$, tích phân đường của một hàm số. Sách đại học thường gọi đây là tích phân đường loại một, còn tổng của gió là tích phân đường loại hai. Loại một dùng cho độ dài, diện tích hàng rào, khối lượng một sợi dây. Với gió thì phải dùng loại hai, vì ở đó tổng tùy vào hướng đi.

## Con đường đã đi

![Hình 7. Từ một bước thẳng đến tích phân đường.](figs/07-vi.svg)

Lúc mặt trời lặn, cánh cửa đứng cạnh chong chóng ở $(1;\ 1)$, đóng kín, phía trước phía sau đều là đồng không mông quạnh. Oliver mang tay nắm đến và gõ cửa.

::: {.verse}
**Hai đường đến một chiếc chong chóng**

| Cùng đi từ chân cột,
| Một thẳng với một cong.
| Lối thẳng tuy ngắn nhất,
| Lối cong lại nhiều công.
|
| Chung điểm đầu, điểm cuối,
| Chia khúc nhỏ mà ghi.
| Cộng lại hai trang sổ
| Vẫn khác nhau một ly.
:::

Giáo sư không vừa ý với con số $\frac56$. Ông bảo mình đã đi quá nhanh, chứ ai đi thong thả thì ở trong gió lâu hơn, ắt phải được gió cho nhiều hơn. Có đúng thế không?

## Bí mật toán học

> **Đường đi có góc gãy.** Đường đi $\mathbf r:[a;\ b]\to\mathbb R^n$ gọi là trơn từng khúc nếu nó liên tục và gồm hữu hạn khúc, trên mỗi khúc vận tốc liên tục, kể cả ở hai đầu khúc.
>
> **Tích phân đường của trường vector.** Cho $F$ là trường vector liên tục trên một tập mở chứa đường đi. Khi đó $\int F\cdot d\mathbf r=\int_a^bF(\mathbf r(t))\cdot\mathbf r'(t)\,dt$, cộng qua mọi khúc. Trong mặt phẳng còn viết $\int P\,dx+Q\,dy$. Nếu $F$ là một lực thì đây là công của lực ấy.
>
> **Tích phân đường của hàm số.** Với hàm số $f$ liên tục trên đường đi, $\int f\,ds=\int_a^bf(\mathbf r(t))\,\lVert\mathbf r'(t)\rVert\,dt$.
>
> **Ước lượng.** Nếu $\lVert F\rVert\le M$ trên đường đi và đường dài $L$ thì $\left|\int F\cdot d\mathbf r\right|\le M\cdot L$.

Ký hiệu $dx$ và $dy$ thay cho $x'(t)\,dt$ và $y'(t)\,dt$, tức là phần về đông và phần về bắc của bước đi nhỏ. Dòng cuối đúng vì bóng không bao giờ dài hơn mũi tên: mỗi bước, gió cho nhiều nhất là $M$ nhân với độ dài bước đó. Nếu đường đi không lúc nào đứng lại, tích phân của gió cũng viết được như tích phân của hàng rào, $\int F\cdot T\,ds$, với $T$ là mũi tên dài 1 chỉ hướng đang đi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $F\cdot d$ | Bóng của gió đổ xuống đường | Biết gió đều cho bao nhiêu trên một bước thẳng |
| Cộng, trừ và số 0 | Gió sau lưng, trước mặt và ngang hông | Ghi sổ cho đúng dấu |
| Cắt khúc nhỏ | Sai số nhiều nhất là 0,01 nhân độ dài con đường | Được phép coi gió đang đổi là gió đều |
| $\int F\cdot d\mathbf r$ | Giáo sư vác cánh cửa | Tính công của một lực dọc theo đường bất kỳ |
| Hai đường, hai tổng | $\frac56$ và $\frac{13}{15}$ | Nhớ rằng đi đường khác thì tổng có thể khác |
| $\int f\,ds$ | Sơn hàng rào | Diện tích, độ dài, khối lượng, không kể hướng |

## Thử nghĩ xem

1. Gió ở mọi chỗ là $(3;\ 0)$. Gió cho bao nhiêu khi đi từ $(0;\ 0)$ đến $(0;\ 5)$ rồi đến $(2;\ 5)$, và bao nhiêu khi đi thẳng từ $(0;\ 0)$ đến $(2;\ 5)$?
2. Trong ngọn gió $(y^2;\ x)$, giáo sư đi từ $(0;\ 0)$ sang đông đến $(1;\ 0)$, rồi lên bắc đến $(1;\ 1)$. Ông được bao nhiêu?
3. Một chuyến đi có tổng bằng 0. Nói được gì về gió trên chuyến đi đó?

::: {.answers}
**Lời giải.** 1. Trên đoạn lên bắc gió cho 0, trên 200 mét về đông gió cho $3\cdot2=6$. Đi thẳng cũng được $3\cdot2+0\cdot5=6$. 2. Trên đoạn sang đông $y=0$, nên gió là $(0;\ x)$, vuông góc với đường và cho 0. Trên đoạn lên bắc $x=1$, phần đẩy về bắc là 1, nên được 1. Cộng lại là 1, nhiều hơn cả hai đường kia. 3. Nói được rất ít. Có thể trời lặng gió, có thể gió luôn thổi ngang đường, cũng có thể gió cho một ít rồi về sau lấy lại đúng chừng ấy.
:::

## Ghi chú lịch sử

**Chữ "công".** Tổng trong câu chuyện này mang tên "công" là nhờ Gaspard-Gustave de Coriolis, người dạy cơ học ở Paris. Chính ông đã cho hai từ "công" và "động năng" cái nghĩa mà khoa học dùng đến nay. Ông bắt đầu nghĩ về chuyện đó từ năm 1819, và năm 1829 ông in một cuốn sách về cách tính tác dụng của máy móc. Jean-Victor Poncelet, người cũng viết về đề tài ấy, nói rằng từ "công" là do Coriolis đưa ra. Coriolis còn đề nghị một đơn vị tên là dynamode, bằng công để nâng một nghìn kilôgam lên cao một mét. Đơn vị ấy dùng chung cho người, cho ngựa và cho máy hơi nước. Đơn vị này không mấy ai dùng theo, còn từ "công" thì ở lại.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gaspard-Gustave de Coriolis", MacTutor.*
