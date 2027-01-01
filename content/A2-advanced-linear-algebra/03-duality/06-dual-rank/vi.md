---
title: Đếm từ phía sau
form: 2
quote: "Đếm từ phía trước: một. Đếm từ phía sau: một. Sáng mai sẽ tìm xem lệch ở đâu."
by: "Báo cáo buổi tối của Xưởng Tối"
---

"Một!" Oliver gọi vào bức tường.

"Một!" bức tường gọi lại.

Cậu gật đầu. Hầm sâu thì lúc nào chẳng có tiếng vọng. Cho chắc, cậu gọi "một" lần nữa, và tiếng ấy lại dội về, trầm hơn hẳn. Đến khi cậu hỏi bên kia có ai không, tiếng vọng mới trả lời rằng nó đang làm việc và muốn được yên.

Tấm biển của cỗ máy treo trong một ô trổ thủng qua tường, nên nhìn được cả hai mặt. Đứng phía trước là Oliver, cậu đếm xem các tay gạt làm được những gì. Đứng phía sau là bác ghi số, bác đếm xem các đồng hồ mang được gì về nhà. Không ai biết có người kia. Cả hai phải trả lời: sáu con số ấy thật ra nói được mấy điều độc lập? Và cả hai cùng đếm được một.

Phải chăng chỉ là may?

## Một tấm biển, hai lần đếm

Cỗ máy này có ba tay gạt $x,y,z$ và hai chiếc kim $p,q$. Tấm biển của nó có mỗi kim một hàng, mỗi tay gạt một cột:

$$A=\begin{pmatrix}1&2&1\\2&4&2\end{pmatrix},\qquad p=x+2y+z,\quad q=2x+4y+2z$$

Oliver đọc theo cột. Cột của một tay gạt cho biết hai kim đi tới đâu khi tay gạt ấy nhích một nấc. Tay gạt thứ nhất đưa kim đến $(1;\ 2)$, tay gạt thứ hai đến $(2;\ 4)$, tay gạt thứ ba lại đến $(1;\ 2)$. Cả ba kéo về cùng một hướng. Vậy chỉ cần một hướng là có đủ mọi chỗ máy với tới được. Số cột độc lập gọi là **hạng theo cột**, và ở đây nó bằng 1.

Bác ghi số đọc theo hàng. Trong câu chuyện trước ta đã thấy mỗi hàng là một chiếc đồng hồ từ chỗ kim của nó về nhà. Kim thứ nhất về nhà thành $x+2y+z$, kim thứ hai thành $2x+4y+2z$, chỉ là hai lần chiếc kia. Vậy bác có một đồng hồ nói ra điều mới. Số hàng độc lập gọi là **hạng theo hàng**, và ở đây nó cũng bằng 1.

![Hình 1. Một tấm biển, vẽ hai lần, mỗi lần theo cách đếm của một người. Phía trước, Oliver thấy ba cột. Phía sau, bác ghi số thấy hai hàng.](figs/01-vi.svg)

## Lẽ ra phải khác nhau

"Biển bé thì trùng nhau cũng thường thôi," Oliver nói qua ô tường. "Bác cứ lấy tấm ba hàng một nghìn cột xem. Cháu thắng đứt."

Nghe rất có lý. Cột với hàng là hai thứ khác nhau. Độ dài khác, số lượng cũng khác. Thế là hai bên thử những tấm biển lớn hơn, tạm chưa cần đến nghìn cột.

$$A_2=\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix},\qquad A_3=\begin{pmatrix}1&0&2\\0&1&3\\1&1&5\end{pmatrix}$$

Ở $A_2$, cột giữa là tổng của hai cột kia, nên còn 2. Hai hàng thì chẳng dính gì tới nhau, nên cũng là 2. Ở $A_3$, cột cuối bằng hai lần cột đầu cộng ba lần cột thứ hai. Còn hàng cuối đơn giản là tổng của hai hàng kia. Vậy là ở $A_3$, phía trước rụng đi một cột, phía sau cũng rụng đi một hàng, mà lý do thì khác hẳn nhau.

