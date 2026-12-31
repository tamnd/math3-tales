---
title: Cọng rơm trên bàn tròn
form: 2
quote: "Một buổi chiều bị thả, bị đẩy, bị lăn, rồi có ba người ghi lại. Ở nhà trong cái chổi yên hơn."
by: "Một cọng rơm"
---

"Một phần ba," cậu Oliver nói. "Một phần hai," cô bé Alice nói. "Một phần tư," bác thợ diều nói. Cả buổi chiều ba người thay phiên nhau, cùng một cọng rơm, cùng một cái bàn tròn, và không ai đếm sai.

Trên mặt bàn này có một hình tam giác vẽ bằng phấn. Ba cạnh bằng nhau, ba đỉnh nằm trên mép bàn. Bác thợ diều cần nó để chọn nan. Bác đặt một que ngang bàn. Phần của đường thẳng nằm trong hình tròn, nối hai điểm trên mép, gọi là một **dây cung**. Nếu dây cung ấy dài hơn cạnh tam giác thì bác dùng que cho diều lớn. Câu hỏi của buổi chiều là thế này: nếu một cọng rơm rơi ngang bàn mà không thiên vị gì, xác suất để dây cung của nó dài hơn cạnh tam giác là bao nhiêu?

Ai cũng đã rất cẩn thận để không có sự thiên vị nào lọt vào. Sao lại có ba câu trả lời?

![Hình 1. Bàn tròn nhìn từ trên xuống. Cọng rơm dài thì dài hơn cạnh tam giác, cọng ngắn thì không.](figs/01-vi.svg)

## Ba cách công bằng

Oliver nghĩ rằng cọng rơm cắt mép bàn ở hai chỗ. Vì vậy cậu xoay một cái chai ở giữa bàn, đánh dấu điểm trên mép mà cổ chai chỉ vào, rồi xoay lần nữa và đánh dấu điểm thứ hai. Sau đó cậu đặt cọng rơm qua hai điểm ấy.

Alice nghĩ rằng điều đáng kể là cọng rơm nằm cách tâm bao xa. Cô xoay chai một lần và đặt cây thước từ tâm ra mép theo hướng ấy. Cô chọn một chỗ trên thước, mọi chỗ đều có cơ hội như nhau. Ở chỗ đó cô đặt cọng rơm vuông góc với thước.

Bác thợ diều nghĩ rằng cọng rơm nào cũng có một điểm giữa. Bác nhắm mắt thả một hạt đậu lăng xuống bàn, thả đến khi hạt nằm lại trên bàn, mọi chỗ trên mặt bàn đều có cơ hội như nhau. Rồi bác đặt cọng rơm sao cho hạt đậu nằm đúng giữa dây cung.

| Ai | Chọn cái gì mà không thiên vị | Số cọng dài trong 300 |
|---|---|---:|
| Oliver | hai điểm trên mép bàn | 97 |
| Alice | một điểm trên cây thước | 155 |
| Bác thợ diều | một điểm trên mặt bàn | 75 |

"Vậy là hai trong ba người đã ăn gian mà không biết," Oliver nói. Nhưng không phải thế. Hãy xem từng cọng rơm.

## Khi nào cọng rơm dài?

Lấy nửa bề ngang cái bàn làm đơn vị, để bán kính bằng 1. Cọng rơm cách tâm một khoảng $d$ thì điểm giữa của dây cung nằm ở đó. Từ tâm đến một đầu dây cung là 1, nên theo định lý Pythagoras nửa dây cung dài $\sqrt{1-d^2}$, cả dây cung dài $2\sqrt{1-d^2}$. Càng gần tâm thì càng dài.

Các cạnh của tam giác cũng là dây cung. Chúng cách tâm $\frac12$, vì trong tam giác đều, tâm chia mỗi đường cao theo tỉ lệ $2:1$, và phần dài hơn chính là bán kính 1. Vậy cọng rơm dài khi và chỉ khi khoảng cách của nó nhỏ hơn $\frac12$. Bây giờ chỉ cần ba phép tính ngắn.

