---
title: Bốn mặt số, hai mặt số, hai mặt số
form: 2
quote: "Cho tôi ba tấm rèm. Sau rèm có gì thì tôi không biết. Tôi chỉ biết là có ba."
by: "Phiếu đặt hàng của phòng vẽ"
---

Bà họa viên vừa đặt may ba tấm rèm cho Số Tám. Tấm thứ nhất rộng bằng bốn mặt số, tấm thứ hai và tấm thứ ba mỗi tấm rộng bằng hai mặt số. Cả xưởng xôn xao, vì không ai được mở Số Tám ra, mà cũng chưa ai bảo bà rằng bên trong có ba phòng.

Số Tám đứng ở tầng đáy của Xưởng Tối. Máy có tám mặt số, mỗi nhịp là một toán tử trên không gian tám chiều, và không ai vẽ nổi không gian ấy. "Tôi có nhìn vào trong đâu," bà họa viên nói. "Tôi chỉ cắt công thức ra từng khối, rồi cứ theo khối mà biết có những phòng nào." Bà hứa sẽ làm cho hai đứa trẻ xem. Nhưng trước hết bà đặt lên bàn một cỗ máy nhỏ hơn, chỉ cần hai tấm rèm.

![Hình 1. Bản phác gửi thợ may: ba tấm rèm cho Số Tám. Chưa ai nhìn vào trong, và rèm cũng chưa được treo.](figs/01-vi.svg)

## Mỗi nhân tử để sót lại gì

Cỗ máy nhỏ có hai mặt số, với tấm biển

$$A=\begin{pmatrix}4&-2\\1&1\end{pmatrix}\qquad\det(xI-A)=x^2-5x+6=(x-2)(x-3)$$

Theo mục 5.4, công thức này làm máy im lặng. Từng nhân tử một mình thì chưa. Alice đẩy cú $(5,3)$, và sau một nhịp các mặt số chỉ $(4\cdot5-2\cdot3,\ 5+3)=(14,8)$. Nhân tử $x-2$ để sót lại $(14,8)-2\,(5,3)=(4,2)$. Nhân tử $x-3$ để sót lại $(14,8)-3\,(5,3)=(-1,-1)$.

Hai phần sót lại ấy đáng xem kỹ hơn. Phần $(4,2)$ đã đi qua $x-2$. Cho đi tiếp qua $x-3$ thì cả hai nhân tử đều đã làm việc, và máy phải im. Vậy $x-3$ làm im $(4,2)$, nghĩa là một nhịp máy biến phần này thành gấp ba: $(12,6)$. Cũng thế, $x-2$ làm im $(-1,-1)$, và một nhịp máy biến phần này thành gấp đôi. Thứ mà nhân tử này để sót thì nằm trong phòng của nhân tử kia.

Chưa hết. Lấy phần thứ nhất trừ phần thứ hai thì được $(4,2)-(-1,-1)=(5,3)$, đúng cú đẩy Alice đã cho vào. Đó không phải chuyện tình cờ, vì

$$(x-2)-(x-3)=1$$

mà công thức 1 thì để nguyên mọi cú đẩy. Đây chính là dòng chữ trên cổ tay áo bà họa viên, viết cho hai nhân tử không có mảnh nào chung.

Phải để ý dấu. Trong hiệu này, nhân tử thứ hai mang dấu trừ. Nhân tử ấy để sót $(-1,-1)$, nên phần góp vào tổng là $(1,1)$. Công thức cho phần này là $-(x-3)=3-x$, thả máy vào thì được $3I-A$. Thế nên cú đẩy nào cũng tách được thành hai phần, chỉ cần một nhịp máy và hai phép tính ngắn.

| Cú đẩy | Phần của $x-3$: lấy $A-2I$ | Phần của $x-2$: lấy $3I-A$ | Cộng lại |
| --- | --- | --- | --- |
| $(5,3)$ | $(4,2)$ | $(1,1)$ | $(5,3)$ |
| $(1,0)$ | $(2,1)$ | $(-1,-1)$ | $(1,0)$ |
| $(0,1)$ | $(-2,-1)$ | $(2,2)$ | $(0,1)$ |

