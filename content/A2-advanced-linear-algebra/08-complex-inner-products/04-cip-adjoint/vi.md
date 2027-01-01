---
title: Khiêng máy sang bên kia
form: 2
quote: "Người ta bảo tôi đưa nó sang phía bên kia. Tôi đi vòng quanh nó ba lượt rồi đấy."
by: "Một anh khuân vác, lưng cõng cỗ máy"
---

Trưa nào bác thợ làm thước cũng ăn súp ở đầu bên phải của bàn đo, và mấy anh khuân vác đã đặt cỗ máy đúng vào chỗ ấy. Nó to bằng cái bếp lò, kêu ù ù, và bác chưa kịp nói câu nào thì họ đã đi mất. Từ nay mũi tên nào muốn đến bên phải cây thước cũng phải chui qua nó trước. Trên tấm biển của máy có ghi

$$T=\begin{pmatrix}1&i\\0&2\end{pmatrix}.$$

Bác muốn đòi lại chỗ ngồi. Đầu bên trái của bàn còn trống. Nhưng có một người khách đang dùng những con số đo được ở đây, và không số nào được phép thay đổi. Vậy bác cần một thứ đặt ở đầu bên trái mà vẫn cho ra đúng những số ấy, với mọi mũi tên ở cả hai bên. "Thế thì khiêng cái bếp lò sang bên kia thôi," Oliver nói rồi xắn tay áo lên.

## Ba cách thử, hai cách sai

Hai bạn lấy hai mũi tên để thử: $w=(i,1)$ cho bên trái và $v=(1,1)$ cho bên phải. Khi bếp lò đứng bên phải, $v$ biến thành $Tv=(1+i,\ 2)$, và cây thước chỉ

$$\langle w,Tv\rangle=-i\,(1+i)+1\cdot2=3-i.$$

Số này phải giữ nguyên. Rồi hai bạn khiêng bếp lò sang trái. Ở đó nó biến $w$ thành $(2i,2)$, và cây thước chỉ $2-2i$. Oliver lại thả tay áo xuống. Alice nhớ rằng ở đâu đó hàng và cột phải đổi chỗ cho nhau, nên cô lật tấm biển qua đường chéo chính. Lần này ra $1-i$. Sau đó cô soi gương luôn cả các số trên tấm biển.

| Đứng bên trái là | $w=(i,1)$ biến thành | Cây thước đo với $v=(1,1)$ | Có đúng $3-i$ không? |
|---|---|---|---|
| chính $T$ | $(2i,\ 2)$ | $-2i+2=2-2i$ | không |
| $T$ đã lật | $(i,\ 1)$ | $-i+1=1-i$ | không |
| $T$ đã lật và soi gương | $(i,\ 3)$ | $-i+3=3-i$ | có |

Cỗ máy thứ ba có tấm biển mà ta đã gặp ở câu chuyện 8.1 với tên gọi ma trận chuyển vị liên hợp:

$$T^*=\begin{pmatrix}1&0\\-i&2\end{pmatrix}.$$

Đúng một lần thì có thể chỉ là may. "Bác bán hàng, chứ có bán vận may đâu," bác thợ làm thước bảo.

![Hình 1. Phía trên, máy T làm việc với mũi tên bên phải. Phía dưới, máy bạn của nó làm việc với mũi tên bên trái. Cây thước chỉ cùng một số.](figs/01-vi.svg)

## Bốn cú gõ

Các thanh đo sẽ phân xử. Đặt $e_1=(1,0)$ và $e_2=(0,1)$. Để thanh $e_j$ nằm bên trái và cho $e_k$ chui qua $T$ ở bên phải. Khi đó $Te_k$ là cột $k$ của tấm biển, và cây thước nhặt ra số ở hàng $j$ của cột ấy. Bốn cú gõ như vậy là đọc được cả bốn số trên tấm biển của $T$.

Bây giờ đặt một cỗ máy $S$ chưa biết vào bên trái. Thanh $e_j$ biến thành cột $j$ trên tấm biển của $S$. Cây thước soi gương cột ấy rồi nhặt ra số ở hàng $k$. Vậy hai bên cho cùng số khi và chỉ khi