| Tấm biển | Phía trước, cột | Phía sau, hàng |
|---|---|---|
| $A$ | 3 cột, 1 độc lập | 2 hàng, 1 độc lập |
| $A_2$ | 3 cột, 2 độc lập | 2 hàng, 2 độc lập |
| $A_3$ | 3 cột, 2 độc lập | 3 hàng, 2 độc lập |

Thế còn tấm biển nghìn cột? Mỗi cột chỉ có ba con số, nên nằm trong một không gian có số chiều 3. Ở đó không bao giờ có quá ba cột độc lập. Oliver đành rút lại lời thách.

## Hai phép trừ

Vì sao hai bên khớp nhau? Có thể chứng minh bằng cách biến đổi các hàng từng bước một, cho đến khi tấm biển có dạng đơn giản. Nhưng tầng dưới của dây đai cho ta lý do mà không cần bước nào như thế.

Cho máy $T$ có $m$ chiếc kim, và giả sử Oliver đã đếm được $r$ cột độc lập. Các tổ hợp của các cột là tất cả những vị trí kim với tới được. Vậy ảnh của $T$ có số chiều $r$.

Bây giờ các đồng hồ ở lối ra lên đường về nhà. Chúng tạo thành không gian đối ngẫu $W^{*}$, có số chiều $m$. Một số chiếc về tay không. Ta biết đó là những chiếc nào: những chiếc chỉ 0 ở mọi vị trí với tới được, tức là linh hóa tử của ảnh. Theo quy tắc về căn phòng và danh sách, số chiều của chúng là $m$ trừ số chiều của căn phòng, tức $m-r$. Đó là phép trừ thứ nhất.

Phép trừ thứ hai dựa vào một quy tắc đúng với mọi ánh xạ tuyến tính. Phần mất dọc đường và phần đến nơi cộng số chiều lại thì bằng phần lúc lên đường:

$$\dim W^{*}=\dim\ker T'+\dim\operatorname{im}T'$$

Vế trái là $m$, phần bị mất là $m-r$. Vậy phần đến nơi còn lại

$$\operatorname{rank}T'=m-(m-r)=r$$

Phần đến được phía sau bức tường chính là các tổ hợp của các hàng. Thế nên bác ghi số đếm được $r$, vì Oliver đã đếm được $r$. Con số này gọi là **hạng**, và từ nay không cần nói rõ mình đứng ở phía nào nữa.

![Hình 2. Các đồng hồ ở lối ra, từng tấm biển một. Phần mất dọc đường và phần về đến nhà cộng lại luôn bằng m.](figs/02-vi.svg)

Với $A$, đồng hồ $2p-q$ bị mất, vì $2(x+2y+z)-(2x+4y+2z)=0$. Với $A_3$, nơi có thêm kim thứ ba $s$, đồng hồ $p+q-s$ bị mất, vì hàng thứ ba là tổng của hai hàng đầu. Còn từ $A_2$ thì chiếc nào cũng về đến nhà.

::: {.verse}
**Hai bên bức tường**

| Cột phần cháu, bác đếm hàng,
| Giữa hai bác cháu chắn ngang tường dày.
| Chiều về gọi số qua đây,
| Bên kia cũng đúng số này gọi sang.
:::

## Trên mặt đồng hồ hai giờ cũng thế

Hai phép trừ ấy không hề hỏi trên tấm biển ghi những số gì. Các số có thể lấy từ bất kỳ trường nào. Tuy vậy, bản thân con số hạng có thể thay đổi theo trường. Hãy nhìn tấm biển này:

$$\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}$$

Với các số thường ngày, hạng của nó là 3. Nhưng trên mặt đồng hồ chỉ có hai giờ, nơi $1+1=0$, hai hàng đầu cộng lại thành $(1\ \ 0\ \ 1)$, đúng là hàng thứ ba. Ở đó hạng bằng 2. Các cột cũng vậy: với $1+1=0$, hai cột đầu cộng lại thành cột thứ ba. Ai đổi trường số thì đổi cả hai lần đếm cùng lúc.

