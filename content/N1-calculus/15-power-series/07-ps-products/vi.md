---
title: Hai ngọn đèn, một ánh sáng
form: 2
quote: "Tôi đặt một ô cửa sổ. Họ giao tới vô số ô kính nhỏ, vậy mà lắp vào khung vẫn khít."
by: "Bác thợ kính, tay cầm thước gập"
---

Người xin tích là một bác thợ kính. Bác làm cửa sổ cho các cửa hiệu, và chiều rộng, chiều cao của cửa sổ tùy vào vạch mà khách chọn. Một ngọn đèn chỉ chiều rộng ở vạch $x$, một ngọn đèn khác chỉ chiều cao. Muốn mua kính, bác phải biết diện tích, tức chiều rộng nhân chiều cao, và bác muốn có một ngọn đèn duy nhất chỉ ra số ấy.

"Dễ thôi," Oliver nói. "Hai ngọn đèn, cùng một vạch, cứ nhân từng sợi bấc với nhau." Cậu thử ở vạch $0{,}5$ với hai ngọn đèn giống hệt ngọn đầu tiên, mọi nhãn bằng $1$. Mỗi ngọn chỉ $2$ gang, nên diện tích là $4$. Oliver nhân phần góp của hai sợi cùng số, $1\cdot1$, rồi $\frac12\cdot\frac12$, rồi $\frac14\cdot\frac14$ và cứ thế. Tổng của chúng là $1+\frac14+\frac1{16}+\cdots=\frac43$. Thiếu mất hai phần ba số kính.

## Cửa sổ ghép từ ô nhỏ

Alice vẽ cái cửa sổ ra. Chiều rộng của nó là một tổng, $1+\frac12+\frac14+\cdots$, nên cô kẻ những đường thẳng đứng, chia nó thành một ô rộng $1$, một ô rộng $\frac12$, một ô rộng $\frac14$ và cứ thế. Chiều cao cô cũng chia như vậy. Bây giờ sợi bấc nào của đèn thứ nhất cũng gặp đủ các sợi của đèn thứ hai, và mỗi cặp có một ô kính nhỏ. Oliver chỉ đếm những ô nằm trên đường từ góc này sang góc kia, sợi số $0$ với sợi số $0$, sợi số $1$ với sợi số $1$. Những ô còn lại bị bỏ quên cả.

![Hình 1. Cửa sổ ở vạch 0,5, rộng 2 và cao 2. Mỗi ô ứng với một cặp sợi bấc. Các ô cùng màu có cùng lũy thừa của x. Dải trắng là chỗ của các sợi sau số 4, ô ở đó mảnh quá nên không vẽ.](figs/01-vi.svg)

Làm sao cộng một bảng không có điểm cuối, cả về bên phải lẫn lên trên? Đi theo hàng thì chẳng bao giờ xong nổi một hàng. Nhưng các lũy thừa của $x$ chỉ ra một lối khác. Sợi số $k$ của đèn thứ nhất và sợi số $j$ của đèn thứ hai cho một ô có diện tích

$$a_kx^k\cdot b_jx^j=a_kb_j\,x^{k+j}.$$

Những cặp có cùng tổng $k+j=n$ thì có cùng lũy thừa $x^n$. Trong bảng, chúng nằm trên một đường xiên, cắt ngang lối mà Oliver đã đếm. Đường xiên nào cũng ngắn: đường số $n$ có $n+1$ ô. Vậy nhãn của đèn mới là

$$d_n=a_0b_n+a_1b_{n-1}+\cdots+a_nb_0.$$

![Hình 2. Các đường xiên. Đường số 3 gom bốn cặp sợi bấc có tổng hai số bằng 3.](figs/02-vi.svg)

Với hai ngọn đèn giống ngọn đầu tiên, tích hai nhãn nào cũng là $1$, nên $d_n$ chính là số ô trên đường xiên.