$$\overline{\text{hàng }k,\text{ cột }j\text{ của }S}\;=\;\text{hàng }j,\text{ cột }k\text{ của }T.$$

Đẳng thức này bảo ta: lật tấm biển rồi soi gương. Đã khớp với các thanh đo thì sẽ khớp với mọi mũi tên, vì mũi tên nào cũng là tổng các bội của các thanh đo, mà ở cả hai bên cây thước, đặt một tổng vào thì ra tổng các số. Vậy $T^*$ lần nào cũng cho số đúng, và không có cỗ máy nào khác làm được như thế.

::: {.verse}
**Lời dặn thợ khuân vác**

| Muốn khiêng máy nọ sang ngang,
| Trước tiên lật biển cho hàng dựng lên.
| Hàng đầu thành cột đầu tiên,
| Cứ theo thứ tự, đừng quên hàng nào.
|
| Soi gương từng số, chép vào,
| Máy sang bên ấy, thước nào có hay.
:::

## Máy bạn là gì

Còn một lý do nữa không cần đến tấm biển nào. Để $w$ nằm bên trái, còn máy $T$ đứng bên phải. Đưa một mũi tên $v$ đến thì một con số hiện ra. Đưa một tổng đến thì ra tổng các số, đưa một bội đến thì ra bội của số. Vậy $w$, cây thước và $T$ gộp lại là một chiếc đồng hồ đo! Từ câu chuyện 8.3 ta biết bên trong một chiếc đồng hồ đo có gì, nếu không gian có số chiều hữu hạn: đúng một mũi tên. Ta gọi mũi tên ấy là $T^*w$. Nó thỏa mãn

$$\langle T^*w,v\rangle=\langle w,Tv\rangle\qquad\text{với mọi }v\text{ và }w.$$

Thay $w$ thì được đồng hồ khác, bên trong là mũi tên khác. Vậy $T^*$ là một cỗ máy: đưa $w$ vào thì $T^*w$ đi ra. Máy này cũng tuyến tính. Đặt $cw$ vào bên trái. Hệ số $c$ ra khỏi bên trái cây thước thì bị soi gương, quay trở vào thì bị soi gương lần nữa:

$$\langle T^*(cw),v\rangle=\langle cw,Tv\rangle=\bar c\,\langle T^*w,v\rangle=\langle c\,T^*w,v\rangle.$$

Vậy $T^*(cw)=c\,T^*w$. Với tổng thì cũng làm như thế, mà không cần soi gương. Máy này được gọi là **toán tử liên hợp** của $T$. Dân trong Xưởng thì gọi là máy bạn. Ở Chương 3, ánh xạ đối ngẫu của $T$ nhận một chiếc đồng hồ đo và cho ra một chiếc mới: qua $T$ trước, rồi vào chiếc đồng hồ cũ. Máy bạn cũng làm đúng việc ấy. Nếu sau mặt kính của chiếc cũ là $w$, thì sau mặt kính của chiếc mới là $T^*w$.

![Hình 2. Mũi tên w, cây thước và máy T gộp lại thành một chiếc đồng hồ đo. Mũi tên nằm sau mặt kính là T*w.](figs/02-vi.svg)

Trong định nghĩa này không hề có chữ *lật*, và như thế là có lý do. Nếu cây thước nhân đôi phần của mặt số thứ hai thì quy tắc ngắn gọn về tấm biển bị sai. Hãy lấy cỗ máy đưa $(0,1)$ thành $(1,0)$ và đưa $(1,0)$ thành $0$. Đặt $(1,0)$ bên trái và $(0,1)$ bên phải thì thước chỉ $1$. Tấm biển đã lật đưa mũi tên bên trái thành $(0,1)$, và cây thước này chỉ $2\cdot1\cdot1=2$. Máy bạn thật sự đưa nó thành $(0,\frac12)$. Với cây thước này $(0,1)$ không phải là thanh đo, vì độ dài của nó là $\sqrt2$. Máy bạn phụ thuộc vào cả cỗ máy lẫn cây thước. Tấm biển của nó là ma trận chuyển vị liên hợp nếu các trục là thanh đo, còn nói chung thì phải tính.