Phần thứ nhất luôn nằm trên đường thẳng của $(2,1)$, phần thứ hai trên đường thẳng của $(1,1)$. Đó là hai phòng của cỗ máy. Alice tìm ra cả hai mà không hề đi tìm vector riêng.

![Hình 2. Cú đẩy (5, 3) và hai phần của cú đẩy ấy. Trên đường thẳng này một nhịp là nhân 2, trên đường thẳng kia một nhịp là nhân 3.](figs/02-vi.svg)

Cũng cú đẩy ấy, có thể tách thành hai phần khác được không? Giả sử $v=a+b$ mà cũng có $v=a'+b'$, với $a$ và $a'$ trong phòng của $x-3$, $b$ và $b'$ trong phòng của $x-2$. Khi đó $a-a'=b'-b$. Vế trái nằm trong phòng thứ nhất, vế phải nằm trong phòng thứ hai, vậy cú đẩy này, ta gọi là $w$, nằm trong cả hai phòng. Cả hai nhân tử đều làm $w$ im, nên hiệu của hai nhân tử cũng làm $w$ im. Nhưng hiệu ấy là công thức 1, cứ để $w$ y nguyên. Vậy $w=0$, tức là $a=a'$ và $b=b'$. Chỉ có một cách tách. Chương 4 gọi đó là **tổng trực tiếp** của hai phòng.

::: {.verse}
**Phần còn lại**

| Bớt hai thì sót phòng ba,
| Bớt ba thì sót đúng là phòng hai.
| Trừ nhau một lượt, chẳng sai:
| Cú đưa vào lại ra ngoài y nguyên.
:::

Chẳng có gì ở đây phụ thuộc vào riêng hai số 2 và 3. Cho $p$ và $q$ là hai công thức không có mảnh nào chung, và $pq$ làm máy $T$ im lặng. Theo mục 5.1, có $s$ và $t$ sao cho $sp+tq=1$. Thả $T$ vào rồi cho một cú đẩy $v$:

$$v=s(T)\,p(T)\,v+t(T)\,q(T)\,v$$

Phần thứ nhất đã đi qua $p$, nên $q$ làm im phần ấy. Phần thứ hai đã đi qua $q$, nên $p$ làm im phần ấy.

## Cái kéo không cắt được

Oliver cũng muốn may rèm cho cỗ máy $\begin{pmatrix}2&1\\0&2\end{pmatrix}$. Công thức của máy này là $(x-2)(x-2)$. "Hai nhân tử, vậy là hai phòng," cậu nói. Cậu đã nhầm, và thử may rèm là thấy ngay. Cậu dùng nhân tử thứ nhất. Cú đẩy $(a,b)$ thành $(2a+b,\ 2b)$, trừ đi $2\,(a,b)$ thì còn $(b,0)$. Cậu dùng nhân tử thứ hai, lại được $(b,0)$. Phòng nào cũng là đường thẳng của $(1,0)$. Hai tấm rèm sẽ treo chồng lên nhau ở cùng một chỗ, còn một cú đẩy như $(0,1)$ thì đứng ngoài cả hai.

![Hình 3. Hai nhân tử giống nhau. Những gì x − 2 để sót đều nằm trên một đường thẳng, và đường thẳng ấy là phòng của cả hai nhân tử.](figs/03-vi.svg)

Hai nhân tử này có mảnh chung, mà lại chung toàn bộ. Tổ hợp nào của $x-2$ và $x-2$ cũng có nhân tử $x-2$, nên chẳng bao giờ ra được số 1. Vì vậy lũy thừa của một nhân tử phải được giữ nguyên khối. Công thức $(x-2)^2$ chỉ cho một phòng, và phòng ấy là cả mặt phẳng.

## Xuống chỗ Số Tám

