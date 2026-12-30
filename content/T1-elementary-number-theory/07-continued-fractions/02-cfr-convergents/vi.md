---
title: Đọc ngọn tháp từ trên xuống
form: 2
quote: "Mấy tầng trên tôi nhường cho những ai thích leo cầu thang."
by: "Con chuột sau chân tường"
---

Trong xưởng của bác Urradom có một con chuột thích ăn giấy, nhất là giấy có chép số. Con chuột này lại lười. Ngọn tháp của hai chiếc bánh răng cũ treo trên tường, từ trần xuống tận mặt đất, mà chuột thì không muốn trèo. Đêm đầu, chuột gặm con số dưới cùng. Đêm thứ hai, chuột gặm con số ngay trên đó, vì bây giờ số ấy ở dưới cùng, và đêm thứ ba lại thêm một số nữa.

Ngọn tháp như thế là do đo mà có. Bánh lớn của bộ chuông có $67$ răng, bánh nhỏ có $29$ răng. Phần nguyên của $\frac{67}{29}$ là $2$, đem đặt lên nóc. Phần dư thì lật ngược, lấy phần nguyên đặt xuống tầng dưới, rồi làm tiếp cho tới khi không còn dư. Kết quả là $[2;3,4,2]$. Sáng ngày thứ ba, trên tường chỉ còn mỗi cái nóc.

Oliver thương tiếc mấy tầng dưới. Alice thì xem lại những gì còn sót sau mỗi đêm và thấy lần nào cũng vẫn là một ngọn tháp, có điều thấp hơn. Tháp thấp hơn thì cũng là một phân số. Bác Urradom bảo ngón cái chờ một chút rồi xin xem hết các phân số ấy, vì hôm đó bác phải cắt bánh răng, mà bánh nhỏ thì rẻ.

Mất mấy tầng dưới cùng, một ngọn tháp còn đáng giá bao nhiêu?

## Phần chuột chừa lại

Sáng ngày thứ hai, trên giấy còn $[2;3]$, tức là $2+\frac13=\frac73$. Một bánh lớn $7$ răng và một bánh nhỏ $3$ răng làm được gần như đúng việc của cặp bánh cũ. Dưới đây là các buổi sáng, buổi muộn nhất xếp trước. Hàng cuối là ngọn tháp lúc chưa ai gặm.

| Còn lại | Phân số | Viết thập phân | Cách $\frac{67}{29}$ |
|---|---:|---:|---:|
| $[2]$ | $\frac21$ | $2$ | $0{,}31034$ |
| $[2;3]$ | $\frac73$ | $2{,}33333$ | $0{,}02299$ |
| $[2;3,4]$ | $\frac{30}{13}$ | $2{,}30769$ | $0{,}00265$ |
| $[2;3,4,2]$ | $\frac{67}{29}$ | $2{,}31034$ | $0$ |

Gần như toàn bộ giá trị nằm ở các tầng trên. Mất tầng cuối, phân số chỉ xê dịch chưa đến ba phần nghìn, mà số răng phải cắt giảm đi hơn một nửa. Các phân số lấy từ những tầng trên của một ngọn tháp gọi là **giản phân** của số ấy. Giản phân dừng ở tầng $n$ viết là $\frac{p_n}{q_n}$, và nóc là tầng $0$. Vậy $\frac{p_0}{q_0}=\frac21$, $\frac{p_1}{q_1}=\frac73$ và $\frac{p_2}{q_2}=\frac{30}{13}$.

![Hình 1. Bốn ngọn tháp. Chuột gặm từ dưới lên, và ngọn tháp thấp hơn cũng là một phân số.](figs/01-vi.svg)

![Hình 2. Khoảng cách tới tỉ số đúng 67/29. Thêm một tầng, thanh ngắn đi rất nhiều, thêm tầng cuối thì không còn gì.](figs/02-vi.svg)

Hãy nhìn cột thứ ba. Giản phân thứ nhất nhỏ quá, giản phân thứ hai lớn quá, giản phân thứ ba lại nhỏ quá. Lát nữa ta sẽ thấy vì sao phải như thế.

## Một quy tắc không cần xuống tầng hầm

