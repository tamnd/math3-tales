---
title: Chiếc đồng hồ cái gì cũng đúng, trừ giờ
form: 2
quote: "Hỏi tôi tuần trăng, con nước hay thứ mấy trong tuần đều được. Không hiểu sao ai cũng chỉ thích hỏi giờ."
by: "Chiếc đồng hồ, kim vẫn chỉ số ba"
---

Giáo sư Abel có một chiếc đồng hồ cái gì cũng biết, chỉ không biết mấy giờ. Nó biết hôm nay thứ mấy, trăng đã bao nhiêu tuổi, và khi nào nước lên ở một bến cảng mà cả nhà chưa ai từng đến. Đồng hồ chỉ có một kim, phải lên dây thì kim mới chạy. Nhiều năm rồi không ai lên dây, nên cái kim cứ đứng ở số ba. Mỗi khi muốn biết giờ, giáo sư kính cẩn nhìn chiếc đồng hồ một cái, rồi rút đồng hồ quả quýt ra xem.

Tay quay để lên dây nằm ở mặt sau, bên cạnh gắn một tấm biển đồng. Người thợ ngày xưa ghi lên đó cách kim chạy: *Đầu kim đi vuông góc với kim. Nếu cứ đi thẳng thì trong một giờ nó đi được một quãng bằng chiều dài của kim.* Có thêm một mũi tên nhỏ chỉ chiều quay, và là chiều ngược. Thảo nào chẳng ai hỏi giờ chiếc đồng hồ này.

Một buổi tối, còn một giờ mười hai phút nữa thì giáo sư phải ra khỏi nhà để đi giảng bài. Ông vặn tay quay cho kim chạy, rồi nhờ Oliver lấy phấn đánh dấu chỗ đầu kim sẽ đến đúng lúc ông phải đi. Oliver đo, tính, rồi đánh một dấu chéo. Dấu ấy nằm trên giấy dán tường, cách chiếc đồng hồ một đoạn.

## Một bước và nhiều bước

Tấm biển cho biết tốc độ ở mỗi chỗ, mà đã có tốc độ thì Oliver biết phải làm gì. Cậu đặt tâm mặt đồng hồ ở $(0;\ 0)$, đầu kim ở $(1;\ 0)$, nghĩa là lấy chiều dài của kim làm $1$. Nếu đầu kim ở $(x;\ y)$ thì mũi tên vuông góc với kim là $(-y;\ x)$. Dùng dấu phẩy trên để chỉ tốc độ, tấm biển viết thành

$$\mathbf x'=A\mathbf x\qquad\text{với}\qquad A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

Lúc bắt đầu, tốc độ ấy là $(0;\ 1)$, hướng thẳng lên. Oliver cứ thế đi suốt $1{,}2$ giờ và tới $(1;\ 1{,}2)$. Muốn với tới dấu phấn của cậu, kim phải dài thêm hơn một nửa.

![Hình 1. Chiếc đồng hồ cổ và tấm biển đồng. Đầu kim đi vuông góc với kim. Dấu phấn của Oliver nằm trên tường.](figs/01-vi.svg)

Tốc độ cậu dùng chỉ đúng vào khoảnh khắc đầu, sau đó là sai, vì kim quay và mũi tên phải quay theo. Cô bé Alice, nãy giờ đứng xem, lau dấu phấn đi, bước một bước ngắn hơn, nhìn lại tấm biển, rồi mới bước tiếp. Sau một bước dài $h$, điểm $\mathbf x$ đến $\mathbf x+hA\mathbf x$. Gọi $I$ là ma trận đơn vị, ma trận không làm gì thay đổi, thì chỗ đến là $(I+hA)\mathbf x$. Vậy $n$ bước bằng nhau là nhân với ma trận ấy $n$ lần.

| Số bước | Mỗi bước dài | Đầu kim | Kim phải dài |
|---:|---:|---:|---:|
| 1 | 72 phút | (1,000; 1,200) | 1,562 |
| 2 | 36 phút | (0,640; 1,200) | 1,360 |
| 4 | 18 phút | (0,468; 1,092) | 1,188 |
| 12 | 6 phút | (0,389; 0,988) | 1,062 |
| 72 | 1 phút | (0,366; 0,941) | 1,010 |

