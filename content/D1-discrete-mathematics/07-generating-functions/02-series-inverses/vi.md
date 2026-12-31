---
title: Sợi dây toàn số một
form: 2
quote: "Nhãn trông ngắn thế thôi chứ dài lắm. Xin đừng là ủi."
by: "Lời dặn khi giặt, bà thợ giặt khâu vào mép vải"
---

Trên nhãn ghi $\dfrac1{1-x}$, và Oliver lật mặt sau để tìm phần còn lại.

Không có phần còn lại nào. Mặt sau chỉ có một ít hồ dán. Vậy mà sợi dây khăn chạy qua cửa sổ, qua sân, qua con kênh rồi vào sương mù, kẹp nào cũng có thẻ, và thẻ nào cũng ghi số $1$. Bà thợ giặt đang ăn trưa nên chẳng hỏi ai được. Alice soi cái nhãn lên ánh sáng, còn Oliver đếm các số $1$ ra đến tận bờ kênh.

Làm sao năm ký hiệu trên một con tem lại nói hết được những gì treo trên một sợi dây dài vô tận?

## Sợi dây và bản sao

Trên chiếc đinh cạnh cửa sổ treo một cuộn dây thứ hai cùng loại. Alice chăng cuộn ấy ngay dưới dây thứ nhất, nhưng bắt đầu chậm một kẹp, để số $1$ đầu tiên của bản sao nằm ở kẹp số $1$. Đó là dây toàn số một nhân với $x$, vì $x$ đẩy mỗi tấm thẻ đi xa thêm một kẹp. Rồi cô lấy dây trên trừ dây dưới, từng kẹp một.

![Hình 1. Dây toàn số một, chính dây ấy treo chậm một kẹp, và phần còn lại khi lấy dây trên trừ dây dưới.](figs/01-vi.svg)

Ở kẹp số $1$ cô được $1-1=0$, ở kẹp số $2$ cũng thế, và ở mọi kẹp sau cũng thế, vì ngoài ấy dây nào cũng có số $1$. Chỉ kẹp số $0$ là không có bạn. Ở đó còn lại $1-0=1$. Gọi dây toàn số một là $S$ thì cả công việc vừa rồi gói trong một câu ngắn, $S-xS=1$. Dây trên là một lần $S$, dây dưới là $x$ lần $S$. Lấy một lần trừ đi $x$ lần thì còn $1-x$ lần $S$:

$$(1-x)\cdot S=1.$$

Vậy dây $1-x$, có $1$ ở kẹp số $0$, có $-1$ ở kẹp số $1$ và sau đó toàn số $0$, đã biến dây toàn số một thành dây $1$. (Thẻ ghi số âm cũng được. Bà thợ giặt dùng thẻ âm cho những món bà còn nợ.) Dây $B$ thỏa mãn $A\cdot B=1$ gọi là **nghịch đảo** của $A$, và viết là $\dfrac1A$. Cái nhãn nói đúng điều ấy: dây treo ở đây đem nhân với $1-x$ thì được $1$:

$$\frac1{1-x}=1+x+x^2+x^3+\cdots.$$

Dấu gạch phân số ở đây không phải là phép chia hai số, vì $x$ vẫn chỉ là một cái tên. Cũng như vậy, $\dfrac CA$ là dây mà nhân với $A$ thì được $C$. Dây ấy bằng $C$ nhân với nghịch đảo của $A$.

::: {.verse}
**Dây trừ dây**

| Một dây toàn số một,
| Dài khuất nẻo sương xa.
| Dây nữa y như thế,
| Treo chậm một kẹp ra.
|
| Kẹp bảy: một trừ một,
| Kẹp mười cũng một đôi.
| Có đôi thì trừ hết,
| Cứ thế đến chân trời.
|
| Chỉ còn bên cửa sổ
| Một tấm thẻ đầu tiên.
| Dây sau ra muộn quá,
| Nên thẻ ấy còn nguyên.
:::

## Chiếc kẹp ở trong bếp