Muốn tính một ngọn tháp, ta bắt đầu từ tầng dưới cùng rồi leo lên. Nếu sau đó có người treo thêm một tầng ở dưới, ta phải tính lại hết từ tầng hầm mới. Oliver đã làm vậy bốn lần, và cậu bắt đầu thông cảm với con chuột.

Có một cách nhanh hơn, đi từ trên xuống dưới như chính ngọn tháp. Viết các tầng thành một hàng. Muốn có tử số tiếp theo, lấy số ở tầng mới nhân với tử số vừa có, rồi cộng với tử số trước đó. Mẫu số cũng làm y như vậy.

| Tầng | | | $2$ | $3$ | $4$ | $2$ |
|---|---:|---:|---:|---:|---:|---:|
| $p$ | $0$ | $1$ | $2$ | $7$ | $30$ | $67$ |
| $q$ | $1$ | $0$ | $1$ | $3$ | $13$ | $29$ |

Tới tầng $4$, quy tắc cho $4\cdot7+2=30$ ở trên và $4\cdot3+1=13$ ở dưới. Tới tầng cuối, quy tắc cho $2\cdot30+7=67$ và $2\cdot13+3=29$. Hai cột bên trái, $0,1$ và $1,0$, được đặt sẵn để lúc đầu quy tắc có chỗ mà bám. Nhờ hai cột ấy, tầng nóc tính ra đúng: $2\cdot1+0=2$ và $2\cdot0+1=1$.

![Hình 3. Quy tắc chép sau tờ hóa đơn: số ở tầng mới nhân với số vừa có, cộng với số trước đó.](figs/03-vi.svg)

## Vì sao quy tắc đúng

Khoét một lỗ trong ngọn tháp. Hai tầng trên để nguyên, còn bên dưới chỉ treo một số duy nhất, gọi là $t$, thay cho tất cả những gì ở phía dưới:

$$2+\frac{1}{\displaystyle 3+\frac{1}{t}}$$

Tính làm hai bước. Trước hết $3+\frac1t=\frac{3t+1}{t}$. Lật ngược lại, được $\frac{t}{3t+1}$. Sau đó

$$2+\frac{t}{3t+1}=\frac{2(3t+1)+t}{3t+1}=\frac{7t+2}{3t+1}.$$

Hãy nhìn những con số vừa hiện ra. $7$ và $3$ là giản phân vừa có, còn $2$ và $1$ là giản phân trước đó. Các tầng trên chẳng biết gì về $t$, vậy mà đã dặn sẵn phải làm gì với $t$: nhân với số vừa có, cộng với số trước đó.

Bây giờ lấp cái lỗ lại. Nếu $t$ là số $4$ ở tầng dưới, ta được $\frac{7\cdot4+2}{3\cdot4+1}=\frac{30}{13}$, đúng như quy tắc. Nếu dưới số $4$ còn treo số $2$ thì $t$ là $4+\frac12=\frac92$, và cũng công thức ấy cho $\frac{67}{29}$, tức là cả ngọn tháp. Nhờ vậy, bước tiếp theo cũng đúng. Thay $4$ bằng $4+\frac1t$ thì $7\cdot4+2$ thành $7\cdot4+2+\frac7t$, còn $3\cdot4+1$ thành $3\cdot4+1+\frac3t$. Nhân cả tử lẫn mẫu với $t$, ta được $\frac{30t+7}{13t+3}$. Lại là giản phân vừa có nhân với $t$, cộng với giản phân trước đó. Trong bước này không chỗ nào cần đến chuyện các tầng là $2$, $3$ và $4$. Đổi sang các tầng khác thì con số đổi, còn bước tính giữ nguyên, nên quy tắc đúng ở mọi tầng của mọi ngọn tháp.

![Hình 4. Ngọn tháp có một cái lỗ. Tất cả những gì treo dưới tầng 3 gộp thành một số t.](figs/04-vi.svg)

::: {.verse}
**Con chuột và ngọn tháp**

