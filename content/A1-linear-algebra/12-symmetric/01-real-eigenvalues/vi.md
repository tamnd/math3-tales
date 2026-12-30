---
title: Những mũi tên không cần số ảo
form: 2
---

Ông thợ gốm Frederick không nói câu nào từ một hôm thứ ba, và chẳng ai còn nhớ là thứ ba của năm nào. Ông to lớn, tóc bạc, không giận ai cả. Chỉ là ông nhận thấy đất sét nghe lời đôi tay hơn là nghe lời nói, và ông quyết định đối xử với người ta cũng như vậy. Khi thật cần nói điều gì, ông viết lên một mẩu giấy.

Trong xưởng của ông, kệ gỗ cao đến tận trần, kệ nào cũng đầy bát, trứng đá và hũ có nắp. Alice và Oliver mang đến một câu hỏi về ma trận. Ông Frederick đọc câu hỏi, nghĩ một lát, rồi dẫn hai đứa đến một đường ray nhỏ bên cửa sổ. Trên ray có hai chiếc xe con, mỗi xe chở một ấm trà, một ấm nâu và một ấm xanh, men còn ướt. Hai ấm mà chạm vào nhau thì sẽ dính nhau cả đời. Vì thế ông đặt một chiếc lò xo ở giữa hai xe, và nối mỗi xe với bức tường bên cạnh bằng một chiếc lò xo nữa.

![Hình 1. Hai chiếc xe và ba lò xo giống hệt nhau. Khi cả hai ấm đứng đúng vạch, không lò xo nào bị kéo hay bị nén.](figs/01-vi.svg)

Oliver đẩy thử ấm nâu sang phải một bước. Ấm xanh cũng nhúc nhích, dù không ai đụng đến. Cậu đẩy ấm xanh thì đến lượt ấm nâu nhúc nhích. Ông Frederick viết một mẩu giấy, đặt lên đường ray: "Đẩy thế nào thì được trả lời thẳng?"

## Lò xo trả lời ra sao

Muốn trả lời thì phải có số. Alice dùng hai tay giữ hai xe, dời chúng từng bước một, và để ý xem mỗi tay phải đẩy mạnh bao nhiêu. Lò xo dài hơn hay ngắn hơn bình thường một bước thì kéo hoặc đẩy với một lực bằng $1$. Lực hướng sang phải mang dấu cộng, sang trái mang dấu trừ.

Đầu tiên cô chỉ dời ấm nâu sang phải một bước. Lò xo bên trái bị kéo dài, lò xo ở giữa bị nén ngắn. Cả hai đều muốn đưa ấm nâu về chỗ cũ, nên tay cô phải đẩy một lực bằng $2$. Lò xo ở giữa còn ép sang ấm xanh. Muốn ấm xanh đứng yên trên vạch, tay kia phải đẩy nó về bên trái, tức là một lực bằng $-1$.

Rồi cô chỉ dời ấm xanh, và gặp lại đúng những số ấy, có điều đổi chỗ: $-1$ ở ấm nâu và $2$ ở ấm xanh. Hai lần thử ấy cho hai cột của một ma trận:

$$K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

Nếu ấm nâu dời $x_1$ bước và ấm xanh dời $x_2$ bước, tay Alice cần hai lực $K\mathbf x$, với $\mathbf x=(x_1;x_2)$. Ta gọi chúng là lời đáp của cú đẩy. Còn các lò xo thì kéo lại mạnh đúng bằng thế, theo chiều ngược lại.

Oliver đã đoán khác. Ấm nâu là kẻ bị đẩy, hẳn nó phải tác động đến ấm xanh nhiều hơn ấm xanh tác động đến nó. Nhưng hãy nhìn hai số $-1$. Cả hai đều do chiếc lò xo ở giữa mà ra, và lò xo thì có hai đầu, không thiên vị đầu nào. Nó ép ấm bên trái mạnh bao nhiêu thì ép ấm bên phải mạnh bấy nhiêu.

## Hai bên đường chéo giống hệt nhau

Hai số $2$ nằm trên **đường chéo chính** của $K$, là đường đi từ góc trên bên trái xuống góc dưới bên phải. Gấp ma trận theo đường này, số nào cũng úp lên một số bằng nó. Viết bằng ký hiệu: $a_{ij}=a_{ji}$, trong đó $a_{ij}$ là số ở hàng $i$, cột $j$. Một ma trận vuông như vậy gọi là **ma trận đối xứng**.