Oliver mừng lắm, và lập tức muốn có một con tem cho mỗi sợi dây trong nhà. Cậu bắt đầu từ dây ngắn nhất, dây $x$, chỉ có một số $1$ ở kẹp số $1$. Cậu cần một dây $B$ sao cho $x\cdot B=1$. Chắc là dễ, cậu nghĩ, chỉ việc đẩy số $1$ từ kẹp số $1$ về kẹp số $0$ thôi mà.

Nhưng nhân với $x$ thì thẻ nào cũng bị đẩy ra xa cửa sổ thêm một kẹp. Muốn rơi đúng vào kẹp số $0$, tấm thẻ phải xuất phát từ một kẹp đứng trước đó. Oliver chạy vào bếp, giơ tấm thẻ lên khoảng không sau cửa sổ và hỏi xin một chiếc kẹp mang số $-1$. Bà thợ giặt đang ăn súp trong ấy. Bà nhìn chỗ cậu chỉ rồi bảo chỗ đó để lọ muối.

![Hình 2. Dây nào nhân với x cũng có số 0 ở kẹp số 0. Tấm thẻ muốn rơi vào đó thì phải xuất phát từ trong bếp.](figs/02-vi.svg)

Vậy $x$ không có nghịch đảo. Dây nào có số $0$ ở kẹp số $0$ cũng chịu chung số phận: ở kẹp số $0$ của tích chỉ có mỗi số hạng $a_0b_0$, mà $0\cdot b_0$ thì không bao giờ bằng $1$.

## Hết kẹp này đến kẹp sau

Thế nếu thẻ ở kẹp số $0$ khác $0$ thì sao? Giáo sư Abel đặt lên bàn một sợi dây mới, $1-x-x^2$. Dây này có nghịch đảo không?

Alice chưa biết. Cô gọi các thẻ của dây cần tìm là $b_0,b_1,b_2,\dots$ rồi xét tích ở từng kẹp một. Ở kẹp số $0$, tích phải bằng $1$, còn ở mọi kẹp khác phải bằng $0$.

| Kẹp | Tích ở kẹp này | Phải bằng | Vậy thẻ mới là |
|---:|---|---:|---|
| 0 | $1\cdot b_0$ | 1 | $b_0=1$ |
| 1 | $b_1-b_0$ | 0 | $b_1=b_0=1$ |
| 2 | $b_2-b_1-b_0$ | 0 | $b_2=1+1=2$ |
| 3 | $b_3-b_2-b_1$ | 0 | $b_3=2+1=3$ |
| 4 | $b_4-b_3-b_2$ | 0 | $b_4=3+2=5$ |

Từ kẹp số $2$ trở đi, hàng nào của bảng cũng nói cùng một điều: thẻ mới bằng tổng của hai thẻ đứng ngay trước. "Cổ tay áo của tớ đây mà!" Oliver kêu lên. Đúng là các con số của người lát đường trong Chương 6, đủ hết, và nhãn của chúng là $\dfrac1{1-x-x^2}$.

![Hình 3. Sợi dây cần tìm được điền dần từ cửa sổ trở ra. Mỗi thẻ mới chỉ cần đến những thẻ đã treo.](figs/03-vi.svg)

Cách làm này chẳng có gì riêng cho $1-x-x^2$. Lấy một dây bất kỳ có các thẻ $a_0,a_1,a_2,\dots$ với $a_0\ne0$. Ở kẹp số $0$ ta cần $a_0b_0=1$, vậy $b_0=\tfrac1{a_0}$. Ở mỗi kẹp số $n$ sau đó ta cần

$$a_0b_n+\underbrace{a_1b_{n-1}+\cdots+a_nb_0}_{\text{đến lúc này đã biết hết}}=0.$$

Trong đẳng thức này chỉ có một thẻ mới là $b_n$, và ta chia được cho $a_0$. Vậy lúc nào cũng tìm được $b_n$, và $b_n$ chỉ có một giá trị duy nhất. Ta có quy tắc: **một dây có nghịch đảo khi và chỉ khi thẻ ở kẹp số $0$ khác $0$, và nghịch đảo ấy là duy nhất.** Các thẻ mới có thể là phân số. Với $2-x$ thì chúng là $\tfrac12,\tfrac14,\tfrac18$ và cứ thế tiếp.