| Đêm đầu chuột gặm tầng hầm,
| Đêm sau gặm nữa, âm thầm leo lên.
| Oliver khóc liên miên,
| Tháp cười: "Tôi vẫn còn nguyên mái nhà.
| Mất tầng cuối, lệch chỉ là
| Một nghìn mảnh nhỏ, chưa qua ba phần."
:::

## Hai giản phân cạnh nhau chỉ lệch một răng

Lấy hai giản phân cạnh nhau, chẳng hạn $\frac{7}{3}$ và $\frac{30}{13}$, rồi nhân chéo: $30\cdot3=90$ và $7\cdot13=91$. Hai tích hơn kém nhau $1$. Với cặp kế tiếp cũng thế, $67\cdot13=871$ và $30\cdot29=870$. Cặp đầu tiên cũng vậy, $7\cdot1=7$ và $2\cdot3=6$.

| Hai giản phân cạnh nhau | Nhân chéo | Hiệu |
|---|---|---:|
| $\frac21$ và $\frac73$ | $7\cdot1-2\cdot3$ | $+1$ |
| $\frac73$ và $\frac{30}{13}$ | $30\cdot3-7\cdot13$ | $-1$ |
| $\frac{30}{13}$ và $\frac{67}{29}$ | $67\cdot13-30\cdot29$ | $+1$ |

Điều này do quy tắc mà ra. Viết $30$ thành $4\cdot7+2$ và $13$ thành $4\cdot3+1$. Khi đó

$$30\cdot3-7\cdot13=(4\cdot7+2)\cdot3-7\cdot(4\cdot3+1).$$

Phần $4\cdot7\cdot3$ có ở cả hai bên nên mất đi. Còn lại $2\cdot3-7\cdot1$, chính là hiệu của cặp trước, nhưng đổi dấu. Số $4$ của tầng ấy biến mất hẳn. Vậy các tầng mang số gì cũng được, hiệu của mỗi cặp chỉ là hiệu của cặp trước đổi dấu. Lúc đầu là $1$ thì về sau chỉ có thể là $1$ hoặc $-1$.

Từ điều nhỏ bé ấy suy ra được ba việc.

*Hai giản phân cạnh nhau ở rất gần nhau.* Hiệu của hai phân số bằng hiệu nhân chéo chia cho cả hai mẫu số. Vậy $\frac73$ và $\frac{30}{13}$ cách nhau $\frac1{3\cdot13}=\frac1{39}$, cặp kế tiếp cách nhau $\frac1{13\cdot29}=\frac1{377}$. Tử số là số nguyên, nên hai phân số khác nhau với các mẫu số ấy không thể gần nhau hơn được nữa. Và vì dấu đổi sau mỗi bước, dãy giản phân đi lên, đi xuống, rồi lại đi lên, bước sau ngắn hơn bước trước.

*Giản phân không rút gọn được.* Nếu một số nguyên là ước của cả $30$ và $13$ thì cũng là ước của $30\cdot3-7\cdot13$, tức là của $-1$. Chỉ có $1$ làm được việc ấy. Vậy tử số và mẫu số lúc nào cũng **nguyên tố cùng nhau**, nghĩa là ước chung duy nhất của chúng là $1$.

*Có một phương trình tự giải lấy mình.* Lắp hai bánh vào nhau xong, bác Urradom muốn biết phải quay bánh lớn bao nhiêu vòng để bánh nhỏ đứng nhích lên đúng một răng so với lúc đầu, không hơn một li. Sau $x$ vòng của bánh lớn, đã có $67x$ răng đi qua. Bánh nhỏ quay được $y$ vòng và thêm một răng, nếu $67x=29y+1$. Câu trả lời nằm sẵn ở hàng cuối của bảng: $x=13$ và $y=30$.

![Hình 5. Bánh lớn quay 13 vòng thì 871 răng đi qua. Đó là 30 vòng của bánh nhỏ và thêm một răng.](figs/05-vi.svg)

Còn nhiều nghiệm khác, chỉ cần cộng thêm những lượt quay trọn. Bánh lớn quay thêm $29$ vòng, bánh nhỏ quay thêm $67$ vòng thì mọi thứ về đúng chỗ cũ. Vậy $(42,97)$ cũng là nghiệm, $(71,164)$ cũng thế. Nếu muốn nhích năm răng thay vì một, bác lấy gấp năm lần, $x=65$ và $y=150$, rồi có thể bớt đi $29$ và $67$.

