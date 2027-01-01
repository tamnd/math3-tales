---
title: Vẫn tấm biển ấy, làm nghề khác
form: 2
quote: "Ba chục năm nay tôi đỡ cỗ máy ấy trên lưng, vậy mà chưa một lần nó hỏi xem tôi nghĩ gì về nó."
by: "Cái nền của sảnh số mười"
---

Bà thợ lát nền ở Xưởng Tối cả đời làm việc trong tư thế quỳ, thành ra bà nhận người quen bằng giày. "Chào cháu dây giày nâu," bà bảo Oliver. "Cháu đang đứng lên xi măng ướt của bà đấy."

Bà đang sửa nền cho một cỗ máy và muốn hỏi ý kiến mọi người. Trên máy có một tấm biển đồng nhỏ ghi bốn con số, chuyện ấy thì chẳng lạ. Lạ là dưới nền, ngay bên dưới, lại có một tấm biển đồng nữa, cũng bốn con số ấy, trong khi dưới đó xưa nay có gì chuyển động đâu. Cả hai tấm đều ghi

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

"Một trong hai ta đã đúc thừa một tấm," bà thợ bảo cái nền, và nhìn nó với vẻ trách móc.

Alice đã cởi giày cho chắc, và bước lên. Hai bên tấm biển có hai tấm đế bằng đồng đặt trên con lăn, cách nhau vừa đúng tầm hai bàn chân. Đế nào cũng đẩy đi được một chút, hướng nào cũng được. Giữa hai đế là một mặt số. Alice đẩy đế trái tới trước một bước, kim vẫn chỉ số 0. Cô đẩy tiếp đế phải thì kim nhúc nhích.

## Hai mũi tên, một con số

Tấm biển trên máy thì ta đã quen từ chương đầu của cuốn sách này. Đưa vào một cú đẩy $\mathbf u$, máy trả ra cú đẩy $A\mathbf u$. Ở sảnh này người ta gọi thứ máy như thế là **máy chuyển**. Còn cái máy dưới nền nhận vào hai mũi tên, mỗi bàn chân một mũi, và thứ nó trả ra không phải là mũi tên. Đó chỉ là một con số trên mặt số. Bà thợ gọi nó là **máy đo**.

![Hình 1. Bên trên: một mũi tên đi vào, một mũi tên đi ra. Bên dưới: hai mũi tên đi vào, một con số đi ra. Hai tấm biển ghi cùng bốn con số.](figs/01-vi.svg)

Giáo sư Abel nhấc cái nắp đồng lên. Dưới mỗi đế có ba kim đo. Kim thứ nhất đọc số thứ nhất của cú đẩy, kim thứ hai đọc số thứ hai, còn kim thứ ba đọc tổng của hai số. Máy đo lấy số chỉ của mỗi kim bên trái nhân với số chỉ của kim cùng loại bên phải, rồi cộng ba tích lại. Chẳng hạn bên trái là $\mathbf u=(1;\ 0)$, bên phải là $\mathbf v=(1;\ 1)$:

| Kim đo | Bên trái, với (1; 0) | Bên phải, với (1; 1) | Tích |
|---|---:|---:|---:|
| Số thứ nhất | 1 | 1 | 1 |
| Số thứ hai | 0 | 1 | 0 |
| Tổng hai số | 1 | 2 | 2 |
| **Mặt số** | | | **3** |

Vậy là từng kim một đem cú đẩy bên trái cân với cú đẩy bên phải, và mặt số ghi kết quả chung. Bây giờ làm lại bằng chữ. Ba tích là $u_1v_1$, $u_2v_2$ và $(u_1+u_2)(v_1+v_2)$. Cộng lại, ta được

$$2u_1v_1+u_1v_2+u_2v_1+2u_2v_2.$$

