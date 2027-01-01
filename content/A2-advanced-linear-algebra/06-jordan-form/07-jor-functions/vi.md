---
title: Lên rồi mới xuống
form: 2
quote: "Tôi không phàn nàn về tiếng ồn. Tôi phàn nàn về chữ im lặng, chữ ấy từ nửa đêm đến giờ tôi đã đọc mười một lần."
by: "Ông hàng xóm tầng dưới, trang hai của lá thư"
---

Tờ giấy bảo hành in trên giấy dày, có con dấu, viền quanh là những bậc thang nhỏ. "Mỗi nhịp còn lại chín phần mười," giấy viết, "và mất đi một phần mười. Cho nên sẽ im lặng." Ông hàng xóm tầng dưới đã lồng tờ giấy vào khung kính. Bây giờ ông ấy bưng cả khung lên trả, kèm một tờ giấy tự ghi.

Cầu thang của ông ấy có hai bậc, mang số $0{,}9$, treo ngay dưới trần nhà. Buổi tối, ông Edmund đặt số $1$ lên bậc trên cùng, rồi máy chạy suốt đêm. Thứ gì xuống tới bậc 1 thì phòng ngủ bên dưới nghe thấy. Ông hàng xóm đã ghi từng nhịp: $1$; $1{,}8$; $2{,}43$. "Chín phần mười của cái gì?" ông ấy hỏi.

Ông Edmund đem số $0{,}9$ cân lại hai lần, lần nào cũng đúng. Vậy bên nào sai, cầu thang hay tờ giấy?

![Hình 1. Cầu thang treo phía trên phòng ngủ. Thứ gì tới bậc 1 thì bên dưới nghe thấy.](figs/01-vi.svg)

## Ông hàng xóm đã nghe thấy gì

Oliver biết ngay là ai sai: ông hàng xóm. "Mỗi lần bớt một phần mười thì mỗi lần phải ít đi," cậu nói. "Số học mà. Chắc ông ấy vừa ngủ vừa đếm."

Thế là họ cho máy chạy thật chậm. Tấm biển của cầu thang là

$$J=\begin{pmatrix}0{,}9&1\\0&0{,}9\end{pmatrix},\qquad (x;\ y)\ \text{thành}\ (0{,}9x+y;\ 0{,}9y).$$

Ở đây $x$ nằm trên bậc 1, $y$ nằm trên bậc 2. Lúc đầu là $(0;\ 1)$. Sau một nhịp là $(1;\ 0{,}9)$. Sau hai nhịp, trên bậc 1 có $0{,}9+0{,}9=1{,}8$, trên bậc 2 có $0{,}81$. Sau ba nhịp, trên bậc 1 có $1{,}62+0{,}81=2{,}43$. Vậy là đêm ấy ông hàng xóm thức thật.

Phép tính của Oliver đúng với từng bậc riêng lẻ. Cái gì nằm trên một bậc thì mỗi nhịp quả có mất một phần mười. Nhưng bậc 1 còn được nhận thêm từ trên xuống, nhịp nào cũng nhận, chừng nào trên bậc 2 vẫn còn. Mấy nhịp đầu, phần nhận vào nhiều hơn phần mất đi.

| Số nhịp | Trên bậc 1 | Trên bậc 2 |
|---:|---:|---:|
| 1 | $1$ | $0{,}9$ |
| 2 | $1{,}8$ | $0{,}81$ |
| 5 | $3{,}28$ | $0{,}59$ |
| 9 | $3{,}87$ | $0{,}39$ |
| 10 | $3{,}87$ | $0{,}35$ |
| 20 | $2{,}70$ | $0{,}12$ |
| 35 | $0{,}97$ | $0{,}03$ |
| 50 | $0{,}29$ | $0{,}01$ |

Từ hàng thứ ba trở đi, các số được làm tròn đến hai chữ số sau dấu phẩy. Tiếng ồn tăng cho đến nhịp thứ chín, đứng yên một nhịp, rồi giảm. Phải sau 35 nhịp mới nhỏ hơn lúc ban đầu. Vậy tờ giấy và ông hàng xóm đều đúng. Rồi sẽ im lặng. Chỉ có điều phải đợi, và trước khi tốt lên thì còn tệ đi đã.

![Hình 2. Tiếng ồn ở bậc 1 qua từng nhịp. Tiếng ồn lên tới gần bốn lần lúc đầu. Đến nhịp 35 mới xuống dưới đường nét đứt, tức là mức ban đầu.](figs/02-vi.svg)

## Một lần rơi, nhiều nhịp để chọn