**Oliver.** Xoay cái bàn cho đến khi một đỉnh tam giác trùng với điểm thứ nhất của cậu. Hai đỉnh kia chia mép bàn thành ba cung bằng nhau. Cọng rơm dài hơn cạnh nếu điểm thứ hai rơi vào cung đối diện, tức là $\frac13$ mép bàn.

**Alice.** Cọng rơm dài nếu điểm của cô nằm ở nửa trong của cây thước. Đó là $\frac12$.

**Bác thợ diều.** Cọng rơm dài nếu hạt đậu nằm trong hình tròn bán kính $\frac12$ quanh tâm. Hình tròn ấy có diện tích $\pi\cdot\frac14$, mặt bàn có $\pi$. Đó là $\frac14$.

![Hình 2. Mỗi cách hỏi đến một phần khác: một cung, một đoạn thước, một hình tròn.](figs/02-vi.svg)

Vậy trong 300 cọng rơm, theo lý thuyết phải có chừng 100, 150 và 75 cọng dài, và số đếm được rất gần như thế. Ai cũng đúng với cách chọn của mình. Mấy chữ "không thiên vị" chưa nói là không thiên vị cái gì: các điểm trên mép, các chỗ trên thước hay các chỗ trên mặt bàn. Một câu hỏi về xác suất chỉ đủ khi đã nói rõ chọn bằng cách nào.

## Những vành tròn trên bàn

Alice vẫn chưa yên tâm. Con số của cô là khoảng cách đến tâm. Cọng rơm của bác thợ diều cũng có khoảng cách ấy. Hạt đậu rơi đều khắp mặt bàn, vậy sao các khoảng cách lại không đều nhau?

Cô vẽ những vành tròn trên bàn, mỗi vành rộng một phần mười. Phần trong cùng, từ 0 đến $0{,}1$, có diện tích $\pi\cdot0{,}01$. Vành từ $0{,}5$ đến $0{,}6$ có $\pi\cdot(0{,}36-0{,}25)=\pi\cdot0{,}11$. Bề rộng như nhau mà chỗ cho hạt đậu nhiều gấp mười một lần.

Một vành mỏng ở khoảng cách $r$ gần như một dải giấy có thể duỗi thẳng ra, dài $2\pi r$. Trên bàn, độ dày của xác suất ở đâu cũng là $\frac1\pi$, vì cả mặt bàn có diện tích $\pi$. Vậy khoảng cách có hàm mật độ

$$2\pi r\cdot\frac1\pi=2r,$$

bằng 0 ở tâm và bằng 2 ở mép. Xác suất để khoảng cách không quá $\frac12$ là diện tích dưới đường này, một tam giác, $\frac12\cdot\frac12\cdot1=\frac14$. Lại đúng câu trả lời của hạt đậu.

![Hình 3. Hai mảnh có cùng bước theo r và cùng bước theo góc. Ở ngoài rộng hơn, và hệ số diện tích là r.](figs/03-vi.svg)

Nói chung, ta mô tả một điểm bằng những con số khác, ở đây là khoảng cách $r$ và góc $\theta$ (chữ Hy Lạp "têta") thay cho $x$ và $y$. Một bước nhỏ theo $r$ và một bước nhỏ theo $\theta$ cắt ra một mảnh nhỏ của mặt phẳng. Mảnh vành từ $r_1$ đến $r_2$ chắn góc $\theta$, đo bằng radian, có diện tích

$$\tfrac12\theta\,(r_2^2-r_1^2)=\tfrac{r_1+r_2}2\cdot(r_2-r_1)\,\theta.$$

Đó là bước theo $r$ nhân với bước theo góc, rồi nhân với bán kính ở giữa. Vậy **hệ số diện tích** là $r$. Xác suất của mảnh ấy vẫn thế, gọi nó bằng tên nào cũng vậy. Vì thế nếu $f(x;\ y)$ là độ dày trên mặt phẳng thì độ dày của cặp khoảng cách và góc là $f(x;\ y)\cdot r$.

