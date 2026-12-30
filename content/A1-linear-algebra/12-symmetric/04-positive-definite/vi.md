---
title: Chiếc bát luôn đưa viên bi về đáy
form: 2
quote: "Người ta đi quanh cái đĩa rồi gật gù. Tôi thì chảy thẳng đến chỗ họ quên xem."
by: "Xúp, thanh tra đồ gốm"
---

Ông Frederick chỉ tin một nhà phê bình, và đó là một viên bi. Mỗi khi có chiếc bát mới rời bàn xoay, ông đặt viên bi gần miệng bát rồi thả tay. Viên bi lăn về đáy thì chiếc bát dùng được. Viên bi không về thì chiếc bát trở lại thành đất sét.

Chiếc đĩa trong thùng hàng thứ hai được nặn đúng như tấm thiếp yêu cầu. Tại điểm $(x;y)$, mặt đĩa cao

$$x^2+4xy+y^2$$

so với chính giữa, hoặc thấp hơn chính giữa nếu con số ấy âm. Oliver thử đĩa trước cả viên bi. Cậu ngắm từ trái sang phải: hai bên đều có độ cao $1$ rồi $4$. Cậu ngắm từ trước ra sau: cũng $1$ rồi $4$. Thế là cậu ngồi xuống trước đĩa và rót xúp.

| Điểm | Độ cao | Nhìn từ giữa đĩa |
|---|---|---|
| $(1;0)$ | $1$ | dốc lên |
| $(0;1)$ | $1$ | dốc lên |
| $(1;1)$ | $6$ | dốc lên |
| $(1;-1)$ | $-2$ | dốc xuống |
| $(2;-2)$ | $-8$ | xuống rất sâu |

Xúp thì không cần bảng. Xúp tìm ra hướng $(1;-1)$ ngay lập tức, chảy xuống đó, tràn qua mép, mà Oliver lại ngồi đúng góc ấy. Làm sao biết chắc một chiếc bát đúng là chiếc bát, mà không phải rót xúp thử theo mọi hướng?

![Hình 1. Bốn đường đi từ giữa đĩa ra. Ba đường dốc lên. Đường thứ tư dốc xuống, và xúp chỉ cần một đường như thế.](figs/01-vi.svg)

::: {.verse}
**Đĩa xúp**

| Trái phải đều dốc lên,
| Trước sau cao như vậy.
| Tôi rót đầy đĩa xúp,
| Yên tâm ngồi xuống đấy.
|
| Nhưng có một lối chéo
| Dốc xuống chỗ tôi ngồi.
| Xúp tìm ra tức khắc,
| Quần tôi ướt sũng rồi.
|
| Vậy trước khi rót xúp,
| Hãy thử đủ mọi chiều.
| Chỉ một chiều đi xuống
| Cũng đủ giặt hơi nhiều.
:::

## Bát, máng và yên ngựa

Độ cao ấy là một dạng toàn phương, $\mathbf x\cdot A\mathbf x$, và truyện trước cho biết khi đo theo các trục của nó, ta được $\lambda_1u^2+\lambda_2v^2$. Chiếc đĩa có ma trận $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ với hai trị riêng $3$ và $-1$. Dấu trừ gây chuyện chính ở chỗ ấy: dọc theo một trục, mặt đĩa đi xuống chứ không đi lên. Mặt như thế gọi là **mặt yên ngựa**, vì hai chân người cưỡi buông xuống hai bên, còn trước mặt và sau lưng thì nhô cao. Ma trận của mặt yên ngựa gọi là **không xác định dấu**: dạng toàn phương của nó có cả giá trị dương lẫn giá trị âm.

Nếu mọi trị riêng đều dương thì đi khỏi chính giữa theo hướng nào cũng là đi lên. Khi đó ma trận đối xứng $A$ gọi là **xác định dương**. Viết gọn: $\mathbf x\cdot A\mathbf x>0$ với mọi mũi tên $\mathbf x$ khác $\mathbf 0$. Đứng giữa chiếc bát và yên ngựa là **chiếc máng**. Mặt máng không dốc xuống ở phía nào cả, nhưng có một đường nằm ngang. Ma trận của nó chỉ là **nửa xác định dương**: giá trị không bao giờ âm, nhưng có thể bằng $0$ ở những điểm khác chính giữa.