![Hình 2. Bên trái: ma trận của lò xo. Ở giữa: một ma trận đối xứng cỡ 3 × 3, các ô cùng màu thì bằng nhau. Bên phải: một ma trận không đối xứng.](figs/02-vi.svg)

Còn một cách nói ngắn hơn. Viết các hàng của $A$ thành cột, ta được **ma trận chuyển vị** $A^{\mathsf T}$. Ma trận đối xứng là ma trận chuyển vị xong vẫn y như cũ: $A^{\mathsf T}=A$.

Ta gặp ma trận đối xứng mỗi khi mô tả một điều mà chiều đi và chiều về như nhau. Những điều như thế không hiếm:

| Con số của một cặp | Vì sao hai chiều bằng nhau |
|---|---|
| Lực giữa hai chiếc xe | Lò xo tác động lên hai đầu như nhau |
| Khoảng cách giữa hai thị trấn | Đường về dài bằng đường đi |
| Tích vô hướng của hai cột | $\mathbf a\cdot\mathbf b=\mathbf b\cdot\mathbf a$ |
| Số tiền người đầu bếp này nợ người kia | Hai chiều không bằng nhau, nên ma trận này không đối xứng |

Dòng thứ ba trả lời câu hỏi mà Alice mang đến. Ở chương trước, câu trả lời tốt nhất được tính từ ma trận $A^{\mathsf T}A$. Số ở hàng $i$, cột $j$ của ma trận ấy là tích vô hướng của cột $i$ và cột $j$ trong $A$. Trong tích vô hướng, mũi tên nào đứng trước cũng được, nên $A^{\mathsf T}A$ lúc nào cũng đối xứng.

## Những cú đẩy được trả lời thẳng

Giờ đến câu hỏi trên mẩu giấy. Mỗi cú đẩy là một mũi tên $(x_1;x_2)$, và lời đáp cũng là một mũi tên. Lời đáp gọi là thẳng nếu nó nằm trên cùng một đường thẳng với cú đẩy.

| Cú đẩy | Lời đáp | Cùng đường thẳng? |
|---|---|---|
| $(1;0)$ | $(2;-1)$ | không |
| $(0;1)$ | $(-1;2)$ | không |
| $(2;1)$ | $(3;0)$ | không |
| $(1;1)$ | $(1;1)$ | có, gấp $1$ lần cú đẩy |
| $(1;-1)$ | $(3;-3)$ | có, gấp $3$ lần cú đẩy |

![Hình 3. Một cú đẩy được đáp lệch, và hai cú đẩy được đáp thẳng. Mũi tên cam là số bước, mũi tên xanh là lực của đôi tay giữ xe ở đó.](figs/03-vi.svg)

Khi hai ấm cùng sang phải một bước, lò xo ở giữa vẫn dài như cũ nên không làm gì cả. Mỗi xe chỉ còn chịu lò xo nối với tường. Khi hai ấm tiến lại gần nhau, mỗi ấm một bước, lò xo ở giữa ngắn đi hai bước. Mỗi xe chịu lực $2$ từ lò xo ấy và lực $1$ từ phía tường.

Một phương được trả lời thẳng gọi là **vector riêng** của ma trận, và con số nhân với nó gọi là **giá trị riêng**. Vậy $K$ có vector riêng $(1;1)$ với giá trị riêng $1$, và vector riêng $(1;-1)$ với giá trị riêng $3$. Alice vẽ cả hai lên một tờ giấy, cùng vài cú đẩy khác, và thấy hai đường thẳng ấy cắt nhau thành một góc vuông.

![Hình 4. Mỗi mũi tên cam là một cú đẩy, mũi tên xanh chỉ phương của lời đáp. Chỉ trên hai đường đứt nét chúng mới trùng nhau, và hai đường ấy vuông góc.](figs/04-vi.svg)

Còn hai cái ấm thì kể lại chuyện này như sau:

::: {.verse}
**Ấm Nâu và ấm Xanh**