Bốn con số trên tấm biển hiện ra ở đây! Số ở hàng $i$, cột $j$ đứng trước $u_iv_j$. Viết bằng ma trận thì đó là $\mathbf u^{\mathsf T}A\mathbf v$. Chữ T nhỏ là phép chuyển vị: nó đặt mũi tên bên trái nằm ngang thành một hàng, như ở tập A1.

Quy tắc này thuộc loại gì? Alice giữ đế trái ở $(1;\ 0)$ và chỉ xê dịch đế phải. Khi ấy mặt số chỉ $2v_1+v_2$, tức là một phiếm hàm tuyến tính, loại dụng cụ treo kín bức tường ở Chương 3. Cộng hai cú đẩy bên phải thì hai số chỉ cộng lại. Nhân đôi cú đẩy bên phải thì số chỉ cũng gấp đôi. Giữ yên đế phải và xê dịch đế trái thì cũng như vậy.

![Hình 2. Mũi tên bên trái được giữ ở (1; 0). Các mũi tên bên phải kết thúc trên cùng một đường thì cho cùng số chỉ, và các đường ấy cách đều nhau.](figs/02-vi.svg)

Một quy tắc $B(\mathbf u,\mathbf v)$ nhận hai vector, trả về một số thuộc trường đang dùng, và tuyến tính ở mỗi chỗ khi chỗ kia được giữ yên, gọi là một **dạng song tuyến tính**. Cứ coi nó như một phép tính có hai ô trống: điền đủ hai ô thì được một con số. Nó không tuyến tính theo cả hai ô cùng lúc. Hai mũi tên $(1;\ 0)$ và $(1;\ 1)$ cho số $3$. Nhân đôi cả hai thì mặt số chỉ $12$, vì mỗi lần nhân đôi được tính riêng.

## Oliver đỡ một chuyến đi

Nền làm xong thì hóa ra nằm hơi chéo. Xưởng bèn quyết định đo bằng hai cây **thước** mới. Hai cây cũ là $(1;\ 0)$ và $(0;\ 1)$. Hai cây mới, ghi bằng số cũ, là $\mathbf r_1=(1;\ 0)$ và $\mathbf r_2=(1;\ 1)$. Chúng là một cơ sở, mà cơ sở là do người ta chọn: người khác đo thì cú đẩy vẫn y nguyên, chỉ có hai con số của nó đổi đi.

Cỗ máy có người thợ máy riêng. Ông làm tấm biển mới cho nó, đúng như ở Chương 6 của tập A1. Ông cho từng cây thước đi qua máy rồi ghi kết quả bằng thước mới. Cây thứ nhất đi ra thành $(2;\ 1)$, tức là $\mathbf r_1+\mathbf r_2$. Cây thứ hai đi ra thành $(3;\ 3)$, tức là $3\mathbf r_2$. Đó là hai cột:

$$\text{máy chuyển, thước mới:}\quad\begin{pmatrix}1&0\\1&3\end{pmatrix}.$$

Oliver được giao mang tấm biển xuống thang. Dọc đường cậu nảy ra một ý. Trước kia hai tấm giống hệt nhau thì bây giờ cũng phải giống nhau chứ! Cậu nhờ đúc thêm một tấm y như thế, vặn vào nền, và về nhà trước giờ trà.

Bà thợ không yên tâm, bèn thử mũi tên $\mathbf w=(2;\ 1)$ dưới cả hai chân. Hồi chưa đổi, nó cho $2\cdot4+2+2+2\cdot1=14$. Với thước mới, $\mathbf w$ là $\mathbf r_1+\mathbf r_2$, nên hai số của nó là $(1;\ 1)$. Tấm biển của Oliver cho

$$1\cdot1+0\cdot1+1\cdot1+3\cdot1=5.$$

Không ai động đến kim đo, đế đồng hay mũi tên cả. Một cái nền hôm thứ hai bảo $14$, hôm thứ ba bảo $5$, chỉ vì có người mới mua thước, thì chẳng đo được cái gì.

