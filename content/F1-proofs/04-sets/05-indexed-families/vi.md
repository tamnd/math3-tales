---
title: Cái kệ không có điểm cuối
form: 2
quote: "Quý khách thân mến, đồ của quý khách nằm ở hộp kế tiếp."
by: "Thông báo dán trên mọi chiếc hộp của cái kệ"
---

Sáng thứ Tư, mọi người tìm thấy cô bé Alice trên cái kệ dài ngoài hành lang. Cô nằm sấp, tay cầm kính lúp, và đã bò đến hộp số $1000$. "Hộp này chưa phải hộp cuối," cô nói mà không ngẩng lên.

Cái kệ dài một mét, bắt đầu từ bức tường. Trên kệ có những chiếc hộp không đáy, chiếc nọ lồng trong chiếc kia, và chiếc nào cũng bắt đầu từ bức tường. Hộp $1$ dài một mét, hộp $2$ dài nửa mét, hộp $3$ dài một phần ba mét, còn hộp $n$ dài $\frac1n$ mét. Hộp $40$ dài $2{,}5$ xăng-ti-mét. Hộp $1000$ chỉ dài một mi-li-mét, bằng bề ngang một hạt cát to. Sau nó là hộp $1001$.

Trên tường có tờ giấy của bà Quonna: "Thứ gì nằm trong *tất cả* các hộp thì gói trước." Oliver đã viết sẵn một chiếc nhãn đỏ cho thứ ấy. Phải dán nhãn vào cái gì đây?

![Hình 1. Những chiếc hộp đầu tiên trên kệ. Chiếc nào cũng bắt đầu từ bức tường, chiếc sau ngắn hơn chiếc trước.](figs/01-vi.svg)

## Ba buổi tối

Bà Quonna không ưa chuyện leo trèo trên kệ trước bữa sáng. Bà lấy cuốn sổ ghi tên khách của ngôi nhà xuống. Trong đó có tên những người khách của ba buổi tối vừa qua.

| Buổi tối | Khách |
|---|---|
| Chủ nhật | ông thợ bánh, bác đưa thư |
| Thứ Hai | bác đưa thư, ông chỉnh đàn, bà cô |
| Thứ Ba | ông chỉnh đàn, bà cô, bác làm vườn, anh quét ống khói |

Ai đã đến *ít nhất một* buổi thì được một tấm thiệp chào tạm biệt. Đó là hợp của ba tập hợp, cần sáu tấm thiệp. Ai đã đến *mọi* buổi thì được một chiếc bánh ngọt. Đó là giao.

Oliver xem sổ rồi đặt một chiếc bánh. Chủ nhật và thứ Hai có một người khách chung, cậu nói, thứ Hai và thứ Ba còn có tận hai người. Ba buổi tối móc vào nhau như những mắt xích, nên thế nào cũng có người đến cả ba buổi.

Ai vậy? Thứ Ba không có bác đưa thư. Chủ nhật không có ông chỉnh đàn, cũng không có bà cô. Chẳng ai đến đủ ba lần. Bánh thì vẫn được mang tới, và nó bị ăn hết trước khi có ai kịp hỏi thêm câu nào.

![Hình 2. Ba buổi tối và sáu người khách. Hai buổi liền nhau có khách chung, nhưng không cột nào đầy.](figs/02-vi.svg)

Ai từng tìm một buổi tối cho ba người bạn thì biết chuyện này. Người thứ nhất rảnh thứ Hai hoặc thứ Ba, người thứ hai rảnh thứ Ba hoặc thứ Tư, người thứ ba rảnh thứ Hai hoặc thứ Tư. Hai người bất kì thì gặp nhau được. Cả ba cùng gặp thì không.

## Mỗi số một chiếc hộp

Khi mỗi chỉ số có một tập hợp riêng, ta có một **họ tập hợp**. Trong cuốn sổ, chỉ số là một ngày. Trên kệ, chỉ số là một số: họ này gồm $A_1,A_2,A_3,\ldots$, và $A_n$ chứa mọi chỗ cách bức tường chưa đến $\frac1n$ mét. Bản thân bức tường không tính, vì không ai cất được thứ gì vào trong tường. Thế nên $A_n=(0;\frac1n)$.

Bây giờ hai chữ quen thuộc có thể làm việc với vô hạn chiếc hộp cùng một lúc:

$$
\begin{aligned}
x\in\bigcup_{n}A_n&\iff x\text{ thuộc ít nhất một }A_n\\
x\in\bigcap_{n}A_n&\iff x\text{ thuộc mọi }A_n
\end{aligned}
$$

Tìm hợp thì nhanh thôi. Mọi hộp đều nằm trong hộp $1$, nên gộp cả lại cũng chỉ được những gì hộp $1$ chứa. Chiếc nhãn đỏ thì hỏi về giao.

Oliver có lí do để hi vọng. Chẳng có hộp nào rỗng. Mười hộp đầu có phần chung, đó là tất cả những gì nằm trong hộp $10$. Một nghìn hộp đầu cũng có phần chung, đó là tất cả những gì nằm trong hộp $1000$. Đi xa đến đâu cũng vẫn còn lại chút gì đó. "Thế thì cũng có thứ nằm trong tất cả các hộp," cậu nói.

![Hình 3. Các hộp xếp cái nọ dưới cái kia. Đường nét đứt chỉ hạt cườm ở 0,3 mét: nó nằm trong ba hộp, còn hộp 4 thì quá ngắn.](figs/03-vi.svg)

## Hạt cườm phải dời chỗ

Giáo sư Abel đưa cho cậu một hạt cườm thủy tinh và bảo cậu đặt nó vào chỗ ấy.

Oliver đặt hạt cườm ở $0{,}3$ mét. Hộp $1$ chứa nó, hộp $2$ chứa nó, hộp $3$ dài $0{,}333$ mét cũng vậy. Hộp $4$ chỉ dài $0{,}25$ mét, và hạt cườm nằm ngoài. Cậu đẩy nó vào gần hơn, cách tường một xăng-ti-mét, bằng bề ngang ngón tay. Bây giờ nó nằm trong chín mươi chín hộp. Hộp $100$ dài đúng một xăng-ti-mét, mà đầu cuối của hộp thì không thuộc hộp. Lại nằm ngoài.

| Hạt cườm nằm ở | Trong các hộp | Hộp đầu tiên không chứa nó |
|---|---|---|
| $0{,}3$ m | $1$ đến $3$ | $4$ |
| $0{,}01$ m | $1$ đến $99$ | $100$ |
| $0{,}000\,001$ m | $1$ đến $999\,999$ | $1\,000\,000$ |

![Hình 4. Nhìn thật gần hạt cườm ở chỗ một xăng-ti-mét. Hộp 99 còn đi quá nó, hộp 100 thì dừng đúng ở đó.](figs/04-vi.svg)

::: {.verse}
**Hạt cườm trên kệ**

| Hạt cườm nằm đó, thở than:
|     "Trong ba chiếc hộp đầu hàng có tôi.
| Hộp tư nhỏ quá đi thôi,
|     Tôi nằm ngoài cửa, mồ côi bất ngờ."
| Đẩy vào sát vách, đứng chờ:
|     "Chín mươi chín hộp bây giờ có tôi."
| Hộp trăm lại bảo: "Chật rồi!"
|     Cứ đi, cứ nhỏ, một đời chẳng xong.
:::

Ba hạt cườm không được thì mới chỉ là ba ví dụ. Nhưng ta nhìn ra được lần nào cũng xảy ra chuyện gì. Nếu hạt cườm nằm ở phân số $\frac pq$ của mét thì hộp $q$ sẽ loại nó: hộp này chỉ dài đến $\frac1q$, mà $\frac1q\le\frac pq$. Và với *mỗi* chỗ $x>0$, dù là phân số hay không, đều có một số nguyên $n$ sao cho $n>\frac1x$. Khi đó $\frac1n<x$, và hộp $n$ quá ngắn. Việc luôn có một số $n$ như thế, ở đây ta tạm tin. Nó được gọi là **tính chất Archimedes**, và tập sách về số thực sẽ chứng minh.

Như vậy chỗ nào cũng bị một hộp nào đó loại ra, và chẳng có gì nằm trong tất cả:

$$\bigcap_{n}\left(0;\tfrac1n\right)=\varnothing$$

Bà Quonna cầm chiếc nhãn đỏ, cất lại vào ngăn kéo.

## Hi vọng sai ở chỗ nào

