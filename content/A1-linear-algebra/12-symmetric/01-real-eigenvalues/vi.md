---
title: Những mũi tên không cần số ảo
form: 2
quote: "Miễn tiếp số ảo. Số nào đến cửa cũng phải soi gương, thấy đúng mình mới được vào."
by: "Giấy dán cửa xưởng gốm, chữ ông Frederick"
---

Ông thợ gốm Frederick không nói câu nào từ một hôm thứ ba, và chẳng ai còn nhớ là thứ ba của năm nào. Ông to lớn, tóc bạc, không giận ai cả. Chỉ là ông nhận thấy đất sét nghe lời đôi tay hơn là nghe lời nói, và ông quyết định đối xử với người ta cũng như vậy. Khi thật cần nói điều gì, ông viết lên một mẩu giấy.

Trong xưởng của ông, kệ gỗ cao đến tận trần, kệ nào cũng đầy bát, trứng đá và hũ có nắp. Cô bé Alice và cậu bạn Oliver mang đến một câu hỏi. Ở chương trước, câu trả lời tốt nhất nào cũng được tính từ một ma trận $A^{\mathsf T}A$, và lần nào số ở hàng 1, cột 2 cũng bằng số ở hàng 2, cột 1. Có phải tình cờ không? Ông Frederick đọc câu hỏi, nghĩ một lát, rồi dẫn hai bạn đến một đường ray nhỏ bên cửa sổ. Trên ray có hai chiếc xe con, mỗi xe chở một ấm trà, một ấm nâu và một ấm xanh, men còn ướt. Chỉ chạm nhẹ vào nhau là hỏng men. Vì thế ông đặt một chiếc lò xo ở giữa hai xe, và nối mỗi xe với bức tường bên cạnh bằng một chiếc lò xo nữa.

![Hình 1. Hai chiếc xe và ba lò xo giống hệt nhau. Khi cả hai ấm đứng đúng vạch, không lò xo nào bị kéo hay bị nén.](figs/01-vi.svg)

Oliver đẩy thử ấm nâu sang phải một bước. Ấm xanh cũng nhúc nhích, dù không ai đụng đến. Cậu đẩy ấm xanh thì đến lượt ấm nâu nhúc nhích. Ông Frederick viết một mẩu giấy, đặt lên đường ray: "Đẩy thế nào thì được trả lời thẳng?"

## Lò xo trả lời ra sao

Muốn trả lời thì phải có số. Trong truyện này, **cú đẩy** là độ dời, cho biết mỗi xe được đưa đi mấy bước. Alice đẩy hai xe đến chỗ mới, giữ yên ở đó, và để ý xem mỗi tay phải dùng bao nhiêu lực. Hai lực ấy là **lời đáp** cho cú đẩy. Lò xo dài hơn hay ngắn hơn bình thường một bước thì kéo hoặc ép với một lực bằng $1$. Sang phải mang dấu cộng, sang trái mang dấu trừ.

Đầu tiên cô chỉ dời ấm nâu sang phải một bước. Lò xo bên trái bị kéo giãn, lò xo ở giữa bị nén ngắn. Cả hai đều muốn đưa ấm nâu về chỗ cũ, nên tay này phải giữ bằng một lực $2$. Lò xo ở giữa còn ép sang ấm xanh. Muốn ấm xanh đứng yên trên vạch, tay kia phải ép nó về bên trái, tức là một lực $-1$.

Rồi cô chỉ dời ấm xanh, và gặp lại đúng những số ấy, có điều đổi chỗ: $-1$ ở ấm nâu và $2$ ở ấm xanh. Hai lần thử ấy cho hai cột của một ma trận:

$$K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

Nếu ấm nâu dời $x_1$ bước và ấm xanh dời $x_2$ bước, cú đẩy là $\mathbf x=(x_1;x_2)$ và lời đáp là $K\mathbf x$. Các lò xo kéo lại mạnh đúng bằng đôi tay, theo chiều ngược lại.

Oliver đã đoán khác. Ấm nâu là kẻ bị đẩy, hẳn nó phải tác động đến ấm xanh nhiều hơn ấm xanh tác động đến nó. Nhưng hãy nhìn hai số $-1$. Cả hai đều do chiếc lò xo ở giữa mà ra. Nó ép ấm bên trái mạnh bao nhiêu thì ép ấm bên phải mạnh bấy nhiêu.