Giờ thì mọi người đi thang máy xuống tầng đáy. Bà họa viên đã tìm công thức của Số Tám đúng như ở mục 5.3, bằng cách đẩy riêng từng mặt số một. Bà tính trên trường các phân số.

| Đẩy vào mặt số | Các nhịp làm gì | Công thức ngắn nhất |
| --- | --- | --- |
| 3 | từ 3 sang 2, từ 2 sang 1, rồi từ 1 thì mất | $x^3$ |
| 2, 1 | vẫn cầu thang ấy, nhưng vào từ bậc thấp hơn | $x^2$, $x$ |
| 4 | mất sau một nhịp | $x$ |
| 5, 6 | sau hai nhịp thành cú đẩy đổi dấu | $x^2+1$ |
| 7, 8 | cú đẩy, một nhịp và hai nhịp cộng lại bằng 0 | $x^2+x+1$ |

Chỉ cần xem nhịp đầu tiên của tám cú đẩy ấy là biết cả quy tắc của máy. Nếu các mặt số đang chỉ $d_1$ đến $d_8$ thì sau một nhịp chúng chỉ:

| Mặt số | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chỉ | $d_2$ | $d_3$ | $0$ | $0$ | $-d_6$ | $d_5$ | $-d_8$ | $d_7-d_8$ |

Bội chung nhỏ nhất của năm công thức kia là công thức ngắn nhất của cả cỗ máy, gồm ba khối không có mảnh nào chung:

$$x^3\,(x^2+1)\,(x^2+x+1)$$

Bà đẩy một cú có số 1 trên cả tám mặt số. Rồi bà cho máy chạy hai trong ba khối, mỗi lượt để ngoài một khối khác nhau. Đây chỉ là cộng vài lần đọc số, ai có giấy thì cứ theo quy tắc trên mà thử lại. Ta chỉ chép kết quả.

| Đã dùng | Để ngoài | Mặt số 1 đến 8 chỉ |
| --- | --- | --- |
| $(x^2+1)(x^2+x+1)$ | $x^3$ | $4,2,1,1,0,0,0,0$ |
| $x^3\,(x^2+x+1)$ | $x^2+1$ | $0,0,0,0,1,1,0,0$ |
| $x^3\,(x^2+1)$ | $x^2+x+1$ | $0,0,0,0,0,0,1,0$ |

"Tiếng ù còn lại là từ phòng của khối để ngoài," Oliver nói, và cậu nói đúng. Ở dòng cuối chỉ có mặt số 7 còn kêu, nhưng đó mới là một cú đẩy. Muốn biết phòng rộng bao nhiêu, bà đẩy riêng từng mặt số một, lần nào cũng dùng hai khối như trên. Rồi bà đếm xem trong tám phần sót lại có mấy phần độc lập tuyến tính. Để $x^3$ ở ngoài thì được bốn, hai trường hợp kia mỗi trường hợp được hai. Vậy sau ba tấm rèm là bốn mặt số, hai mặt số và hai mặt số.

![Hình 4. Số Tám sau khi dùng hai trong ba khối. Chỉ phòng của khối thứ ba còn kêu.](figs/04-vi.svg)

## Mười hai nhịp

Biết có ba phòng rồi, nhưng muốn tách một cú đẩy thì phải biết chính xác từng phần. Có một tổ hợp của ba khối cho ra số 1, tính tay thì dài. Với Số Tám, bà họa viên có cách ngắn hơn. Bà chỉ bấm nút rồi chờ.

Mặt số 1 đến 4 về 0 sau ba nhịp rồi nằm im ở đó. Mặt số 5 và 6 đổi dấu sau hai nhịp, nên trở lại như cũ sau bốn nhịp. Mặt số 7 và 8 trở lại sau ba nhịp, vì

$$x^3-1=(x-1)(x^2+x+1)$$

