---
title: Chẳng cần đi đâu xa
form: 2
quote: "Tôi đi bốn nước để tìm cặp kính. Hóa ra kính ở ngay trên mũi, nhưng nhờ thế mà cũng xem được khối thứ."
by: "Một vị khách du lịch, đã về đến nhà"
---

Va li của Oliver có hai đôi tất, một cái bánh mì kẹp phô mai và số $i$. Cậu đặt va li xuống trước cánh cửa sắt, ngay cạnh Euclid, rồi chào tạm biệt từng người. Trên hai cái móc là hai tấm biển mới, lần này mỗi tấm chỉ có bốn con số. Oliver đã tìm ra chìa cho chúng, nhưng trên răng chìa lại có $i$. Mà chiếc chìa bạc của bà thợ khuôn chỉ chỉnh được thành số thực, ngoài ra thì chịu. Thế nên cậu phải ra nước ngoài, sang xứ của số phức, nhờ người ta cắt cho một chiếc. Bốn giờ tàu chạy.

Chìa có ở nước ngoài thì có nhất thiết phải ra tận đó mà lấy không?

![Hình 1. Hai tấm biển mới, con mèo cũ và một chiếc va li.](figs/01-vi.svg)

## Hai tấm biển không có nghiệm

$$A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\qquad B=\begin{pmatrix}1&-2\\1&-1\end{pmatrix}$$

| | Biển trái $A$ | Biển phải $B$ |
|---|---|---|
| Một nhịp đưa $(a,b)$ tới | $(-b,\,a)$ | $(a-2b,\,a-b)$ |
| Hai nhịp đưa tới | $(-a,-b)$ | $(-a,-b)$ |
| Công thức ngắn nhất | $x^2+1$ | $x^2+1$ |

Máy bên trái xoay một phần tư vòng. Máy bên phải đi từ $(1,0)$ tới $(1,1)$ rồi tới $(-1,0)$, trông chẳng giống xoay chút nào, vậy mà cứ hai nhịp là mọi dấu cũng đổi hết. Công thức của cả hai là $x^2+1$, với số thực thì không phân tích được. Cho nên ở nhà, chẳng tấm nào có cầu thang hay có dạng đường chéo. Ra nước ngoài thì cả hai đều có, mà lại là cùng một tấm, với $i$ và $-i$ trên đường chéo chính. Hai máy chung một tấm biển thì là một máy, Oliver nói, vậy ở ngoài ấy chúng là một, và trên chìa phải có $i$, chứ không thì $i$ ở đâu chui ra?

![Hình 2. Hai nhịp của mỗi máy, bắt đầu từ (1, 0). Sau hai nhịp cả hai cùng chỉ (−1, 0).](figs/02-vi.svg)

Luật của cánh cửa vẫn như cũ. Chìa $S$ xoay được nếu $SA=BS$, và mở được cửa nếu ngoài ra chìa không làm mất gì, nghĩa là định thức khác $0$. Chìa của Oliver có hai cột $(1,\,i)$ và $(1-2i,\,1-i)$. Cột thứ hai là thứ mà máy bên phải làm ra từ cột thứ nhất sau một nhịp. Chìa này xoay được, định thức là $(1-i)-i\,(1-2i)=-1-2i$. Số này khác $0$. Ở nước ngoài thì chiếc chìa ấy chẳng có gì để chê.

## Một chiếc chìa, hai nửa

Trước khi chìa vào va li, Alice xin xem một chút. Mỗi con số trên đó gồm một phần thực và một phần đi với $i$. Cô bé xếp hai loại ra hai bên.

$$S=\begin{pmatrix}1&1-2i\\i&1-i\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}+i\begin{pmatrix}0&-2\\1&-1\end{pmatrix}$$

Hai nửa ấy cô gọi là $S_1$ và $S_2$. Lúc này đẳng thức $SA=BS$ nói rằng $S_1A+i\,S_2A$ bằng $BS_1+i\,BS_2$. Trên hai tấm biển $A$ và $B$ chỉ có số thực, nên chẳng có gì từ nửa này lọt sang nửa kia được. Phần thực phải tự khớp với phần thực, phần đi với $i$ cũng vậy:

$$S_1A=BS_1\qquad\text{và}\qquad S_2A=BS_2$$

Nửa nào cũng xoay được trong ổ. Và nửa nào cũng chỉ có số thực. Định thức của nửa thứ nhất là $1$, của nửa thứ hai là $2$. Vậy cả hai đều mở được cửa, chẳng cần đến $i$. Oliver mang chìa nhà trong lòng chìa ngoại từ đầu đến giờ mà không biết.

