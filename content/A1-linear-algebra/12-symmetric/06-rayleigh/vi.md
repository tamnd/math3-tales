---
title: Đi tìm phương mạnh nhất
form: 2
---

Cả hai mươi tư mũi tên đều bảo mình đã thắng. Alice vẽ chúng lên một tấm đất sét tròn, từ tâm ra đến mép, như mặt chiếc đồng hồ có quá nhiều giờ. Rồi ông Frederick nắm lấy tấm đất mà kéo. Nó thành hình bầu dục. Mỗi điểm $\mathbf x$ chạy đến $A\mathbf x$, với ma trận

$$A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$$

và mũi tên nào cũng dài ra, cũng nghĩ mình mạnh nhất. Có mũi dài ra thật nhiều. Có mũi bị kéo lệch sang bên, và lấy thế làm hãnh diện.

![Hình 1. Tấm đất trước và sau khi kéo. Các mũi tên cam và xanh vẫn nằm trên đường thẳng cũ. Mọi mũi khác đều bị xoay đi.](figs/01-vi.svg)

::: {.verse}
**Các mũi tên cãi nhau**

| Mũi thứ nhất: "Tôi thắng!"
| Mũi thứ hai: "Tôi cơ!"
| Cãi từ khi còn sáng
| Đến lúc trời tối mờ.
|
| "Tôi dài nhất cả bọn!"
| "Thì trước cậu đã dài!"
| "Còn tôi xoay nhiều nhất!"
| "Xoay thì ăn thua ai?"
|
| "Thắng là gì đã nhé?"
| Alice hỏi một câu.
| Hai mươi tư mũi nhọn
| Đều im lặng cúi đầu.
:::

Tìm được vector riêng thì phân xử xong ngay, và các giá trị riêng thì tính được. Nhưng với ma trận một triệu hàng, chỉ để biết ai thắng mà phải tính như thế thì quá tốn công. Có thể tìm phương mạnh nhất bằng một cuộc thi không?

## Luật của cuộc thi

Oliver được cử làm trọng tài, và cậu cần chấm cho mỗi mũi tên một con số. Lấy độ dài sau khi kéo thì không được. Mũi tên bị đẩy sang bên cũng dài ra, nhưng đâu phải vì thế mà mạnh hơn theo phương của chính nó. Vậy cậu chỉ tính xem mũi tên đi được bao xa dọc theo đường thẳng của mình. Muốn thế, cậu lấy bóng của $A\mathbf x$ trên đường thẳng của $\mathbf x$, và tích vô hướng $\mathbf x\cdot A\mathbf x$ cho biết cái bóng ấy.

Có một mũi tên ra thi mà đội chiếc mũ chóp thật cao. Nó dài gấp đôi các bạn, còn con số thì lớn gấp bốn: $12$ chứ không phải $3$. Đó không phải là sức mạnh, đó là cái mũ. Vì vậy trọng tài chia cho bình phương độ dài, tức là $\mathbf x\cdot\mathbf x$:

$$R(\mathbf x)=\frac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$$

Số này gọi là **thương Rayleigh**. Nó chỉ phụ thuộc vào phương. Nếu $\mathbf x$ là vector riêng thì $A\mathbf x=\lambda\mathbf x$, và số điểm đúng bằng giá trị riêng $\lambda$.

![Hình 2. Cách trọng tài đo. Mũi tên (1; 0) chạy đến (3; 1). Chỉ tính phần nằm dọc theo đường thẳng của nó, và phần ấy bằng 3.](figs/02-vi.svg)

## Trận hòa không phải là hòa

Oliver thử mũi tên chỉ sang phải, được $3$. Cậu thử mũi tên chỉ lên trên, lại được $3$. Đó là hai số trên đường chéo của $A$. Thế là cậu tuyên bố hòa và định đi ăn trưa. Các mũi tên đứng giữa hai mũi ấy đồng loạt la lên.

| Mũi tên | $\mathbf x\cdot A\mathbf x$ | $\mathbf x\cdot\mathbf x$ | Điểm $R$ |
|---|---|---|---|
| $(1;0)$ | $3$ | $1$ | $3$ |
| $(1;1)$ | $8$ | $2$ | $4$ |
| $(0;1)$ | $3$ | $1$ | $3$ |
| $(1;-1)$ | $4$ | $2$ | $2$ |

![Hình 3. Điểm của mọi hướng, đi hết một vòng. Có hai đỉnh ở mức 4 và hai đáy ở mức 2.](figs/03-vi.svg)