Có một điều kiện không bỏ được: hai số răng phải nguyên tố cùng nhau. Với $134$ và $58$ răng, hai số đều chẵn, số răng đi qua lúc nào cũng chẵn, nên quay bao nhiêu vòng cũng không thừa ra đúng một răng.

## Con đường đã đi

![Hình 6. Từ con chuột đến một phương trình không cần mò.](figs/06-vi.svg)

Các tầng trên quyết định gần hết. Tầng dưới chỉ sửa lại chút ít cho những tầng trên, và chỗ phải sửa nhỏ đi rất nhanh. Trên đường đi, có hai giản phân rồi thì làm được giản phân kế tiếp.

::: {.verse}
**Quy tắc**

| Lấy số tầng mới tới
| Nhân với số vừa rồi,
| Cộng số trước đó nữa,
| Trên, dưới như nhau thôi.
|
| Nhân chéo hai người bạn
| Đứng sát cạnh bên nhau,
| Hơn kém nhau đúng một,
| Cặp trước như cặp sau.
|
| Riêng dấu thì cứ đổi,
| Cộng, trừ, cộng, trừ thôi:
| Vừa vượt qua một chút
| Đã lại hụt mất rồi.
:::

Đêm thứ tư, chuột gặm nốt cái nóc rồi ngủ liền hai ngày. Bác Urradom thở dài, treo một dải giấy mới cho một con số mà khách vừa mang tới. Bác viết mãi, viết mãi. Giấy đã chạm đất từ lâu, bò ngang qua xưởng, chui ra ngoài cửa, mà bác vẫn còn viết. Nếu tháp không có tầng cuối thì chuột biết bắt đầu từ đâu?

## Bí mật toán học

> **Giản phân.** Với liên phân số $[a_0;a_1,a_2,\dots]$, đặt
>
> $$\begin{gathered}p_{-2}=0,\quad p_{-1}=1,\quad q_{-2}=1,\quad q_{-1}=0,\\p_n=a_np_{n-1}+p_{n-2},\qquad q_n=a_nq_{n-1}+q_{n-2}.\end{gathered}$$
>
> **Định lý 1.** Khi đó $[a_0;a_1,\dots,a_n]=\dfrac{p_n}{q_n}$. Tổng quát hơn, với mọi $t>0$,
>
> $$[a_0;a_1,\dots,a_{n-1},t]=\frac{t\,p_{n-1}+p_{n-2}}{t\,q_{n-1}+q_{n-2}}.$$
>
> **Định lý 2.** Với $n\ge0$ ta có $p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}$. Do đó $\gcd(p_n,q_n)=1$, và với $n\ge1$
>
> $$\frac{p_n}{q_n}-\frac{p_{n-1}}{q_{n-1}}=\frac{(-1)^{n-1}}{q_nq_{n-1}}.$$
>
> **Ứng dụng.** Nếu $a$ và $b$ là hai số dương nguyên tố cùng nhau, và $\frac ab$ là giản phân cuối cùng $\frac{p_n}{q_n}$, thì $x=(-1)^{n-1}q_{n-1}$, $y=(-1)^{n-1}p_{n-1}$ là một nghiệm của $ax-by=1$. Mọi nghiệm có dạng $x+bt$, $y+at$ với $t$ là số nguyên.

Số nhỏ ở chân chữ cái cho biết đang ở tầng nào. Hai chỗ $-1$ và $-2$ là hai cột bên trái của bảng. Ký hiệu $(-1)^{n-1}$ bằng $1$ khi $n$ lẻ và bằng $-1$ khi $n$ chẵn. Trong Định lý 1, $t$ là số nằm trong lỗ, không nhất thiết là số nguyên. Nếu nghiệm có $x$ âm, cộng thêm vài lượt quay trọn là được nghiệm dương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giản phân | Phần tháp phía trên vết gặm của chuột | Có một phân số nhỏ hơn mà gần đúng |
| Quy tắc | Số ở tầng mới nhân số vừa có, cộng số trước đó | Tính tiếp mà không phải làm lại từ đầu |
| Số trong lỗ | Cả phần dưới gộp thành một số $t$ | Thấy vì sao quy tắc đúng |
| Hiệu nhân chéo | Hai bánh răng chỉ lệch nhau một răng | Biết hai giản phân cạnh nhau gần nhau thế nào |
| Nguyên tố cùng nhau | Ước của cả hai thì phải là ước của $1$ | Giản phân không rút gọn được |
| $ax-by=1$ | Quay $13$ vòng, thừa một răng | Tìm nghiệm mà không phải mò |