![Hình 3. Một mũi tên và hai cặp thước. Đo bằng thước cũ thì được 2 và 1, bằng thước mới thì được 1 và 1. Mũi tên vẫn là một.](figs/03-vi.svg)

Vậy tấm biển đúng phải tìm thế nào? Alice đọc lại xem bốn con số có nghĩa gì. Số ở hàng $i$, cột $j$ là số chỉ khi cây thước $i$ nằm dưới chân trái và cây thước $j$ nằm dưới chân phải. Thế là cô đặt hai cây thước mới xuống dưới chân, lần lượt từng cặp.

![Hình 4. Bốn lần đọc với hai cây thước mới. Bốn số chỉ ấy là bốn con số của tấm biển mới.](figs/04-vi.svg)

$$\text{máy đo, thước mới:}\quad\begin{pmatrix}2&3\\3&6\end{pmatrix}$$

Với $\mathbf w$, tấm này cho $2+3+3+6=14$, đúng như phải thế.

## Vì sao hai nghề có hai luật

Oliver muốn biết mình sai ở đâu, vì hai tấm biển trước kia giống nhau thật. Giáo sư bảo cậu tạm quên đôi thước chéo, và lấy hai cây thước dài gấp đôi thước cũ.

Đo bằng thước dài gấp đôi thì các số của mũi tên nào cũng còn một nửa. Với máy chuyển, việc này không ảnh hưởng gì. Số đi vào còn một nửa, số đi ra cũng phải còn một nửa, nên tấm biển cũ vẫn dùng tốt. Với máy đo thì có hai mũi tên đi vào, mũi nào cũng còn một nửa. Tích của hai nửa là một phần tư. Nhưng thứ đi ra là một số chỉ, chẳng ai lấy thước mà đo nó. Nó phải y như trước. Vậy tấm biển phải bù lại chỗ hụt ấy, tức là lớn gấp bốn:

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}\ \text{giữ nguyên, hoặc thành}\ \begin{pmatrix}8&4\\4&8\end{pmatrix}.$$

Khác nhau là ở cửa ra. Máy chuyển trả ra một mũi tên, mà muốn ghi mũi tên thì phải dùng thước. Máy đo trả ra một số chỉ, và ở cửa vào nó nhận hai mũi tên chứ không phải một.

Cặp thước nào cũng vậy. Hãy viết hai cây thước mới thành hai cột của một ma trận $P$. Đó là cuốn từ điển ở tập A1: nếu $\mathbf u'$ ghi các số mới của một mũi tên thì $P\mathbf u'$ là các số cũ. Máy chuyển cần tra từ điển một lần ở cửa vào, và một lần tra ngược ở cửa ra:

$$\text{máy chuyển:}\qquad P^{-1}AP.$$

Máy đo cần tra cho mũi tên bên trái và cho mũi tên bên phải:

$$(P\mathbf u')^{\mathsf T}A\,(P\mathbf v')=\mathbf u'^{\,\mathsf T}\bigl(P^{\mathsf T}AP\bigr)\mathbf v'.$$

Ở vế trái ta đã dùng một điều: chuyển vị một tích thì thứ tự đảo lại, $(P\mathbf u')^{\mathsf T}=\mathbf u'^{\,\mathsf T}P^{\mathsf T}$. Vậy tấm biển mới là

$$\text{máy đo:}\qquad P^{\mathsf T}AP.$$

![Hình 5. Chỗ nào có mũi tên đi vào hay đi ra thì chỗ đó có cuốn từ điển P. Con số thì không cần dịch.](figs/05-vi.svg)

Với $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ ta thử lại được ngay trên một mẩu giấy:

$$\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}2&1\\1&2\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}2&3\\3&6\end{pmatrix}.$$