## Hai bên đường chéo chính giống hệt nhau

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

Dòng thứ ba trả lời câu hỏi mà Alice mang đến. Trong ma trận $A^{\mathsf T}A$, số ở hàng $i$, cột $j$ là tích vô hướng của cột $i$ và cột $j$ trong $A$. Trong tích vô hướng, mũi tên nào đứng trước cũng được, nên $A^{\mathsf T}A$ lúc nào cũng đối xứng. Không phải tình cờ.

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

Một phương được trả lời thẳng gọi là **vector riêng** của ma trận, và con số nhân với nó gọi là **trị riêng**. Vậy $K$ có vector riêng $(1;1)$ với trị riêng $1$, và vector riêng $(1;-1)$ với trị riêng $3$. Alice vẽ cả hai lên một tờ giấy, cùng vài cú đẩy khác, và thấy hai đường thẳng ấy cắt nhau thành một góc vuông.

![Hình 4. Mỗi mũi tên cam là một cú đẩy, mũi tên xanh chỉ phương của lời đáp. Chỉ trên hai đường đứt nét chúng mới trùng nhau, và hai đường ấy vuông góc. Mọi mũi tên xanh đều được vẽ dài bằng nhau.](figs/04-vi.svg)

Còn hai cái ấm thì kể lại chuyện này như sau:

::: {.verse}
**Ấm Nâu và ấm Xanh**

| Nâu vừa nhích một bước,
| Xanh kêu ầm lên ngay:
| "Cậu ép tôi chừng ấy,
| Tôi trả đủ, đây này!"
|
| "Ta cùng sang phải nhé?"
| Hai ấm bước song song.
| Lò xo giữa không giãn,
| Nằm ngủ, chẳng bận lòng.
|
| "Hay mỗi người một ngả?"
| Mỗi bên một bước thôi.
| Lò xo liền rít lớn,
| Vì phải giãn gấp đôi.
:::

## Cỗ máy chẳng trả lời thẳng ai

Oliver chưa tin góc vuông ấy, cũng chưa tin hai số nguyên đẹp đẽ kia. Cậu từng gặp một cỗ máy quay mọi mũi tên đi một phần tư vòng:

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

Với những mũi tên gồm các số quen thuộc, cỗ máy này không trả lời thẳng lần nào. Ở Chương 8, nhờ số ảo $i$ có bình phương bằng $-1$, ta vẫn tìm được lời đáp thẳng cho nó. Mũi tên $(1;-i)$ biến thành $(i;1)$, tức là $i$ lần $(1;-i)$. Vậy $i$ là một trị riêng. Với hai ấm trà thì mọi chuyện êm đẹp. Nhưng nếu có năm mươi ấm và đủ loại lò xo, biết đâu một chữ $i$ lại lọt vào?

![Hình 5. Phép quay một phần tư vòng làm mũi tên nào cũng lệch đi một góc vuông, nên không mũi tên nào giữ được đường của mình. Các lò xo thì giữ được hai đường.](figs/05-vi.svg)

Với những chiếc lò xo, đó là tin xấu. Khi tay buông ra, các trị riêng quyết định hai xe dao động thế nào. Ở truyện 9.6, *Cây cầu không chịu đứng yên*, mỗi chuyển động có một số $a+bi$, và nó lớn dần nếu $a$ lớn hơn $0$. Với hai xe không có ma sát, bình phương của số ấy bằng $-\lambda$, trong đó $\lambda$ là trị riêng. Có số ấy thì cũng có số đối của nó. Nếu $\lambda$ lẫn $i$ thì cả hai số đều có $a$ khác $0$, nên một trong hai có $a$ dương. Khi ấy hai ấm trà sẽ lắc mỗi lúc một rộng, cho đến khi văng khỏi ray.

Giáo sư Abel mở nắp bút. "Năm mươi cái thì thử không xuể," ông nói. "Ta cần một lý do đúng với bao nhiêu ấm cũng được."

## Ma trận được phép đổi bên

