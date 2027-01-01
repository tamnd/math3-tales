---
title: Sau mặt kính đồng hồ
form: 2
quote: "Xin đừng gõ nữa. Tôi có trả lời thì cũng vẫn con số ấy thôi."
by: "Mảnh giấy dán trên một chiếc đồng hồ đo ở Xưởng Tối"
---

Thứ Sáu nào bàn đo cũng nhận được một đơn đặt hàng, và lần nào cũng chỉ đặt đúng một mũi tên. Người đặt là thợ làm đồng hồ đo. Ông chưa bao giờ đặt một cặp hay một bộ thanh đo, cũng chưa bao giờ ghi là mua về để làm gì. Bác thợ làm thước cứ cắt mũi tên, cứ gửi hóa đơn, nhiều năm rồi như thế. Bác có thắc mắc, nhưng không hỏi.

Hôm nay Oliver đặt lên bàn một chiếc đồng hồ đo, một trong vô số chiếc treo trên tường của Xưởng Tối. Đồng hồ đo nhận một mũi tên và chỉ một con số. Nó thật thà và hơi buồn tẻ. Đưa vào tổng của hai mũi tên, kim chỉ tổng của hai con số; đưa vào $c$ lần một mũi tên, kim chỉ $c$ lần con số cũ. Ở Chương 3, đồng hồ đo đã có tên chính thức là **phiếm hàm tuyến tính**, và có một ký hiệu là chữ Hy Lạp $\varphi$, đọc là "phi". Trên vành đồng của chiếc này khắc quy tắc cho các mũi tên có hai mặt số:

$$\varphi(z)=z_1+i\,z_2.$$

Oliver đưa chiếc hộp $z=(2,\ 1+i)$ tới trước mặt kính, và đồng hồ chỉ $2+i(1+i)=2+i-1=1+i$. Cậu tin chắc bên trong phải có một bánh xe để nhân và một bánh xe nữa để cộng. Bác thợ với tay lấy cái tuốc nơ vít.

## Chẳng có bánh xe nào

Sau mặt kính không có bánh xe nào cả. Ở đó có một cây thước nhỏ, đúng loại bác làm ra. Bên trái thước là một chiếc hộp dẹt bắt vít chặt, trên hộp là hai số $1$ và $-i$. Bên phải thước để trống, vì đó là chỗ dành cho mũi tên mà người ta mang tới.

![Hình 1. Chiếc đồng hồ đo đã mở. Mũi tên sau mặt kính đứng bên trái cây thước, còn chiếc hộp mang tới thì vào bên phải.](figs/01-vi.svg)

"Thì ra chúng nó vào đây cả," bác thợ nói. Bác tính lại bằng tay số chỉ của cây thước. Các số bên trái được soi gương, nên $1$ vẫn là $1$, còn $-i$ thành $i$:

$$\langle(1,-i),\,(2,1+i)\rangle=1\cdot2+i\,(1+i)=1+i.$$

Điều ấy đúng với mọi chiếc hộp, không phải chỉ vì chiếc này đẹp số. Với mũi tên nào thì hai số đã soi gương cũng là $1$ và $i$, mà $1\cdot z_1+i\cdot z_2$ chính là quy tắc khắc trên vành đồng. Việc duy nhất chiếc đồng hồ làm là đo với mũi tên $u=(1,-i)$.

## Đứng ngoài mà gõ

Oliver muốn biết trong chiếc đồng hồ kế tiếp có gì, nhưng ốc vít của chiếc này đã bị sơn phủ kín. May là không cần tới tuốc nơ vít. Hãy đưa cho đồng hồ mũi tên $(1,0)$, rồi mũi tên $(0,1)$. Cả hai đều là thanh đo, và thanh nào có số $1$ ở mặt số nào thì hỏi đúng con số nằm ở mặt số ấy của mũi tên giấu bên trong.