Hai ma trận liên hệ với nhau qua $P^{\mathsf T}AP$, với $P$ khả nghịch, gọi là **tương đẳng**. Chúng là một máy đo ghi theo hai cặp thước. Còn hai ma trận đồng dạng, liên hệ qua $P^{-1}AP$, là một máy chuyển.

::: {.verse}
**Lời tấm biển dưới nền**

| Anh tôi đón một mũi tên,
| Trả ra một mũi đặt bên tay người.
| Thước thay thì dịch hai nơi:
| Dịch khi đưa tới, dịch lời trả ra.
| Dưới nền, tôi đợi người qua,
| Hai chân hai mũi, tôi là cái cân.
| Mũi nào cũng dịch một lần,
| Số tôi đọc được chẳng cần đổi thay.
:::

## Những gì ở lại

Đã đổi thước thì phải biết còn trông cậy được vào cái gì. Giáo sư kẻ một vạch giữa bảng đen.

| | Máy chuyển | Máy đo |
|---|---|---|
| Nhận gì, trả gì | một mũi tên, một mũi tên | hai mũi tên, một con số |
| Tấm biển mới | $P^{-1}AP$ | $P^{\mathsf T}AP$ |
| Định thức | vẫn là $3$ | nhân với $(\det P)^2$, thước dài gấp đôi thì $3\cdot16=48$ |
| Trị riêng $1$ và $3$ | ở lại | không ở lại |
| Hạng | ở lại | ở lại |
| Hai bên đường chéo chính có số bằng nhau | có thể mất | ở lại |

Khi dùng số thực thì $(\det P)^2$ dương, nên dấu của định thức cũng ở lại. Còn hạng thì vì sao ở lại? Có những mũi tên bên phải đo với mũi tên bên trái nào cũng được $0$. Dùng thước nào cũng thế, vì số chỉ không phụ thuộc vào thước. Chúng làm thành một không gian, và hạng bằng số cây thước trừ đi số chiều của không gian ấy.

Nếu $B(\mathbf u,\mathbf v)=B(\mathbf v,\mathbf u)$ với mọi cặp thì dạng ấy là **đối xứng**. Đó là tính chất của chính máy đo, dùng thước nào cũng thế, và tấm biển trong cơ sở nào cũng cho thấy điều ấy: hai bên đường chéo chính soi gương vào nhau.

Vì sao ở tập A1 chẳng ai dặn trước? Vì ở Chương 12 của tập ấy, cây thước nào cũng dài $1$ và vuông góc với nhau. Với những cây thước như thế, $P^{\mathsf T}=P^{-1}$, nên hai luật là một. Hãy quay đôi thước cũ một góc vuông thành $\mathbf r_1=(0;\ 1)$ và $\mathbf r_2=(-1;\ 0)$. Trên máy đo, mỗi cây đo với chính nó được $2$, hai cây đo với nhau được $-1$. Còn cỗ máy đưa $\mathbf r_1$ thành $(1;\ 2)=2\mathbf r_1-\mathbf r_2$ và đưa $\mathbf r_2$ thành $(-2;\ -1)=-\mathbf r_1+2\mathbf r_2$. Vậy cả hai nghề đều được tấm biển $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$. Cách đi tắt của Oliver được phép dùng với đúng loại thước ấy, và cậu ghi ngay vào sổ.

Tích vô hướng cũng là một máy đo, với tấm biển $\begin{pmatrix}1&0\\0&1\end{pmatrix}$. Đo bằng hai cây thước $(1;\ 0)$ và $(1;\ 1)$ thì tấm biển của nó thành $\begin{pmatrix}1&1\\1&2\end{pmatrix}$. Người nghiên cứu tinh thể hay dùng những tấm biển như thế, vì các cạnh của tinh thể nhiều khi không vuông góc với nhau. Nhờ tấm biển, từ những con số đo chéo họ lấy lại được chiều dài thật. Mũi tên có số mới là $3$ và $-1$ thì bình phương chiều dài bằng $9-3-3+2=5$. Tính bằng số cũ, nó là $(2;\ -1)$, và $4+1=5$.