![Hình 2. Ba mặt cong, kèm trị riêng của từng ma trận. Chỉ ở mặt thứ nhất viên bi mới lăn về đáy.](figs/02-vi.svg)

Nhìn các số trong ma trận thì không đoán được đó là mặt nào. Oliver đã thử đoán. Cả bốn số của chiếc đĩa đều dương nên cậu cứ ngỡ đĩa tốt. Nhưng hãy so hai ma trận này:

| Ma trận | Các số trong đó | Dạng toàn phương | Là mặt gì |
|---|---|---|---|
| $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ | đều dương | $x^2+4xy+y^2$ | yên ngựa |
| $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ | có hai số âm | $x^2+y^2+(x-y)^2$ | bát |

Ma trận thứ hai là ma trận của hai ấm trà nối bằng lò xo. Dạng của nó là tổng ba bình phương nên không thể âm. Ở ma trận thứ nhất, số hạng chứa $xy$ quá mạnh so với hai bình phương. Khi $x$ và $y$ trái dấu, nó kéo mặt đĩa xuống nhiều hơn mức hai bình phương nâng lên được.

## Năm cánh cửa

Có vô số hướng, không ai đi thử hết được. May thay, có năm cách kiểm tra chỉ cần vài con số. Alice thử lần lượt với $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, một chiếc bát đã được viên bi chấp nhận.

1. **Mọi hướng.** Viết dạng toàn phương thành tổng các bình phương: $2x^2+2xy+2y^2=x^2+y^2+(x+y)^2$. Tổng này lớn hơn $0$, trừ khi $x=y=0$.
2. **Trị riêng.** Chúng là $3$ và $1$, đều dương.
3. **Một ma trận nhân với chuyển vị của nó.** Ở cánh cửa thứ nhất, ba số được bình phương là $x$, $y$ và $x+y$. Ma trận $R$ có ba hàng $(1;0)$, $(0;1)$ và $(1;1)$ biến $\mathbf x$ thành đúng ba số ấy. Vậy dạng toàn phương là bình phương độ dài của $R\mathbf x$, tức là $\mathbf x\cdot R^{\mathsf T}R\,\mathbf x$, và $A=R^{\mathsf T}R$. Dạng này chỉ bằng $0$ khi $R\mathbf x=\mathbf 0$. Với một chiếc bát, chỉ riêng $\mathbf x=\mathbf 0$ được phép về đó, nên các cột của $R$ phải độc lập tuyến tính.
4. **Định thức con chính góc trái.** Cắt từ góc trên bên trái ra các hình vuông cỡ $1$, cỡ $2$, cứ thế tiếp tục, rồi tính định thức của từng hình. Ở đây ta được $2$ và $2\cdot2-1\cdot1=3$, đều dương.
5. **Phần tử trụ.** Tách $x$ ra bằng cách thêm bớt cho đủ bình phương: $2\left(x+\tfrac12y\right)^2+\tfrac32y^2$. Hai số $2$ và $\tfrac32$ đứng trước các bình phương gọi là **phần tử trụ**, đúng những số mà phép khử để lại trên đường chéo chính. Chúng đều dương.

![Hình 3. Năm cách kiểm tra với các số của một chiếc bát và của đĩa xúp. Với mỗi ma trận, cả năm cách cho cùng một câu trả lời.](figs/03-vi.svg)

Cả năm cánh cửa đều dẫn vào một căn phòng, và chiếc bát nào qua được một cửa thì cửa nào cũng qua được. Hai cửa đầu ta đã biết. Từ các trị riêng, ta còn dựng được ma trận $R$ cho cửa thứ ba. Theo các trục của mình, dạng toàn phương là $\lambda_1u^2+\lambda_2v^2$, tức là tổng bình phương của $\sqrt{\lambda_1}\,u$ và $\sqrt{\lambda_2}\,v$. Hãy để $R$ làm ra hai số này. Phải lấy căn, nên không trị riêng nào được âm.

Sở dĩ dùng định thức được là vì một phần của chiếc bát vẫn là bát. Nếu chỉ cho phép những điểm có $y=0$ thì viên bi vẫn phải về đáy, và phần ấy có ma trận là hình vuông nhỏ hơn. Định thức của mỗi hình vuông như vậy bằng tích các trị riêng của nó, nên phải dương.

