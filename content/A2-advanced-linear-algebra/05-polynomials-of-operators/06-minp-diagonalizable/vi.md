---
title: Đổi chỗ trên hai chiếc đồng hồ
form: 2
quote: "Cứ chuông reo là anh em tôi đổi mũ. Ở tầng trên thì người ta còn nhận ra."
by: "Lời một trong hai người trực thang máy"
---

Trực thang máy ở Xưởng Tối là hai anh em, và cứ chuông reo là hai người đổi mũ cho nhau. Sáng hôm ấy bà họa viên lấy phấn viết lên mỗi mũ một con số, mũ bên trái số 5, mũ bên phải số 1. Chuông reo. Số 1 sang trái, số 5 sang phải.

Đó là một cỗ máy có hai mặt số, và mỗi nhịp của máy là một phép **đổi chỗ**:

$$S=\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad S\begin{pmatrix}5\\1\end{pmatrix}=\begin{pmatrix}1\\5\end{pmatrix}$$

Hôm trước Alice hỏi làm sao chỉ nhìn công thức mà biết một cỗ máy có dễ chịu hay không. Dễ chịu nghĩa là trong mỗi phòng, một nhịp chỉ là nhân với một con số. Bà họa viên chẳng nói gì, chỉ mời cô bé ra thang máy.

![Hình 1. Hai người trực thang máy. Chuông reo thì số bên trái sang phải, số bên phải sang trái.](figs/01-vi.svg)

## Hai mũ cùng số và hai mũ đối nhau

Chuông reo hai lần thì mũ ai lại về đầu nấy. Vậy $S^2=I$, và ta có công thức

$$x^2-1=(x-1)(x+1)$$

Hai nhân tử không có mảnh nào chung, vì $(x+1)-(x-1)=2$, và một nửa của số ấy là 1. Theo mục 5.5, cú đẩy nào cũng có hai phần: một nửa tổng của cú đẩy với nhịp kế tiếp, và một nửa hiệu. Với $(5,1)$ thì nhịp kế tiếp là $(1,5)$. Một nửa tổng là $(3,3)$, một nửa hiệu là $(2,-2)$.

| Cú đẩy | Sau một nhịp | Phần của $x-1$ | Phần của $x+1$ |
| --- | --- | --- | --- |
| $(5,1)$ | $(1,5)$ | $(3,3)$ | $(2,-2)$ |
| $(4,0)$ | $(0,4)$ | $(2,2)$ | $(2,-2)$ |
| $(0,2)$ | $(2,0)$ | $(1,1)$ | $(-1,1)$ |

Hai mũ cùng một số thì đổi cũng như không. Ở đây một nhịp là nhân với 1. Hai mũ là hai số đối nhau thì đổi xong, cả hai số cùng đổi dấu. Ở đây một nhịp là nhân với $-1$. Hai phòng là hai đường thẳng. Cú đẩy nào cũng tách được thành hai phần, mỗi phần nằm trên một đường thẳng, và ở đó máy chỉ nhân với một số.

![Hình 2. Cú đẩy (5, 1) và cú đẩy sau một nhịp, (1, 5). Phần (3, 3) thì giữ nguyên, phần kia thì đổi dấu.](figs/02-vi.svg)

::: {.verse}
**Ở cửa thang máy**

| Ba, ba đổi chỗ cho nhau,
| Ba ba vẫn thế, khác đâu chút nào.
| Hai, trừ hai lúc đổi trao,
| Chỉ hai dấu đảo, số nào có thay.
:::

Chương 8 của A1 gọi cỗ máy như thế là **chéo hóa được**: máy có một cơ sở gồm toàn vector riêng. Viết theo cơ sở ấy, ma trận của máy chỉ có số trên đường chéo chính, ở đây là 1 và $-1$, còn lại toàn số 0.

## Công thức phải có dáng thế nào

"Vậy tớ biết phải nhìn vào đâu rồi," Alice nói. "Nhân tử nào cũng là $x$ trừ đi một số, và không nhân tử nào có mặt hai lần."

Cô thử câu ấy theo cả hai chiều. Giả sử công thức ngắn nhất của một cỗ máy là $(x-c_1)\cdots(x-c_k)$, với $k$ số khác nhau. Hai nhân tử $x-c$ khác nhau thì không có mảnh nào chung, nên mỗi nhân tử có một phòng. Trong phòng của $x-c$, chỉ riêng nhân tử này đã đủ làm im, vậy ở đó một nhịp là nhân với $c$. Trong mỗi phòng chọn cơ sở nào cũng được. Gộp lại thì có một cơ sở gồm toàn vector riêng.