## Hai cỗ máy nối nhau

Sau bếp lò $T$ còn một cỗ máy thứ hai, tên là $S$. Mũi tên $v$ chui qua $T$ trước, qua $S$ sau, rồi mới đến cây thước: $\langle w,S\,T\,v\rangle$. Phải chuyển từng máy một, và máy đứng sát cây thước đi trước. Khi $S$ đã đổi bên, cây thước đo $\langle S^*w,Tv\rangle$. Bây giờ đến lượt $T$ đứng sát cây thước, nên nó cũng đi được: $\langle T^*S^*w,v\rangle$. Vậy thứ tự bị đảo ngược,

$$(ST)^*=T^*S^*.$$

![Hình 3. Hai cỗ máy đổi bên. Máy đứng sát cây thước đi trước, nên hai máy bạn đứng theo thứ tự ngược lại.](figs/03-vi.svg)

Còn hai quy tắc nhỏ nữa. Hệ số $c$ của cỗ máy cũng đổi bên, và sang đó thì nó bị soi gương: $(cT)^*=\bar c\,T^*$. Còn nếu lật và soi gương hai lần thì mọi thứ trở lại như cũ: $T^{**}=T$.

## Những gì không bao giờ đi ra

Bác thợ làm thước đã có lại chỗ ăn súp. Thế còn ai khác cần đến máy bạn, và để làm gì? Để trả lời một câu hỏi mà cứ thử mãi cũng không trả lời được. Hãy lấy cỗ máy

$$T=\begin{pmatrix}1&i\\i&-1\end{pmatrix}.$$

Nó biến $v$ thành $(v_1+iv_2,\ iv_1-v_2)$, tức là $(v_1+iv_2)$ lần $(1,i)$. Vậy thứ gì đi ra cũng là bội của $(1,i)$. Những mũi tên nào vuông góc với tất cả những gì từng đi ra? Một mũi tên $w$ như thế thỏa mãn $\langle w,Tv\rangle=0$ với mọi $v$. Nhìn từ phía bên kia thì $\langle T^*w,v\rangle=0$ với mọi $v$. Khi ấy $T^*w$ vuông góc với cả chính nó, nên nó bằng $0$. Tóm lại: các mũi tên vuông góc với ảnh của $T$ chính là các mũi tên bị $T^*$ đưa về $0$, tức là **hạt nhân** của $T^*$. (Ảnh của $T$ là tập hợp mọi mũi tên mà $T$ cho ra. Chữ "ảnh" này không liên quan gì đến ảnh trong gương.)

Ở đây $T^*w=0$ có nghĩa là $w_1-iw_2=0$, và nghiệm là các bội của $(1,-i)$. Từ nay chỉ cần một mũi tên ấy để biết máy có làm ra được $b$ hay không. Nếu giữa $(1,-i)$ và $b$ cây thước chỉ một số khác $0$ thì máy chịu thua. Còn nếu thước chỉ $0$? Khi ấy $b_1+ib_2=0$, nên $b_2=ib_1$ và $b=b_1(1,i)$. Mũi tên này thì máy làm ra được từ $(b_1,0)$. Vậy phép thử không bao giờ sai:

| Muốn làm ra $b$ | $\langle(1,-i),b\rangle$ | Máy có làm ra được không? |
|---|---|---|
| $(2,2i)$ | $2+i\cdot2i=0$ | có, từ $(2,0)$ |
| $(1,0)$ | $1$ | không |
| $(1,1)$ | $1+i$ | không |
| $(i,-1)$ | $i-i=0$ | có, từ $(i,0)$ |

Gặp chữ "không" là ta khỏi phải thử nữa.

![Hình 4. Cùng chuyện ấy với số thực. Máy đưa (x, y) thành (2x + 4y, x + 2y), lúc nào cũng nằm trên đường thẳng màu xanh. Máy bạn đưa cả đường thẳng màu cam về 0.](figs/04-vi.svg)

