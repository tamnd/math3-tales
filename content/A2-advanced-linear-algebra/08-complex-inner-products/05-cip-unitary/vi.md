---
title: Cho cây thước chui qua máy
form: 2
quote: "Lúc vào tôi dài một, lúc ra tôi vẫn dài một. Còn ở trong đó xảy ra chuyện gì thì đấy là việc riêng của tôi."
by: "Một mũi tên, vừa tới Gian Số Ba"
---

*Kính gửi bác thợ làm thước, mũi tên bác gửi có độ dài 1 trên hóa đơn và độ dài $\sqrt2$ trên bàn chúng tôi. Chúng tôi không trả tiền cho phần gỗ không đặt mua. Gian Số Ba.*

Bác thợ đọc lá thư hai lần, lần thứ hai đọc thành tiếng. Chính tay bác đã đo mũi tên ấy vào một buổi tối, dưới cả hai ngọn đèn. Nhưng từ bàn đo đến Gian Số Ba, mũi tên nào cũng phải chui qua một cỗ máy vận chuyển, và chưa ai từng nhìn tấm biển của nó. Alice đi chép lại. Bên cạnh có một cỗ máy mới còn bọc rơm, cô chép luôn cả tấm biển ấy:

$$L=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad U=\frac15\begin{pmatrix}3&4i\\4i&3\end{pmatrix}.$$

Cỗ máy cũ $L$ trông rất hiền lành. Còn cỗ máy mới, nào là phần năm, nào là $4i$, trông như thể chẳng thứ gì đi vào mà trở ra còn nguyên vẹn.

## Bốn mũi tên đi đường

Alice cho bốn mũi tên chui qua cả hai cỗ máy. Với mũi tên $(2,i)$, máy mới cho ra

$$U\begin{pmatrix}2\\i\end{pmatrix}=\frac15\begin{pmatrix}6-4\\8i+3i\end{pmatrix}=\frac15\begin{pmatrix}2\\11i\end{pmatrix},$$

và bình phương độ dài của nó là $\frac{4+121}{25}=5$. Trước khi lên đường, số ấy cũng là $4+1=5$.

| Mũi tên | Bình phương độ dài lúc đi | sau máy $L$ | sau máy $U$ |
|---|---|---|---|
| $(1,0)$ | $1$ | $1$ | $1$ |
| $(0,1)$ | $1$ | $2$ | $1$ |
| $(1,1)$ | $2$ | $5$ | $2$ |
| $(2,i)$ | $5$ | $6$ | $5$ |

Vậy thủ phạm kéo dài gỗ là cỗ máy cũ. Ai chỉ thử nó với $(1,0)$ thì chẳng thấy gì. Thế còn cỗ máy mới? Chiếc bảng chẳng nói gì về mũi tên thứ năm.

![Hình 1. Bình phương độ dài của bốn mũi tên. Trong mỗi thanh có phần của mặt số thứ nhất và phần của mặt số thứ hai.](figs/01-vi.svg)

## Chỉ cần nhìn tấm biển

Mũi tên $(a,b)$ là $a$ lần thanh đo thứ nhất cộng $b$ lần thanh đo thứ hai. Máy đưa hai thanh đo thành hai cột $c_1$ và $c_2$ của tấm biển, nên $(a,b)$ biến thành $ac_1+bc_2$. Alice đem thước ra đo tổng này. Bình phương độ dài của $ac_1+bc_2$ là

$$|a|^2\lVert c_1\rVert^2+2\operatorname{Re}\bigl(\bar a\,b\,\langle c_1,c_2\rangle\bigr)+|b|^2\lVert c_2\rVert^2,$$

trong đó $\operatorname{Re}$ là phần thực của một số phức. Nếu hai cột đều dài $1$ và thước chỉ $0$ giữa chúng, thì chỉ còn lại $|a|^2+|b|^2$, đúng bằng bình phương độ dài lúc đi. Vậy với chiếc hộp có hai mặt số, ba phép đo trên tấm biển là đủ cho mọi mũi tên. Nhiều mặt số hơn thì tổng ấy có nhiều số hạng hơn. Khi đó phải đo độ dài của từng cột, rồi đặt thước vào giữa từng cặp cột.