Giờ đến chiều ngược lại. Giả sử một cỗ máy có cơ sở gồm toàn vector riêng, và $c_1,\dots,c_k$ là các trị riêng khác nhau của chúng. Lấy tích của mọi $x-c_i$, mỗi nhân tử một lần. Cú đẩy nào trong cơ sở cũng gặp nhân tử của mình và im. Vậy cả máy im, và công thức ngắn nhất là ước của tích này. Một tích không có nhân tử lặp thì ước của nó cũng không có.

Thế là nhìn công thức mà biết được. Bà họa viên rút trong ngăn kéo ra năm tấm thẻ.

| Cỗ máy | Công thức ngắn nhất, tách thành nhân tử | Dễ chịu không? |
| --- | --- | --- |
| phép đổi chỗ | $(x-1)(x+1)$ | có |
| $(a,b)$ thành $(a,0)$ | $x\,(x-1)$ | có, với 0 và 1 |
| phép trượt $(a,b)$ thành $(a+b,b)$ | $(x-1)(x-1)$ | không, chỉ có một đường thẳng |
| $D$ ở mục 5.3: 2, 2, 3 trên đường chéo chính | $(x-2)(x-3)$ | có |
| $J$ ở mục 5.3: như $D$, thêm số 1 ở phía trên | $(x-2)(x-2)(x-3)$ | không |

Hai máy cuối có cùng đa thức đặc trưng, $(x-2)^2(x-3)$. Vậy đa thức đặc trưng không quyết định được. Một nhân tử đứng hai lần ở đó có khi vô hại, như với $D$. Đứng hai lần trong công thức ngắn nhất thì không.

![Hình 3. Ba cỗ máy trong bảng và phép quay một phần tư vòng, sẽ gặp ở phần sau. Trên trường số thực, mỗi máy giữ những đường thẳng này.](figs/03-vi.svg)

## Xuống tầng hầm

Nãy giờ Oliver cứ nhìn cái thang máy. Dưới tầng hầm có chiếc đồng hồ chỉ có hai giờ, 0 và 1, ai làm việc dưới ấy cũng phải đếm theo đồng hồ này. "Hai bác mà xuống đó," cậu nói, "thì mất một đường thẳng cho xem."

Giáo sư Abel cho rằng đi thang máy thì chẳng ai mất gì cả. Thế là mọi người cùng xuống xem. Trên đồng hồ hai giờ chỉ có ba cú đẩy khác vector 0.

| Cú đẩy | Sau một nhịp | Có ở lại đường thẳng của mình không? |
| --- | --- | --- |
| $(1,0)$ | $(0,1)$ | không |
| $(0,1)$ | $(1,0)$ | không |
| $(1,1)$ | $(1,1)$ | có, nhân với 1 |

Chỉ còn một đường thẳng. Trên đồng hồ hai giờ $1+1=0$, nên $-1$ cũng chính là 1. Ở đây hai mũ đối nhau cũng là hai mũ cùng số. Nhìn công thức cũng thấy thế. Trên đồng hồ hai giờ

$$x^2-1=(x+1)(x+1)$$

Một nhân tử đứng đó hai lần. Muốn tách cú đẩy như ban nãy cũng không được, vì phải chia cho 2, mà 2 là 0. Hai anh em vẫn cứ chuông reo là đổi mũ. Nhưng 5 là số lẻ, nên trên đồng hồ hai giờ nó là 1. Giờ mũ nào cũng số 1, và cả tầng hầm chẳng ai hay.

Oliver đã đúng, và giáo sư ngả mũ của chính mình chào cậu. Nói một ma trận "chéo hóa được" thì chưa đủ. Phải nói cả trường đang dùng.

![Hình 4. Ba cú đẩy trên đồng hồ hai giờ. Hai cú đổi chỗ cho nhau, chỉ có (1, 1) ở lại.](figs/04-vi.svg)

::: {.verse}
**Dưới tầng hầm**

| Dưới hầm chỉ có hai giờ,
| Một và trừ một ai ngờ giống nhau.
| Hai đường thẳng nhập, tìm lâu
| Chỉ còn có một, trên lầu vẫn hai.
:::