Giữa hai mũi tên bằng điểm nhau lại có mũi giỏi nhất, còn ở phía bên kia là mũi kém nhất. Hình vẽ còn cho thấy có đến hai nhà vô địch. Họ đứng quay lưng vào nhau, ở $45$ độ và $225$ độ. Hai mũi tên ngược hướng nằm trên cùng một đường thẳng nên luôn bằng điểm. Người thắng là một phương, không phải một mũi tên.

## Vì sao vector riêng phải thắng

Mũi thắng $(1;1)$ là vector riêng, mũi thua $(1;-1)$ cũng vậy. Không phải tình cờ. Giả sử cú kéo đưa một mũi tên lệch sang một bên. Khi ấy hãy xoay mũi tên một chút về phía đó. Đường thẳng dùng để đo giờ nằm thuận hơn, và vì ma trận đối xứng nên lực kéo dọc theo đường ấy cũng tăng thêm đúng bằng chừng đó. Vậy mũi tên lúc trước chưa phải là giỏi nhất. Chỉ mũi tên nào không bị đưa lệch sang bên nào mới không thể khá hơn theo cách này, và mũi tên như thế là vector riêng.

Nhìn vào các bóng cũng thấy điều đó. Ma trận đối xứng có các vector riêng vuông góc với nhau. Một mũi tên dài $1$ có bóng trên hai phương ấy là $u$ và $v$. Theo định lý Pythagoras, $u^2+v^2=1$, và số điểm là

$$R=\lambda_1u^2+\lambda_2v^2$$

Vậy $u^2$ và $v^2$ là hai phần góp lại thành một đơn vị, còn số điểm là trung bình của hai giá trị riêng, tính theo hai phần ấy. Trung bình thì không bao giờ vượt quá số lớn nhất, cũng không thấp hơn số nhỏ nhất. Ở đây, mọi số điểm đều nằm giữa $2$ và $4$.

![Hình 4. Bốn mũi tên và các phần của chúng. Phần theo vector riêng thứ nhất càng nhiều thì điểm càng gần 4.](figs/04-vi.svg)

Không thi thố gì thì điều này vẫn có ích. Các số trên đường chéo của $A$ là điểm của những mũi tên nằm dọc các trục. Vậy số nào trong đó cũng nằm giữa giá trị riêng nhỏ nhất và giá trị riêng lớn nhất, nhìn qua là biết.

## Lệch khỏi đỉnh một chút

Phải ngắm trúng người thắng đến mức nào? Oliver chỉ bằng ngón cái, còn giáo sư Abel đo xem cậu lệch bao nhiêu.

| Lệch khỏi người thắng (độ) | Điểm | Còn thiếu so với $4$ |
|---|---|---|
| $0$ | $4$ | $0$ |
| $5$ | $3{,}985$ | $0{,}015$ |
| $10$ | $3{,}940$ | $0{,}060$ |
| $20$ | $3{,}766$ | $0{,}234$ |

Lệch gấp đôi thì mất chừng gấp bốn. Sai số của điểm tỉ lệ với bình phương sai số của phương, vì ngay tại chỗ cao nhất thì đỉnh nào cũng bằng phẳng. Do đó, chỉ cần đoán phương tương đối đúng là đã có một giá trị riêng khá chính xác.

Các kỹ sư sống nhờ điều này. Lấy ba chiếc xe đứng thành hàng giữa hai bức tường, khoảng nào cũng có một lò xo. Ma trận của chúng chính là ma trận có các định thức con chính $2$, $3$ và $4$. Khi ba xe dao động, giá trị riêng nhỏ nhất ứng với kiểu dao động chậm nhất. Kiểu ấy trông thế nào? Không cần biết thật đúng. Hãy đoán xem mỗi xe đi bao xa rồi tính điểm:

| Đoán cho ba chiếc xe | Điểm |
|---|---|
| $(1;1;1)$: ba xe đi xa bằng nhau | $2/3\approx0{,}667$ |
| $(2;3;2)$: xe giữa đi xa hơn | $10/17\approx0{,}588$ |
| dao động thật $(1;\sqrt2;1)$ | $2-\sqrt2\approx0{,}586$ |

![Hình 5. Ba phỏng đoán về dao động chậm nhất. Chiều cao mũi tên cho biết xe đi sang phải bao xa. Phỏng đoán nào cũng cho một số không nhỏ hơn số đúng.](figs/05-vi.svg)