Lý do ấy là một quy tắc nhỏ. Lấy hai mũi tên $\mathbf x$ và $\mathbf y$. Cho ma trận tác động lên $\mathbf x$ rồi nhân vô hướng với $\mathbf y$. Hoặc cho ma trận tác động lên $\mathbf y$ rồi nhân vô hướng với $\mathbf x$. Nếu $A$ đối xứng, hai cách cho cùng một số:

$$(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$$

![Hình 6. Hai mũi tên x = (1; 2) và y = (3; 1), nhân theo hai cách. Với ma trận K của lò xo, cả hai cách đều cho 3. Ma trận B có hai hàng (2; 1) và (0; 1), không đối xứng, thì cho 14 và 9.](figs/06-vi.svg)

Quy tắc đúng là nhờ nếp gấp. Hãy lấy $K$ và hai mũi tên ở Hình 6. Ở vế trái, số $-1$ nằm ở hàng 1, cột 2 nhân với $x_2=2$ và $y_1=3$. Ở vế phải, vẫn hai số $2$ và $3$ ấy, nhưng chúng gặp số $-1$ ở hàng 2, cột 1. Số hạng nào cũng vậy: vế trái là tổng của mọi $a_{ij}x_jy_i$, còn ở vế phải $x_j$ và $y_i$ gặp số $a_{ji}$. Trong ma trận đối xứng, hai số ấy bằng nhau. Còn nếu có một chỗ $a_{ij}$ khác $a_{ji}$ thì sao? Hãy lấy hai mũi tên dài $1$, một mũi tên trên trục $i$, một mũi tên trên trục $j$. Hai vế khi đó cho đúng hai số ấy, và quy tắc sai. Vì thế chỉ ma trận đối xứng mới có quy tắc này.

## Vì sao không chữ i nào lọt vào được

Giả sử có một trị riêng $\lambda$ lẫn $i$, cùng một vector riêng $\mathbf v$: $A\mathbf v=\lambda\mathbf v$. Hãy thay mỗi $i$ bằng $-i$. Kết quả gọi là **số phức liên hợp**, ký hiệu bằng một gạch ngang trên đầu. Đó là ảnh của con số trong một tấm gương đặt dọc theo trục các số thực. Thử với phép quay một phần tư vòng. Nó đưa $(1;-i)$ đến $i$ lần chính mũi tên ấy. Thay mỗi $i$ bằng $-i$: nó đưa $(1;i)$ đến $(-i;1)$, tức là $-i$ lần chính mũi tên ấy. Lúc nào cũng làm được như vậy. Về số $i$ ta chỉ biết một điều là bình phương của nó bằng $-1$, mà bình phương của $-i$ cũng bằng $-1$, nên mọi phép tính với $i$ vẫn đúng. Ma trận không chứa $i$ nên không đổi. Ta được $A\bar{\mathbf v}=\bar\lambda\bar{\mathbf v}$.

![Hình 7. Một con số và ảnh trong gương của nó. Chỉ trên trục số thực, hai số ấy mới bằng nhau.](figs/07-vi.svg)

Đặt ma trận vào giữa $\bar{\mathbf v}$ và $\mathbf v$ rồi dùng quy tắc. Cho nó tác động lên $\mathbf v$, ta được $\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$. Cho nó tác động lên $\bar{\mathbf v}$, ta được $\bar\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$. Hai kết quả phải là một, vậy

$$\lambda\,(\bar{\mathbf v}\cdot\mathbf v)=\bar\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$$

Số trong ngoặc khác $0$. Nó là tổng của những tích như $(2-3i)(2+3i)=2^2+3^2=13$, mỗi thành phần của $\mathbf v$ góp một tích. Không tích nào âm, và ít nhất một tích dương. Vậy ta được phép chia cho nó, và $\lambda=\bar\lambda$. Trị riêng bằng chính ảnh của nó trong gương, mà chỉ số thực mới như thế.

**Mọi trị riêng của một ma trận đối xứng gồm các số thực đều là số thực.** Có bao nhiêu ấm trà cũng thế.

Cũng có một vector riêng không lẫn $i$. Viết $\mathbf v=\mathbf p+i\,\mathbf q$, trong đó $\mathbf p$ và $\mathbf q$ là hai mũi tên gồm các số thực. Giờ $A$ và $\lambda$ đều thực, nên phần có $i$ và phần không có $i$ không lẫn vào nhau: $A\mathbf p=\lambda\mathbf p$ và $A\mathbf q=\lambda\mathbf q$. Trong hai mũi tên này có ít nhất một mũi tên khác $\mathbf 0$, và ta lấy mũi tên đó.

## Vì sao có góc vuông

Góc vuông cũng từ quy tắc ấy mà ra. Cho $\mathbf u$ và $\mathbf v$ là hai vector riêng, với trị riêng $\lambda$ và $\mu$. Đặt ma trận vào giữa chúng. Cho ma trận tác động lên $\mathbf u$, ta được $\lambda$. Cho ma trận tác động lên $\mathbf v$, ta được $\mu$. Theo quy tắc, hai kết quả bằng nhau:

$$\lambda\,(\mathbf u\cdot\mathbf v)=\mu\,(\mathbf u\cdot\mathbf v)$$

Nếu $\lambda$ và $\mu$ khác nhau, điều này chỉ xảy ra khi $\mathbf u\cdot\mathbf v=0$. **Hai vector riêng ứng với hai trị riêng khác nhau thì vuông góc với nhau.** Hai chữ "khác nhau" không bỏ được. Nếu hai trị riêng bằng nhau, dòng trên chẳng cho biết điều gì, và truyện sau sẽ phải xem xét trường hợp đó.

Có quy tắc trong tay, Oliver muốn dùng nó theo chiều ngược lại. Cậu bảo trị riêng đã là số thực thì ma trận phải đối xứng. Nhưng hãy xem lại $B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ ở Hình 6. Nó đưa $(1;0)$ đến $(2;0)$ và giữ nguyên $(1;-1)$, nên hai trị riêng là $2$ và $1$. Chúng là số thực, mà $B$ không đối xứng. Hai đường của nó không vuông góc.

![Hình 8. Ma trận B có hai trị riêng thực, nhưng hai đường của nó cắt nhau 45 độ. Trị riêng thực chưa đủ để ma trận đối xứng.](figs/08-vi.svg)

| Ma trận | Trị riêng | Góc giữa hai đường |
|---|---|---|
| $K$, đối xứng | $1$ và $3$ | góc vuông |
| $B$, không đối xứng | $1$ và $2$ | 45 độ |
| $R$, quay một phần tư vòng | $-i$ và $i$ | không có đường nào |

## Con đường đã đi

![Hình 9. Một quy tắc cho cả hai kết quả. Dòng đầu mỗi ô là sự vật, dòng sau là điều ta biết về nó.](figs/09-vi.svg)

Oliver viết câu trả lời lên một mẩu giấy của chính ông Frederick. Những cú đẩy được trả lời thẳng là $(1;1)$ và $(1;-1)$. Có năm mươi ấm thì các trị riêng vẫn là số thực, và những cú đẩy có trị riêng khác nhau vẫn vuông góc. Vậy không dao động nào lớn dần vì một chữ $i$. Nhưng chỉ có số thực thì chưa an toàn, vì một trị riêng âm sẽ đẩy hai xe ra xa vạch. Ma trận nào chỉ có trị riêng dương là câu hỏi của truyện 12.4. Mặt sau mẩu giấy là bài thơ này:

::: {.verse}
**Nếp gấp**

| Gấp theo đường chéo mà xem,
| Số nào cũng gặp anh em một nhà.
| Nhân bên nào cũng thế mà,
| Đổi bên, tích vẫn thật thà bằng nhau.
| Trị riêng soi bóng trước sau,
| Gặp ngay chính nó, lọt đâu chữ i.
| Trơn như lươn cũng quay đi.
| Hai đường khác trị cắt thì góc vuông.
:::

Ông Frederick đọc cả hai mặt, gấp mẩu giấy theo đường chéo chính rồi cất vào túi tạp dề. Sau đó ông buông tay khỏi hai chiếc xe. Hai ấm trà chạy tới chạy lui, lúc cùng nhau, lúc ngược nhau, rối đến mức không mắt nào theo kịp. Khi không còn ai giữ, chúng đang làm gì vậy? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> Cho $A$ là ma trận vuông gồm các số thực. $A$ là **ma trận đối xứng** nếu $A^{\mathsf T}=A$, tức là $a_{ij}=a_{ji}$ với mọi $i$ và $j$.
>
> **Quy tắc đổi bên.** $A$ đối xứng khi và chỉ khi $(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$ với mọi $\mathbf x$ và $\mathbf y$.
>
> **Trị riêng thực.** Nếu $A$ đối xứng thì mọi trị riêng của $A$ đều là số thực, và mỗi trị riêng có một vector riêng gồm các số thực.
>
> **Góc vuông.** Nếu $A$ đối xứng, $A\mathbf u=\lambda\mathbf u$, $A\mathbf v=\mu\mathbf v$ và $\lambda\ne\mu$, thì $\mathbf u\cdot\mathbf v=0$.

$\lambda$ và $\mu$ là hai chữ cái Hy Lạp, đọc là lam-đa và muy, ở đây chỉ các trị riêng. "Khi và chỉ khi" nghĩa là từ vế này suy ra được vế kia và ngược lại. Hai mệnh đề còn lại chỉ đi một chiều. Chúng cần cả hai điều kiện: ma trận gồm các số thực và ma trận đối xứng. Phép quay một phần tư vòng gồm toàn số thực, nhưng không đối xứng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận đối xứng | Hình vuông gấp theo đường chéo chính | Mô tả tác động hai chiều như nhau |
| Vector riêng của lò xo | Hai ấm trà bước cùng nhau | Tìm những cú đẩy được trả lời thẳng |
| Quy tắc đổi bên | Ma trận đứng giữa hai mũi tên | Chứng minh cả hai định lý |
| Trị riêng thực | Con số gặp chính mình trong gương | Biết rằng không dao động nào lớn dần vì $i$ |
| Vector riêng vuông góc | Hai đường cắt nhau thành góc vuông | Có những trục không quấy rầy nhau |

## Thử nghĩ xem

1. Một bảng ghi số lá thư mà mỗi người trong năm người bạn đã viết cho từng người khác trong năm ngoái. Khi nào ma trận này đối xứng?
2. Không cần tính: ma trận $\begin{pmatrix}1&4\\4&1\end{pmatrix}$ có thể vừa có vector riêng $(1;1)$ với trị riêng $5$, vừa có vector riêng $(1;0)$ với một trị riêng khác không?
3. Một ma trận có hai trị riêng thực là $1$ và $2$, và hai đường của nó cắt nhau $45$ độ. Bạn biết gì về ma trận ấy?

::: {.answers}
**Lời giải.** 1. Chỉ khi trong mỗi cặp bạn, hai người viết cho nhau số thư bằng nhau. Bảng này đếm một việc có chiều đi chiều về, nên không có lý do gì buộc nó phải đối xứng. 2. Không. Ma trận này đối xứng, nên hai vector riêng ứng với hai trị riêng khác nhau phải vuông góc, mà $(1;1)\cdot(1;0)=1$. Vector riêng thứ hai là $(1;-1)$, với trị riêng $-3$. 3. Ma trận ấy không đối xứng. Nếu nó đối xứng thì hai trị riêng khác nhau đã cho một góc vuông.
:::

## Ghi chú lịch sử

**Các hành tinh có ở yên không?** Các hành tinh hút lẫn nhau, giống như hai ấm trà kéo nhau qua chiếc lò xo, và dần dần làm quỹ đạo của nhau thay đổi. Lagrange nghiên cứu chuyện này bằng một phương trình mà ngày nay ta gọi các nghiệm của nó là trị riêng. Với những hành tinh ông tính, các nghiệm đều thực và khác nhau. Nhưng khối lượng các hành tinh thì ông chỉ biết gần đúng. Năm 1784 ông viết rằng với những khối lượng khác, "có thể xuất hiện nghiệm bằng nhau hoặc nghiệm ảo". Đó cũng là nỗi lo của Oliver về năm mươi cái ấm. Năm 1829, Cauchy công bố điều mà theo cách nhìn ngày nay là chứng minh tổng quát đầu tiên rằng trị riêng của ma trận đối xứng là số thực. Lúc ấy ông đang nghĩ về trục của các đường và mặt bậc hai, và ông nhận ra đó cũng chính là phương trình của các hành tinh.

*Nguồn: F. Brechenmacher, bài arXiv:0712.2566, trong đó có lời Lagrange theo bản dịch tiếng Anh của T. Hawkins.*