Chỉ có một thứ phải hữu hạn, đó là số chiều. Trên chiếc kệ vô tận, quy tắc về những đồng hồ bị mất vẫn đúng, nhưng lấy vô cực trừ vô cực thì chẳng biết được gì. Hãy lấy cỗ máy không làm thay đổi gì cả. Phía trước, các hướng độc lập của nó là những thanh sắt, đánh số được hết: 1, 2, 3 và cứ thế. Phía sau tường là các đồng hồ của chiếc kệ, và trong đó có nhiều chiếc độc lập đến mức không cách đánh số nào như thế kể hết được. Điều này người ta đã chứng minh, còn ở đây ta tạm tin.

## Qua máy rồi, còn đọc được gì?

Cỗ máy quên một số cú đẩy. Với $A_2$, đó là $(1;\ -1;\ 1)$ và các bội của nó, vì $1-1=0$ và $-1+1=0$: tay gạt có dịch mà kim không nhúc nhích. Những cú đẩy bị quên tạo thành hạt nhân.

Bây giờ có người đến hỏi $x-y$ bằng bao nhiêu. Người ấy chỉ nhìn thấy hai kim của $A_2$. Có thể lấy tổ hợp của hai số chỉ mà ra được con số cần tìm không? Với cú đẩy bị quên, cả hai kim chỉ 0, nên mọi tổ hợp cũng chỉ 0. Nhưng $x-y$ thì phải chỉ 2. Vậy là không được. Với $x-z$ thì khác, vì ở cú đẩy bị quên nó bằng 0. Và quả thật $p-q=(x+y)-(y+z)=x-z$.

| Đồng hồ | Ở cú đẩy bị quên $(1;\ -1;\ 1)$ | Là tổ hợp của các hàng? |
|---|---:|---|
| $x-y$ | 2 | không |
| $x+y$ | 0 | có, hàng thứ nhất |
| $x-z$ | 0 | có, hàng thứ nhất trừ hàng thứ hai |

Vậy là có một phép thử. Một đồng hồ đọc được ở lối ra khi và chỉ khi nó chỉ 0 với mọi cú đẩy mà cỗ máy quên:

$$\operatorname{im}T'=(\ker T)^0$$

Ta vừa thấy hàng nào, tổ hợp nào của các hàng cũng nằm trong danh sách này. Ngoài ra còn gì nữa không? Không, và chỉ cần đếm là thấy. Với $n$ tay gạt, hạt nhân có số chiều $n-r$, và danh sách của nó có số chiều $n-(n-r)=r$. Các tổ hợp của các hàng cũng có số chiều $r$. Một không gian nằm trong một không gian khác có cùng số chiều hữu hạn thì lấp đầy không gian ấy.

## Số Tám nhìn từ hai phía

Số Tám là cỗ máy có tám mặt số, và mỗi nhịp nó làm từ tám số cũ ra tám số mới. Nói theo toán học, đó là một ánh xạ tuyến tính từ một không gian có số chiều 8 vào chính không gian ấy, dùng đi dùng lại nhiều lần. Tấm biển của nó to hơn cánh cửa, nhưng gần như trống trơn.

![Hình 3. Tấm biển của Số Tám. Ô để trống là số 0. Cột 1 và cột 4 trống, hàng 3 và hàng 4 cũng trống.](figs/03-vi.svg)

Đứng phía trước, Oliver thấy cột 1 và cột 4 trống. Trước đó mặt số 1 và mặt số 4 chỉ gì thì sau một nhịp đều bị quên. Sáu cột còn lại thì độc lập, vì không có hai cột nào cùng có số trên một hàng, trừ cột 7 và cột 8, mà hai cột này không phải là bội của nhau. Thế là cậu gọi sáu.

Phía sau tường, bác ghi số đợi các đồng hồ về. Gọi $d_5$ là con số mà mặt số 5 chỉ trước nhịp ấy, các mặt khác cũng thế. Sau một nhịp, mặt số 1 và 2 về nhà thành $d_2$ và $d_3$. Mặt số 3 và 4 về tay không, vì sau một nhịp cả hai đều chỉ 0, trước đó có gì cũng mặc. Mặt số 5 và 6 về nhà thành $-d_6$ và $d_5$, mặt số 7 và 8 thành $-d_8$ và $d_7-d_8$. Cũng là sáu.