| Đường số | Số ô | Phần góp ở vạch 0,5 | Cộng dồn |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 2 | 1 | 2 |
| 2 | 3 | 3/4 | 2,75 |
| 3 | 4 | 1/2 | 3,25 |
| 4 | 5 | 5/16 | 3,5625 |
| 5 | 6 | 3/16 | 3,75 |

Tổng tiến về $4$, đúng số bác thợ kính cần. Mà các nhãn $1,2,3,4,\ldots$ thì ta đã gặp: chúng treo trên đèn độ dốc của ngọn đèn đầu tiên. Độ dốc của $\frac1{1-x}$ là $\frac1{(1-x)^2}$, và đó cũng là $\frac1{1-x}$ nhân với chính nó. Ở chuyện 3 ta lấy độ dốc mà có ngọn đèn này, còn bây giờ ta nhân.

::: {.verse}
**Đi xiên**

| Đi ngang chẳng hết một hàng,
| Leo lên theo cột lại càng thấy xa.
| Đường xiên đếm hết được mà:
| Một ô, kế đó hai, ba, bốn dần.
| Mỗi đường gộp lại một phần,
| Cặp nào cũng được một lần ghé qua.
:::

## Có mất ô nào không?

"Lỡ sót một ô thì sao?" bác thợ kính hỏi. Một ví dụ đẹp chưa đủ làm bác yên tâm. Cộng theo đường xiên và cộng theo khung cửa sổ là hai cách đi qua một bảng vô hạn, mà với tổng vô hạn thì thứ tự có khi làm đổi kết quả. Vậy hãy xem hai cách ấy chênh nhau những gì.

Lấy các sợi bấc đến số $N$ của cả hai đèn. Tích của chúng là diện tích một cửa sổ hữu hạn, một bảng vuông có các hàng và cột từ $0$ đến $N$. Các đường xiên từ $0$ đến $N$ chỉ lấp được một hình tam giác trong bảng ấy. Tam giác bỏ sót những ô nào của hình vuông? Những ô có $k+j>N$. Trong mỗi cặp như thế, ít nhất một trong hai số lớn hơn $\frac N2$.

Bây giờ cho vạch $x$ nằm trong cả hai vòng sáng. Ở đó, độ lớn của các phần góp trong mỗi đèn có tổng hữu hạn, gọi là $A$ cho đèn thứ nhất và $B$ cho đèn thứ hai. Nếu chỉ cộng độ lớn của các sợi sau số $\frac N2$ thì tổng nhỏ hơn. Gọi phần đuôi ấy là $r$ cho đèn thứ nhất và $s$ cho đèn thứ hai. Các ô có $k>\frac N2$ chỉ dùng phần đuôi của đèn thứ nhất, nên cộng lại nhiều nhất là $r\cdot B$. Các ô có $j>\frac N2$ cộng lại nhiều nhất là $A\cdot s$. Khi $N$ lớn lên, $r$ và $s$ tiến về $0$, còn $A$ và $B$ vẫn giữ nguyên. Vậy tam giác và hình vuông tiến về cùng một số, và số ấy là chiều rộng nhân chiều cao.

![Hình 3. Hình vuông của các sợi bấc đầu và tam giác của các đường xiên. Mỗi ô màu cam cần ít nhất một sợi bấc có số lớn hơn N/2, mà những sợi ấy góp rất ít, nên cả đám ô cam cộng lại vẫn nhỏ.](figs/03-vi.svg)

Vậy với đèn mới, vạch nào nằm trong cả hai vòng sáng cũng đọc được, và số đọc được đúng là tích. Bán kính của đèn mới ít nhất bằng bán kính nhỏ hơn trong hai bán kính. Đèn mới còn có thể soi xa hơn. Hãy nhân ngọn đèn đầu tiên với ngọn đèn chỉ có hai nhãn $1,-1$, tức đèn cho $1-x$. Các đường xiên cho $1,0,0,0,\ldots$: chỉ còn một sợi bấc, đứng ở vạch nào cũng đọc được đúng một gang, tuy ngọn đèn đầu tiên hết sáng ở vạch $1$.