Chiếc đồng hồ lúc nãy chỉ $1$ và $i$. Gọi $u$ là mũi tên sau mặt kính, thì thước cho $\langle u,(1,0)\rangle=\bar u_1$ và $\langle u,(0,1)\rangle=\bar u_2$. Các số chỉ là ảnh trong gương của những số nằm trong hộp. Bởi vậy bước cuối cùng là soi gương chúng trở lại.

![Hình 2. Gõ bằng hai thanh đo, ghi số chỉ rồi soi gương. Kết quả là mũi tên giấu bên trong.](figs/02-vi.svg)

Oliver quên mất bước này và viết $(1,i)$ lên nhãn. Chỉ cần thử vài mũi tên là thấy khác nhau ngay:

| Mũi tên $z$ | Đồng hồ chỉ | Thước, bên trái là $(1,i)$ | Thước, bên trái là $(1,-i)$ |
|---|---|---|---|
| $(1,0)$ | $1$ | $1$ | $1$ |
| $(0,1)$ | $i$ | $-i$ | $i$ |
| $(1,i)$ | $0$ | $2$ | $0$ |
| $(2,1+i)$ | $1+i$ | $3-i$ | $1+i$ |

Ở hàng thứ ba, chiếc nhãn của cậu tự đo với chính mình nên được $2$, là bình phương độ dài của nó. Đồng hồ thì chỉ $0$.

::: {.verse}
**Tìm bánh xe**

| Tưởng đâu có bánh xe quay,
| Ai ngờ sau kính chỉ bày mũi tên.
| Hộp nào mang tới, đặt bên,
| Thước đo hai mũi, kim lên số ngay.
| Đổi bao nhiêu hộp, mũi này
| Vẫn nguyên chỗ cũ, vít xoay chặt rồi.
:::

## Chiếc nào cũng có, và chỉ có một

Liệu có chiếc đồng hồ nào không giấu mũi tên, hoặc giấu tới hai mũi tên? Lấy một chiếc $\varphi$ bất kỳ, đo những mũi tên có hữu hạn mặt số, và lấy các thanh đo $e_1,\dots,e_n$ đủ để dựng nên mọi mũi tên ấy. Câu chuyện 8.2 đã cho biết cách dựng một mũi tên $z$: thước cho các số $\langle e_1,z\rangle,\dots,\langle e_n,z\rangle$, đem nhân từng số với thanh tương ứng rồi cộng lại thì được $z$. Đồng hồ là tuyến tính, nên nó chỉ cần $n$ số chỉ ứng với các thanh đo:

$$\varphi(z)=\langle e_1,z\rangle\,\varphi(e_1)+\dots+\langle e_n,z\rangle\,\varphi(e_n).$$

Bây giờ hãy dựng mũi tên $u$ từ các số chỉ đã soi gương, $u=\overline{\varphi(e_1)}\,e_1+\dots+\overline{\varphi(e_n)}\,e_n$. Đứng ở bên trái cây thước, mỗi hệ số lại được soi gương lần nữa, nên $\langle u,z\rangle$ đúng là tổng trên. Vậy lúc nào cũng có một mũi tên. Chiếc đồng hồ luôn chỉ $0$ thì giấu vector $0$.

Cũng không thể có hai. Nếu $u$ và $u'$ cho cùng một số với mọi mũi tên $z$, thì $u-u'$ cho $0$ với mọi mũi tên. Khi đo với chính mình, $u-u'$ cũng cho $0$, mà mũi tên có độ dài $0$ thì phải là vector $0$. Lại là ngăn tủ ở câu chuyện 8.1, và ngoài vector $0$ ra chẳng có gì bỏ vừa ngăn tủ ấy.

Điều Oliver và bác thợ vừa tìm ra là **định lý biểu diễn Riesz**: trên một không gian hữu hạn chiều có tích vô hướng, mọi phiếm hàm tuyến tính đều là "đo với một vector $u$ cố định", và $u$ là duy nhất. Ở Chương 3, các đồng hồ đo làm thành một không gian riêng là không gian đối ngẫu, và muốn ghép đồng hồ với mũi tên thì trước hết phải chọn một thứ gì đó, chẳng hạn một cơ sở. Ở đây thứ được chọn là cây thước, và cây thước khác thì ghép theo cách khác. Hãy cho mặt số thứ hai trọng số $2$. Khi ấy $\bar u_1z_1+2\bar u_2z_2$ phải bằng $z_1+iz_2$ với mọi $z$, nên $\bar u_1=1$ và $2\bar u_2=i$. Sau vành đồng y hệt như trên, bây giờ là mũi tên $(1,-\frac i2)$.