## Một hướng bị tê

Trong kho còn ba máy đo nữa.

| Tấm biển | Số chỉ | Lạ ở chỗ nào |
|---|---|---|
| $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $u_1v_1$ | $(0;\ 1)$ đo với mũi tên nào cũng được $0$ |
| $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ | $u_1v_1-u_2v_2$ | $(1;\ 1)$ đo với chính nó được $0$, nhưng đo với $(1;\ 0)$ được $1$ |
| $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | $u_1v_1+2u_1v_2+u_2v_2$ | $(1;\ 0)$ trái, $(0;\ 1)$ phải thì được $2$, đổi chân thì được $0$ |

Máy thứ nhất đã tê hẳn một hướng. Nếu có một vector khác vector 0 mà đo với vector nào cũng được $0$ thì dạng ấy gọi là **suy biến**. Chuyện này xảy ra khi và chỉ khi định thức bằng $0$. Thật vậy, cho mũi tên bên phải $\mathbf v$ có $\mathbf u^{\mathsf T}A\mathbf v=0$ với mọi $\mathbf u$. Lấy $\mathbf u$ là cây thước thứ nhất thì ta đọc được số thứ nhất của $A\mathbf v$, lấy cây thứ hai thì được số thứ hai. Cả hai số đều bằng $0$, nên $A\mathbf v=\mathbf 0$. Bên trái cũng vậy, chỉ thay $A$ bằng $A^{\mathsf T}$, mà hai định thức bằng nhau. Máy thứ hai không suy biến. Một mũi tên đo với chính nó được $0$, nhưng đo với mũi tên khác thì kim vẫn có thể nhích. Máy thứ ba thì không đối xứng, nên phải nói rõ chân nào là chân trái.

## Con đường đã đi

![Hình 6. Từ hai tấm đế đồng đến hai luật đổi thước.](figs/06-vi.svg)

Oliver tháo tấm biển của mình ra. Bà thợ treo nó lên tường làm tranh. Vào chỗ cũ bà lắp tấm biển đúng, và bên dưới khắc thêm mấy chữ nhỏ: tên hai cây thước.

Rồi bà rút trong tạp dề ra một bản vẽ. Đó là đơn đặt nền cho sảnh bên cạnh, và trong đó có một con số làm bà bực đến nỗi đã khoanh tròn nó lại. Con số ấy nằm ngoài đường chéo chính. Tấm biển của máy đo thay đổi theo thước. Vậy có tìm được đôi thước nào làm cho những con số như thế bằng $0$ không?

## Bí mật toán học

> **Dạng song tuyến tính:** cho $V$ là không gian vector trên trường $F$. Quy tắc $B$ đặt tương ứng mỗi cặp vector của $V$ với một số $B(\mathbf u,\mathbf v)$ của $F$ là một dạng song tuyến tính nếu nó tuyến tính theo $\mathbf u$ khi $\mathbf v$ cố định, và tuyến tính theo $\mathbf v$ khi $\mathbf u$ cố định.
>
> **Ma trận của dạng:** nếu $V$ có cơ sở $\mathbf r_1,\dots,\mathbf r_n$ thì $a_{ij}=B(\mathbf r_i,\mathbf r_j)$, và $B(\mathbf u,\mathbf v)=\mathbf x^{\mathsf T}A\mathbf y$, với $\mathbf x$, $\mathbf y$ là tọa độ của $\mathbf u$, $\mathbf v$.
>
> **Đổi cơ sở:** nếu các cột của $P$ là các vector cơ sở mới viết bằng tọa độ cũ thì ma trận của dạng trở thành $P^{\mathsf T}AP$ (tương đẳng), còn ma trận của toán tử trở thành $P^{-1}AP$ (đồng dạng).
>
> **Những gì ở lại:** hai ma trận tương đẳng có cùng hạng, và $\det(P^{\mathsf T}AP)=(\det P)^2\det A$. Dạng suy biến khi và chỉ khi $\det A=0$.