![Hình 2. Cùng một khoảng thời gian, đi 1, 2, 4 và 12 bước. Dấu xanh là chỗ đúng. Bước ngắn thì đường đi nằm sát đường tròn.](figs/02-vi.svg)

Các hàng trong bảng tiến dần đến một điểm, và đằng sau các hàng ấy, các ma trận tiến dần đến một ma trận. Ma trận vuông $A$ nào, thời gian $t$ nào cũng vậy. Ma trận ở cuối con đường ấy gọi là **hàm mũ ma trận**, viết là $e^{tA}$:

$$\Bigl(I+\frac tnA\Bigr)^n\longrightarrow e^{tA}\qquad\text{khi }n\text{ tăng mãi}.$$

Gọi như vậy vì các số bình thường cũng làm thế. Với một số $x$, tích $\bigl(1+\frac xn\bigr)^n$ tiến dần đến $e^x$. Lấy $x=-0{,}3$ và $n=1000$ thì được đúng số $0{,}9997^{1000}$ của câu chuyện trước. Và đây chính là chiếc máy ta mong có khi khách đông, mỗi người một điểm xuất phát. Ma trận này chẳng cần biết điểm xuất phát. Nếu trạng thái tuân theo $\mathbf x'=A\mathbf x$ thì sau thời gian $t$ nó là $e^{tA}\mathbf x(0)$, cho dù $\mathbf x(0)$ là gì.

## Đi mãi không có bước cuối

Nhưng chẳng ai bước được vô số bước trước giờ giảng bài. Alice bèn nhân các dấu ngoặc ra xem bên trong có gì. Hai bước thì được

$$\Bigl(I+\frac t2A\Bigr)^2=I+tA+\frac{t^2}4A^2.$$

Với $n$ bước, phần đầu $I+tA$ không đổi. Muốn có $A^2$ thì phải chọn hai trong $n$ dấu ngoặc. Có $\frac{n(n-1)}2$ cách chọn, mỗi cách góp $\frac{t^2}{n^2}A^2$. Khi $n$ lớn, tất cả cộng lại gần đúng bằng $\frac12t^2A^2$. Với $A^3$ thì lấy lần lượt ba dấu ngoặc, có $n(n-1)(n-2)$ cách. Nhưng ba dấu ngoặc có thể lấy theo $1\cdot2\cdot3=6$ thứ tự, mà thứ tự nào cũng là ba dấu ngoặc ấy. Vậy số đứng trước tiến đến $\frac16$, và với $A^4$ là $\frac1{24}$, dưới mẫu là $1\cdot2\cdot3\cdot4$. Càng nhiều bước, ta càng đến gần

$$e^{tA}=I+tA+\frac{t^2}2A^2+\frac{t^3}6A^3+\frac{t^4}{24}A^4+\cdots$$

Tổng này có đúng như tấm biển đòi hỏi không? Hãy nghĩ đến một hình vuông cạnh $t$. Khi $t$ tăng một chút, hình vuông có thêm hai dải mỏng ở hai cạnh, mỗi dải dài $t$. Vậy $t^2$ tăng với tốc độ $2t$, còn $\frac{t^2}2$ tăng với tốc độ $t$. Hình lập phương thì có thêm ba lớp mỏng ở ba mặt, nên $t^3$ tăng với tốc độ $3t^2$, còn $\frac{t^3}6$ với tốc độ $\frac{t^2}2$. Cứ thế, tốc độ của mỗi số hạng bằng $A$ nhân với số hạng đứng trước, và tốc độ của cả tổng bằng $A$ nhân với cả tổng. Đó đúng là điều mà $\mathbf x'=A\mathbf x$ yêu cầu. Ở thời điểm $0$ chỉ có số hạng $I$, và kim ở đúng chỗ ban đầu.

Với chiếc đồng hồ, các số hạng là những mũi tên. Ma trận $A$ quay mũi tên sang trái một góc vuông. Mũi tên đầu là chính cái kim. Mũi tên thứ hai đi lên, dài $1{,}2$. Mũi tên thứ ba sang trái $0{,}72$, thứ tư đi xuống $0{,}288$, thứ năm sang phải $0{,}086$. Mũi tên thứ sáu chỉ dài $0{,}02$, không viên phấn nào vẽ nổi.