Họ ở lại thêm cho đủ bốn nhịp, sau mỗi nhịp lại gọi một lần. Cả hai cùng gọi 6, 5, 4, 4. Sau nhịp thứ hai, mặt số 2 cũng chỉ 0, vì nhận lấy số 0 của mặt số 3, rồi sau nhịp thứ ba đến lượt mặt số 1. Các mặt số 5 đến 8 thì không quên gì, vì từ số mới lúc nào cũng tính lại được số cũ, nên còn lại mãi bốn.

![Hình 4. Hạng sau 0, 1, 2, 3 và 4 nhịp, gọi từ phía trước và từ phía sau. Từ nhịp thứ ba, hạng đứng yên ở 4.](figs/04-vi.svg)

## Bốn mươi đồng hồ, hai tay gạt

Cỗ máy hai tay gạt của buổi tối đầu tiên có bốn mươi đồng hồ trên tường. Viết chúng nối nhau từ trên xuống dưới, ta được một tấm biển 40 hàng và 2 cột. Từ hai cột thì hạng không thể quá 2. Vậy trong bốn mươi hàng có nhiều nhất hai hàng độc lập. Hai chiếc đồng hồ chọn khéo là nói đủ mọi điều, 38 chiếc kia đều là tổ hợp của hai chiếc ấy.

Không phải chúng treo đó cho vui. Chẳng hạn số chỉ của đồng hồ số 7 lúc nào cũng phải bằng một tổ hợp nhất định của hai chiếc đã chọn. Nếu một hôm số chỉ bị lệch thì trong ba chiếc có chiếc hỏng. Chiếc nào? Cứ hỏi những đồng hồ khác. Nếu tất cả vẫn khớp với hai chiếc đã chọn thì chiếc hỏng là số 7.

Cũng nhờ sự thật này mà người ta cất được những bảng số lớn. Tấm biển hạng 1 là một cột nhân với một hàng. Tấm biển đầu tiên của ta là $(1;\ 2)$ viết dọc, nhân với $(1\ \ 2\ \ 1)$. Một bảng cho 1.000 cửa hàng trong 365 ngày có 365.000 con số. Nếu hạng của nó bằng 1 thì chỉ cần một cột 1.000 số và một hàng 365 số, tổng cộng 1.365. Bảng số thật chỉ gần giống như thế. Nhưng thường thì vài cặp cột và hàng như vậy đã cho kết quả khá sát, và nhiều chương trình dùng cách đó để đoán những ô còn thiếu trong bảng.

![Hình 5. Một cột nhân một hàng thành cả tấm biển đầu tiên: mỗi ô là số ở bên trái nhân với số ở phía trên.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một tiếng vọng đến một con số giống nhau từ cả hai phía.](figs/06-vi.svg)

Buổi tối, trong báo cáo có hai lần chữ *một*, vậy mà vẫn có người được giao sáng mai đi tìm chỗ lệch. Oliver xin giúp một tay. Cậu muốn bắt đầu từ tiếng vọng.

::: {.verse}
**Sáu câu về nhà**

| Tám câu hỏi đứng cuối dây,
| Hai câu về tới, trắng tay, còn gì.
| Sáu câu kia chẳng mất đi,
| Trước tường cũng sáu, ta ghi thành hàng.
:::

Trên đường ra cầu thang, đèn bỗng tắt, và mọi người phải lần theo một bức tường cao có mép trên uốn cong. Đâu đó phía trên đầu có treo đèn, nhưng chỉ ba chiếc. Phải nhìn ít nhất mấy chỗ thì biết được cả một đường cong?

## Bí mật toán học