Hãy đọc $a_{ij}$ là "thước $i$ bên trái, thước $j$ bên phải". Ở đây số chiều phải hữu hạn, vì một tấm biển chỉ có hữu hạn hàng. Riêng định nghĩa thì không gian nào cũng dùng được. Lỡ quên luật nào của nghề nào, bạn hãy lấy hai cây thước dài gấp đôi rồi hỏi: cái gì phải giữ nguyên?

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dạng song tuyến tính | Hai tấm đế và một mặt số | So sánh hai vector |
| $a_{ij}=B(\mathbf r_i,\mathbf r_j)$ | Đặt từng cặp thước xuống dưới chân | Đọc ra tấm biển mà không phải học thuộc |
| $P^{\mathsf T}AP$ | Hai cửa vào, cửa ra là một con số | Đổi thước cho máy đo |
| $P^{-1}AP$ | Một cửa vào, một cửa ra | Đổi thước cho máy chuyển |
| $P^{\mathsf T}=P^{-1}$ | Đôi thước quay một góc vuông | Khi nào hai luật là một |
| Suy biến | Một hướng bị tê | Tìm cái mà máy đo không thấy |

## Thử nghĩ xem

1. Hai cây thước mới dài gấp ba thước cũ. Tấm biển của máy chuyển thay đổi thế nào, tấm biển của máy đo thay đổi thế nào?
2. Có người tráo hai cây thước, thành ra $\mathbf r_1=(0;\ 1)$ và $\mathbf r_2=(1;\ 0)$. Trong hai tấm biển $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ của ta, tấm nào thay đổi?
3. Vì sao không có cách chọn thước nào biến một máy đo suy biến thành không suy biến? Hãy trả lời một lần mà không dùng ma trận.

::: {.answers}
**Lời giải.** 1. Máy chuyển vẫn giữ $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Với máy đo, số nào cũng gấp chín lần: $\begin{pmatrix}18&9\\9&18\end{pmatrix}$. 2. Không tấm nào. Trên máy đo, cây thước nào đo với chính nó cũng được $2$, hai cây đo với nhau được $1$, gọi tên cây nào trước cũng thế. Với máy chuyển, cây nào cũng thành hai lần chính nó cộng với cây kia. 3. Nếu một mũi tên đo với mũi tên nào cũng được $0$ thì dùng thước nào nó vẫn vậy, vì số chỉ không phụ thuộc vào thước. Nói bằng ma trận: $\det$ được nhân với $(\det P)^2$, mà $0$ nhân lên vẫn là $0$.
:::

## Ghi chú lịch sử

**Einstein cần một người bạn.** Tháng 8 năm 1912, Albert Einstein trở lại Zürich và đang bế tắc với lý thuyết về lực hấp dẫn. Ông tìm đến Marcel Grossmann, người bạn mà thời sinh viên ông từng mượn những cuốn vở ghi bài rất cẩn thận. Grossmann chỉ cho ông một phép tính mà Gregorio Ricci-Curbastro đã xây dựng ở Ý từ năm 1884 đến năm 1894, khi nghiên cứu các dạng toàn phương vi phân. Tháng 10 năm ấy Einstein viết rằng cả đời ông chưa bao giờ phải vất vả đến thế, và nay ông kính trọng toán học vô cùng. Trước đó, những phần tinh tế của nó ông vẫn coi là thứ "xa xỉ". Năm 1913 bài báo đầu tiên về thuyết tương đối rộng ra đời: Einstein viết phần vật lý, Grossmann viết phần toán. Phép tính ấy ghi rõ mỗi đại lượng thay đổi theo luật nào khi người ta đổi thước.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Marcel Grossmann" và "Gregorio Ricci-Curbastro", MacTutor.*