![Hình 3. Các số hạng đặt nối đuôi nhau. Mỗi mũi tên rẽ một góc vuông. Mũi tên thứ sáu khó mà nhìn ra. Điểm cuối nằm sát đường tròn.](figs/03-vi.svg)

::: {.verse}
**Đi mãi không thôi**

| Rẽ ngang, rồi lại rẽ ngang,
| Bước sau, sau nữa, lại càng ngắn đi.
| Bước mười bé tí ti ti,
| Đem soi kính lúp, còn gì nữa đâu?
| Khoe rằng: "Tớ bước còn lâu,
| Nghìn năm chưa thấy bước sau cùng mà!"
| Nối vào đo thử, xem ra
| Hơn ba một chút, chỉ là thế thôi.
:::

Tất cả các bước cộng lại dài gấp $3{,}32$ lần cái kim. Ma trận nào, thời gian nào cũng vậy. Các lũy thừa của $tA$ cũng có thể lớn lên, nhưng từ số hạng này sang số hạng sau chỉ lớn gấp nhiều nhất một số lần cố định. Còn dưới mẫu, bước thứ mười nhân thêm $10$, bước thứ một trăm nhân thêm $100$, nên cuối cùng mẫu số thắng. Vì thế tổng bao giờ cũng tới một chỗ xác định. Ở đây chỗ ấy là $(0{,}362;\ 0{,}932)$, và Alice đánh dấu phấn của mình vào đó, trên mặt kính.

Cosin và sin của $t$ là hai tọa độ của một điểm xuất phát từ $(1;\ 0)$ và đi một quãng dài $t$ dọc theo đường tròn bán kính $1$. Đầu kim ở đây đi đúng như thế. Vậy các số hạng sang phải, sang trái cộng lại thành cosin của $t$, các số hạng lên, xuống cộng lại thành sin. Vậy với ma trận $A$ này

$$e^{tA}=\begin{pmatrix}\cos t&-\sin t\\\sin t&\cos t\end{pmatrix}.$$

Đây là một phép quay, và phép quay giữ nguyên chiều dài của kim. Đầu kim đi hết một vòng mất $6{,}28$ giờ.

## Đồng hồ nhảy khi chưa ai vặn

Trong lúc đó Oliver tìm thấy phím $e^x$ trên máy tính bỏ túi. Một ma trận có bốn số, nên cậu đề nghị bấm phím ấy bốn lần rồi đi ăn tối. Giáo sư bảo cậu hãy thử với thời gian $0$ trước đã.

Ở thời điểm $0$, cả bốn số của $tA$ đều bằng $0$, mà $e^0=1$. Vậy ma trận của Oliver là

$$\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$

Nó đưa $(1;\ 0)$ đến $(1;\ 1)$. Chưa ai vặn đồng hồ mà kim đã nhảy lên và dài ra. Ma trận đúng ở thời điểm $0$ là $I$. Lũy thừa của $A$ là tích của các ma trận, mà trong một tích như thế, chẳng số nào chịu lo riêng việc của mình.

![Hình 4. Thời gian là 0. Với ma trận đúng, kim vẫn chỉ số ba. Với cách bấm phím của Oliver, kim nhảy.](figs/04-vi.svg)

Có một trường hợp được phép bấm phím. Nếu $D$ chỉ có số trên đường chéo chính thì lũy thừa của $D$ tính riêng từng số. Vậy ở chỗ nào trên đường chéo chính $D$ có $\lambda$ thì $e^{tD}$ có $e^{\lambda t}$, còn các số $0$ bên ngoài vẫn là $0$.

## Trà cho mọi vị khách

Trường hợp ấy giúp được nhiều trường hợp khác. Hãy lấy hai bình trà nối với nhau bằng thanh đồng của bà Clara làm đèn. Với ma trận của hai bình

$$A=\begin{pmatrix}-0{,}15&0{,}15\\0{,}15&-0{,}15\end{pmatrix}$$