![Hình 3. Chìa của Oliver tách làm hai nửa. Nửa nào cũng xoay, và không nửa nào làm mất gì.](figs/03-vi.svg)

::: {.verse}
**Chiếc va li**

| Hai đôi tất, một bánh mì
| Va li nhét cả số i lên đường
| Mèo ngồi chắn cửa như thường
| Chẳng buồn đưa tiễn, chẳng nhường lối nào
|
| Chìa kia tách nửa xem sao
| Nửa nào cũng mở, nửa nào cũng xoay
| Va li lại mở ra ngay
| Tất thì xếp lại, bánh này để ăn
:::

## Hai nửa đều hỏng

"Khoan đã," bà thợ khuôn nói khi cậu sắp tra chìa vào ổ. Lần này có phải chỉ là may không? Nếu có lúc cách này không ăn thua thì tuần nào trong kho của bà cũng có một chiếc va li.

Hỏi thế là phải. Lấy cỗ máy nhân đôi mặt số 1, nhân ba mặt số 2, rồi treo biển của máy lên cả hai cái móc. Chìa có $1$ và $i$ trên đường chéo chính thì xoay được và mở được, ở nước ngoài. Tách đôi ra thì được

$$S_1=\begin{pmatrix}1&0\\0&0\end{pmatrix}\qquad S_2=\begin{pmatrix}0&0\\0&1\end{pmatrix}$$

Cả hai đều xoay. Nhưng nửa thứ nhất bỏ quên mặt số 2, nửa thứ hai bỏ quên mặt số 1. Vậy chẳng nửa nào mở được cửa. Gặp bạn thì bạn làm gì với chúng?

Alice ráp chúng lại, nhưng không dùng $i$. Cô lấy nửa thứ nhất cộng với $t$ lần nửa thứ hai, trong đó $t$ là một số thực. Nửa nào cũng xoay nên tổ hợp này cũng xoay. Định thức là $t$. Lấy $t=1$ thì được chiếc chìa có $1$ và $1$, lấy $t$ khác cũng xong, chỉ trừ $0$.

Liệu có khi nào chẳng $t$ nào dùng được không? Định thức của $S_1+t\,S_2$ là một đa thức theo $t$. Tại $t=i$ đa thức này khác $0$, vì đó chính là định thức của chiếc chìa ngoại. Vậy đa thức này không đồng nhất bằng $0$, nên chỉ có vài nghiệm, nhiều nhất là bằng bậc. Số thực thì nhiều vô kể. Thế nào cũng còn một số thực $t$ dùng được, và số ấy cho ta chiếc chìa ở nhà. Với hai tấm biển trên cửa, đa thức là $(1-t)^2+t^2$, không có lấy một nghiệm thực.

![Hình 4. Định thức của tổ hợp S₁ + t S₂, cho cặp biển trên cửa và cho hai nửa hỏng. Với hai nửa hỏng, đồ thị là đường thẳng, và chỉ t = 0 cho chìa hỏng.](figs/04-vi.svg)

## Tấm nhãn ở lại nhà

Đó là một lý do, và lý do này có chỗ yếu. Oliver tìm ra ngay, vì dù sao cậu vẫn muốn đi chơi một chuyến. Nhỡ ở nhà không đủ số thì sao? Có những trường chỉ vỏn vẹn hai số, mà hai số thì thử một loáng là hết $t$.

Nhưng đã có tấm nhãn. Nhãn từ đâu mà có? Từ việc dọn $xI-A$ bằng cộng, trừ, nhân, chia. Bắt đầu với các số ở nhà và chỉ dùng bốn món ấy thì ra toàn số ở nhà. Không có bước nào để $i$ lẻn vào. Ra nước ngoài, ta cũng có thể dọn y như thế, từng bước một, mà ở mục 7.3 ta đã biết kết quả không phụ thuộc vào cách dọn. Vậy nhãn ở nước ngoài chính là nhãn ở nhà.

Phần còn lại là một chuỗi ngắn. Hai tấm biển có chìa ở nước ngoài thì ra đó dọn sẽ được cùng một nhãn. Nhãn ở đâu cũng vậy, nên dọn ở nhà cũng ra cùng một nhãn. Mà đã cùng nhãn thì có chìa, làm được ngay tại nhà, như ta đã thấy ở mục 7.5. Điều này đúng với mọi trường và mọi trường lớn hơn chứa nó, dù ở nhà có ít số đến đâu.