Ngược lại, tính trên đồng hồ thì có khi nào một cỗ máy lại có thêm đường thẳng không? Phép quay một phần tư vòng biến $(a,b)$ thành $(-b,a)$, có công thức $x^2+1$. Trên trường số thực không tách ra được nhân tử nào, và không đường thẳng nào đứng yên. Trên đồng hồ năm giờ thì $2\cdot2=4=-1$, nên 2 là một nghiệm, nghiệm kia là 3. Alice thử cú $(1,3)$. Sau một nhịp là $(-3,1)$, ở đó cũng là $(2,1)$. Mà hai lần $(1,3)$ là $(2,6)$, cũng bằng $(2,1)$. Trong bảng dưới đây, $i$ là số phức có $i^2=-1$.

| Trường | $x^2+1$ tách thành | Các đường thẳng mà phép quay giữ |
| --- | --- | --- |
| số thực | không tách được | không có |
| số phức | $(x-i)(x+i)$ | của $(1,-i)$ với $i$, của $(1,i)$ với $-i$ |
| đồng hồ 5 giờ | $(x-2)(x-3)$ | của $(1,3)$ với 2, của $(1,2)$ với 3 |
| đồng hồ 2 giờ | $(x+1)(x+1)$ | của $(1,1)$ với 1 |

Trên đồng hồ này, mỗi đường thẳng chỉ có năm điểm. Đường thẳng của $(1,3)$ gồm các bội $(0,0)$, $(1,3)$, $(2,1)$, $(3,4)$ và $(4,2)$, nên vẽ ra trông không giống một đường thẳng.

![Hình 5. Hai mươi lăm cú đẩy trên đồng hồ năm giờ. Số trong chấm cho biết phép quay nhân cú đẩy ấy với mấy.](figs/05-vi.svg)

## Có lặp hay không, khỏi cần tìm nghiệm

Công thức của một cỗ máy lớn có thể rất dài, nghiệm có thể rất khó tìm. Nhưng nhân tử có lặp hay không thì chẳng cần nghiệm cũng biết. Ta lấy đạo hàm $m'$ của công thức $m$, theo quy tắc $x^k$ thành $k\,x^{k-1}$. Trên đồng hồ, đây chỉ là quy tắc cho các hệ số, không có độ dốc nào cả. Quy tắc đạo hàm của tích ở đó vẫn đúng, cứ thử với các tích $x^i\cdot x^j$ thì thấy.