Alice muốn biết con số ở nhịp thứ chín mà không phải tính qua tám nhịp trước. Cô theo dõi số $1$ từ bậc trên cùng. Muốn cuối cùng có mặt trên bậc 1, số ấy phải rơi đúng một lần. Rơi ở nhịp nào? Có thể là nhịp đầu, nhịp hai, hay bất cứ nhịp nào cho đến nhịp cuối. Ở mọi nhịp còn lại, số ấy nằm yên một chỗ và bị cắt còn chín phần mười.

Chẳng hạn sau bốn nhịp thì có bốn cách, mỗi cách ứng với một nhịp xảy ra lần rơi. Cách nào cũng có ba nhịp còn lại, nên có thừa số $0{,}9^3=0{,}729$. Cộng cả bốn cách được $4\cdot0{,}729=2{,}916$.

![Hình 3. Bốn cách để tới bậc 1 sau bốn nhịp. Mỗi hàng có một lần rơi và ba lần nhân với 0,9.](figs/03-vi.svg)

Sau $m$ nhịp có $m$ cách, mỗi cách có $m-1$ nhịp phải nhân với $0{,}9$. Vậy trên bậc 1 có

$$m\cdot0{,}9^{\,m-1}.$$

Trong tích này có hai bên kéo nhau. Số cách thì tăng, lũy thừa thì giảm. Bên nào thắng? Đi từ $m$ nhịp sang $m+1$ nhịp, tiếng ồn được nhân với

$$0{,}9\cdot\frac{m+1}{m}.$$

Với $m=1$, số này là $1{,}8$. Với $m=9$, số này là $0{,}9\cdot\frac{10}{9}=1$, vì thế nhịp 9 và nhịp 10 ồn như nhau. Từ đó về sau thì nhỏ hơn $1$. Từ $m=18$ trở đi, số này nhiều nhất là $0{,}95$, nghĩa là mỗi nhịp mất ít nhất một phần hai mươi của những gì đang có. Cứ thế, tiếng ồn xuống dưới mọi mức, dù mức ấy thấp đến đâu.

::: {.verse}
**Từ tầng dưới**

| Nhịp đầu một tiếng, cũng vừa,
| Lên gần gấp bốn, ai ưa được nào!
| Ba lăm nhịp, bớt ồn ào,
| Năm mươi: chỉ tiếng rì rào gió đưa.
| Bây giờ im hẳn như xưa,
| Nhớ cầu thang quá, nên chưa ngủ liền.
:::

## Thêm bậc, thêm ồn

"Vậy tôi bán cho ông ấy loại ba bậc," ông Edmund nói. "Nhiều gỗ hơn."

Hãy tính xem đã. Với ba bậc, số $1$ phải rơi hai lần mới tới bậc 1. Trong $m$ nhịp, phải chọn hai nhịp cho hai lần rơi. Số cách chọn viết là $\binom m2$, và bằng $\frac{m(m-1)}2$. Còn $m-2$ nhịp kia, mỗi nhịp nhân với $0{,}9$. Vậy trên bậc 1 có $\binom m2\cdot0{,}9^{m-2}$. Với 19 nhịp thì đó là $171\cdot0{,}9^{17}$, khoảng $28{,}5$. Như vậy hơn gấp bảy lần loại hai bậc, và phải sau 78 nhịp mới xuống dưới $1$.

![Hình 4. Tiếng ồn với cầu thang hai bậc (xanh) và ba bậc (cam), cả hai đều mang số 0,9. Cuối cùng cả hai đều im lặng.](figs/04-vi.svg)

Với khối nào cũng đếm như thế. Số nằm cách đường chéo chính $j$ chỗ về bên phải cho biết bao nhiêu phần từ một bậc xuống tới bậc thấp hơn $j$ bậc. Muốn vậy thì phải rơi $j$ lần, và ta chọn $j$ nhịp trong $m$ nhịp. Vậy với một số $\lambda$ bất kỳ thay cho $0{,}9$:

$$J_3(\lambda)^m=\begin{pmatrix}\lambda^m&m\lambda^{m-1}&\binom m2\lambda^{m-2}\\0&\lambda^m&m\lambda^{m-1}\\0&0&\lambda^m\end{pmatrix}$$

Nếu $m$ nhỏ hơn $j$ thì không có cách chọn nào, và chỗ ấy là số $0$.

Bây giờ ta xét được cả một cỗ máy, dù tấm biển của máy viết trong cơ sở nào. Dạng chuẩn Jordan của máy là một bộ cầu thang, và cầu thang nào đi đường của cầu thang ấy. Nếu mọi trị riêng đều có $|\lambda|<1$ thì trên từng cầu thang, lũy thừa của $\lambda$ thắng, như ta đã thấy với $0{,}9$. Số cách chọn, dù là $m$, $\binom m2$ hay số nào khác, tuy có tăng nhưng càng về sau mỗi nhịp chỉ nhích thêm một phần rất nhỏ. Từ nhịp 100 sang nhịp 101, $m$ chỉ tăng thêm một phần trăm, còn lũy thừa của $0{,}9$ vẫn mất một phần mười. Vậy tất cả đều về $0$. Trong quyển A1, Chương 9, điều này mới chỉ chứng minh được cho những máy có cả một cơ sở gồm vector riêng. Nhờ các cầu thang, giờ thì đúng cho mọi máy.