Từ các định thức, ta sang được các phần tử trụ. Phép khử lấy một hàng trừ đi bội của một hàng ở trên, và việc ấy không làm thay đổi định thức nào trong số này. Cuối cùng, dưới các phần tử trụ chỉ còn số $0$, và mỗi định thức bằng tích các phần tử trụ nằm trong nó: $2$, rồi $2\cdot\tfrac32=3$. Vậy mỗi phần tử trụ bằng một định thức chia cho định thức đứng ngay trước. Mọi định thức đều dương thì mọi phần tử trụ cũng dương, và dạng toàn phương là tổng các bình phương với những số dương đứng trước. Thế là ta lại đứng ở cửa thứ nhất.

![Hình 4. Các hình vuông ở góc của một ma trận ba hàng. Định thức của chúng là 2, 3 và 4, nên ma trận này xác định dương.](figs/04-vi.svg)

Vào cửa nào thì tùy cỡ ma trận. Với hai hàng, tính định thức là nhanh nhất. Với một nghìn hàng, máy tính dùng các phần tử trụ, vì đằng nào nó cũng phải làm phép khử, và các số ấy tự hiện ra.

## Cẩn thận với số 0

Nghe thì có vẻ hợp lý: muốn nhận ra chiếc máng, cứ dùng những cách trên và cho phép thêm số $0$. Với trị riêng thì đúng. Với các định thức con chính góc trái thì sai. Lấy ma trận $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$. Hai định thức của nó là $0$ và $0$, không số nào âm. Nhưng dạng toàn phương của nó là $-y^2$, dốc xuống ở cả hai phía, như một mái nhà. Trong ma trận này, định thức đầu bằng $0$ thì định thức sau cũng bằng $0$, dù ở vị trí cuối là số nào. Số $-1$ đứng đó bị che mất.

| Ma trận | Định thức con chính góc trái | Trị riêng | Là mặt gì |
|---|---|---|---|
| $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $1$; $0$ | $2$; $0$ | máng, vì dạng là $(x+y)^2$ |
| $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$ | $0$; $0$ | $0$; $-1$ | mái nhà, vì dạng là $-y^2$ |

Vậy hễ gặp số $0$ trong các định thức ấy, hãy quay về tính trị riêng.

## Vì sao có câu trả lời tốt nhất

Đáy của chiếc bát cũng có thể nằm ở chỗ khác trên bàn. Trước hết hãy xem trường hợp một biến. Đường cong $x^2-4x$ là $(x-2)^2-4$, nên thấp nhất tại $x=2$. Nó có dạng $\tfrac12ax^2-bx$ với $a=2$, $b=4$, và $2$ chính là nghiệm của $ax=b$. Hễ $a$ dương thì lúc nào cũng vậy. Từ chỗ có $ax=b$, đi thêm một bước $h$ thì độ cao thay đổi $axh-bh+\tfrac12ah^2$. Hai số hạng đầu triệt tiêu nhau. Còn lại $\tfrac12ah^2$, và số này tăng ở cả hai phía.

Với ma trận, phép tính vẫn y như vậy. Độ cao là $\tfrac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$. Từ chỗ có $A\mathbf x=\mathbf b$, đi thêm một mũi tên $\mathbf h$ thì độ cao thay đổi

$$\mathbf h\cdot A\mathbf x-\mathbf h\cdot\mathbf b+\tfrac12\,\mathbf h\cdot A\mathbf h=\tfrac12\,\mathbf h\cdot A\mathbf h$$

Với một chiếc bát, số này dương. Vậy điểm thấp nhất là nghiệm của $A\mathbf x=\mathbf b$, và một viên bi lăn về đáy là đã giải xong hệ phương trình. Với $\mathbf b=(4;5)$ và ma trận của Alice, viên bi dừng tại $(1;2)$.

![Hình 5. Chiếc bát nhìn từ trên xuống, như bản đồ có các đường đồng mức. Điểm thấp nhất (1; 2) là nghiệm của hai phương trình.](figs/05-vi.svg)