## Thử nghĩ xem

1. Lập bảng cho ngọn tháp $[2;3,1,4]$. Hai số nguyên nào thỏa mãn $43x-19y=1$?
2. Trên giấy còn $[2;3,4,\,?]$. Chuột đã gặm số cuối, nhưng ta biết số ấy ít nhất là $1$. Số ban đầu nằm giữa hai phân số nào?
3. Trong các ngọn tháp sáu tầng, ngọn nào có mẫu số nhỏ nhất? Các mẫu số của ngọn ấy lớn lên thế nào?

::: {.answers}
**Lời giải.** 1. Các tử số là $2,7,9,43$, các mẫu số là $1,3,4,19$. Hai cột cuối cho $43\cdot4-9\cdot19=172-171=1$, nên $x=4$ và $y=9$. 2. Số $t$ trong lỗ ít nhất là $1$, và số ban đầu là $\frac{30t+7}{13t+3}$. Với $t=1$ ta được $\frac{37}{16}$, còn khi $t$ rất lớn thì số ấy gần $\frac{30}{13}$ bao nhiêu cũng được. Vậy số ban đầu lớn hơn $\frac{30}{13}$ và không vượt quá $\frac{37}{16}$. 3. Ngọn tháp có mọi tầng dưới nóc đều là $1$. Khi đó mỗi mẫu số bằng tổng của hai mẫu số trước: $1,1,2,3,5,8$. Đó là các số Fibonacci.
:::

## Ghi chú lịch sử

**Cái cây của người thợ đồng hồ.** Ai làm đồng hồ cũng muốn bánh ít răng mà tỉ số tốt. Năm 1858, nhà toán học Đức Moriz Stern tìm ra một cái cây trên đó mọc đủ mọi phân số dương, mỗi phân số đúng một lần. Hai năm sau, người thợ đồng hồ Pháp Achille Brocot cũng tìm ra cái cây ấy, độc lập với Stern. Trên cây, một phân số mới được làm từ hai phân số cũ: tử cộng tử, mẫu cộng mẫu. Nếu làm thế với $\frac21$ và $\frac73$ trong truyện, rồi cứ cộng thêm $\frac73$, bạn được $\frac94$, $\frac{16}7$, $\frac{23}{10}$ và $\frac{30}{13}$. Sau bốn bước bạn đứng ở giản phân kế tiếp, và $4$ là con số của tầng ấy.

*Nguồn: Alexander Bogomolny, "Stern-Brocot Tree", Cut the Knot.*

**Một phân số cho căn bậc bốn của 2.** Năm 1711, Isaac Newton và Roger Cotes, người chuẩn bị bản in lần thứ hai cho cuốn sách lớn của Newton, tranh luận về nước chảy ra từ một cái lỗ. Hai ông cần đến số mà lũy thừa bậc bốn bằng $2$. Newton đưa ra $\frac65$, $\frac{13}{11}$ và $\frac{25}{21}$. Cotes đưa ra $\frac{44}{37}$. Ngọn tháp của số này bắt đầu bằng $[1;5,3,1,1]$, và quy tắc cho các giản phân $1$, $\frac65$, $\frac{19}{16}$, $\frac{25}{21}$, $\frac{44}{37}$, nên Cotes đứng thấp hơn Newton một tầng. Ông có một phương pháp tìm những phân số như thế dưới dạng giản phân của liên phân số, và có tác giả cho rằng ông đã tìm ra $\frac{44}{37}$ bằng cách ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Roger Cotes", MacTutor History of Mathematics Archive.*