Với những con số mới khác cũng làm như vậy. Giả sử có người đo cái bàn này bằng nửa đơn vị, $u=2x$ và $v=2y$. Một ô vuông của các số mới, cạnh 1, thì theo số cũ chỉ là $\frac12$ nhân $\frac12$, nên diện tích chỉ bằng một phần tư, và xác suất cũng thế. Độ dày mới bằng độ dày cũ nhân với $\frac14$. Vậy ta **nhân** với diện tích cũ ứng với một đơn vị mới. Nhiều khi ta lại biết theo chiều kia: trong các số mới, diện tích nào cũng lớn gấp 4. Khi ấy ta **chia** cho 4, và kết quả vẫn thế.

Bây giờ ba phân phối của khoảng cách đứng cạnh nhau. Của Alice là phẳng, cao 1. Của bác thợ diều là $2d$. Của Oliver thì phải thêm một bước. Gọi $\alpha$ là góc giữa dây cung của cậu và đường nối tâm với một trong hai điểm. Góc này phân phối đều từ 0 đến góc vuông $\frac\pi2$, và khoảng cách là $\sin\alpha$. Vậy khoảng cách không quá $d$ khi $\alpha$ không quá $\arcsin d$, tức là góc có sin bằng $d$. Xác suất ấy là $\arcsin d$ chia cho $\frac\pi2$, bằng $\frac2\pi\arcsin d$. Với $d=\frac12$ thì góc là $\frac\pi6$, và lại ra $\frac13$. Hàm mật độ là hệ số góc của đường cong này, $\frac2{\pi\sqrt{1-d^2}}$. Về phía mép nó lên cao không giới hạn, nhưng diện tích bên dưới vẫn là 1, vì bằng $\frac2\pi\arcsin1$.

![Hình 4. Khoảng cách từ cọng rơm đến tâm theo ba cách. Các diện tích được tô là 1/3, 1/2 và 1/4.](figs/04-vi.svg)

::: {.verse}
**Ba cách đặt rơm**

| Người chấm hai chỗ mép,
| Người chọn trên thước dài,
| Người thả rơi hạt đậu,
| Ba cách, chẳng ai sai.
|
| Cọng nào rơi đúng nhất?
| Cái bàn cứ lặng thinh.
| Muốn đếm, xin nói trước
| Cách đặt rơm của mình.
:::

## Quanh cái cọc

Trên bãi cỏ sau nhà có một cái cọc cắm xuống đất. Diều của bác thợ diều được làm để đáp xuống đúng chỗ ấy, và chúng đáp có sai số. Sai số $X$ về phía đông và sai số $Y$ về phía bắc độc lập, cả hai đều có phân phối chuẩn, trung bình 0 và độ lệch chuẩn 1 (tính bằng bước chân). Độ dày là tích của hai ngọn đồi ở Chương 6:

$$\frac1{\sqrt{2\pi}}e^{-x^2/2}\cdot\frac1{\sqrt{2\pi}}e^{-y^2/2}=\frac1{2\pi}e^{-(x^2+y^2)/2}.$$

Độ dày lớn nhất ở ngay cái cọc. "Vậy phần lớn nằm sát cọc," Oliver nói, và cậu tìm trên bản đồ ghi hai trăm lần đáp của bác. Cách cọc không quá một phần mười bước, cậu chỉ thấy một lần.

Với các con số mới, $x^2+y^2$ là $r^2$, và hệ số diện tích là $r$. Độ dày theo khoảng cách và góc là

$$\frac1{2\pi}\cdot r\,e^{-r^2/2}.$$

Góc $\theta$ không có mặt trong đó, và vùng là một hình chữ nhật, mọi khoảng cách đi với mọi góc. Đây là tích của phân phối của góc, vốn phẳng, và phân phối của khoảng cách, $r\,e^{-r^2/2}$. Vậy khoảng cách và hướng độc lập. Hàm mật độ của khoảng cách bằng 0 ở cọc, vì các vành ở đó nhỏ quá. Nó lớn nhất ở $r=1$, nơi hệ số góc $(1-r^2)\,e^{-r^2/2}$ bằng 0.