| Đèn thứ nhất | Đèn thứ hai | Các nhãn của tích | Đèn cho ra |
|---|---|---|---|
| $1,1,1,1,\ldots$ | $1,1,1,1,\ldots$ | $1,2,3,4,\ldots$ | $\frac1{(1-x)^2}$ |
| $1,1,1,1,\ldots$ | $1,-1,1,-1,\ldots$ | $1,0,1,0,\ldots$ | $\frac1{1-x^2}$ |
| $1,1,1,1,\ldots$ | $0,1,\frac12,\frac13,\ldots$ | $0,1,\frac32,\frac{11}6,\ldots$ | diện tích dưới $\frac1{1-x}$ từ $0$ đến $x$, chia cho $1-x$ |
| $1,1,1,1,\ldots$ | $1,-1,0,0,\ldots$ | $1,0,0,0,\ldots$ | số $1$ |

Ở đây, các nhãn của tích luôn là các tổng cộng dồn của đèn thứ hai. Ở hàng thứ ba, đó là các tổng của $1+\frac12+\frac13+\cdots$.

Ngay trên vạch sơn thì quy tắc có thể hỏng. Với đèn có các nhãn $1,-\frac1{\sqrt2},\frac1{\sqrt3},-\frac1{\sqrt4},\ldots$, vạch $1$ đọc được, vì các phần góp đổi dấu luân phiên và nhỏ dần về $0$. Hãy nhân ngọn đèn ấy với chính nó, rồi nhìn đường số 3. Cả bốn ô đều mang dấu trừ, và độ lớn của chúng là

$$\frac1{\sqrt{1\cdot4}},\quad\frac1{\sqrt{2\cdot3}},\quad\frac1{\sqrt{3\cdot2}},\quad\frac1{\sqrt{4\cdot1}}.$$

Đó là $0{,}5$; $0{,}408$; $0{,}408$ và $0{,}5$, cộng lại chừng $1{,}82$. Hai số dưới mỗi dấu căn luôn có tổng $5$. Tích như thế lớn nhất khi hai số bằng nhau, vì $(2{,}5-t)(2{,}5+t)=2{,}5^2-t^2$. Vậy không ô nào nhỏ hơn $\frac1{2{,}5}=0{,}4$, và bốn ô cộng lại ít nhất là $1{,}6$.

Trên đường số $n$ có $n+1$ ô cùng dấu, và hai số dưới mỗi dấu căn có tổng $n+2$. Vậy không ô nào nhỏ hơn $\frac2{n+2}$, và cả đường có độ lớn ít nhất là $\frac{2n+2}{n+2}$, không bao giờ dưới $1$. Các phần góp của tích không tiến về $0$, và vạch $1$ tối. Trong chứng minh ta đã cần tổng của các *độ lớn* là hữu hạn, mà trên vạch sơn thì không ai hứa điều đó.

## Ngọn đèn xóa một ngọn đèn

Bác thợ kính cảm ơn rồi ra về. Nhưng Alice cứ nhìn mãi hàng cuối của bảng. Ở đó, tích của hai ngọn đèn chỉ còn là số $1$. "Đèn nào cũng xóa được như thế chứ?" cô hỏi. Nếu một ngọn đèn cho $g(x)$, cô muốn có ngọn đèn cho nghịch đảo $\frac1{g(x)}$. Để thử, bác giữ đèn lấy ba sợi bấc và treo lên chúng $1,-1,-1$, thành ngọn đèn cho $1-x-x^2$.

Gọi các nhãn chưa biết là $e_0,e_1,e_2,\ldots$. Tích phải bằng $1$, nên đường số $0$ phải cho $1$, còn mọi đường khác phải cho $0$. Trên đường số $n$ chỉ có ba ô đáng kể, vì chỉ có ba sợi bấc.

| Đường số | Điều phải đúng | Suy ra |
|---:|---|---|
| 0 | $e_0=1$ | $e_0=1$ |
| 1 | $e_1-e_0=0$ | $e_1=1$ |
| 2 | $e_2-e_1-e_0=0$ | $e_2=2$ |
| 3 | $e_3-e_2-e_1=0$ | $e_3=3$ |
| 4 | $e_4-e_3-e_2=0$ | $e_4=5$ |
| 5 | $e_5-e_4-e_3=0$ | $e_5=8$ |
| 6 | $e_6-e_5-e_4=0$ | $e_6=13$ |