Nhân tử sau cùng làm im hai mặt số ấy. Vậy $x^3-1$ cũng làm chúng im, nghĩa là bấm ba nhịp hay không bấm nhịp nào cũng như nhau. Vậy mười hai nhịp thì vừa cho tất cả: mặt số 1 đến 4 bằng 0, còn mặt số 5 đến 8 y như lúc mới đẩy. Sau sáu nhịp, mặt số 7 và 8 cũng đã trở lại, riêng mặt số 5 và 6 mới quay được một vòng rưỡi nên đang đổi dấu. Với số 1 trên cả tám mặt số:

| Lúc đọc | Mặt số 1 đến 8 chỉ |
| --- | --- |
| cú đẩy | $1,1,1,1,1,1,1,1$ |
| sau 6 nhịp | $0,0,0,0,-1,-1,1,1$ |
| sau 12 nhịp | $0,0,0,0,1,1,1,1$ |

Lấy cú đẩy trừ dòng cuối thì được phần của phòng thứ nhất. Một nửa tổng của hai dòng dưới là phần của mặt số 7 và 8, vì ở mặt số 5 và 6 hai dấu khử nhau. Một nửa hiệu của chúng là phần của mặt số 5 và 6. Vậy cả ba phần đều là công thức theo cỗ máy: $1-x^{12}$, $\tfrac12(x^{12}+x^6)$ và $\tfrac12(x^{12}-x^6)$.

![Hình 5. Ba lần đọc Số Tám, và ba phần tính được từ đó.](figs/05-vi.svg)

::: {.verse}
**Mười hai nhịp**

| Ba lần bấm, hết cầu thang,
| Bốn lần, năm sáu lại sang vòng hai.
| Ba lần, bảy tám chẳng sai,
| Mười hai nhịp hợp cả hai đôi này.
:::

Có một điều công thức không cho biết. Khối $x^3$ có số mũ 3, mà phòng của khối này lại có bốn mặt số. Số mũ cho biết một cú đẩy trụ được bao lâu trong phòng: ba nhịp, trên cầu thang của mặt số 3, 2 và 1. Mặt số 4 cũng ở phòng này nhưng sau một nhịp đã mất, nên công thức ngắn nhất không hề nhận ra. Muốn biết tấm rèm rộng bao nhiêu thì phải đo, bằng cách đếm các phần sót lại độc lập tuyến tính như ở trên.

## Con đường đã đi

![Hình 6. Từ công thức cắt thành khối đến các phòng của cỗ máy.](figs/06-vi.svg)

Khi công thức tách thành những khối không có mảnh nào chung, cỗ máy cũng tách thành từng ấy phòng. Phần của cú đẩy trong một phòng lại chính là một công thức theo cỗ máy, nên đứng ngoài cũng tính ra được. Một lũy thừa như $x^3$ thì không cắt, vì các nhân tử có mảnh chung. Nhưng như thế không có nghĩa là phòng của nó liền một khối: mặt số 4 của Số Tám ở trong phòng của $x^3$ mà chẳng dính gì đến cầu thang.

Thứ Năm, rèm về. Euclid dọn từ sọt giấy sang nằm sau tấm rèm bốn mặt số. Nghĩ lại thì cỗ máy nhỏ trên bàn là dễ chịu nhất: trong mỗi phòng, một nhịp chỉ là nhân với một con số. Chỉ nhìn công thức thì làm sao biết một cỗ máy có dễ chịu đến thế không?

## Bí mật toán học

> **Hai khối.** Cho $T$ là toán tử trên $V$, và $p$, $q$ là hai đa thức nguyên tố cùng nhau với $(pq)(T)=0$. Khi đó $V=\ker p(T)\oplus\ker q(T)$.
>
> **Phân tích nguyên sơ.** Cho $V$ hữu hạn chiều và $m_T=p_1^{e_1}\cdots p_k^{e_k}$, trong đó các $p_i$ bất khả quy, khác nhau và có hệ số cao nhất bằng 1. Đặt $V_i=\ker p_i(T)^{e_i}$. Khi đó:
>
> 1. $V=V_1\oplus\cdots\oplus V_k$, và $T$ đưa mỗi $V_i$ vào chính $V_i$.
> 2. Trên $V_i$, đa thức tối tiểu của $T$ là $p_i^{e_i}$.
> 3. Phép chiếu lên $V_i$ dọc theo các phòng còn lại là một đa thức của $T$.