Vì $r\,e^{-r^2/2}$ là hệ số góc của $-e^{-r^2/2}$, nên xác suất để khoảng cách không quá $r$ là $1-e^{-r^2/2}$. Trong vòng một phần mười bước là $0{,}005$, trong vòng một bước là $0{,}39$, trong vòng hai bước là $0{,}86$. Nếu chỉ được nhìn vào một mảnh cỏ nhỏ thì nên nhìn ngay ở cọc, nơi độ dày lớn nhất. Nhưng khoảng cách hay gặp nhất lại là chừng một bước, vì vành cỏ ở đó đủ chỗ cho rất nhiều mảnh như thế.

![Hình 5. Hai trăm lần đáp. Chúng dày nhất ở cọc, nhưng 119 lần ở cách cọc hơn một bước.](figs/05-vi.svg)

| Số bước tính từ cọc | Lý thuyết, trong 200 lần | Số lần trong hình 5 |
|---|---:|---:|
| 0 đến nửa bước | 24 | 22 |
| nửa bước đến 1 | 55 | 59 |
| 1 đến một bước rưỡi | 56 | 56 |
| một bước rưỡi đến 2 | 38 | 36 |
| hơn 2 | 27 | 27 |

Máy tính dùng điều này theo chiều ngược lại. Máy chọn một số phân phối đều từ 0 đến 1, chẳng hạn $0{,}39$, rồi hỏi đường cong $1-e^{-r^2/2}$ có độ cao ấy ở khoảng cách nào. Đó là $r=1$. Với $0{,}86$ thì được $r=2$. Rồi máy chọn thêm một góc phân phối đều. Điểm ứng với chúng có hai tọa độ, và đó là hai biến chuẩn tắc độc lập.

## Con đường đã đi

![Hình 6. Từ ba câu trả lời đến một hệ số diện tích.](figs/06-vi.svg)

Các chỗ đáp quanh cọc làm thành một đám mây tròn. Trong ngăn kéo, bác thợ diều còn giữ một danh sách điểm khác, chẳng tròn chút nào. Bác làm mỗi con diều cao đúng bằng người sẽ thả nó, và rất nhiều lần một người cha cùng con trai đã lớn đến đo một lượt. Oliver đã thấy đám mây này có hình quả trứng. Cậu cũng đã có ý kiến về cách đọc nó, và sẵn sàng cược một tuần rửa bát. Nếu người cha rất cao, thì người con chừng cao bao nhiêu?

## Bí mật toán học

> **Đổi biến:** cho $(X;\ Y)$ có hàm mật độ $f$, và cho $x=x(u;\,v)$, $y=y(u;\,v)$ mô tả mỗi điểm của mặt phẳng bằng đúng một cặp $(u;\ v)$ (trừ một tập có diện tích 0), trơn theo cả hai chiều. Khi ấy $(U;\ V)$ có hàm mật độ
>
> $$\begin{gathered}g(u;\,v)=f\bigl(x(u;\,v);\,y(u;\,v)\bigr)\cdot\lvert J\rvert,\\J=\frac{\partial x}{\partial u}\frac{\partial y}{\partial v}-\frac{\partial x}{\partial v}\frac{\partial y}{\partial u}.\end{gathered}$$
>
> **Khoảng cách và góc:** với $x=r\cos\theta$, $y=r\sin\theta$ thì $\lvert J\rvert=r$.
>
> **Quanh cái cọc:** với hai biến chuẩn tắc độc lập $X$ và $Y$, khoảng cách $R$ và góc $\Theta$ độc lập, $\Theta$ phân phối đều từ 0 đến $2\pi$, và
>
> $$P(R\le r)=1-e^{-r^2/2}\qquad(r\ge0).$$