## Những sợi dây khác từ cùng một con tem

Từ một con tem ta làm được nhiều con khác. Hãy đặt $2x$ vào chỗ của $x$ trên nhãn. Làm vậy được, vì nếu cả trong dây lẫn trong bản sao, chỗ nào có $x$ ta cũng viết $2x$, thì vẫn những cặp ấy trừ hết cho nhau. Khi ấy $x^n$ thành $(2x)^n=2^nx^n$, và thẻ ở kẹp số $n$ thành $2^n$:

$$\frac1{1-2x}=1+2x+4x^2+8x^3+\cdots.$$

Chưa tin thì cứ thử lại. Trong tích với $1-2x$, kẹp số $n$ có $2^n-2\cdot2^{n-1}=0$, với mọi $n$ từ $1$ trở đi. Cũng như vậy, thay $2$ bằng một số $c$ bất kỳ thì được các thẻ $1,c,c^2,c^3,\dots$

| Đặt vào chỗ của $x$ | Nhãn | Các thẻ trên dây |
|---|---|---|
| $2x$ | $\dfrac1{1-2x}$ | $1,2,4,8,16,\dots$ |
| $-x$ | $\dfrac1{1+x}$ | $1,-1,1,-1,1,\dots$ |
| $x^2$ | $\dfrac1{1-x^2}$ | $1,0,1,0,1,\dots$ |

![Hình 4. Ba sợi dây sinh ra từ dây toàn số một: cứ mỗi kẹp lại gấp đôi, dấu đổi luân phiên, và cách một kẹp lại có số 0.](figs/04-vi.svg)

Oliver đặt $1+x$ vào chỗ của $x$, và hóa ra việc ấy không được phép. Trong $1+(1+x)+(1+x)^2+\cdots$, mỗi ngoặc đều bỏ một số $1$ vào kẹp số $0$. Thẻ ở đó sẽ phải là $1+1+1+\cdots$ không bao giờ dứt, mà chẳng có số nào như thế. Với $2x$ hay $x^2$ thì chuyện này không xảy ra, vì lũy thừa càng cao thì càng bắt đầu xa cửa sổ, nên kẹp số $n$ chỉ nhận được thẻ từ một số lũy thừa đầu tiên. Vậy với một dây ngoài dài vô tận như dây toàn số một, quy tắc là: ta được phép đặt một sợi dây vào chỗ của $x$ nếu thẻ ở kẹp số $0$ của dây đặt vào là $0$, còn nếu khác $0$ thì không được. Nếu dây ngoài có hạn thì tổng nào cũng có hạn, và đặt dây nào vào cũng được. Chẳng hạn, đặt $1+x$ vào chỗ của $x$ thì $1+x^2$ thành $1+(1+x)^2=2+2x+x^2$.

![Hình 5. Đặt 1 + x vào chỗ của x thì lũy thừa nào cũng thêm một số 1 vào kẹp số 0, và tổng không bao giờ dừng. Với 2x thì mỗi kẹp chỉ nhận từ một lũy thừa.](figs/05-vi.svg)

## Đồng hồ nước trên tường

Sau bữa trưa, người của sở nước đến đọc đồng hồ. Đồng hồ chỉ tổng lượng nước đã dùng từ hôm thứ Năm. Bà thợ giặt thì lại ghi sổ theo từng ngày. Trong năm ngày, bà dùng $3$, $1$, $4$, $1$ và $5$ thùng.

Alice treo năm con số ấy lên một sợi dây rồi nhân với dây toàn số một. Thẻ nào của dây thứ hai cũng là $1$, nên kẹp số $n$ của tích có $a_0\cdot1+a_1\cdot1+\cdots+a_n\cdot1$. Đó là tất cả những gì có từ đầu đến kẹp số $n$:

$$3,\quad 3+1=4,\quad 4+4=8,\quad 8+1=9,\quad 9+5=14.$$

Đồng hồ chỉ số $14$. **Chia một dây cho $1-x$ là lập các tổng dồn của dây ấy.** Nhân với $1-x$ thì gỡ các tổng ra trở lại, vì phép nhân ấy lấy mỗi thẻ trừ đi thẻ đứng ngay trước: $4-3=1$, $8-4=4$, $9-8=1$, $14-9=5$.

![Hình 6. Lượng nước mỗi ngày và tổng dồn trên đồng hồ. Chiều đi là chia cho 1 - x, chiều về là nhân.](figs/06-vi.svg)

Tiền nong cũng hay được ghi theo hai cách như vậy: tiền thu mỗi ngày và tiền đang có trong két.

## Áo ba màu

Dây toàn số một cũng có tổng dồn của nó. Đó là $1,2,3,4,\dots$, sợi dây của áo trắng và áo xanh. Làm lần nữa thì được $1,3,6,10,\dots$, và dây này ta cũng đã gặp, ở những gói hàng ban sáng. Viết bằng nhãn thì chúng là

$$\frac1{(1-x)^2}=1+2x+3x^2+4x^3+\cdots,\qquad\frac1{(1-x)^3}=1+3x+6x^2+10x^3+\cdots.$$

Không phải tình cờ. Mỗi màu cho một dây toàn số một, vì với mỗi cỡ thì chỉ có một bó toàn áo trắng, một bó toàn áo xanh, một bó toàn áo vàng. Phép nhân đếm số cách ghép các bó ấy lại. Vậy thẻ ở kẹp số $n$ của $\frac1{(1-x)^k}$ cho biết có bao nhiêu bó $n$ áo với $k$ màu, nếu ta chỉ để ý mỗi màu có mấy chiếc. Chương 2 đã đếm việc này bằng que: xếp $n$ chiếc áo thành một hàng rồi đặt $k-1$ cái que để ngăn các màu. Có $n+k-1$ chỗ, và ta chọn chỗ cho các que. Vậy thẻ ấy là

$$\binom{n+k-1}{k-1}.$$

Với $3$ áo và $3$ màu thì được $\binom52=10$, đúng là thẻ ở kẹp số $3$.

![Hình 7. Ba chiếc áo và hai cái que. Áo đứng trước que thứ nhất màu trắng, giữa hai que màu xanh, sau que thứ hai màu vàng. Có 10 cách xếp.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ một con tem đến nhiều con tem.](figs/08-vi.svg)

Oliver xin một chiếc áo mới có khâu nhãn $\dfrac1{1-x-x^2}$ ở cổ tay. Chiếc áo này mặc nhẹ hơn chiếc chép đầy số. Alice viết bên dưới:

::: {.verse}
**Vừa một con tem**

| Cả sợi dây số một
| Nằm vừa một con tem:
| Một, trên một trừ x,
| Chưa tin, cứ nhân xem.
|
| Thay x bằng hai x,
| Thẻ cứ thế gấp đôi.
| Thay bằng một cộng x,
| Kẹp đầu cộng không thôi.
|
| Dây x thì đành chịu,
| Không tem nào cho đâu:
| Thẻ cần treo trong bếp,
| Chỗ để muối từ lâu.
:::

Cái nhãn ở cổ tay áo nói hết mọi con số của người lát đường. Nhưng chính người lát đường lại muốn biết kẹp số $50$ treo số nào, mà ông chẳng muốn đi bộ qua ngần ấy chiếc kẹp đứng trước. Có thể đọc riêng một tấm thẻ ở tít ngoài xa, ngay từ cái nhãn không?

## Bí mật toán học