Với cỗ máy bất kỳ thì ta đếm. Trong không gian $n$ chiều, gọi $r$ là hạng của $T$, tức là số chiều của ảnh. Khi đó các mũi tên vuông góc với ảnh làm thành một không gian $n-r$ chiều. Các mũi tên vuông góc với tất cả những mũi tên ấy lại làm thành một không gian $r$ chiều. Ảnh của $T$ nằm trong đó và cũng có $r$ chiều, nên hai thứ là một. Vì thế phép thử trên dùng được cho mọi cỗ máy. Máy bạn đưa $n-r$ hướng về $0$. Với cỗ máy nào cũng vậy, số chiều của phần bị đưa về $0$ cộng với số chiều của phần đi ra bằng $n$. Vậy từ máy bạn cũng có $r$ hướng đi ra: một cỗ máy và máy bạn của nó có cùng hạng.

Hãy thử cách đếm này với một cỗ máy lớn. Dưới đáy Xưởng Tối có Số Tám, cỗ máy ta đã gặp từ câu chuyện 1.2. Nó có tám mặt số, và cứ mỗi nhịp, một quy tắc tuyến tính cố định lại đổi cả tám con số. Mặt 1, 2 và 3 là một cầu thang: số ở mặt 3 sang mặt 2, số ở mặt 2 sang mặt 1, còn số ở mặt 1 thì mất. Số ở mặt 4 cũng mất. Từ mặt 5 đến mặt 8, các số trộn với nhau và không mất gì. Vậy mỗi nhịp đưa hai hướng về $0$, và hạng là $8-2=6$. Tấm biển của Số Tám chỉ có số thực nên muốn có máy bạn thì chỉ cần lật, và khi ấy cầu thang chạy theo chiều ngược lại.

![Hình 5. Bốn mặt số đầu của Số Tám và của máy bạn trong một nhịp. Bốn mặt số còn lại không vẽ ở đây.](figs/05-vi.svg)

Sau một nhịp, Số Tám luôn chỉ $0$ ở mặt 3 và mặt 4, vì không có số nào đi đến đó. Vậy máy bạn đưa về $0$ mọi mũi tên chỉ có số ở mặt 3 và mặt 4. Đó là hai hướng, và theo cách đếm ở trên thì không còn hướng nào khác.

## Con đường đã đi

![Hình 6. Từ chỗ ngồi ăn súp đến những mũi tên không bao giờ đi ra.](figs/06-vi.svg)

Đến tối, mấy anh khuân vác quay lại và khiêng cái bếp lò đi. Họ không để ý rằng cỗ máy ở đầu bên kia là một cỗ máy khác.

::: {.verse}
**Điều không bao giờ đi ra**

| Muốn hay thứ chẳng ra ngoài,
| Đừng ngồi trước cửa trông hoài suốt ngày.
| Vòng sang máy bạn bên này,
| Đếm xem mấy thứ vào đây mất rồi.
|
| Mũi tên vừa mất tăm hơi
| Đứng vuông với mọi thứ rơi ra ngoài.
| Đã ra hay đợi đến mai,
| Thì vuông góc ấy chẳng sai chút nào.
:::

Alice cho mũi tên $(1,0)$ chui qua bếp lò rồi chui tiếp qua máy bạn, mong là nó sẽ trở lại như cũ. Nó trở lại thành $(1,-i)$. Có cỗ máy nào mà máy bạn gỡ được hết những gì nó làm không?

## Bí mật toán học

> **Ánh xạ liên hợp.** Cho $V$ và $W$ là hai không gian vector phức hữu hạn chiều có tích vô hướng Hermite, và $T:V\to W$ là ánh xạ tuyến tính. Có đúng một ánh xạ $T^*:W\to V$ sao cho
>
> $$\langle T^*w,v\rangle=\langle w,Tv\rangle\quad\text{với mọi }v\text{ thuộc }V,\ w\text{ thuộc }W.$$
>
> Ánh xạ này tuyến tính, và được gọi là ánh xạ liên hợp của $T$. Khi $V=W$, nó là toán tử liên hợp của $T$.
>
> **Ma trận.** Trong các cơ sở trực chuẩn, ma trận của $T^*$ là chuyển vị liên hợp của ma trận của $T$.
>
> **Các quy tắc.** $(S+T)^*=S^*+T^*$, $(cT)^*=\bar c\,T^*$, $(ST)^*=T^*S^*$, $T^{**}=T$.
>
> **Hạt nhân và ảnh.** Hạt nhân của $T^*$ gồm tất cả các vector trực giao với ảnh của $T$. $T$ và $T^*$ có cùng hạng.