> **Hạng của ánh xạ đối ngẫu.** Cho $V$ và $W$ hữu hạn chiều, $T:V\to W$ tuyến tính. Khi đó $\operatorname{rank}T'=\operatorname{rank}T$, trong đó hạng là số chiều của ảnh.
>
> **Ảnh của ánh xạ đối ngẫu.** Với $T$ như trên, $\operatorname{im}T'=(\ker T)^0$. Đẳng thức này vẫn đúng khi bỏ điều kiện về số chiều.
>
> **Hạng theo hàng và hạng theo cột.** Với mọi ma trận $A$ trên trường $F$, không gian hàng (mọi tổ hợp của các hàng) và không gian cột (mọi tổ hợp của các cột) có cùng số chiều. Số chiều ấy là hạng của $A$.
>
> **Phép thử.** Một hàng $a$ là tổ hợp của các hàng của $A$ khi và chỉ khi $ax=0$ với mọi cột $x$ thỏa mãn $Ax=0$.

$\operatorname{rank}T$ đọc là "hạng của T". Với ma trận $A$ của $T$, các cột của $A$ tả ảnh của $T$, còn các hàng tả ảnh của $T'$. Vậy khẳng định về hàng và cột chính là khẳng định đầu tiên, nói cho một bảng số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hạng theo cột | Oliver đứng trước tường | Đếm những gì tay gạt với tới |
| Hạng theo hàng | Bác ghi số đứng sau tường | Đếm các đồng hồ độc lập |
| $m-(m-r)=r$ | Đồng hồ bị mất và đồng hồ về nhà | Hiểu vì sao hai lần đếm khớp nhau |
| $\operatorname{im}T'=(\ker T)^0$ | Cú đẩy bị quên $(1;\ -1;\ 1)$ | Thử xem sau khi qua máy còn đọc được gì |
| Hạng và trường | Tấm biển có hạng 3 hoặc 2 | Nhớ xem đang nói về loại số nào |
| Hạng 1 | Một cột nhân một hàng | Cất một bảng lớn bằng ít con số |

## Thử nghĩ xem

1. Một tấm biển có 4 hàng, 6 cột, và hạt nhân có số chiều 3. Hạng của nó bằng bao nhiêu? Không gian các đồng hồ về tay không lớn đến đâu?
2. Một cỗ máy có các hàng $(1\ \ 0\ \ 1)$, $(0\ \ 1\ \ 2)$ và $(1\ \ 1\ \ 3)$. Nó quên cú đẩy $(1;\ 2;\ -1)$ và các bội. Trong hai đồng hồ $3x+y+5z$ và $x+y+z$, chiếc nào đọc được ở lối ra?
3. Một cỗ máy với tới mọi vị trí ở lối ra. Những đồng hồ nào về tay không? Điều đó nói gì về các hàng?

::: {.answers}
**Lời giải.** 1. Hạng bằng $6-3=3$. Lối ra có 4 chiều, nên $4-3=1$. 2. Ở cú đẩy bị quên, $3x+y+5z$ chỉ $3+2-5=0$, nên đọc được. Nó bằng ba lần hàng thứ nhất cộng hàng thứ hai. Còn $x+y+z$ chỉ $1+2-1=2$, nên không đọc được. 3. Chỉ chiếc bị đóng đinh. Vậy không tổ hợp nào của các hàng bằng 0, trừ tổ hợp có mọi hệ số bằng 0: các hàng độc lập.
:::

## Ghi chú lịch sử

**Một thứ hạng không đứng về phía nào.** Từ "hạng" trong toán học do Georg Frobenius đặt ra. Năm 1879 ông dùng từ tiếng Đức *Rang* trong một bài báo về phương trình vi phân. Ông không có dây đai cũng chẳng có đồng hồ. Ông xét các định thức nhỏ có thể cắt ra từ một cái bảng, và hạng là cỡ của định thức lớn nhất khác 0. Trong tấm biển đầu tiên của ta, mọi định thức hai hàng đều bằng 0, chẳng hạn $1\cdot4-2\cdot2$, nên hạng bằng 1. Định nghĩa này không phải chọn phía nào, vì định thức giữ nguyên khi lật nghiêng cái bảng. Trong tiếng Anh, từ "rank" có trong một cuốn sách của Bromwich năm 1906, có lẽ còn sớm hơn vài năm.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ R.*