mũi tên $(1;\ 1)$ là vector riêng ứng với trị riêng $0$, còn $(1;\ -1)$ ứng với $-0{,}3$. Xếp hai mũi tên thành hai cột của ma trận $P$, đặt các trị riêng vào ma trận đường chéo $D$. (Đây là $P$ và $D$ của Chương 8, không dính gì đến đồng xu hay cây cầu.) Khi ấy $A=PDP^{-1}$, và ta đọc từ phải sang: $P^{-1}$ tách trạng thái thành hai phần, $D$ lo riêng từng phần, $P$ ghép các phần lại. Trong $A^2=PDP^{-1}PDP^{-1}$, phần ở giữa triệt tiêu, còn lại $PD^2P^{-1}$, và số hạng nào trong tổng cũng thế. Vậy trong $e^{tA}$ chỉ có $D$ đổi thành $e^{tD}$. Với năm phút thì $e^{-0{,}3\cdot5}\approx0{,}223$, và trà đi như sau:

$$\begin{pmatrix}80\\20\end{pmatrix}\;\xrightarrow{P^{-1}}\;\begin{pmatrix}50\\30\end{pmatrix}\;\xrightarrow{e^{5D}}\;\begin{pmatrix}50\\6{,}7\end{pmatrix}\;\xrightarrow{P}\;\begin{pmatrix}56{,}7\\43{,}3\end{pmatrix}.$$

Nhân cả ba bước lại thì được một ma trận:

$$e^{tA}=P\,e^{tD}\,P^{-1}\qquad\text{và với bàn trà}\qquad e^{5A}\approx\begin{pmatrix}0{,}612&0{,}388\\0{,}388&0{,}612\end{pmatrix}.$$

Đó là ma trận của lúc 5 phút, dùng chung cho mọi vị khách. Đọc một hàng: sau năm phút, nhiệt độ bình thứ nhất gồm $0{,}612$ nhiệt độ ban đầu của chính nó và $0{,}388$ nhiệt độ ban đầu của bình kia. Vị khách sau mang đến $90$ và $10$ độ, Alice chỉ phải nhân một lần: $58{,}9$ và $41{,}1$.

![Hình 5. Năm phút viết thành một ma trận. Lúc ấy nhiệt độ mỗi bình là pha trộn hai nhiệt độ ban đầu.](figs/05-vi.svg)

Có những ma trận không đủ vector riêng để lập $P$. Hãy lấy chiếc xe đẩy trà lăn trên sàn nhẵn, không ai đẩy. Vị trí $x$ và vận tốc $v$ của xe thỏa mãn $x'=v$ và $v'=0$. Khi ấy

$$A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad A^2=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad e^{tA}=I+tA=\begin{pmatrix}1&t\\0&1\end{pmatrix}.$$

Tổng dừng lại sau hai số hạng, và nó nói một điều người bồi bàn nào cũng biết: vị trí mới bằng vị trí cũ cộng với $t$ lần vận tốc. Tổng ấy không cần đến vector riêng, nên ma trận vuông nào cũng dùng được.

## Tay quay vặn được cả hai chiều

Một giờ rồi mười hai phút cũng bằng mười hai phút rồi một giờ, và đều là $1{,}2$ giờ. Nói bằng ma trận thì

$$e^{sA}\,e^{tA}=e^{(s+t)A}.$$

Bây giờ cho $s$ bằng $-t$. Hai khoảng thời gian triệt tiêu, còn lại $e^{0A}=I$. Vậy $e^{tA}$ lúc nào cũng có ma trận nghịch đảo, tức ma trận gỡ lại việc nó đã làm (Chương 3), đó là $e^{-tA}$: vặn tay quay ngược lại đúng chừng ấy thời gian. Nhờ thế có thể hỏi trà về chuyện đã qua. Nếu hai bình $80$ và $20$ độ của bà Clara đã đứng đó được một phút thì lúc đầu chúng phải là $90{,}5$ và $9{,}5$ độ.

Nhưng khi có hai ma trận khác nhau thì phải cẩn thận. Đồng hồ có bức tranh bến cảng của nó, vẽ trên một tấm cao su, với hai tay quay nhỏ để kéo. Tay quay $A$ đẩy mỗi điểm sang ngang, càng ở cao càng nhanh, $x'=y$. Tay quay $B$ đẩy điểm lên trên, càng ở bên phải càng nhanh, $y'=x$. Ngọn hải đăng ở $(1;\ 1)$, và vặn một vòng ứng với thời gian $1$.