| | Ở nhà, trong $\mathbb R$ | Ở nước ngoài, trong $\mathbb C$ |
|---|---|---|
| Nhãn của $A$ và của $B$ | $x^2+1$ | $x^2+1$ |
| Công thức ngắn nhất | $x^2+1$ | $x^2+1$ |
| Các mảnh dưới lưỡi kéo | $x^2+1$ | $x-i,\ x+i$ |
| Mũi tên nằm yên trên đường thẳng của mình | không có | chẳng hạn $(1,-i)$ với $A$, $(1+i,1)$ với $B$ |
| $A$ và $B$ có là một máy không? | có | có |

Vậy đi một chuyến cũng có cái để xem. Ở nước ngoài người ta cắt được $x^2+1$ và tìm được vector riêng. Còn muốn biết hai tấm biển có là một máy hay không thì cứ ở nhà.

![Hình 5. Qua biên giới thì cái gì đổi, cái gì không.](figs/05-vi.svg)

Lúc tính toán, điều này rất được việc. Nếu trên hai tấm biển chỉ có phân số thì chỉ dùng phân số cũng trả lời được. Không cần căn nào, nên cũng khỏi phải làm tròn căn nào. Một chữ số sai gây ra chuyện gì, ta đã thấy ở mục 7.3.

## Chỗ không còn đúng

Nhà phải là một trường, nơi người ta được phép chia. Oliver hỏi về một ngôi nhà nhỏ hơn, chỉ có số nguyên. Lần này thì cậu đúng, mãi mới được một lần.

Lấy tấm biển có $1$ và $-1$ trên đường chéo chính. Máy này đổi dấu mặt số 2. Rồi lấy tấm biển đổi chỗ hai mặt số cho nhau. Cả hai có công thức $x^2-1$, và với phân số thì chúng là một máy. Chìa phải có hai cột $(a,a)$ và $(b,-b)$, vì phép đổi chỗ phải để yên cột thứ nhất và đổi dấu cột thứ hai. Định thức là $-2ab$. Nếu đường về $S^{-1}$ cũng chỉ có số nguyên thì cả hai định thức đều là số nguyên, mà tích của chúng bằng $1$. Vậy mỗi định thức phải là $1$ hoặc $-1$, trong khi $-2ab$ là số chẵn. Không chiếc chìa nào loại này có đường về mà không dính phân số. Với $a=b=1$, số đọc $(1,0)$ bên phải ứng với $(\tfrac12,\tfrac12)$ bên trái.

![Hình 6. Chìa với a = b = 1 đưa số nguyên tới số nguyên, nhưng cứ hai điểm thì chỉ tới được một.](figs/06-vi.svg)

Nhưng ở mục 7.3 ta đã dọn những bảng toàn số nguyên, và dọn được. Sao ở đây lại không? Ở đó mỗi ô là một con số, mà số nguyên chia cho số nguyên thì còn lại số dư nhỏ hơn. Trong $xI-A$, mỗi ô là một công thức. Muốn chia $x^2$ cho $2x$ sao cho phần dư ngắn hơn $2x$ thì phải dùng đến $\tfrac12$, mà ngôi nhà này không có $\tfrac12$.

## Con đường đã đi

![Hình 7. Từ chiếc va li tới cánh cửa mở.](figs/07-vi.svg)

::: {.verse}
**Ở nhà**

| Cộng, trừ, nhân với phép chia
| Tính hoài trong cửa, chẳng lìa khỏi sân
| Ra ngoài cắt được nhiều phần
| Tìm thêm hướng mới, máy vần chẳng lay
|
| Ngoài kia có chiếc chìa xoay
| Thì nhà cũng có được ngay một chìa
:::

Oliver chỉnh bốn cái răng thành $1,1,0,1$. Chìa xoay, và cánh cửa sắt mở ra. Mọi người cùng bước qua, mang theo cả va li.

Trước mặt họ là kho khuôn. Vẫn cái kho ấy, nhìn từ đầu bên kia. Cỗ máy nhỏ đứng trên bàn thợ, cây kéo treo trên tường. Tít phía trong có một cánh cửa sắt đang mở, và trên tấm thảm trước cửa là một con mèo đen ngồi quay lưng lại. Chú chưa hề nhúc nhích. Oliver ngồi xuống va li và ăn cái bánh mì.

Trên bàn, ai đó đã bày mấy tấm biển nhỏ cho khách, còn tấm bảng về chuyện mỗi người một cú gõ thì vẫn chưa thấy treo lại. Bạn đoán xem, tấm nào chỉ một cú gõ là tỉnh?

## Bí mật toán học