Còn nếu có một trị riêng với $|\lambda|\geq1$? Khi ấy vector riêng ứng với số đó cứ mỗi nhịp lại được nhân với $\lambda$, và không về $0$.

## Đúng bằng một

Giữa im lặng và ầm ĩ có số $1$. Ở đây chỉ biết trị riêng thì chưa đủ. Một bậc rời mang số $1$ giữ nguyên những gì đang có, mãi mãi. Với cầu thang hai bậc, con số ở góc là $m\cdot1^{m-1}=m$, nên bậc 1 chỉ $1;\ 2;\ 3;\ 4$ và không bao giờ ngừng tăng. Với số $-1$ thì là $1;\ -2;\ 3;\ -4$.

| $\lvert\lambda\rvert$ | Bậc rời | Cầu thang từ hai bậc trở lên |
|---|---|---|
| nhỏ hơn $1$ | về $0$, mỗi nhịp một ít đi | về $0$, nhưng trước đó có thể tăng |
| đúng bằng $1$ | giữ nguyên độ lớn | tăng không giới hạn |
| lớn hơn $1$ | tăng không giới hạn | tăng không giới hạn |

Bảng này dành cho cú đẩy có đặt gì đó lên bậc trên cùng. Nếu một cầu thang mang số $1$ chỉ có đồ trên bậc thấp nhất thì chẳng có gì rơi xuống, và chẳng có gì tăng.

![Hình 5. Hai cầu thang mang số 1, lúc đầu đều có số 1 trên bậc trên cùng. Trên: bậc rời giữ nguyên số 1. Dưới: với cầu thang hai bậc, mỗi nhịp bậc 1 lại thêm một.](figs/05-vi.svg)

Ông hàng xóm hỏi loại cầu thang mang số $1$ giá bao nhiêu. Ông ấy muốn biết chắc để không bao giờ mua nhầm.

Có những cỗ máy không chạy từng nhịp mà chạy liền một mạch, như chiếc đồng hồ cũ của giáo sư trong quyển A1, Chương 9. Ở đó người ta không đếm nhịp mà đo thời gian $t$, và chỗ của các lũy thừa là hàm mũ ma trận $e^{tJ}$. Vẫn phải rơi một lần thì mới từ bậc 2 xuống được bậc 1. Lần rơi ấy có thể vào bất cứ lúc nào từ $0$ đến $t$, và các thời điểm ấy trải ra một đoạn dài $t$. Trước khi rơi cũng như sau khi rơi, cú đẩy co lại như nhau, tính cả hai phần là thừa số $e^{\lambda t}$. Vậy con số ở góc là $t\,e^{\lambda t}$. Với $\lambda=-0{,}1$, con số ấy tăng cho đến $t=10$, lúc đó khoảng $3{,}68$, rồi giảm về $0$. Muốn cuối cùng im lặng thì phần thực của mọi $\lambda$ phải âm.

Ông Edmund lấy tờ giấy bảo hành ra khỏi khung. Ông không gạch chữ nào. Ông chỉ viết thêm hai chữ "cuối cùng" vào câu chót. Rồi vì là người trung thực, ông gói luôn tấm thảm lót cầu thang của buổi diễn thứ Năm gửi xuống tầng dưới. Gói hàng đi qua bưu điện và hai tuần sau thì tới nơi, trên mái nhà.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

Đó là cầu thang cuối cùng trong danh mục. Alice mang về nhà một chiếc nhỏ ba bậc, đặt lên bàn bếp. Ở đó sẵn có mấy đồng xu, vài cuốn sách và một túi đậu chẳng ai dùng đến. Với những thứ ấy thì tìm hiểu được gì về một cỗ máy?

## Bí mật toán học