Phỏng đoán thứ hai thì trẻ con cũng nghĩ ra được, vậy mà chỉ sai chưa tới một phần hai trăm. Ta còn luôn biết sai về phía nào. Không số điểm nào thấp hơn giá trị riêng nhỏ nhất, nên trong hai phỏng đoán, số nhỏ hơn là số tốt hơn. Người ta cũng ước lượng như thế để biết một cây cầu sẽ đung đưa chậm đến đâu, từ khi cầu còn chưa xây.

## Ai về nhì?

Mũi tên đứng cạnh người thắng được $3{,}9$ điểm và đòi huy chương bạc. Trọng tài không cho. Nó được từng ấy điểm chỉ vì đứng sát người thắng. Hạng nhì thuộc về mũi tên giỏi nhất trong số những mũi **vuông góc** với người thắng. Trên tấm đất chỉ còn phương $(1;-1)$, được $2$ điểm. Trong không gian thì có cả một vòng tròn mũi tên vuông góc với mũi thứ nhất, và cuộc thi bắt đầu lại trên vòng tròn ấy. Mũi thắng ở đó là vector riêng thứ hai. Vector riêng thứ ba thì vuông góc với cả hai.

Còn một cách khác để tìm tất cả các trục. Đừng đi tìm phương, hãy xoay chính ma trận. Chọn hai trục rồi xoay chúng, như đã xoay tờ giấy bên dưới quả trứng, cho đến khi số nằm ngoài đường chéo của hai trục ấy bằng $0$. Rồi chọn hai trục khác. Đó là **phương pháp Jacobi**.

![Hình 6. Hai lần xoay cho một ma trận ba hàng. Tổng bình phương các số màu cam giảm từ 6 xuống 4 rồi xuống 0, còn các giá trị riêng 4, 1 và 1 ở lại trên đường chéo.](figs/06-vi.svg)

Ở đây hai lần xoay là đủ. Nói chung, một lần xoay sau có thể làm hỏng số $0$ đã có. Nhưng lần xoay nào cũng làm giảm tổng bình phương các số ngoài đường chéo, và sau vài vòng thì phần còn lại chẳng đáng kể.

## Cuộc thi cần tấm đất công bằng

Oliver muốn dùng luật này ở mọi nơi, và thử với $\begin{pmatrix}1&4\\0&1\end{pmatrix}$. Ma trận này chỉ có một giá trị riêng là $1$. Thế mà mũi tên $(1;1)$ thắng với $3$ điểm, rồi chạy đến $(5;1)$, lệch hẳn khỏi đường thẳng của mình. Sao nó không thể khá hơn khi xoay về phía $(5;1)$? Trong số điểm, mũi tên có mặt hai lần: một lần là đường thẳng dùng để đo, một lần là mũi tên bị kéo. Với ma trận đối xứng, khi xoay thì cả hai cùng được lợi như nhau. Ở đây, bên này được bao nhiêu thì bên kia mất đúng bấy nhiêu. Vậy lập luận trên cần ma trận đối xứng. Không có điều kiện ấy, người thắng chưa chắc là vector riêng.

![Hình 7. Bên trái: với ma trận đối xứng, người thắng giữ nguyên phương. Bên phải: ma trận không đối xứng, mũi tên cao điểm nhất đã bị xoay đi.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ luật của cuộc thi đến tất cả các trục.](figs/08-vi.svg)

Vậy là có thể tìm phương mạnh nhất bằng cách đi hỏi, mà cũng không cần hỏi thật đúng. Alice viết kết quả lên mặt sau tấm đất, nơi không mũi tên nào đọc được.

::: {.verse}
**Quán quân**

| Quán quân cứ thẳng mà đi,
| Chỉ dài thêm chứ hướng thì y nguyên.
| Kẻ thua ngả cả về bên
| Quán quân đứng đó, nghiêng thêm một phần.
| Ngắm sai một chút, chẳng cần
| Lo chi, con số vẫn gần thế thôi.
| Hạng nhì không ở kề ngôi,
| Mà vuông góc, ở một nơi riêng mình.
:::

Tấm đất vào lò, cùng hai mươi tư mũi tên, và cuối cùng thì mũi nào cũng cứng như nhau. Trên bàn còn lại hai chiếc chìa khóa, một sợi dây, một hộp trứng và viên bi. Ông Frederick đẩy cả sang cho Alice và Oliver rồi đi rửa tay. Trong chương này hai đứa đã tính rất nhiều. Còn với hai chiếc chìa khóa và một sợi dây, có thể biết được gì về các trục?

## Bí mật toán học