Lập luận của Oliver đúng từng bước, cho đến hai chữ "thế thì". Câu "mỗi hộp có một hạt cườm" cho phép mỗi hộp có hạt của riêng mình. Câu "có một hạt cườm nằm trong mọi hộp" thì cần một hạt làm được hết một mình. Ở Chương 2 bạn đã thấy rằng "với mọi" và "tồn tại" không được đổi chỗ cho nhau, và ở đây có vô hạn chiếc hộp phụ thuộc vào điều ấy.

![Hình 5. Bên trái, mỗi hộp có một hạt cườm riêng. Bên phải, một hạt phải nằm trong mọi hộp, và nó không làm nổi.](figs/05-vi.svg)

Với mười hộp đầu thì hi vọng ấy đúng, vì ở đó có một hộp *cuối cùng*. Nó nằm trong tất cả các hộp kia, nên nó chứa gì thì mọi hộp đều chứa. Cả cái kệ thì không có hộp cuối cùng. Đó chính là thứ Alice đã cầm kính lúp đi tìm.

## Chiếc đinh trên tường

Rốt cuộc cũng có một thứ ở đó. Trên tường, đúng chỗ cái kệ bắt đầu, có một chiếc đinh nhỏ bằng đồng. Nếu tính cả bức tường thì hộp $n$ là đoạn $[0;\frac1n]$, và chiếc đinh ở chỗ $0$ nằm trong mọi hộp. Các chỗ khác vẫn bị loại như trước. Lần này giao không rỗng:

$$\bigcap_{n}\left[0;\tfrac1n\right]=\{0\}$$

Alice giơ chiếc nhãn đỏ lên trước cái đinh. Bà Quonna bảo chẳng ai phải gói nó đâu, vì nó đang giữ cái kệ.

![Hình 6. Khi tính cả bức tường, chiếc đinh ở chỗ 0 nằm trong mọi hộp. Không chỗ nào khác được như thế.](figs/06-vi.svg)

Đến trưa thì phải phủ một tấm vải lên kệ cho khỏi bụi. Bà Quonna kéo vải từ bên phải về phía bức tường. Ở bước thứ $n$ còn hở một khúc dài $\frac1n$ mét, nên tấm vải phủ được $B_n=(\frac1n;1]$. Không bước nào phủ hết. Nhưng mỗi chỗ $x>0$ đều được phủ ở *một* bước nào đó, ngay khi $\frac1n<x$. Vì vậy hợp của tất cả các bước là $(0;1]$. Chiếc đinh thì không bao giờ bị phủ.

![Hình 7. Tấm vải ở các bước 2 đến 6, dưới cùng là hợp của tất cả các bước. Bức tường vẫn để hở.](figs/07-vi.svg)

Luật De Morgan ở đây cũng như ở nhà. Nằm ngoài hợp nghĩa là nằm ngoài *mọi* tập hợp. Nằm ngoài giao nghĩa là nằm ngoài *ít nhất một* tập hợp. Chữ "không" đi vào trong, và cái dấu lớn lật lại.

## Con đường đã đi

![Hình 8. Hai chữ quen thuộc, mỗi chỉ số một chiếc hộp, và những điều cái kệ dạy ta.](figs/08-vi.svg)

::: {.verse}
**Ai cũng có một**

| Hộp nào cũng có hạt,
| Tôi xem thấy đúng rồi.
| Hạt nào rồi cũng gặp
| Một hộp đuổi: "Chật thôi!"
|
| Vua nào cũng có mũ,
| Đâu có nghĩa trên đời
| Có một cái mũ lớn
| Cho mọi vua đội chơi.
|
| Tính luôn cả bức vách,
| Có chiếc đinh ở đây.
| Cách vách không một tấc,
| Hộp nào cũng nhận ngay.
:::

Bà Quonna viết lên cái kệ: "Chuyển nguyên cả kệ." Trên cầu thang dẫn lên gác xép có một ông khách đang đứng, đầu đội ba chiếc mũ chồng lên nhau. Ông muốn mang theo một số mũ khi đi xa, có thể là tất cả, cũng có thể chẳng chiếc nào, và ông xin cho mỗi khả năng một chiếc hộp. Ông cần bao nhiêu hộp?

## Bí mật toán học