Cho $x-c$ là một nhân tử, tức là $m=(x-c)\,h$. Theo quy tắc đạo hàm của tích, $m'=h+(x-c)\,h'$. Tại $c$, giá trị của $m'$ là $h(c)$. Vậy $x-c$ cũng là nhân tử của $m'$ khi và chỉ khi trong $h$ vẫn còn nhân tử này, nghĩa là $x-c$ có mặt hai lần trong $m$. Với một nhân tử $p$ dài hơn mà không tách được nữa, phép tính cũng như vậy: từ $m=p\,h$ suy ra $m'=p'h+p\,h'$. Nếu $p$ có mặt hai lần thì $p$ là ước của $h$, nên cũng là ước của $m'$. Nếu $p$ chỉ có mặt một lần thì $p$ không là ước của $h$, cũng không là ước của $p'$, vì $p'$ ngắn hơn và khác 0. (Trên mọi trường dùng trong chương này, $p'$ luôn khác 0.) Khi đó $p$ không là ước của $m'$. Vậy chỉ cần tìm mảnh chung của $m$ và $m'$, mà việc đó thì phép chia liên tiếp ở mục 5.1 làm được.

Với $x^2-1$, đạo hàm là $2x$, không có mảnh nào chung. Dưới tầng hầm thì $2x$ bằng 0, mà công thức nào cũng là ước của 0. Vậy ở đó mảnh chung là cả $x^2-1$. Với phép trượt, $(x-1)^2$ có đạo hàm $2\,(x-1)$, mảnh chung là $x-1$. Phép thử này chỉ cho biết có nhân tử lặp hay không. Với phép quay trên trường số thực, chẳng tìm thấy gì lặp, mà vẫn không có đường thẳng nào, vì $x^2+1$ không tách được thành các nhân tử $x-c$.

## Con đường đã đi

![Hình 6. Hai câu hỏi dành cho công thức ngắn nhất. Câu nào cũng phải biết trường.](figs/06-vi.svg)

Cỗ máy dễ chịu là cỗ máy có công thức ngắn nhất tách được thành những nhân tử $x-c$ khác nhau, trên chính trường ta đang dùng để tính. Khi ấy trong mỗi phòng một nhịp là nhân với một số, và mười nhịp là nhân với lũy thừa bậc mười của số ấy.

Hai anh em lên lại tầng trên, và trên mũ lại là 1 và 5 như trước. Trên bàn còn hai tấm thẻ không đạt, phép trượt và $J$. Ở cả hai, chỉ vì một con số 1 nằm cạnh đường chéo chính mà hỏng hết. Oliver hỏi có cắt số 1 ấy đi được không. Mà cắt thì phải để ý điều gì?

## Bí mật toán học

> **Chéo hóa được.** Toán tử $T$ trên không gian hữu hạn chiều $V$ trên trường $F$ gọi là chéo hóa được nếu $V$ có một cơ sở gồm các vector riêng của $T$.
>
> **Định lý.** $T$ chéo hóa được trên $F$ khi và chỉ khi đa thức tối tiểu của $T$ là một tích
>
> $$m_T=(x-c_1)(x-c_2)\cdots(x-c_k)$$
>
> với các $c_i$ khác nhau trong $F$.
>
> **Cách thử nhân tử lặp.** Cho $c$ là một nghiệm của $m$ trong $F$. Khi đó $(x-c)^2$ là ước của $m$ khi và chỉ khi $m'(c)=0$.

Các số $c_i$ là các trị riêng của $T$, mỗi số chỉ viết một lần, dù phòng của số ấy lớn đến đâu. Cả hai điều kiện đều cần: trên trường số thực, $x^2+1$ không có nhân tử lặp nhưng cũng không tách được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Chéo hóa được | Hai mũ cùng số và hai mũ đối nhau | Trong mỗi phòng, một nhịp chỉ là nhân với một số |
| Các nhân tử $x-c$ khác nhau | Năm tấm thẻ trong ngăn kéo | Quyết định mà không cần vector riêng |
| Đa thức đặc trưng thì chưa đủ | $D$ và $J$ | Nhớ hỏi công thức ngắn nhất |
| Trường cũng quyết định | Hai anh em dưới tầng hầm | Viết tên trường bên cạnh ma trận |
| $m$ và $m'$ | $x^2-1$ và $2x$ | Tìm nhân tử lặp mà không cần nghiệm |

## Thử nghĩ xem

1. Ma trận $\begin{pmatrix}0&1\\4&0\end{pmatrix}$ có công thức $x^2-4$. Trên trường các phân số, máy giữ hai đường thẳng nào?
2. Một cỗ máy chạy ba nhịp cũng như chạy một nhịp, tức là $T^3=T$. Máy có chéo hóa được trên trường số thực không? Còn trên đồng hồ hai giờ?
3. Ba người ngồi quanh bàn tròn, cứ chuông reo là chuyền mũ sang cho người bên trái. Cỗ máy này có chéo hóa được trên trường số thực không? Trên trường số phức?

::: {.answers}
**Lời giải.** 1. $x^2-4=(x-2)(x+2)$. Cú đẩy $(1,2)$ thành $(2,4)$, gấp đôi. Cú đẩy $(1,-2)$ thành $(-2,4)$, tức là nhân với $-2$. Đó là hai đường thẳng phải tìm. 2. Công thức ngắn nhất là ước của $x^3-x=x(x-1)(x+1)$. Trên trường số thực, đó là ba nhân tử khác nhau, nên có. Trên đồng hồ hai giờ thì không phải lúc nào cũng được. Ở đó $x^3-x$ là $x(x+1)^2$, và phép đổi chỗ là một cỗ máy có $S^3=S$ mà không chéo hóa được. 3. Ba nhịp thì mũ ai về đầu nấy, công thức là $x^3-1=(x-1)(x^2+x+1)$. Nhân tử thứ hai không có nghiệm thực, nên trên trường số thực thì không. Đạo hàm $3x^2$ không có mảnh nào chung với $x^3-1$, nên trên trường số phức có ba nhân tử khác nhau, và máy chéo hóa được.
:::

## Ghi chú lịch sử

**Chàng kỹ sư và trường hữu hạn.** Camille Jordan học để làm kỹ sư, rồi làm kỹ sư thật, và phần lớn công trình nghiên cứu của ông ra đời trong những năm ấy. Năm 1870 ông cho in *Traité des substitutions et des équations algébriques*, cuốn sách đầu tiên về lý thuyết nhóm. Trong đó ông đưa mỗi ma trận về một dạng đơn giản, nhìn vào là biết ma trận còn cách dạng đường chéo bao xa. Ngày nay người ta thường học dạng này trên trường số phức trước. Còn Jordan viết trên một trường hữu hạn. Trong các trường loại này, đơn giản nhất là những chiếc đồng hồ có số giờ là số nguyên tố. Có vẻ ông không biết Karl Weierstrass đã có kết quả tương tự.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Marie Ennemond Camille Jordan", MacTutor History of Mathematics Archive.*