## Mũi tên giấu bên trong chỉ về đâu?

Với số thực, ta vẽ được tất cả ra giấy. Đồng hồ $2x+y$ giấu mũi tên $u=(2,1)$. Những điểm mà tại đó đồng hồ chỉ cùng một số nằm trên một đường thẳng, và tất cả các đường ấy đều vuông góc với $u$. Lý do rất ngắn: nếu hai điểm $p$ và $q$ cho cùng một số thì $\langle u,p-q\rangle=0$.

![Hình 3. Đồng hồ 2x + y. Trên mỗi đường thẳng, đồng hồ chỉ một số duy nhất. Mũi tên (2, 1) vuông góc với các đường ấy, còn đường tròn chứa những mũi tên dài 1.](figs/03-vi.svg)

Trong những mũi tên dài $1$, mũi tên nào làm kim chỉ số lớn nhất? Bất đẳng thức Cauchy-Schwarz nói rằng $|\langle u,v\rangle|$ không quá $\lVert u\rVert\cdot1$, ở đây là $\sqrt5\approx2{,}24$. Mũi tên dài $1$ cùng hướng với $u$ đạt được đúng số ấy. Vậy mũi tên giấu bên trong chỉ về phía số chỉ tăng nhanh nhất, còn độ dài của nó cho biết nhanh đến mức nào. Những người leo núi bằng giấy bút gọi nó là gradient.

## Chiếc đồng hồ chỉ nhìn một điểm

Quy tắc của chiếc đồng hồ kế tiếp không nhắc gì đến mặt số. Nó dùng cho các đa thức $p(x)=a+bx$, trên vành ghi "giá trị tại $0$". Gặp $a+bx$, nó chỉ $a$. Để đo các đa thức, bàn đo dùng cây thước ở câu chuyện 8.1: lấy liên hợp hàm thứ nhất, nhân với hàm thứ hai rồi tính trung bình. Trên đoạn từ $0$ đến $1$, trung bình ấy là diện tích dưới đồ thị.

Nghe thì vô lý. Cây thước nhìn mọi điểm từ $0$ đến $1$, còn chiếc đồng hồ chỉ nhìn đúng một điểm. Nhưng các đa thức $a+bx$ làm thành một không gian có số chiều bằng $2$, nên sau mặt kính phải có một mũi tên. Ta tìm một đa thức $u=s+tx$. Với các đa thức thực, đồng hồ chỉ số thực, nên ta thử với $s$ và $t$ thực. Nếu có nghiệm thì đó cũng là mũi tên duy nhất. Diện tích dưới đồ thị của $1$, $x$ và $x^2$ là $1$, $\frac12$ và $\frac13$.

| Đưa vào | Đồng hồ chỉ | Thước với $s+tx$ chỉ | Điều kiện |
|---|---|---|---|
| $1$ | $1$ | diện tích ứng với $s+tx$ | $s+\frac t2=1$ |
| $x$ | $0$ | diện tích ứng với $sx+tx^2$ | $\frac s2+\frac t3=0$ |

Thử với hai đa thức ấy là đủ. Đồng hồ và cây thước đều tuyến tính ở bên phải, nên đã khớp nhau ở $1$ và ở $x$ thì cũng khớp ở $a$ lần $1$ cộng $b$ lần $x$. Nghiệm là $s=4$ và $t=-6$. Sau mặt kính là $4-6x$. Nếu chỉ nhìn hai số chỉ $1$ và $0$, ta dễ tưởng đó là đa thức hằng $1$. Nhưng theo cây thước này, $1$ và $x$ không phải là hai thanh đo, nên phải giải hệ hai phương trình.