| Oliver làm gì | Hải đăng đi đến đâu |
|---|---|
| $B$ trước, $A$ sau | (1; 1), (1; 2), (3; 2) |
| $A$ trước, $B$ sau | (1; 1), (2; 1), (2; 3) |
| Cả hai cùng một lúc | (1; 1), đi thẳng tới (2,72; 2,72) |

![Hình 6. Bến cảng lúc đầu, và sau ba cách vặn cùng hai tay quay ấy. Chấm tròn là ngọn hải đăng.](figs/06-vi.svg)

Ở hàng cuối, tốc độ tại $(1;\ 1)$ là $(1;\ 1)$. Vậy hải đăng giữ nguyên hướng, và sau thời gian $1$ thì được nhân với $e\approx2{,}72$.

Với các số thì $e^{a+b}=e^ae^b$. Với ma trận, điều đó chỉ chắc chắn khi $AB=BA$. Trong $e^Ae^B$, thừa số bên phải làm trước, nên đây là hàng đầu của bảng, và chữ $A$ nào cũng đứng bên trái chữ $B$. Nhưng $(A+B)^2$ là $A^2+AB+BA+B^2$, ở đó có cả hai thứ tự. Chỉ khi đổi thứ tự không ảnh hưởng gì thì ta mới được xếp lại, mà ở đây thì có ảnh hưởng.

## Con đường đã đi

![Hình 7. Từ tấm biển đồng đến mọi thời điểm.](figs/07-vi.svg)

Alice lau tấm biển và thấy dưới lớp bụi có mấy dòng chữ.

::: {.verse}
**Mặt sau đồng hồ**

| Tôi dạy kim cách bước,
| Chẳng nói bước về đâu.
| Ai hỏi từng li một
| Sẽ tới, dẫu còn lâu.
|
| Vặn lui, về chốn cũ,
| Vặn tới, giờ cộng vào.
| Còn hai tay quay nọ,
| Nhớ vặn trước tay nào.
:::

Giáo sư quay lại lấy mũ. Đầu kim nằm ngay dưới dấu phấn, và ông đi giảng bài đúng giờ.

Oliver ở lại với cái tay quay. Thời gian nào cũng đặt vào ma trận được, nên cậu đặt hẳn một năm. Kim đồng hồ vẫn còn quay. Trà đứng ở $50$ độ và không nhúc nhích nữa. Chiếc xe đẩy đã sang tận nước ngoài. Làm sao nhìn vào ma trận, trước khi vặn tay quay, mà biết được thứ gì rồi sẽ trở về chỗ yên?

## Bí mật toán học

> **Hàm mũ ma trận:** với ma trận vuông $A$ và số $t$, $e^{tA}=\sum_{k=0}^{\infty}\dfrac{t^k}{k!}A^k$. Tổng này có giới hạn với mọi $A$ và mọi $t$, và $\bigl(I+\frac tnA\bigr)^n$ cũng có giới hạn ấy.
>
> **Dùng để làm gì:** nghiệm duy nhất của $\mathbf x'=A\mathbf x$ với điểm xuất phát $\mathbf x(0)=\mathbf x_0$ là $\mathbf x(t)=e^{tA}\mathbf x_0$.
>
> **Các quy tắc:** $e^{0A}=I$, $e^{sA}e^{tA}=e^{(s+t)A}$ và $(e^{tA})^{-1}=e^{-tA}$. Nếu $AB=BA$ thì $e^{A+B}=e^Ae^B$.
>
> **Khi có đủ vector riêng:** nếu $A=PDP^{-1}$ và $D$ là ma trận đường chéo thì $e^{tA}=Pe^{tD}P^{-1}$, và trên đường chéo chính của $e^{tD}$ là các số $e^{\lambda_it}$.