Dấu $\frac{\partial x}{\partial u}$ là hệ số góc của $x$ khi chỉ có $u$ thay đổi còn $v$ đứng yên. $J$ là định thức của bốn hệ số góc và gọi là định thức Jacobi. Với $r$ và $\theta$ nó bằng $\cos\theta\cdot r\cos\theta+r\sin\theta\cdot\sin\theta=r$. Chứng minh của phát biểu đầu nằm ở tập giải tích nhiều biến (N2), còn định thức thì ở tập đại số tuyến tính (A1). Chữ hoa $\Theta$ là góc khi xem như biến ngẫu nhiên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chọn bằng cách nào | Cái chai, cây thước, hạt đậu | Hỏi cho đủ trước khi trả lời |
| Khoảng cách của cọng rơm | $2\sqrt{1-d^2}$, dài nếu $d<\frac12$ | Đưa ba cách về một con số |
| Hệ số diện tích $r$ | Những vành rộng như nhau | Từ $x$ và $y$ sang khoảng cách và góc |
| Hệ số khác | Cái bàn đo bằng nửa đơn vị | Nhân với diện tích cũ của một đơn vị mới |
| Quanh cái cọc | Dày nhất ở cọc, mà hầu như không con diều nào nằm đó | Đừng lẫn độ dày với xác suất |

## Thử nghĩ xem

1. Theo từng cách, xác suất để dây cung ngắn hơn bán kính là bao nhiêu?
2. Cho $X$ và $Y$ có hàm mật độ $f(x;\ y)$, lấy $u=x$ và $s=x+y$ làm các số mới. Hệ số diện tích là gì, và công thức nói gì khi $X$ và $Y$ độc lập?
3. Người phụ việc của bác thợ diều muốn chọn một điểm phân phối đều trên bàn. Anh chọn góc phân phối đều từ 0 đến $2\pi$ và khoảng cách phân phối đều từ 0 đến 1. Chỗ nào có quá nhiều điểm, và anh phải sửa thế nào?

::: {.answers}
**Lời giải.** 1. $2\sqrt{1-d^2}<1$ nghĩa là $d>\frac{\sqrt3}2\approx0{,}866$. Oliver: điểm thứ hai phải cách điểm thứ nhất không quá một phần sáu mép bàn về phía này hoặc phía kia, được $\frac13$. Alice: $1-0{,}866\approx0{,}13$. Bác thợ diều: $1-\frac34=\frac14$. 2. Ở đây $x=u$ và $y=s-u$, nên $J=1\cdot1-0\cdot(-1)=1$. Hàm mật độ của cặp là $f(u;\ s-u)$. Nếu hai số độc lập thì đó là $f_X(u)\,f_Y(s-u)$, và hàm mật độ biên của $s$ chính là tích chập ở câu chuyện thứ tư. 3. Gần tâm có quá nhiều điểm. Khoảng cách phải có hàm mật độ $2r$, tức là $P(R\le r)=r^2$. Anh chọn một số phân phối đều từ 0 đến 1 rồi lấy căn bậc hai.
:::

## Ghi chú lịch sử

**Rơm chổi trên sàn nhà.** Năm 1889, Joseph Bertrand đặt câu hỏi về cọng rơm, với đường thẳng và hình tròn, rồi đưa ra ba câu trả lời $\frac12$, $\frac13$ và $\frac14$ để cho thấy câu hỏi chưa được đặt đúng. Năm 1973, nhà vật lý Edwin Jaynes đáp rằng có thể đặt đúng được. Nếu có người ném cọng rơm từ xa mà không nhắm vào hình tròn, thì phân phối phải giữ nguyên khi ta dời hình tròn đi một chút hay làm nó nhỏ lại. Chỉ một phân phối của khoảng cách làm được điều đó, phân phối đều, với câu trả lời $\frac12$. Ông cũng thử cùng Charles Tyler. Họ đứng thẳng, ném rơm chổi xuống một hình tròn năm inch trên sàn, và 128 lần ném khớp với phân phối đều. Vậy với những cọng rơm ném như thế, cách chọn của Alice là đúng.

*Nguồn: E. T. Jaynes, "The Well-Posed Problem", Foundations of Physics 3, 1973, trang 477 đến 493.*