Ký hiệu $\oplus$ chỉ tổng trực tiếp: mỗi vector là tổng của các phần lấy từ các phòng, và chỉ viết được theo một cách. Phép chiếu là toán tử cho ta phần ấy. Ký hiệu $\ker$ chỉ hạt nhân. Có $k$ khối thì cứ cắt dần theo phát biểu thứ nhất. Mục 2 có lý do ngắn gọn. Nếu một công thức ngắn hơn $p_i^{e_i}$ mà làm im được phòng $V_i$, thì đem nhân với các khối còn lại, ta được một công thức làm im mọi phòng mà ngắn hơn $m_T$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Phần một nhân tử để sót | $(4,2)$ và $(-1,-1)$ | Vào được phòng mà không cần bản vẽ |
| $(x-2)-(x-3)=1$ | Cú đẩy trở lại nguyên vẹn | Tách mọi cú đẩy, theo đúng một cách |
| Các khối nguyên tố cùng nhau | Ba tấm rèm | Cắt cỗ máy thành các phòng |
| Hai nhân tử giống nhau | Hai tấm rèm treo một chỗ | Nhớ giữ nguyên khối lũy thừa |
| Mỗi phần là một công thức | Sáu nhịp và mười hai nhịp | Đứng ngoài mà tính được các phần |
| Số mũ và bề rộng | $x^3$ mà bốn mặt số | Không lẫn thời gian với kích thước |

## Thử nghĩ xem

1. Ma trận $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ có công thức $(x-1)(x-2)$. Hãy tách cú đẩy $(1,3)$ thành hai phần.
2. Một cỗ máy có công thức ngắn nhất là $x^2-x$. Hai phần của một cú đẩy được cho bởi những công thức nào?
3. Trên đồng hồ năm giờ, $x^2+1$ là $(x+2)(x+3)$, còn $x^2+x+1$ không có nghiệm. Ở đó Số Tám cần mấy tấm rèm?

::: {.answers}
**Lời giải.** 1. Một nhịp biến $(1,3)$ thành $(4,6)$. Nhân tử $x-1$ để sót $(3,3)$, nằm trong phòng của $x-2$. Hai lần cú đẩy trừ đi một nhịp là $(2,6)-(4,6)=(-2,0)$, nằm trong phòng của $x-1$. Thử lại: $(3,3)+(-2,0)=(1,3)$. 2. $x$ và $1-x$, vì $x+(1-x)=1$. Công thức đầu cho $Tv$, thêm một nhịp nữa cũng không đổi. Công thức sau cho $v-Tv$, thêm một nhịp thì về 0. Cỗ máy như thế là một phép chiếu. 3. Bốn. Phòng của mặt số 5 và 6 tách thành hai đường thẳng, mỗi nghiệm một đường. Còn $x^2+x+1$ bậc 2 mà không có nghiệm nên vẫn nguyên khối.
:::

## Ghi chú lịch sử

**Nhà vô địch thế giới đi cắt khối.** Emanuel Lasker giành ngôi vô địch cờ vua thế giới năm 1894 và giữ cho đến năm 1921. Trong quãng ấy có mấy năm ông rất ít đánh cờ, vì còn bận làm toán. Năm 1905, trên tạp chí *Mathematische Annalen*, ông chỉ cách cắt một loại tập hợp đa thức, gọi là ideal, thành những ideal nguyên sơ. Vai trò của chúng đối với ideal cũng giống như vai trò của lũy thừa số nguyên tố đối với số nguyên. Năm 1921, Emmy Noether mở rộng kết quả ấy sang một lớp vành rộng hơn nhiều. Chữ "nguyên sơ" trong định lý của chúng ta cũng là chữ ấy: mỗi phòng ứng với lũy thừa của một nhân tử bất khả quy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Emanuel Lasker", MacTutor History of Mathematics Archive.*