Dấu $\sum$ nghĩa là cộng các số hạng ứng với $k=0,1,2$ và cứ thế tiếp tục. Số $k!$ là $1\cdot2\cdots k$, quy ước $0!=1$, còn $A^0$ là $I$. Vì sao chỉ có một nghiệm? Lấy một nghiệm bất kỳ, từ trạng thái ở thời điểm $t$ quay ngược lại đúng $t$, ta được $e^{-tA}\mathbf x(t)$. Hai tốc độ khử nhau, nên biểu thức này không bao giờ đổi và luôn bằng điểm xuất phát $\mathbf x_0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $(I+\frac tnA)^n\to e^{tA}$ | Những bước ngắn nằm sát đường tròn | Đi từ tốc độ đến trạng thái |
| Chuỗi | Những mũi tên vừa rẽ vừa ngắn lại | Tính $e^{tA}$, kể cả khi thiếu vector riêng |
| $e^{tA}\mathbf x_0$ | Một bảng chung cho lúc 5 phút | Đưa mọi điểm xuất phát đến cùng một thời điểm |
| $Pe^{tD}P^{-1}$ | Chỉ bấm phím trên đường chéo chính | Tính một lần cho mọi thời điểm |
| $e^{-tA}$ | Tay quay vặn ngược | Trở về lúc trước |
| $e^{A+B}$ | Bến cảng và hai tay quay | Nhớ rằng đổi thứ tự có thể đổi kết quả |

## Thử nghĩ xem

1. Alice có ma trận $e^{5A}$ của bàn trà. Làm sao cô tính được lúc 10 phút mà không cần đến chữ $e$?
2. Nếu mọi số trong $A$ đều bằng $0$ thì $e^{tA}$ là gì? Chiếc đồng hồ như thế chạy ra sao?
3. Với kim đồng hồ, có thời gian $t>0$ nào để $e^{tA}=I$ không? Với bàn trà thì sao?

::: {.answers}
**Lời giải.** 1. Cô nhân $e^{5A}$ với chính nó, vì các khoảng thời gian cộng lại với nhau. Trong kết quả có $0{,}525$ và $0{,}475$, và từ $80$ và $20$ độ ta được $51{,}5$ và $48{,}5$. 2. Đó là $I$ với mọi $t$. Mọi tốc độ đều bằng $0$, nên kim đứng yên. 3. Với kim thì có: sau $6{,}28$ giờ kim về đúng chỗ ban đầu. Với trà thì không. Độ chênh cứ nhỏ dần, không bao giờ lớn trở lại.
:::

## Ghi chú lịch sử

**Sáu tháng đi từng bước nhỏ.** Bà Nicole-Reine Lepaute là vợ một người thợ đồng hồ ở Paris, và cuốn sách năm 1755 của ông có những bảng về con lắc do bà tính. Tháng 6 năm 1757, Jérôme Lalande nhờ bà giúp tính ngày trở lại của sao chổi Halley. Suốt sáu tháng họ tính "từ sáng đến tối, có khi cả trong bữa ăn": khoảng cách từ sao Mộc và sao Thổ đến sao chổi, riêng cho từng độ trên đường đi, trong 150 năm. Tháng 11 năm 1758 họ có kết quả: giữa tháng 4 năm 1759. Sao chổi đến gần Mặt Trời nhất vào ngày 13 tháng 4. Clairaut, người vạch ra cách tính, không ghi tên bà trong danh sách những người giúp mình. Cũng như Alice, bà đi từ chỗ này sang chỗ kế tiếp bằng những bước ngắn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Nicole-Reine Etable de Labrière Lepaute", MacTutor.*

**Năm mươi chín số hạng và một dấu sai.** Năm 1978, Cleve Moler và Charles Van Loan so sánh mười chín cách tính $e^A$, và gọi tất cả là những cách đáng ngờ. Trong một ví dụ, hai ông cộng các số hạng của tổng trên một máy tính chỉ giữ ít chữ số. Phải cộng $59$ số hạng, và hai trong bốn số của kết quả ra sai dấu, vì trên đường đi có những số hơn một triệu phải triệt tiêu lẫn nhau. Với những ma trận lớn, người ta dùng $e^{sA}e^{tA}=e^{(s+t)A}$: lấy một khoảng thời gian thật ngắn, khi đó chỉ cần ít số hạng, rồi gấp đôi nó hết lần này đến lần khác.

*Nguồn: C. Moler và C. Van Loan, "Nineteen Dubious Ways to Compute the Exponential of a Matrix, Twenty-Five Years Later", SIAM Review 45, 2003.*