Hai cột của $U$ là $\frac15(3,4i)$ và $\frac15(4i,3)$. Độ dài của chúng là $1$, vì $9+16=25$. Giữa hai cột, thước chỉ

$$\tfrac1{25}\bigl(3\cdot4i+\overline{4i}\cdot3\bigr)=\tfrac1{25}(12i-12i)=0.$$

Oliver từng gợi ý làm một bản sao rẻ tiền hơn, không có chữ $i$ nào:

$$\frac15\begin{pmatrix}3&4\\4&3\end{pmatrix}.$$

Hai cột của nó vẫn dài $1$, nhưng giữa chúng thước chỉ $\frac{24}{25}$, và $(1,1)$ đi ra thành $\frac15(7,7)$. Bình phương độ dài tăng từ $2$ lên $\frac{98}{25}$. Cả bốn số đều dương thì giữa hai cột chẳng có gì triệt tiêu được. Phải có thứ gì đó quay ngược lại. Ở $U$, tấm gương và chữ $i$ làm việc ấy. Một dấu trừ cũng làm được: tấm biển có hai hàng $\frac15(3,-4)$ và $\frac15(4,3)$ cũng qua được phép thử.

| Tấm biển | Độ dài của $c_1$ | Độ dài của $c_2$ | $\langle c_1,c_2\rangle$ | Giữ mọi độ dài? |
|---|---|---|---|---|
| máy cũ $L$ | $1$ | $\sqrt2$ | $1$ | không |
| bản sao rẻ tiền | $1$ | $1$ | $\frac{24}{25}$ | không |
| máy mới $U$ | $1$ | $1$ | $0$ | có |

![Hình 2. Hai cột của máy mới vuông góc với nhau. Hai cột của bản sao rẻ tiền thì không, dù mỗi cột vẫn dài 1.](figs/02-vi.svg)

Ba phép đo ấy cũng không bớt được phép nào. Nếu mọi độ dài đều giữ nguyên, thì $(1,0)$ và $(0,1)$ cho biết hai cột dài $1$. Mũi tên $(1,1)$ cho biết phần thực của $\langle c_1,c_2\rangle$ bằng $0$. Mũi tên $(1,i)$ cho biết phần thực của $i\langle c_1,c_2\rangle$ bằng $0$, nên phần ảo của $\langle c_1,c_2\rangle$ cũng bằng $0$.

::: {.verse}
**Trước khi gửi hàng**

| Thử từng chiếc, biết bao giờ
| Cho xong, khi chúng xếp chờ còn đông?
| Thôi thì bày cột ra trông:
| Hỏi xem dài một hay không, cột này.
|
| Cột kia cũng thế. Rồi đây
| Thước đo giữa chúng, chẳng lay là vuông.
| Ba lần đo đủ, tỏ tường:
| Mũi tên nào cũng đi đường vẹn nguyên.
:::

## Cả cây thước cùng chui qua

Một cỗ máy không làm đổi độ dài nào thì cũng không làm đổi bất cứ thứ gì khác mà cây thước chỉ. Với hai mũi tên $w$ và $v$, đẳng thức phân cực ở câu chuyện 8.2 tính $4\langle w,v\rangle$ từ bốn độ dài:

$$\lVert w+v\rVert^2+i\lVert iw+v\rVert^2-\lVert-w+v\rVert^2-i\lVert-iw+v\rVert^2.$$

Với $Uw$ và $Uv$ thì phải lấy độ dài của $Uw+Uv$, của $iUw+Uv$, và cứ thế. Nhưng đó chính là $U(w+v)$, $U(iw+v)$, và cứ thế, mà $U$ không làm đổi độ dài nào. Vậy bốn số vẫn như cũ, và số chỉ của cây thước cũng như cũ:

$$\langle Uw,Uv\rangle=\langle w,v\rangle\qquad\text{với mọi }w\text{ và }v.$$

Góc vuông vẫn là góc vuông, và thanh đo đi ra vẫn là thanh đo. Cỗ máy như thế được gọi là **toán tử unita**. Với hai mặt số và toàn số thực thì ta đã quen chúng từ tập A1: đó là các phép quay và các phép đối xứng. Nhiều mặt số hơn thì cùng một cỗ máy có thể vừa quay một cặp mặt số, vừa lấy đối xứng ở một mặt số khác.