> **Lũy thừa của một khối.** Với $m\geq0$, số nằm cách đường chéo chính $j$ chỗ về bên phải trong $J_k(\lambda)^m$ là $\binom mj\lambda^{m-j}$. Số ấy bằng $0$ khi $j>m$, và mọi số phía dưới đường chéo chính đều bằng $0$.
>
> **Cuối cùng im lặng.** Với ma trận vuông thực hoặc phức $A$, ta có $A^m\to0$ khi và chỉ khi mọi trị riêng phức đều có $|\lambda|<1$.
>
> **Ngay trên ranh giới.** Nếu mọi $|\lambda|\leq1$ thì các lũy thừa của $A$ bị chặn khi và chỉ khi mọi khối ứng với các $\lambda$ có $|\lambda|=1$ đều có cỡ $1$.
>
> **Khi không có nhịp.** Số nằm cách đường chéo chính $j$ chỗ về bên phải trong $e^{tJ_k(\lambda)}$ là $e^{\lambda t}\,t^j/j!$. Ta có $e^{tA}\to0$ khi $t$ lớn dần khi và chỉ khi mọi trị riêng phức đều có phần thực âm.

$\binom mj$ là số cách chọn $j$ nhịp trong $m$ nhịp. Mũi tên trong $A^m\to0$ nói rằng mọi con số trong ma trận đến gần $0$ tùy ý và ở lại đó. Bị chặn nghĩa là không con số nào vượt qua một mức đã định. $j!$ là tích $1\cdot2\cdots j$, còn $0!$ là $1$. Phép đổi cơ sở $A^m=SJ^mS^{-1}$ chỉ trộn các số của $J^m$ với những số cố định, nên $J^m$ về $0$ thì $A^m$ cũng về $0$, và $J^m$ bị chặn thì $A^m$ cũng bị chặn.

Một ma trận thực có thể có những trị riêng không phải là số thực. Phép xoay một phần tư vòng $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ có hai trị riêng $i$ và $-i$. Nếu chỉ muốn dùng số thực thì với mỗi cặp $a+bi$ và $a-bi$, ta đặt lên mỗi bậc một ma trận vừa xoay vừa kéo giãn $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$, và thay mỗi số $1$ phía trên đường chéo bằng ma trận đơn vị hai hàng. Đó là **dạng chuẩn Jordan thực**.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $m\cdot0{,}9^{m-1}$ | Một lần rơi, $m$ nhịp để chọn | Biết bậc 1 ồn đến mức nào |
| $\binom mj\lambda^{m-j}$ | Chọn nhịp cho $j$ lần rơi | Mọi lũy thừa của một khối, tính một lần |
| Mọi $\lvert\lambda\rvert<1$ | Lên đã, rồi im lặng | Phép thử về lâu dài, cho mọi cỗ máy |
| $\lvert\lambda\rvert=1$ | Bậc rời thì giữ, cầu thang thì tăng | Ở đây cỡ của khối quyết định |

## Thử nghĩ xem

1. Một cầu thang hai bậc mang số $\frac12$, lúc đầu có số $1$ trên bậc trên cùng. Sau 1; 2; 3 và 4 nhịp, bậc 1 chỉ bao nhiêu?
2. Hãy tính $J_2(2)^5$ mà không nhân tấm biển nào.
3. Một cỗ máy có các trị riêng $1$, $1$ và $0{,}5$, và các lũy thừa của máy bị chặn. Dạng chuẩn Jordan của máy là gì?

::: {.answers}
**Lời giải.**

1. $m\cdot(\frac12)^{m-1}$ cho $1$, $1$, $\frac34$ và $\frac12$. Ở đây không có lúc nào tăng, vì ngay từ nhịp 1 sang nhịp 2, thừa số đã là $\frac12\cdot2=1$.
2. Trên đường chéo là $2^5=32$, ở góc là $5\cdot2^4=80$. Vậy kết quả là $\begin{pmatrix}32&80\\0&32\end{pmatrix}$.
3. Ứng với số $1$ chỉ có các bậc rời, vì một cầu thang hai bậc sẽ tăng mãi. Vậy đó là ma trận đường chéo với $1$, $1$ và $0{,}5$.
:::

## Ghi chú lịch sử

**Ồn hơn trước khi im.** Nước chảy chậm trong ống thì chảy êm, chảy nhanh thì cuộn xoáy hỗn loạn. Suốt một thời gian dài người ta tìm nguyên nhân ở các trị riêng, nhưng kết quả nhiều khi không khớp với thí nghiệm. Năm 1993, Lloyd Trefethen, Anne Trefethen, Satish Reddy và Tobin Driscoll viết trên tạp chí Science rằng chỉ nhìn các trị riêng thì chưa đủ. Một nhiễu nhỏ trong dòng chảy êm có thể lớn lên khoảng 100 000 lần, dù phần ứng với từng vector riêng đều chỉ yếu dần. Trong bài của họ, chuyện này không do cầu thang gây ra mà do các vector riêng đứng rất lệch so với góc vuông.

*Nguồn: L. N. Trefethen, A. E. Trefethen, S. C. Reddy và T. A. Driscoll, Science 261 (1993), trang 578 đến 584, phần tóm tắt.*