Oliver đọc to cột cuối, và đến số $13$ thì cậu đặt bút xuống. "Đàn thỏ đây mà!" Trong một bài toán cổ, mỗi đôi thỏ tháng nào cũng đẻ thêm một đôi, còn đôi mới sinh thì phải đợi một tháng mới bắt đầu đẻ. Vậy số đôi tháng này bằng số đôi tháng trước cộng thêm số đôi mới, mà số đôi mới đúng bằng số đôi của tháng trước nữa. Các nhãn cũng thế: nhãn nào cũng bằng tổng hai nhãn đứng trước.

Đến đây mới chỉ là mong ước: *nếu* có ngọn đèn như vậy thì các nhãn phải là thế. Giờ thì kiểm tra. Mỗi nhãn nhiều nhất gấp đôi nhãn đứng trước, nên $e_n\le2^n$, và mọi vạch giữa $-\frac12$ và $\frac12$ đều đọc được. Ở đó ta được phép nhân ngọn đèn này với $1-x-x^2$ theo các đường xiên, và kết quả là $1$, vì ta đã chọn các nhãn cho đúng như thế. Vậy với những vạch này

$$\frac1{1-x-x^2}=1+x+2x^2+3x^3+5x^4+8x^5+\cdots$$

Ở vạch $0{,}01$, đàn thỏ hiện cả lên tường. Tại đó $1-x-x^2$ bằng $0{,}9899$, và

$$\frac1{0{,}9899}=1{,}01\,02\,03\,05\,08\,13\,21\,34\ldots$$

![Hình 4. Đường cong của đèn thỏ và vài sợi bấc đầu. Gần vạch 0,618, số 1 bị chia cho một số gần bằng không.](figs/04-vi.svg)

Vòng sáng thật ra còn rộng hơn một chút, tới tận vạch $\frac{\sqrt5-1}2$, khoảng $0{,}618$, nơi $1-x-x^2$ bằng $0$; điều này ta tạm tin. Với một ngọn đèn bất kỳ, ta vẫn làm được như thế, hết đường này đến đường khác, miễn là nhãn $b_0$ khác $0$, vì bước nào cũng phải chia cho $b_0$. Khi đó đèn mới bao giờ cũng có một vòng sáng, dù nhỏ. Điều này ta cũng tạm tin.

![Hình 5. Một ngọn đèn và ngọn đèn nghịch đảo. Vạch nào đọc được với cả hai đèn thì ở đó tích là 1.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Bảng các cặp được đọc theo đường xiên. Đọc xuôi thì được tích, đọc ngược thì được phân số.](figs/06-vi.svg)

Bác giữ đèn lau nốt vết muội trên kính. Cộng, nhân, chia, độ dốc và diện tích: tính với đèn gần giống như tính với đa thức, miễn là ở trong vòng sáng. Rồi bác lấy chiếc chìa khóa treo trên đinh xuống. Sau ngọn đèn có một căn phòng nhỏ mà bác chưa cho ai xem. Trong đó thơm mùi dầu và mùi bánh kếp, và trên bàn có một ngọn đèn gắn tay quay.

## Bí mật toán học

> Cho $f(x)=\sum a_nx^n$ có bán kính hội tụ $R_1$ và $g(x)=\sum b_nx^n$ có bán kính hội tụ $R_2$. Với $|x|<\min(R_1,R_2)$:
>
> $$f(x)\,g(x)=\sum_{n\ge0}d_nx^n,\qquad d_n=\sum_{k=0}^na_k\,b_{n-k}.$$
>
> Bán kính của tích ít nhất là $\min(R_1,R_2)$. Nếu $b_0\ne0$, các nhãn duy nhất có thể có của $\frac1g$ là $e_0=\frac1{b_0}$ và
>
> $$e_n=-\frac1{b_0}\sum_{k=1}^nb_k\,e_{n-k}\qquad(n\ge1).$$