| Nâu vừa nhích một bước,
| Xanh đã giữ chặt tay:
| "Cậu đẩy tôi chừng ấy,
| Tôi trả cậu chừng này!"
|
| "Ta cùng sang phải nhé?"
| Hai ấm bước song song.
| Lò xo giữa không dãn,
| Nằm ngủ, chẳng bận lòng.
|
| "Hay mỗi người một ngả?"
| Mỗi bên một bước thôi.
| Lò xo liền rít lớn,
| Vì phải dãn gấp đôi.
:::

## Cỗ máy không có đường nào như thế

Oliver chưa tin góc vuông ấy, cũng chưa tin hai số nguyên đẹp đẽ kia. Cậu từng gặp một cỗ máy quay mọi mũi tên đi một phần tư vòng:

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

Cỗ máy này chẳng trả lời thẳng ai bao giờ. Giá trị riêng của nó là $i$ và $-i$, mà $i$ là số ảo có bình phương bằng $-1$. Với hai ấm trà thì mọi chuyện êm đẹp. Nhưng nếu có năm mươi ấm và đủ loại lò xo, biết đâu một chữ $i$ lại lọt vào?

![Hình 5. Phép quay một phần tư vòng làm mũi tên nào cũng lệch đi một góc vuông, nên không mũi tên nào giữ được đường của mình. Các lò xo thì giữ được hai đường.](figs/05-vi.svg)

Với những chiếc lò xo, đó là tin xấu. Khi tay buông ra, các giá trị riêng quyết định hai xe dao động thế nào. Một giá trị riêng có lẫn $i$ nghĩa là có một kiểu dao động tự nó cứ rộng ra mãi, cho đến lúc ấm trà nằm dưới sàn. Ông Frederick có năm mươi cái ấm. Ông muốn biết chuyện đó từ trước hơn là từ sau.

Giáo sư Abel mở nắp bút. "Năm mươi cái thì thử không xuể," ông nói. "Ta cần một lý do đúng với bao nhiêu ấm cũng được."

## Ma trận được phép đổi bên

Lý do ấy là một quy tắc nhỏ. Lấy hai mũi tên $\mathbf x$ và $\mathbf y$. Cho ma trận tác động lên $\mathbf x$ rồi nhân vô hướng với $\mathbf y$. Hoặc cho ma trận tác động lên $\mathbf y$ rồi nhân vô hướng với $\mathbf x$. Nếu $A$ đối xứng, hai cách cho cùng một số:

$$(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$$

![Hình 6. Cùng hai mũi tên, nhân theo hai cách. Với lò xo, cả hai cách đều cho 3. Với một ma trận không đối xứng, ta được 14 và 9.](figs/06-vi.svg)

Quy tắc đúng là nhờ nếp gấp. Nhân hết ra, vế trái là tổng của mọi mảnh $a_{ij}x_jy_i$. Ở vế phải, vẫn hai số $x_j$ và $y_i$ ấy nhưng lại gặp số $a_{ji}$. Trong ma trận đối xứng, hai số $a$ này bằng nhau, nên từng mảnh bằng nhau. Nếu trong ma trận có một cặp số không bằng nhau, hãy lấy hai mũi tên dài $1$ nằm trên trục thứ $i$ và trục thứ $j$ ứng với cặp ấy. Hai vế khi đó cho đúng hai số này, và quy tắc sai. Vì thế quy tắc này là của riêng các ma trận đối xứng.

## Vì sao không chữ i nào lọt vào được

Giả sử có một giá trị riêng $\lambda$ lẫn $i$, cùng một vector riêng $\mathbf v$: $A\mathbf v=\lambda\mathbf v$. Hãy thay mỗi $i$ bằng $-i$. Kết quả gọi là **số phức liên hợp**, ký hiệu bằng một gạch ngang trên đầu. Đó là ảnh của con số trong một tấm gương đặt dọc theo trục các số thực. Ma trận không chứa $i$ nên không đổi, và ta được $A\bar{\mathbf v}=\bar\lambda\bar{\mathbf v}$.

![Hình 7. Một con số và ảnh trong gương của nó. Chỉ trên trục số thực, hai số ấy mới bằng nhau.](figs/07-vi.svg)

Đặt ma trận vào giữa $\bar{\mathbf v}$ và $\mathbf v$ rồi dùng quy tắc. Cho nó tác động lên $\mathbf v$, ta được $\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$. Cho nó tác động lên $\bar{\mathbf v}$, ta được $\bar\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$. Hai kết quả phải là một, vậy

$$\lambda\,(\bar{\mathbf v}\cdot\mathbf v)=\bar\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$$

Số trong ngoặc khác $0$. Nó là tổng của những tích như $(2-3i)(2+3i)=2^2+3^2=13$, mỗi thành phần của $\mathbf v$ góp một tích. Không tích nào âm, và ít nhất một tích dương. Vậy ta được phép chia cho nó, và $\lambda=\bar\lambda$. Giá trị riêng bằng chính ảnh của nó trong gương, mà chỉ số thực mới như thế.

**Mọi giá trị riêng của một ma trận đối xứng gồm các số thực đều là số thực.** Không ai phải đếm ấm trà cả.

## Vì sao có góc vuông

Góc vuông cũng từ quy tắc ấy mà ra. Cho $\mathbf u$ và $\mathbf v$ là hai vector riêng, với giá trị riêng $\lambda$ và $\mu$. Đặt ma trận vào giữa chúng. Đứng về bên này nó biến thành $\lambda$, đứng về bên kia nó biến thành $\mu$:

$$\lambda\,(\mathbf u\cdot\mathbf v)=\mu\,(\mathbf u\cdot\mathbf v)$$

Nếu $\lambda$ và $\mu$ khác nhau, điều này chỉ xảy ra khi $\mathbf u\cdot\mathbf v=0$. **Hai vector riêng ứng với hai giá trị riêng khác nhau thì vuông góc với nhau.** Hai chữ "khác nhau" không bỏ được. Nếu hai giá trị riêng bằng nhau, dòng trên chẳng cho biết điều gì, và truyện sau sẽ phải xem xét trường hợp đó.

Có quy tắc trong tay, Oliver muốn dùng nó theo chiều ngược lại. Cậu bảo giá trị riêng đã là số thực thì ma trận phải đối xứng. Nhưng hãy xem $B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$. Hai giá trị riêng là $2$ và $1$, thực như hai cái ấm trà, mà ma trận thì không đối xứng. Thứ nó thiếu là góc vuông.

![Hình 8. Ma trận B có hai giá trị riêng thực, nhưng hai đường của nó cắt nhau 45 độ. Giá trị riêng thực chưa đủ để ma trận đối xứng.](figs/08-vi.svg)

| Ma trận | Giá trị riêng | Góc giữa hai đường |
|---|---|---|
| $K$, đối xứng | $1$ và $3$ | góc vuông |
| $B$, không đối xứng | $1$ và $2$ | 45 độ |
| $R$, quay một phần tư vòng | $-i$ và $i$ | không có đường nào |

## Con đường đã đi

![Hình 9. Một quy tắc cho cả hai kết quả. Dòng đầu mỗi ô là sự vật, dòng sau là điều ta biết về nó.](figs/09-vi.svg)

Oliver viết câu trả lời lên một mẩu giấy của chính ông Frederick. Những cú đẩy được trả lời thẳng là $(1;1)$ và $(1;-1)$. Có năm mươi ấm thì các giá trị riêng vẫn là số thực, và những cú đẩy có giá trị riêng khác nhau vẫn vuông góc. Sẽ không có chữ $i$ nào hất một ấm trà văng khỏi ray. Mặt sau mẩu giấy là bài thơ này:

::: {.verse}
**Nếp gấp**

| Gấp theo đường chéo mà xem,
| Số nào cũng gặp anh em của mình.
| Nhân bên nào cũng phân minh,
| Tích không đổi, dẫu đổi mình đổi ta.
| Số riêng soi bóng gương nhà,
| Thấy y nguyên nó, vậy là thực thôi.
| Hai phương hai số khác rồi,
| Ắt vuông góc cả, chẳng đôi nào nghiêng.
:::

Ông Frederick đọc cả hai mặt, gấp mẩu giấy theo đường chéo rồi cất vào túi tạp dề. Sau đó ông buông tay khỏi hai chiếc xe. Hai ấm trà chạy tới chạy lui, lúc cùng nhau, lúc ngược nhau, rối đến mức không mắt nào theo kịp. Khi không còn ai giữ, chúng đang làm gì vậy? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> Cho $A$ là ma trận vuông gồm các số thực. $A$ là **ma trận đối xứng** nếu $A^{\mathsf T}=A$, tức là $a_{ij}=a_{ji}$ với mọi $i$ và $j$.
>
> **Quy tắc đổi bên.** $A$ đối xứng khi và chỉ khi $(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$ với mọi $\mathbf x$ và $\mathbf y$.
>
> **Giá trị riêng thực.** Nếu $A$ đối xứng thì mọi giá trị riêng của $A$ đều là số thực, và mỗi giá trị riêng có một vector riêng gồm các số thực.
>
> **Góc vuông.** Nếu $A$ đối xứng, $A\mathbf u=\lambda\mathbf u$, $A\mathbf v=\mu\mathbf v$ và $\lambda\ne\mu$, thì $\mathbf u\cdot\mathbf v=0$.

$\lambda$ và $\mu$ là hai chữ cái Hy Lạp, đọc là lam-đa và muy, ở đây chỉ các giá trị riêng. "Khi và chỉ khi" nghĩa là từ vế này suy ra được vế kia và ngược lại. Hai mệnh đề còn lại chỉ đi một chiều. Chúng cần cả hai điều kiện: ma trận gồm các số thực và ma trận đối xứng. Phép quay một phần tư vòng gồm toàn số thực, nhưng không đối xứng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận đối xứng | Hình vuông gấp theo đường chéo | Mô tả tác động hai chiều như nhau |
| Vector riêng của lò xo | Hai ấm trà bước cùng nhau | Tìm những cú đẩy được trả lời thẳng |
| Quy tắc đổi bên | Ma trận đứng giữa hai mũi tên | Chứng minh cả hai định lý |
| Giá trị riêng thực | Con số gặp chính mình trong gương | Biết rằng không có $i$ làm dao động tự lớn lên |
| Vector riêng vuông góc | Hai đường cắt nhau thành góc vuông | Có những trục không quấy rầy nhau |

## Thử nghĩ xem

1. Một bảng ghi số lá thư mà mỗi người trong năm người bạn đã viết cho từng người khác trong năm ngoái. Khi nào ma trận này đối xứng?
2. Không cần tính: ma trận $\begin{pmatrix}1&4\\4&1\end{pmatrix}$ có thể vừa có vector riêng $(1;1)$ với giá trị riêng $5$, vừa có vector riêng $(1;0)$ với một giá trị riêng khác không?
3. Một ma trận có hai giá trị riêng thực là $1$ và $2$, và hai đường của nó cắt nhau $45$ độ. Bạn biết gì về ma trận ấy?

::: {.answers}
**Lời giải.** 1. Chỉ khi trong mỗi cặp bạn, hai người viết cho nhau số thư bằng nhau. Bảng này đếm một việc có chiều đi chiều về, nên không có lý do gì buộc nó phải đối xứng. 2. Không. Ma trận này đối xứng, nên hai vector riêng ứng với hai giá trị riêng khác nhau phải vuông góc, mà $(1;1)\cdot(1;0)=1$. Vector riêng thứ hai là $(1;-1)$, với giá trị riêng $-3$. 3. Ma trận ấy không đối xứng. Nếu nó đối xứng thì hai giá trị riêng khác nhau đã cho một góc vuông.
:::

## Ghi chú lịch sử

**Các hành tinh có ở yên không?** Các hành tinh hút lẫn nhau, giống như hai ấm trà kéo nhau qua chiếc lò xo, và dần dần làm quỹ đạo của nhau thay đổi. Lagrange nghiên cứu chuyện này bằng một phương trình mà ngày nay ta gọi các nghiệm của nó là giá trị riêng. Với những hành tinh ông tính, các nghiệm đều thực và khác nhau. Nhưng khối lượng các hành tinh thì ông chỉ biết gần đúng. Năm 1784 ông viết rằng với những khối lượng khác, "có thể xuất hiện nghiệm bằng nhau hoặc nghiệm ảo". Đó cũng là nỗi lo của Oliver về năm mươi cái ấm. Năm 1829, Cauchy công bố điều mà theo cách nhìn ngày nay là chứng minh tổng quát đầu tiên rằng giá trị riêng của ma trận đối xứng là số thực. Lúc ấy ông đang nghĩ về trục của các đường và mặt bậc hai, và ông nhận ra đó cũng chính là phương trình của các hành tinh.

*Nguồn: F. Brechenmacher, bài arXiv:0712.2566, trong đó có lời Lagrange theo bản dịch tiếng Anh của T. Hawkins.*