![Hình 3. Hai cỗ máy thực và đường tròn gồm mọi mũi tên dài 1. Phép quay một phần tư vòng giữ nguyên đường tròn, còn máy cũ L biến nó thành một hình elip. Mũi tên đen cho thấy (1, 0) đi về đâu, mũi tên cam cho thấy (0, 1) đi về đâu.](figs/03-vi.svg)

Đến đây máy bạn trong câu chuyện 8.4 giúp được ta. Nó chuyển chữ $U$ bên trái sang bên phải, và đẳng thức trở thành $\langle w,U^*Uv\rangle=\langle w,v\rangle$ với mọi $w$. Hai mũi tên cho cùng một số với mọi $w$ thì là một. Vậy $U^*Uv=v$, viết gọn là

$$U^*U=I,$$

trong đó $I$ là cỗ máy không làm gì cả. Đọc ngược lại cũng được. Nếu $U^*U=I$ thì $\langle Uv,Uv\rangle=\langle v,U^*Uv\rangle=\langle v,v\rangle$, và không độ dài nào thay đổi. Câu hỏi hôm trước của Alice đã có lời đáp: máy bạn gỡ được hết những gì cỗ máy làm khi và chỉ khi cỗ máy giữ nguyên mọi độ dài. Muốn đi ngược trở lại, ta không phải giải phương trình nào. Chỉ cần lật tấm biển, soi gương, và máy bạn

$$U^*=\frac15\begin{pmatrix}3&-4i\\-4i&3\end{pmatrix}$$

đưa $\frac15(2,11i)$ về lại $(2,i)$.

## Những con số của cỗ máy nằm ở đâu

Có những mũi tên chui qua máy chỉ được nhân thêm một hệ số. Chúng là các vector riêng, và hệ số ấy là trị riêng. Với cỗ máy $U$ thì tìm ra chúng rất nhanh:

$$U\begin{pmatrix}1\\1\end{pmatrix}=\frac{3+4i}5\begin{pmatrix}1\\1\end{pmatrix},\qquad U\begin{pmatrix}1\\-1\end{pmatrix}=\frac{3-4i}5\begin{pmatrix}1\\-1\end{pmatrix}.$$

Nếu $Uv=\lambda v$ thì $v$ đi ra dài gấp $|\lambda|$ lần. Cỗ máy unita không làm đổi độ dài, nên $|\lambda|=1$: mọi trị riêng đều nằm trên đường tròn gồm các số có độ lớn $1$. Hệ số ấy chỉ có thể quay các kim, và quay tất cả cùng một góc. Phép quay mặt phẳng một phần tư vòng không có vector riêng nào với số thực. Trên những chiếc hộp của ta thì nó có hai: $(1,-i)$ được nhân với $i$, còn $(1,i)$ được nhân với $-i$.

![Hình 4. Các trị riêng của U và của phép quay một phần tư vòng. Tất cả đều nằm trên đường tròn gồm các số có độ lớn 1.](figs/04-vi.svg)

Hãy nhìn hai vector riêng: $(1,1)$ và $(1,-1)$ vuông góc với nhau. Không thể khác được. Nếu $Uw=\lambda w$ và $Uv=\mu v$ với hai số khác nhau (hai chữ cái Hy Lạp này đọc là lam-đa và muy), thì cây thước chỉ

$$\langle w,v\rangle=\langle Uw,Uv\rangle=\bar\lambda\mu\,\langle w,v\rangle.$$

Vì $|\lambda|=1$ nên $\bar\lambda=\frac1\lambda$. Vậy $\bar\lambda\mu=\frac\mu\lambda$ khác $1$, và chỉ còn một khả năng là $\langle w,v\rangle=0$.

Cắt cho dài đúng $1$ thì hai mũi tên ấy thành hai thanh đo mới. Lấy chúng làm hai cột của một tấm biển $P$. Khi đó $P$ đổi tọa độ theo các thanh đo mới thành các số trên mặt số. Các cột của nó là thanh đo nên $P$ là unita, và $P^*$ đi ngược trở lại. Với một người tính theo các thanh đo mới thì tấm biển của $U$ trông ra sao? Người ấy đổi tọa độ của mình ra mặt số, cho máy chạy, rồi đổi trở về:

$$P^*UP=\frac15\begin{pmatrix}3+4i&0\\0&3-4i\end{pmatrix},\qquad P=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$

Theo các thanh đo này, cỗ máy chỉ nhân mỗi tọa độ với một số, không trộn lẫn gì cả.

## Hai mặt số biết quay về

Cỗ máy mới đã qua kỳ kiểm tra và được bóc hết rơm. Oliver nghĩ ra một phép thử không cần đến thước: cứ cho máy chạy đến khi mọi thứ trở về chỗ cũ. Cậu thử với các mặt từ 5 đến 8 của Số Tám, cỗ máy có tám mặt số ở câu chuyện 8.4. Ở mỗi nhịp, mặt 5 và mặt 6 quay một phần tư vòng, $(a,b)$ thành $(-b,a)$. Ở mặt 7 và mặt 8, $(a,b)$ thành $(-b,\ a-b)$. Cặp đầu trở về chỗ cũ sau bốn nhịp, cặp sau chỉ cần ba nhịp.

"Cái gì đi rồi lại về thì hẳn là tốt," Oliver nói. Alice bảo cậu thử đo dọc đường xem.

![Hình 5. Bình phương độ dài, bắt đầu từ (1, 1). Dưới mỗi cột là mũi tên sau nhịp ấy. Mặt 5 và 6 trở về sau bốn nhịp, mặt 7 và 8 sau ba nhịp.](figs/05-vi.svg)

Cặp thứ hai đúng là trở về sau ba nhịp, nhưng dọc đường thì mũi tên bị ngắn đi. Tấm biển có cột $(-1,-1)$, mà cột này dài $\sqrt2$. Ngay cả các trị riêng của nó cũng nằm trên đường tròn. Sau ba nhịp, vector riêng nào cũng trở về, nên hệ số của nó lũy thừa ba thì bằng $1$, và một số như thế phải có độ lớn $1$. Vậy một cỗ máy có mọi trị riêng nằm trên đường tròn vẫn có thể làm đổi độ dài.

## Con đường đã đi

![Hình 6. Từ một lá thư phàn nàn đến những mặt số biết quay về.](figs/06-vi.svg)

Bác thợ làm thước viết thư trả lời Gian Số Ba. Bác bảo phần gỗ thừa là quà tặng, và từ nay mọi thứ sẽ đi qua cỗ máy có số $4i$.

::: {.verse}
**Cỗ máy vận chuyển**

| Kim quay, số trộn cùng nhau,
| Chẳng ai nhận nổi lúc đầu là chi.
| Vậy mà lúc đến, lúc đi,
| Độ dài chẳng khác chút gì, lạ thay!
|
| Muốn về, máy bạn ra tay,
| Kim nào cũng trở về ngay chỗ mình.
| Số nào số nấy nguyên hình,
| Như chưa từng có hành trình vừa qua.
:::

Trong đống rơm còn sót lại một tấm biển, trên đó có chữ $i$. Alice lật nó, soi gương, và nó vẫn là tấm biển lúc đầu. Một cỗ máy là máy bạn của chính mình thì làm được những gì?

## Bí mật toán học

> **Toán tử unita.** Cho $U$ là một toán tử trên không gian vector phức $V$ hữu hạn chiều có tích vô hướng Hermite. Các khẳng định sau tương đương, và khi chúng đúng thì $U$ được gọi là toán tử unita:
>
> 1. $\langle Uw,Uv\rangle=\langle w,v\rangle$ với mọi $v,w$ thuộc $V$;
> 2. $\lVert Uv\rVert=\lVert v\rVert$ với mọi $v$ thuộc $V$;
> 3. $U^*U=I$, tức là $U^{-1}=U^*$;
> 4. $U$ đưa mọi cơ sở trực chuẩn thành cơ sở trực chuẩn;
> 5. trong một cơ sở trực chuẩn, các cột của ma trận của $U$ là một hệ trực chuẩn.
>
> **Trị riêng.** Mọi trị riêng của toán tử unita thỏa mãn $|\lambda|=1$, và các vector riêng ứng với hai trị riêng khác nhau thì trực giao.
>
> **Đổi trục.** Khi chuyển từ một cơ sở trực chuẩn sang một cơ sở trực chuẩn khác, ma trận $A$ của một toán tử trở thành $P^*AP$, với $P$ là một ma trận unita.