> Cho $F$ là trường con của trường $K$, và cho $A$, $B$ là các ma trận $n\times n$ trên $F$.
>
> 1. Các nhân tử bất biến của $A$ trên $K$ cũng là các nhân tử bất biến trên $F$. Vậy đa thức tối tiểu cũng không đổi.
> 2. Nếu có ma trận khả nghịch $S$ trên $K$ với $SA=BS$ thì cũng có một ma trận như thế trên $F$.
>
> **Lý do.** Dọn $xI-A$ trên $F$ thì chỉ cần các phép tính trong $F$. Kết quả cũng là dạng chuẩn Smith trên $K$, mà dạng ấy chỉ có một. Vậy hai danh sách giống nhau trên $K$ thì cũng giống nhau trên $F$, và từ đó có chìa trên $F$.
>
> **Lý do trực tiếp cho $\mathbb R$ và $\mathbb C$.** Viết $S=S_1+i\,S_2$ với $S_1$, $S_2$ thực. Khi đó $S_1A=BS_1$ và $S_2A=BS_2$. Đa thức $\det(S_1+t\,S_2)$ khác $0$ tại $t=i$, nên chỉ có hữu hạn nghiệm, và có số thực $t$ cho một chiếc chìa khả nghịch.
>
> **Chú ý.** Cách phân tích thành nhân tử phụ thuộc vào trường, kéo theo các ước sơ cấp, các vector riêng và dạng Jordan cũng thế. Nếu thay trường bằng các số nguyên thì khẳng định 2 không còn đúng.

Cách đọc các ký hiệu: $F$ là nhà, $K$ là nước ngoài, chẳng hạn $\mathbb R$ và $\mathbb C$, hoặc tập số hữu tỉ $\mathbb Q$ và $\mathbb R$. "Trên $F$" nghĩa là mọi con số, kể cả các số của $S^{-1}$, đều lấy từ $F$. Số $i$ có bình phương bằng $-1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai nửa của chiếc chìa | Cái va li xếp lại | Bỏ được số $i$ |
| Tổ hợp $S_1+t\,S_2$ | Hai nửa hỏng ráp thành một chiếc lành | Chữa chìa bằng một số $t$ thích hợp |
| Nhãn không đổi | Bốn món đồ nghề, không có lối qua biên giới | Ở nhà mà trả lời |
| Cái có đổi | Cây kéo ở nước ngoài | Cắt và tìm vector riêng thì phải biết đang ở trường nào |
| Số nguyên | Hai điểm thì tới được một | Không được chia thì có thể hỏng |

## Thử nghĩ xem

1. Hãy tìm một chiếc chìa khác cho hai tấm biển trên cửa. Lấy $w=(0,1)$ làm cột thứ nhất, và một nhịp của máy bên phải làm cột thứ hai.
2. Hai tấm biển toàn phân số có một chiếc chìa với $\sqrt2$ trên răng. Có chiếc chìa nào chỉ gồm phân số không?
3. Tấm biển có hai hàng $0,2$ và $1,0$ có công thức $x^2-2$. Trên các phân số, máy này có tấm biển đường chéo không? Còn trên số thực?

::: {.answers}
**Lời giải.** 1. Một nhịp đưa $(0,1)$ tới $(-2,-1)$. Chìa có hai cột $(0,1)$ và $(-2,-1)$, định thức là $0\cdot(-1)-(-2)\cdot1=2$. Đó chính là nửa thứ hai trong chìa của Oliver. 2. Có. Nhà là $\mathbb Q$, nước ngoài là $\mathbb R$, và nhãn không đổi khi qua biên giới. 3. Trên các phân số thì không, vì không phân số nào có bình phương bằng $2$. Trên số thực thì có, với $\sqrt2$ và $-\sqrt2$.
:::

## Ghi chú lịch sử

**Đi rồi về.** Rafael Bombelli sống ở Ý vào thế kỷ mười sáu. Ông viết ra các quy tắc tính với căn bậc hai của số âm. Lúc đầu chính ông cũng không tin chúng. Nhiều người sẽ thấy chuyện này thật ngông, ông viết, và bản thân ông có thời cũng thấy nó "ngụy biện nhiều hơn là thật". Nhưng rồi ông cho thấy chúng dùng được vào việc gì. Công thức giải phương trình bậc ba đôi khi cho ra một biểu thức có những căn như thế, và với các quy tắc của ông, người ta vẫn rút ra được nghiệm thực đúng. Phép tính ra khỏi các số thực rồi lại về với số thực.

*Nguồn: MacTutor History of Mathematics, "Rafael Bombelli".*