Dấu sao biến một cỗ máy thành máy bạn của nó. Cách viết $T:V\to W$ nói rằng $T$ nhận vector của $V$ và cho ra vector của $W$, còn máy bạn thì đi ngược lại. Trong câu chuyện, $V$ và $W$ là cùng một không gian. Trong đẳng thức có hai cặp ngoặc nhọn, cặp bên trái là cây thước của $V$, cặp bên phải là cây thước của $W$. Đừng lẫn ánh xạ liên hợp với số phức liên hợp: cái trước là một cỗ máy, cái sau là một con số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Toán tử liên hợp $T^*$ | Bếp lò sang đầu bên kia của bàn đo | Chuyển một cỗ máy từ bên này sang bên kia cây thước |
| Vì sao nó tồn tại | $w$, cây thước và $T$ là một chiếc đồng hồ đo | Không cần đến ma trận |
| Chuyển vị liên hợp | Lật tấm biển rồi soi gương | Ma trận của $T^*$, nếu các trục là thanh đo |
| $(ST)^*=T^*S^*$ | Máy sát cây thước đi trước | Máy bạn của một tích dài |
| Hạt nhân của $T^*$ | Những gì vuông góc với mọi thứ đi ra | Biết mũi tên nào không làm ra được |

## Thử nghĩ xem

1. Một cỗ máy có tấm biển với hai hàng $(2,\ i)$ và $(1,\ 1-i)$. Hãy viết tấm biển của máy bạn.
2. Máy bạn của cỗ máy nhân mọi mũi tên với $3i$ là máy nào? Với những số $c$ nào thì máy "nhân với $c$" là máy bạn của chính nó?
3. Một cỗ máy làm việc với các mũi tên có năm mặt số. Máy bạn của nó chỉ đưa về $0$ các bội của một mũi tên $w\ne0$. Hạng của cỗ máy là bao nhiêu, và làm sao kiểm tra xem nó có làm ra được một mũi tên $b$ cho trước không?

::: {.answers}
**Lời giải.** 1. Hai hàng là $(2,\ 1)$ và $(-i,\ 1+i)$. 2. Máy nhân với $-3i$, vì $\langle w,3iv\rangle=3i\langle w,v\rangle=\langle-3iw,v\rangle$. Máy là bạn của chính nó nếu $\bar c=c$, tức là khi $c$ là số thực. 3. Hạt nhân của máy bạn có số chiều $1$, nên hạng là $5-1=4$. Máy làm ra được $b$ khi và chỉ khi $\langle w,b\rangle=0$, vì ảnh của nó có số chiều $4$ và đúng bằng tập hợp các mũi tên vuông góc với $w$.
:::

## Ghi chú lịch sử

**Một từ, nhiều nghĩa.** Lagrange viết *équation adjointe* (phương trình liên hợp) trong các công trình về phương trình vi phân. Tiếng Anh thì mãi mới chọn được từ. Năm 1889, T. Craig kể với độc giả cuốn sách của mình rằng ông không tìm thấy thuật ngữ tiếng Anh nào nên đã dùng tạm *adjunct*, theo tiếng Đức *adjungirte*. Đến lúc ấy ông lại thích từ *associate* hơn, và chỉ dùng *adjoint* khi nói riêng về phương trình của Lagrange.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor History of Mathematics Archive.*

**Cái bẫy trong sách cũ.** Cuốn sách đại số năm 1907 của Maxime Bôcher dùng từ *adjoint* của một ma trận cho một thứ khác: ma trận gồm các phần phụ đại số, đã lật qua đường chéo chính, thứ ta cần khi tính ma trận nghịch đảo. Một số sách ngày nay vẫn dùng từ này theo nghĩa ấy. Gặp chữ *adjoint*, hãy xem sách đang nói về cây thước hay về định thức.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor History of Mathematics Archive.*