Toán tử là ánh xạ tuyến tính từ một không gian vào chính nó. $I$ là ánh xạ đồng nhất, $U^{-1}$ là ánh xạ ngược. Ở mục 3, chỉ cần $U^*U=I$ là đủ, vì trong số chiều hữu hạn, một ánh xạ không làm mất vector nào thì đảo ngược được. Ở khẳng định cuối, các cột của $P$ là các vector của cơ sở mới, viết theo các trục cũ. Cho hai cỗ máy unita chạy nối nhau thì kết quả vẫn unita, vì ở cả hai chặng đường không độ dài nào thay đổi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Toán tử unita | Trước và sau chuyến đi, cây thước chỉ như nhau | Những cỗ máy giữ nguyên độ dài và góc vuông |
| Đo các cột | Với hai mặt số, ba phép đo trên tấm biển | Biết ngay cho mọi mũi tên |
| $U^*U=I$ | Máy bạn đi lại đúng đường về | Có ánh xạ ngược mà không cần giải phương trình |
| $\lvert\lambda\rvert=1$ | Hệ số chỉ quay các kim | Trị riêng có thể nằm ở đâu |
| Đổi trục $P^*AP$ | Ra mặt số, qua máy, rồi trở về | Tấm biển theo các thanh đo khác |
| Mặt 7 và mặt 8 | Có trở về, nhưng dọc đường ngắn đi | Trở về được thì chưa đủ |

## Thử nghĩ xem

1. Một tấm biển có hai hàng $(1,i)$ và $(i,1)$. Phải chia nó cho số dương nào để được một ma trận unita?
2. Với những số $c$ nào thì máy "nhân với $c$" là máy unita?
3. Một cỗ máy nhân mặt số thứ nhất với $i$ và mặt số thứ hai với $-1$. Nó có phải là máy unita không? Các trị riêng của nó là gì, và sau bao nhiêu nhịp thì mọi mũi tên đều trở về?

::: {.answers}
**Lời giải.** 1. Chia cho $\sqrt2$. Hai cột đều dài $\sqrt2$, và giữa chúng thước chỉ $1\cdot i+(-i)\cdot1=0$. 2. Với các số có $|c|=1$, vì độ dài của $cv$ bằng $|c|$ lần độ dài của $v$. 3. Có: hai cột là $(i,0)$ và $(0,-1)$, đều dài $1$ và trực giao với nhau. Các trị riêng là $i$ và $-1$. Sau bốn nhịp thì mọi mũi tên đều trở về, vì $i^4=1$ và $(-1)^4=1$, còn trước đó thì lũy thừa của $i$ chưa bằng $1$.
:::

## Ghi chú lịch sử

**Tên gọi từ đâu ra.** Theo cuốn sách về ma trận của C. C. MacDuffee in năm 1933, người đưa ra thuật ngữ *unitary matrix* (ma trận unita) là Alfred Loewy. Ông dùng nó trong một bài báo năm 1900 về các họ dạng toàn phương thực và dạng Hermite. Tấm biển của các dạng Hermite là đề tài của câu chuyện tiếp theo.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (U)", MacTutor History of Mathematics Archive.*

**Alfred Loewy (1873 đến 1935).** Ông dạy ở Đại học Freiburg từ năm 1897. Đến năm 1916 ông đã mất thị lực một mắt, và sau một ca mổ thất bại năm 1928 thì ông mù hẳn. Ông vẫn tiếp tục giảng dạy. Năm 1933 ông bị buộc nghỉ hưu, vì đạo luật công chức mới ở Đức loại các giảng viên người Do Thái khỏi trường đại học. Hai năm sau ông mất tại Freiburg.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Alfred Loewy", MacTutor History of Mathematics Archive.*