Tổng cho $d_n$ chạy dọc một đường xiên: $k$ tăng từ $0$ đến $n$, còn $n-k$ giảm. Đó là tích Cauchy của một chương trước. Tích không phải là $\sum a_nb_nx^n$, nơi mỗi sợi bấc chỉ gặp sợi cùng số. Công thức thứ hai nói rằng đường số $n$ của $g\cdot\frac1g$ bằng $0$. Sau đó còn phải chứng tỏ chuỗi mới hội tụ ở gần $0$. Điều này đúng với mọi $g$ có $b_0\ne0$, nhưng ta mới chỉ chứng minh cho đàn thỏ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích | Cửa sổ ghép từ ô kính nhỏ | Thấy vì sao nhân từng sợi một là sai |
| Đường xiên | Những dòng ngắn qua một bảng vô hạn | Gom các ô cùng lũy thừa |
| Tam giác và hình vuông | Các ô dôi ra cộng lại vẫn nhỏ | Biết rằng không mất ô nào |
| Bán kính nhỏ hơn | Vạch phải nằm trong cả hai vòng sáng | Nói tích chắc chắn đúng ở đâu |
| Đèn nghịch đảo | Đường số $0$ cho $1$, các đường khác cho $0$ | Tìm chuỗi của một phân số |
| Đàn thỏ | $\frac1{0{,}9899}$ | Giấu cả một dãy số trong một phân số |

## Thử nghĩ xem

1. Hãy nhân đèn $1,1,1,1,\ldots$ với đèn $1,0,1,0,1,0,\ldots$. Sáu nhãn đầu tiên là gì?
2. Tìm ngọn đèn xóa $1-x+x^2$, đến sợi số $7$. Bạn nhận thấy điều gì?
3. Một ngọn đèn có bán kính $2$, một ngọn khác có bán kính $3$. Bạn biết gì về bán kính của tích?

::: {.answers}
**Lời giải.** 1. $1,1,2,2,3,3$: đường số $n$ đếm các số chẵn từ $0$ đến $n$. 2. Quy tắc là $e_n=e_{n-1}-e_{n-2}$, nên được $1,1,0,-1,-1,0,1,1$. Sau sáu nhãn, dãy lặp lại từ đầu. 3. Bán kính ít nhất là $2$. Nó có thể lớn hơn, nếu đèn thứ hai chữa được chỗ đã chặn vòng sáng của đèn thứ nhất.
:::

## Ghi chú lịch sử

**Những dòng thơ.** Khoảng năm 1150, học giả Hemchandra ở Ấn Độ đặt câu hỏi: có bao nhiêu dòng thơ dài đúng $n$ đơn vị, nếu âm tiết ngắn tính một đơn vị và âm tiết dài tính hai đơn vị? Một dòng thơ kết thúc bằng âm tiết ngắn hoặc âm tiết dài. Vậy chỉ cần cộng số dòng có $n-1$ đơn vị với số dòng có $n-2$ đơn vị. Đó chính là các nhãn trên ngọn đèn của chúng ta, sớm hơn đàn thỏ chừng năm mươi năm. Khoảng năm 1135, Gopala cũng đã nghiên cứu những con số này.

*Nguồn: "Hemchandra", MacTutor, Đại học St Andrews.*

**Đàn thỏ sau bức tường.** Đàn thỏ ở trong cuốn *Liber abaci* của Fibonacci, một cuốn sách có rất nhiều bài toán cho người đi buôn. Một người thả một đôi thỏ vào nơi có tường vây kín bốn phía. Mỗi tháng, mỗi đôi đẻ thêm một đôi mới, và đôi mới bắt đầu đẻ từ tháng thứ hai. Sau một năm có bao nhiêu đôi? Trong sách, số $1$ đầu tiên của dãy bị bỏ đi.

*Nguồn: "Leonardo Pisano Fibonacci", MacTutor, Đại học St Andrews.*