> Cho tập hợp $I$, và với mỗi $i\in I$ có một tập hợp $A_i$. Đó là một **họ tập hợp đánh theo chỉ số**, với tập chỉ số $I$.
>
> **Hợp:** $x\in\bigcup_{i\in I}A_i$ khi và chỉ khi $x\in A_i$ với ít nhất một $i\in I$.
>
> **Giao**, với $I\neq\varnothing$: $x\in\bigcap_{i\in I}A_i$ khi và chỉ khi $x\in A_i$ với mọi $i\in I$.
>
> **Luật De Morgan**, cho các tập con của $U$ và $I\neq\varnothing$: $\left(\bigcup A_i\right)^c=\bigcap A_i^c$ và $\left(\bigcap A_i\right)^c=\bigcup A_i^c$.
>
> **Cái kệ**, với $n=1,2,3,\ldots$: $\bigcap(0;\frac1n)=\varnothing$, $\bigcap[0;\frac1n]=\{0\}$, $\bigcup(\frac1n;1]=(0;1]$.

Hai dấu lớn $\bigcup$ và $\bigcap$ chính là hai dấu nhỏ, dùng cho nhiều tập hợp cùng một lúc, và bên dưới ghi những chỉ số nào tham gia. Hợp đi với "tồn tại", giao đi với "với mọi". Vì sao với giao thì $I$ không được rỗng? Nếu chẳng có hộp nào thì chẳng có hộp nào loại ai ra cả. Khi ấy mọi thứ trên đời đều nằm trong giao, mà ở 4.7 bạn sẽ thấy rằng không có chiếc hộp nào chứa được mọi thứ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\bigcup A_i$ | Tấm thiệp cho ai đã đến một lần | "Thuộc ít nhất một" |
| $\bigcap A_i$ | Chiếc bánh chẳng dành cho ai | "Thuộc mọi" |
| $\bigcap(0;\frac1n)=\varnothing$ | Hạt cườm cứ phải đẩy vào mãi | Hữu hạn hộp chưa phải là mọi hộp |
| $\bigcap[0;\frac1n]=\{0\}$ | Chiếc đinh đồng | Đầu mút quyết định |
| "Mỗi cái có một" và "một cho mọi cái" | Mũ của các ông vua | Giữ đúng thứ tự "với mọi", "tồn tại" |

## Thử nghĩ xem

1. Với $n\in\mathbb N$, cho $C_n=\{n,n+1\}$. Hãy tìm $C_3\cap C_4$, hợp của mọi $C_n$ và giao của chúng.
2. Hãy tìm hợp và giao của các đoạn $[0;n]$ với $n=1,2,3,\ldots$
3. Một hạt cườm nằm ở $0{,}07$ mét. Nó nằm trong bao nhiêu hộp $(0;\frac1n)$?

::: {.answers}
**Lời giải.** 1. $C_3\cap C_4=\{4\}$. Hợp là $\mathbb N$, vì mỗi $n$ thuộc $C_n$. Giao rỗng, vì riêng $C_0=\{0,1\}$ và $C_2=\{2,3\}$ đã không có gì chung. 2. Hợp gồm mọi số thực $x\ge0$, vì với mỗi $x$ đều có một $n\ge x$. Giao là đoạn ngắn nhất $[0;1]$, vì nó nằm trong tất cả các đoạn kia. 3. Trong $14$ hộp. Hạt cườm nằm trong hộp $n$ khi và chỉ khi $0{,}07<\frac1n$, tức là $n<\frac1{0{,}07}=14{,}28\ldots$
:::

## Ghi chú lịch sử

**Tính chất này còn một người cha khác.** Lấy một độ dài nối tiếp nhau đủ nhiều lần thì sẽ vượt quá mọi độ dài cho trước: điều ấy mang tên Archimedes. Nhưng ý này có trước ông, và có thể lần ngược về đến Eudoxus. Cái tên thì do nhà toán học người Áo Otto Stolz đặt năm 1882, hơn hai nghìn năm sau.

*Nguồn: tiểu sử Otto Stolz, MacTutor, Đại học St Andrews.*

**Một con số cho cát.** Archimedes thích những con số lớn. Trong tác phẩm *Người đếm cát*, ông đặt ra cách gọi tên các số đến tận $8\cdot10^{63}$. Ông lập luận rằng chừng ấy đủ để đếm số hạt cát chứa vừa trong cả vũ trụ.

*Nguồn: tiểu sử Archimedes, MacTutor, Đại học St Andrews.*