Alice thử với $p=1+x$, có giá trị tại $0$ bằng $1$. Tích là $(4-6x)(1+x)=4-2x-6x^2$, và diện tích từ $0$ đến $1$ là $4-1-2=1$.

![Hình 4. Tích của 4 − 6x và 1 + x. Diện tích phía trên trục là 44/27, phía dưới trục là 17/27, hiệu của chúng là 1.](figs/04-vi.svg)

Thì ra chiếc đồng hồ vẫn nhìn khắp nơi. Nó lấy nhiều hơn ở bên trái, bớt đi ở bên phải, và với những đa thức này, mọi thứ khác triệt tiêu vừa khít.

## Khi chiếc kệ dài vô hạn

Nếu chiếc kệ dài mãi không hết và chứa đa thức đủ mọi bậc, chiếc đồng hồ "giá trị tại $0$" còn giấu mũi tên nào không? Không gian này không hữu hạn chiều, và chứng minh ở trên không dùng được nữa, vì không có hệ hữu hạn thanh đo nào đủ cả. Hãy xem các đa thức $(1-x)^n$. Tại $0$, đa thức nào cũng có giá trị $1$. Bình phương độ dài của nó là diện tích dưới đồ thị của $(1-x)^{2n}$, bằng $\frac1{2n+1}$: soi gương thì đó là diện tích ứng với $x^{2n}$.

![Hình 5. Ba đa thức cùng có giá trị 1 tại 0. Số mũ càng lớn thì thước đo ra độ dài càng ngắn.](figs/05-vi.svg)

Nếu có một mũi tên $u$ dùng được cho tất cả, thì theo bất đẳng thức Cauchy-Schwarz, $1\le\lVert u\rVert\cdot\frac1{\sqrt{2n+1}}$ với mọi $n$. Khi $n=12$, điều đó bắt $u$ phải dài ít nhất $5$, khi $n=60$ thì ít nhất $11$, và không độ dài nào đủ cho mọi $n$. Vậy không có mũi tên nào như thế, và định lý không thể thiếu điều kiện hữu hạn chiều. Trên những không gian vô hạn chiều gọi là không gian Hilbert, định lý trở lại đúng cho những đồng hồ có số chỉ không vượt quá một bội cố định của độ dài. "Giá trị tại $0$" không thuộc loại này. Điều vừa nói ta tạm tin, chứng minh có trong các sách giải tích hàm.

## Con đường đã đi

![Hình 6. Từ chiếc đồng hồ đóng kín đến mũi tên bên trong, rồi đến nơi không có mũi tên nào.](figs/06-vi.svg)

Bác thợ làm thước vặn mặt kính lại như cũ rồi viết hóa đơn cho ngày thứ Sáu. Lần đầu tiên bác ghi thêm một dòng: *soi gương trước khi dùng*.

::: {.verse}
**Gõ cửa đồng hồ**

| Gõ từng thanh một lượt,
| Đem số soi gương xong,
| Xếp vào từng mặt số:
| Mũi tên nằm bên trong.
|
| Ví thử còn mũi nữa,
| Đo gì số cũng trùng,
| Đem hai mũi trừ lại:
| Độ dài bằng số không.
:::

Trong chiếc đồng hồ này, bên trái cây thước đã bắt vít vĩnh viễn. Trên bàn đo thì không. Nếu đặt hẳn một cỗ máy vào một bên cây thước mà vẫn muốn số chỉ giữ nguyên, thì phải làm sao?

## Bí mật toán học

> **Định lý biểu diễn Riesz.** Cho $V$ là một không gian vector phức hữu hạn chiều có tích vô hướng Hermite, và $\varphi$ là một phiếm hàm tuyến tính trên $V$. Khi đó có duy nhất một vector $u$ trong $V$ sao cho
>
> $$\varphi(z)=\langle u,z\rangle\quad\text{với mọi }z\text{ trong }V.$$
>
> Nếu $e_1,\dots,e_n$ là một cơ sở trực chuẩn của $V$ thì
>
> $$u=\overline{\varphi(e_1)}\,e_1+\dots+\overline{\varphi(e_n)}\,e_n.$$
>
> Số $\lVert u\rVert$ là giá trị lớn nhất của $|\varphi(z)|$ khi $z$ có độ dài $1$.
>
> Nếu không gian không hữu hạn chiều thì có thể không có vector $u$ nào như thế.