Ở chương trước, ta đi tìm câu trả lời tốt nhất cho hệ $A\mathbf x=\mathbf b$ gồm những phương trình mâu thuẫn nhau. Sai số là bình phương độ dài của $A\mathbf x-\mathbf b$. Nhân ra, phần chứa hai lần $\mathbf x$ là $\mathbf x\cdot A^{\mathsf T}A\,\mathbf x$, tức là bình phương độ dài của $A\mathbf x$. Theo cánh cửa thứ ba, đây là bát hoặc máng, không bao giờ là yên ngựa. Nếu các cột của $A$ độc lập tuyến tính thì đó là một chiếc bát, và có đúng một câu trả lời tốt nhất.

## Bao lâu thì về đến đáy?

Máy tính đi tìm điểm thấp nhất thường làm như một viên bi không biết rẽ. Từ chỗ đang đứng, viên bi tìm hướng dốc xuống nhiều nhất rồi chạy thẳng, chừng nào đường thẳng ấy còn dốc xuống. Hết dốc thì dừng, tìm lại hướng dốc nhất, rồi chạy tiếp. Trong chiếc bát gần tròn, việc này xong rất nhanh. Trong chiếc bát dài và hẹp, hướng dốc nhất đâm ngang qua lòng bát chứ không chạy dọc theo đáy, và viên bi cứ chạy qua chạy lại giữa hai thành.

| Bát | Trị riêng | Số bước từ $(10;1)$ đến khi còn cách đáy chưa tới $0{,}01$ |
|---|---|---|
| $x^2+2y^2$ | $1$ và $2$ | $4$ |
| $x^2+10y^2$ | $1$ và $10$ | $35$ |

![Hình 6. Đường đi của viên bi từ (10; 1) về đáy trong hai chiếc bát, nhìn từ trên xuống. Trong chiếc bát hẹp, viên bi phải đi rất nhiều bước ngắn.](figs/06-vi.svg)

Điều quyết định là tỉ số giữa trị riêng lớn nhất và nhỏ nhất. Những chiếc máy biết học cũng đi xuống dốc như vậy, với hàng triệu biến số. Mặt đất chúng đi không đơn giản là một chiếc bát. Nhưng ở gần một chỗ bằng phẳng, bề mặt nào cũng trông gần giống một dạng toàn phương. Nếu ma trận của dạng ấy xác định dương, chỗ đó thấp nhất so với xung quanh. Nếu có cả trị riêng dương lẫn âm, đó là yên ngựa, và vẫn còn đường đi xuống. Nếu có một trị riêng bằng $0$ còn các số khác dương thì ma trận không trả lời được, phải xem xét kỹ hơn.

## Con đường đã đi

![Hình 7. Năm cánh cửa vào một căn phòng, và chiếc bát dùng để làm gì.](figs/07-vi.svg)

Vậy là không cần rót xúp thử theo mọi hướng, chỉ cần xem vài con số. Alice viết năm câu hỏi thành thơ lên nắp hộp đựng viên bi.

::: {.verse}
**Có phải chiếc bát không?**

| Có là chiếc bát hay không?
| Đi ra mọi phía đều trông dốc lên.
| Trị riêng dương hết, chớ quên,
| Chia đôi, soi ảnh hai bên khớp vừa.
| Dương từng định thức, không chừa,
| Trụ dương tất cả, chẳng thừa số âm.
| Năm khung cửa, chẳng sợ nhầm:
| Cửa nào cũng dẫn về tâm bát tròn.
:::

Oliver viết cho bảo tàng một lá thư giận dữ về chiếc đĩa. Thư trả lời đến ngay chuyến sau. Ở đó chưa ai định ăn bằng thứ ấy bao giờ. Bảo tàng có một con ngựa đá, và món đồ kia là cái yên của nó. Ông Frederick hài lòng, vì đất sét của ông không làm sai điều gì. Nhưng ông vẫn nghĩ mãi về cánh cửa thứ ba. Nếu chiếc bát nào cũng do một ma trận và bản chuyển vị của nó ghép thành, người thợ gốm sẽ muốn đúc nó bằng hai nửa khuôn khớp nhau. Giáo sư Abel bảo rằng với những con số bình thường, người ta cũng từng muốn như vậy, và gọi đó là căn bậc hai. Với một ma trận, thứ giống như căn bậc hai ấy tìm thế nào?

## Bí mật toán học