> Cho $A$ là ma trận thực đối xứng cỡ $n\times n$ có các giá trị riêng $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_n$ và các vector riêng $\mathbf q_1,\dots,\mathbf q_n$ dài $1$, đôi một vuông góc. Với $\mathbf x\ne\mathbf 0$, **thương Rayleigh** là
> $$R(\mathbf x)=\frac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$$
>
> 1. Nếu $\mathbf x$ dài $1$ và $u_i=\mathbf q_i\cdot\mathbf x$ thì $R(\mathbf x)=\lambda_1u_1^2+\dots+\lambda_nu_n^2$ với $u_1^2+\dots+u_n^2=1$.
> 2. Vì vậy $\lambda_n\le R(\mathbf x)\le\lambda_1$. Giá trị lớn nhất là $R(\mathbf q_1)=\lambda_1$, giá trị nhỏ nhất là $R(\mathbf q_n)=\lambda_n$.
> 3. Trong các $\mathbf x$ vuông góc với $\mathbf q_1$, giá trị lớn nhất là $\lambda_2$, và cứ thế tiếp tục.
> 4. Nếu $\mathbf x$ lệch một góc nhỏ $\varepsilon$ so với vector riêng $\mathbf q_i$ thì $R(\mathbf x)$ khác $\lambda_i$ nhiều nhất là $(\lambda_1-\lambda_n)\sin^2\varepsilon$.

Dấu $\ge$ nghĩa là "lớn hơn hoặc bằng", và các giá trị riêng được xếp từ lớn đến nhỏ. Chữ $\varepsilon$ chỉ một góc nhỏ. Sin của góc ấy được bình phương, và đó chính là đỉnh bằng phẳng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thương Rayleigh | Đi được bao xa dọc đường thẳng của mình, không tính cái mũ | Chấm cho mỗi phương một con số |
| Trung bình theo các phần | Một thanh hai màu góp thành một đơn vị | Biết rằng không điểm nào vượt ra ngoài các giá trị riêng |
| Người thắng là vector riêng | Mũi tên không bị lệch sang bên nào | Tìm giá trị riêng lớn nhất bằng cách dò |
| Đỉnh bằng phẳng | Ngón cái chỉ áng chừng, con số vẫn tốt | Ước lượng giá trị riêng từ một phỏng đoán |
| Hạng nhì | Vuông góc với người thắng | Tìm lần lượt các trục còn lại |
| Phương pháp Jacobi | Xoay ma trận đến khi hết số ngoài đường chéo | Tìm mọi trục cùng một lúc |

## Thử nghĩ xem

1. Với $\begin{pmatrix}5&2\\2&2\end{pmatrix}$, hãy tính điểm của $(1;0)$, $(1;1)$ và $(2;1)$. Một trong ba mũi tên là người thắng. Vì sao biết được?
2. Một ma trận đối xứng có $7$; $1$ và $4$ trên đường chéo. Bạn biết gì về giá trị riêng lớn nhất và nhỏ nhất của nó?
3. Hai kỹ sư ước lượng dao động chậm nhất của cùng một cây cầu bằng hai phỏng đoán, được $0{,}52$ và $0{,}49$. Bạn tin số nào hơn?

::: {.answers}
**Lời giải.** 1. Số điểm là $5$; $11/2=5{,}5$ và $30/5=6$. Mũi tên $(2;1)$ chạy đến $(12;6)$, tức là $6$ lần $(2;1)$. Vậy nó là vector riêng với giá trị riêng $6$. Giá trị riêng kia là $5+2-6=1$, nên $6$ là số lớn nhất. 2. Số lớn nhất ít ra cũng bằng $7$, số nhỏ nhất không quá $1$. 3. Số $0{,}49$. Cả hai số đều lớn hơn hoặc bằng số đúng, nên số nhỏ hơn gần số đúng hơn.
:::

## Ghi chú lịch sử

**Đoán đủ gần là được.** John William Strutt, sau này là Huân tước Rayleigh, bắt đầu viết cuốn sách về âm thanh trong một chuyến đi trên sông Nin, mùa đông 1872 sang 1873. Tập một ra mắt năm 1877. Trong đó, ông tính xem một dao động kéo dài bao lâu, từ một hình dạng chỉ là giả định. Ông viết rằng kết quả chỉ khác sự thật những lượng phụ thuộc vào bình phương các sai lệch của hình dạng. Ông cũng viết rằng kết quả nằm giữa dao động lâu nhất và dao động mau nhất vốn có của vật. Năm 1904, ông nhận giải Nobel nhờ tìm ra khí argon.

*Nguồn: J. W. Strutt, Baron Rayleigh, "The Theory of Sound", tập 1, 1877, mục 88 và 89, và MacTutor, University of St Andrews, tiểu sử Lord Rayleigh.*