Chữ $\varphi$ là một chiếc đồng hồ đo: nhận một vector, cho ra một số, và tuyến tính. Các vạch ngang là phép soi gương những số chỉ ứng với các thanh đo. Vector $u$ phụ thuộc vào tích vô hướng: với cây thước khác, cùng chiếc đồng hồ ấy giấu một mũi tên khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phiếm hàm tuyến tính | Đồng hồ đo: vào một mũi tên, ra một con số | Mọi phép đo giữ nguyên phép cộng |
| Định lý biểu diễn Riesz | Mũi tên sau mặt kính | Biến đồng hồ đo thành vector |
| Cách tìm $u$ | Gõ bằng thanh đo, soi gương số chỉ | Mỗi lần gõ được một mặt số |
| $u$ là duy nhất | Hiệu của hai mũi tên lọt vào ngăn tủ độ dài $0$ | Mọi số chỉ bằng nhau thì hai vector bằng nhau |
| Hướng của $u$ | Vuông góc với các đường cùng số chỉ | Phía số chỉ tăng nhanh nhất |
| Hữu hạn chiều | $(1-x)^n$ ngắn dần mà vẫn giữ giá trị $1$ | Điều kiện định lý không thể thiếu |

## Thử nghĩ xem

1. Đồng hồ $\varphi(z)=2z_1-iz_3$ dùng cho các hộp ba mặt số. Sau mặt kính là mũi tên nào?
2. Có người nhân mọi số chỉ của đồng hồ $z_1+iz_2$ với $i$. Sau mặt kính mới phải là mũi tên nào?
3. Đồng hồ "diện tích từ $0$ đến $1$" cho các đa thức $a+bx$ dùng cùng cây thước ấy. Nó giấu gì? Bạn không cần giải phương trình.

::: {.answers}
**Lời giải.** 1. Gõ bằng ba thanh $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ thì đồng hồ chỉ $2$, $0$ và $-i$. Soi gương lại, ta được $u=(2,0,i)$. 2. Đồng hồ mới là $iz_1-z_2$. Các số chỉ là $i$ và $-1$, vậy $u=(-i,-1)$. Đó là $-i$ lần mũi tên cũ $(1,-i)$: hệ số nhân vào đồng hồ thì được soi gương khi sang mũi tên. 3. Đa thức hằng $1$, vì diện tích ứng với $1\cdot p$ chính là diện tích ứng với $p$.
:::

## Ghi chú lịch sử

**Hai thầy giáo, một định lý.** Năm 1907, Maurice Fréchet tìm ra cách viết một loại phiếm hàm trên một không gian các hàm số bằng tích phân. Frigyes Riesz tìm ra một kết quả tương tự một cách độc lập. Cả hai khi ấy đều sống bằng nghề dạy học. Fréchet dạy ở trường Lycée tại Besançon trong năm học 1907-1908, còn Riesz là thầy giáo ở Levoča từ năm 1904. Các hàm số trong định lý của họ cần tới vô hạn mặt số, nên họ phải cẩn thận với đúng điều kiện mà chiếc đồng hồ cuối cùng của ta vi phạm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Maurice René Fréchet" và "Frigyes Riesz", MacTutor History of Mathematics Archive.*

**Giải thưởng văn chương.** Thời đi học ở Győr, Riesz đoạt giải trong các cuộc thi toán, và trong hai năm học cuối cậu học trò ấy còn đoạt cả giải văn. Về sau, một người điểm sách khen lối viết của ông, dù bằng tiếng Hungary, tiếng Pháp hay tiếng Đức. Theo người này, Riesz không bao giờ trừu tượng hóa cho có, và luôn quay về với một tình huống cụ thể.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Frigyes Riesz", MacTutor History of Mathematics Archive.*