> Cho $A$ là ma trận đối xứng gồm các số thực, có $n$ hàng. $A$ **xác định dương** nếu $\mathbf x\cdot A\mathbf x>0$ với mọi $\mathbf x\ne\mathbf 0$. Mỗi mệnh đề sau đây đều nói cùng một điều ấy:
>
> 1. Mọi trị riêng của $A$ đều dương.
> 2. $A=R^{\mathsf T}R$ với một ma trận $R$ có các cột độc lập tuyến tính.
> 3. Cả $n$ định thức con chính góc trái đều dương.
> 4. Phép khử không đổi chỗ các hàng cho $n$ phần tử trụ dương.
>
> $A$ **nửa xác định dương** nếu $\mathbf x\cdot A\mathbf x\ge0$ với mọi $\mathbf x$. Điều này đúng khi và chỉ khi không trị riêng nào âm. $A$ **không xác định dấu** nếu dạng toàn phương nhận cả giá trị dương lẫn giá trị âm.
>
> Nếu $A$ xác định dương thì $\tfrac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$ có đúng một điểm thấp nhất, là nghiệm của $A\mathbf x=\mathbf b$.

$\mathbf 0$ là vector 0, mũi tên không dài chút nào, và dấu $\ne$ đọc là "khác". Tại $\mathbf 0$, dạng toàn phương luôn bằng $0$, nên định nghĩa phải chừa nó ra. Bốn mệnh đề cùng với định nghĩa chính là năm cánh cửa. Những tên gọi này chỉ dùng cho ma trận đối xứng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xác định dương | Chiếc bát đưa viên bi về đáy | Biết rằng có đúng một điểm thấp nhất |
| Nửa xác định dương | Chiếc máng có một đường nằm ngang | Biết rằng điểm thấp nhất có thể không chỉ có một |
| Không xác định dấu | Yên ngựa, nơi xúp chảy đi mất | Biết rằng còn xuống thấp hơn được |
| Năm cách kiểm tra | Năm cánh cửa vào một căn phòng | Chọn cách đỡ tốn công nhất |
| Điểm thấp nhất của bát | Viên bi nằm yên tại $A\mathbf x=\mathbf b$ | Đổi việc giải hệ phương trình thành việc đi xuống dốc |
| Tỉ số các trị riêng | Bát tròn và bát hẹp | Đoán xem đi xuống mất bao lâu |

## Thử nghĩ xem

1. Trong hai ma trận $\begin{pmatrix}4&6\\6&8\end{pmatrix}$ và $\begin{pmatrix}1&2\\2&5\end{pmatrix}$, ma trận nào là của một chiếc bát?
2. Số ở góc trên bên trái của một ma trận đối xứng là $-3$. Ma trận ấy có thể xác định dương không?
3. Máy tính đang ở một chỗ bằng phẳng. Ma trận của bề mặt tại đó có các trị riêng $7$; $2$ và $-0{,}1$. Nó đã đến nơi chưa?

::: {.answers}
**Lời giải.** 1. Ma trận thứ hai. Hai định thức của nó là $1$ và $5-4=1$. Với ma trận thứ nhất, chúng là $4$ và $32-36=-4$, nên đó là yên ngựa. Theo hướng $(-3;2)$ nó xuống đến $-4$. 2. Không. Con số ấy là độ cao tại $(1;0;\dots;0)$, và ở đó bề mặt đã thấp hơn chính giữa. 3. Chưa. Theo hướng của vector riêng thứ ba, mặt đất vẫn đi xuống, dù rất thoải. Đó là một yên ngựa.
:::

## Ghi chú lịch sử

**Mắc kẹt trên yên ngựa.** Khi học, máy tính đi xuống dốc trên một bề mặt có rất nhiều chiều. Người ta thường lo nó sẽ mắc vào một cái hố nhỏ nằm cao hơn nhiều so với chỗ thấp nhất. Năm 2014, Yann Dauphin và năm tác giả khác viết rằng còn một khó khăn sâu xa hơn: các điểm yên ngựa, vốn rất nhiều khi số chiều lớn. Vùng đất quanh chúng vừa cao vừa gần như bằng phẳng, có thể làm việc học chậm hẳn lại, và còn khiến người ta tưởng nhầm là đã xuống đến đáy một cái hố. Họ đề xuất một phương pháp rời khỏi yên ngựa thật nhanh.

*Nguồn: Y. Dauphin và các tác giả khác, "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization", 2014, arXiv:1406.2572, phần tóm tắt.*