> **Nghịch đảo:** $B$ là nghịch đảo của $A$ nếu $A\cdot B=1$. Viết là $B=\dfrac1A$. Nghịch đảo tồn tại khi và chỉ khi $a_0\ne0$, và khi ấy là duy nhất:
>
> $$b_0=\frac1{a_0},\qquad b_n=-\frac{a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0}{a_0}\quad(n\ge1).$$
>
> **Chuỗi hình học (tổng của cấp số nhân vô hạn):** $\dfrac1{1-x}=1+x+x^2+\cdots$, và với mỗi số $c$, hệ số của $x^n$ trong $\dfrac1{1-cx}$ là $c^n$.
>
> **Tổng dồn:** hệ số của $x^n$ trong $\dfrac{A(x)}{1-x}$ là $a_0+a_1+\cdots+a_n$.
>
> **Lũy thừa:** với $k\ge1$, hệ số của $x^n$ trong $\dfrac1{(1-x)^k}$ là $\binom{n+k-1}{k-1}$.
>
> **Phép thế:** được phép thay $x$ bằng một chuỗi $G(x)$ nếu hệ số của $x^0$ trong $G(x)$ bằng $0$. Nếu chuỗi ngoài chỉ có hữu hạn số hạng thì thay bằng $G(x)$ nào cũng được.

Ở trường, ta học $1+x+x^2+\cdots=\frac1{1-x}$ với các số $x$ nằm giữa $-1$ và $1$. Ở đây không cần điều kiện ấy, vì ta không thay số nào vào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\frac1{1-x}$ | Dây trừ đi bản sao treo chậm một kẹp | Viết cả dây toàn số một lên một con tem |
| Nghịch đảo | Điền hết kẹp này đến kẹp sau | Gỡ lại một phép nhân |
| $a_0=0$ thì không có nghịch đảo | Kẹp số $-1$ sẽ nằm trong bếp | Biết khi nào không được chia |
| $\frac1{1-cx}$ | Thẻ sau gấp $c$ lần thẻ trước | Nhận ra các lũy thừa của một số |
| Chia cho $1-x$ | Đồng hồ nước | Cộng dồn mọi thứ từ đầu đến giờ |
| $\frac1{(1-x)^k}$ | Một hàng áo với $k-1$ cái que | Đếm các bó áo có $k$ màu |

## Thử nghĩ xem

1. Bốn kẹp đầu của $\dfrac1{1-3x}$ treo những số nào, và từ thẻ này sang thẻ sau theo quy tắc gì?
2. Trong các dây $5+x$, $x+x^2$ và $1-x^3$, dây nào có nghịch đảo?
3. Dây $\dfrac{1+x}{1-x}$ là dây tổng dồn của $1+x$. Các thẻ của nó là gì?

::: {.answers}
**Lời giải.** 1. Các thẻ là $1,3,9,27$. Thẻ sau gấp ba lần thẻ trước. 2. Dây thứ nhất và dây thứ ba, vì thẻ ở kẹp số $0$ của chúng là $5$ và $1$. Dây $x+x^2$ có số $0$ ở kẹp số $0$ nên không có nghịch đảo. 3. Dây $1+x$ có các thẻ $1,1,0,0,\dots$, nên các tổng dồn là $1,2,2,2,\dots$ Từ kẹp số $1$ trở đi không có gì thêm vào nữa.
:::

## Ghi chú lịch sử

**Euler chán phép chia.** Trong chương thứ tư của cuốn *Nhập môn giải tích các đại lượng vô hạn*, Leonhard Euler biến các phân số thành chuỗi vô hạn. Thoạt đầu ông chia hết lần này đến lần khác, như ta đặt tính chia trên giấy. Ông thấy cách ấy mệt mỏi. Rồi ông trình bày cách thứ hai. Ông viết một chuỗi với các chữ chưa biết ở chỗ của hệ số, nhân chuỗi ấy với mẫu số, rồi so sánh từng lũy thừa của biến ở hai vế. Khi mẫu số có ba số hạng, ông thấy mỗi hệ số tính được từ hai hệ số đứng trước. Alice cũng điền sợi dây có nhãn $\tfrac1{1-x-x^2}$ theo đúng cách ấy.

*Nguồn: L. Euler, "Introductio in analysin infinitorum", tập 1, Chương 4, bản dịch tiếng Anh của Ian Bruce.*
