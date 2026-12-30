---
title: Chiếc bát luôn đưa viên bi về đáy
form: 2
---

Nhà phê bình duy nhất được ông Frederick tin là một viên bi. Mỗi khi có chiếc bát mới rời bàn xoay, ông đặt viên bi gần miệng bát rồi thả tay. Viên bi không có ý kiến gì về màu men hay kiểu dáng. Nếu nó lăn về đáy, chiếc bát dùng được. Nếu nó không về, chẳng còn gì để bàn.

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

Xúp thì không cần bảng. Nó tìm ra hướng $(1;-1)$ ngay lập tức, chảy xuống đó, tràn qua mép, mà Oliver lại ngồi đúng góc ấy. Làm sao biết chắc một chiếc bát đúng là chiếc bát, mà không phải rót xúp thử theo mọi hướng?

![Hình 1. Bốn đường đi từ giữa đĩa ra. Ba đường dốc lên. Đường thứ tư dốc xuống, và xúp chỉ cần một đường như thế.](figs/01-vi.svg)

::: {.verse}
**Đĩa xúp**

| Trái phải đều dốc lên,
| Trước sau cũng như thế.
| Tôi rót đầy đĩa xúp,
| Ngồi xuống ngay một bên.
|
| Nhưng có một lối chéo
| Không ai buồn ngó qua.
| Xúp thì tìm thấy trước,
| Chảy ngay vào quần ta.
|
| Vậy trước khi rót xúp,
| Hãy thử đủ mọi chiều.
| Chỉ một chiều đi xuống
| Xúp cũng mất rất nhiều.
:::

## Bát, máng và yên ngựa

Độ cao ấy là một dạng toàn phương, $\mathbf x\cdot A\mathbf x$, và truyện trước cho biết khi đo theo các trục của nó, ta được $\lambda_1u^2+\lambda_2v^2$. Chiếc đĩa có ma trận $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ với hai giá trị riêng $3$ và $-1$. Dấu trừ gây ra chuyện là ở đó: dọc theo một trục, mặt đĩa đi xuống chứ không đi lên. Mặt như thế gọi là **mặt yên ngựa**, vì hai chân người cưỡi buông xuống hai bên, còn trước mặt và sau lưng thì nhô cao.

Nếu mọi giá trị riêng đều dương thì đi khỏi chính giữa theo hướng nào cũng là đi lên. Khi đó ma trận đối xứng $A$ gọi là **xác định dương**. Viết gọn: $\mathbf x\cdot A\mathbf x>0$ với mọi mũi tên $\mathbf x$ khác mũi tên không. Đứng giữa chiếc bát và yên ngựa là **chiếc máng**. Nó không xuống ở đâu cả, nhưng có một đường nằm ngang. Ma trận của nó chỉ là **nửa xác định dương**: giá trị không bao giờ âm, nhưng có thể bằng $0$ ở những điểm khác chính giữa.

![Hình 2. Ba mặt cong cùng giá trị riêng của ma trận. Chỉ ở mặt thứ nhất viên bi mới lăn về đáy.](figs/02-vi.svg)

Nhìn các số trong ma trận thì không đoán được đó là mặt nào. Oliver đã thử đoán. Cả bốn số của chiếc đĩa đều dương nên cậu cứ ngỡ đĩa tốt. Nhưng hãy so hai ma trận này:

| Ma trận | Các số trong đó | Dạng toàn phương | Là mặt gì |
|---|---|---|---|
| $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ | đều dương | $x^2+4xy+y^2$ | yên ngựa |
| $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ | có hai số âm | $x^2+y^2+(x-y)^2$ | bát |

Ma trận thứ hai là ma trận của hai ấm trà nối bằng lò xo. Dạng của nó là tổng ba bình phương nên không thể âm. Ở ma trận thứ nhất, số hạng chứa $xy$ quá mạnh so với hai bình phương. Khi $x$ và $y$ trái dấu, nó kéo mặt đĩa xuống nhiều hơn mức hai bình phương nâng lên được.

## Năm cánh cửa

Có vô số hướng, không ai đi thử hết được. May thay, có năm cách kiểm tra chỉ cần vài con số. Alice thử lần lượt với $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, một chiếc bát đã được viên bi chấp nhận.

1. **Mọi hướng.** Viết dạng toàn phương thành tổng các bình phương: $2x^2+2xy+2y^2=x^2+y^2+(x+y)^2$. Tổng này lớn hơn $0$, trừ khi $x=y=0$.
2. **Giá trị riêng.** Chúng là $3$ và $1$, đều dương.
3. **Một ma trận nhân với chuyển vị của nó.** $A=R^{\mathsf T}R$, trong đó $R$ có ba hàng $(1;0)$, $(0;1)$ và $(1;1)$. Khi ấy $\mathbf x\cdot A\mathbf x$ là bình phương độ dài của $R\mathbf x$, mà độ dài thì không âm. Nó chỉ bằng $0$ khi $R\mathbf x$ là mũi tên không. Vì vậy các cột của $R$ phải độc lập tuyến tính, nghĩa là chỉ $\mathbf x=\mathbf 0$ mới bị đưa về không.
4. **Định thức con chính.** Cắt từ góc trên bên trái ra các hình vuông cỡ $1$, cỡ $2$, cứ thế tiếp tục, rồi tính định thức của từng hình. Ở đây ta được $2$ và $2\cdot2-1\cdot1=3$, đều dương.
5. **Phần tử trụ.** Tách $x$ ra bằng cách thêm bớt cho đủ bình phương: $2\left(x+\tfrac12y\right)^2+\tfrac32y^2$. Hai số $2$ và $\tfrac32$ đứng trước các bình phương gọi là **phần tử trụ**, đúng những số mà phép khử để lại trên đường chéo. Chúng đều dương.

![Hình 3. Năm cách kiểm tra với các số của một chiếc bát và của đĩa xúp. Với mỗi ma trận, cả năm cách cho cùng một câu trả lời.](figs/03-vi.svg)

Đây không phải là năm loại bát. Đây là năm cánh cửa vào cùng một căn phòng, ai qua được một cửa thì cửa nào cũng qua được. Cách dùng định thức đúng là vì một phần của chiếc bát vẫn là bát. Nếu chỉ cho phép những điểm có $y=0$ thì viên bi vẫn phải về đáy, và phần ấy có ma trận là hình vuông nhỏ hơn. Định thức của mỗi hình vuông như vậy bằng tích các giá trị riêng của nó, nên phải dương. Chiều ngược lại cũng đúng, vì mỗi phần tử trụ bằng một định thức chia cho định thức đứng ngay trước. Ở đây $\tfrac32$ là $3$ chia cho $2$. Mọi định thức ở góc đều dương thì mọi phần tử trụ cũng dương, và dạng toàn phương là tổng các bình phương với những số dương đứng trước.

![Hình 4. Các hình vuông ở góc của một ma trận ba hàng. Định thức của chúng là 2, 3 và 4, nên ma trận này xác định dương.](figs/04-vi.svg)

Vào cửa nào thì tùy cỡ ma trận. Với hai hàng, tính định thức là nhanh nhất. Với một nghìn hàng, máy tính dùng các phần tử trụ, vì đằng nào nó cũng phải làm phép khử, và các số ấy tự hiện ra.

## Cẩn thận với số không

Nghe thì có vẻ hợp lý: muốn nhận ra chiếc máng, cứ dùng những cách trên và cho phép thêm số $0$. Với giá trị riêng thì đúng. Với các định thức ở góc thì sai. Lấy ma trận $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$. Hai định thức của nó là $0$ và $0$, không số nào âm. Nhưng dạng toàn phương của nó là $-y^2$, dốc xuống ở cả hai phía, như một mái nhà. Định thức đầu bằng $0$ thì chẳng báo điều gì, và thứ đứng sau nó có thể trốn mất.

| Ma trận | Các định thức ở góc | Giá trị riêng | Là mặt gì |
|---|---|---|---|
| $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $1$; $0$ | $2$; $0$ | máng, vì dạng là $(x+y)^2$ |
| $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$ | $0$; $0$ | $0$; $-1$ | mái nhà, vì dạng là $-y^2$ |

Vậy hễ gặp số không ở góc, hãy quay về tính giá trị riêng.

## Vì sao có câu trả lời tốt nhất

Ở chương trước, ta đi tìm câu trả lời tốt nhất cho những phương trình mâu thuẫn nhau, và ma trận $A^{\mathsf T}A$ đã làm việc ấy. Giờ thì biết nó thuộc loại nào rồi. Theo cánh cửa thứ ba, dạng toàn phương của nó là bình phương độ dài của $A\mathbf x$. Nó luôn là bát hoặc máng, không bao giờ là yên ngựa. Vì thế sai số không thể cứ giảm mãi. Phải có một chỗ thấp nhất, và nếu các cột của $A$ độc lập tuyến tính thì chỉ có một chỗ như vậy.

Chiếc bát cũng có thể đặt ở chỗ khác trên bàn. Khi đó độ cao của nó là $\tfrac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$, và điểm thấp nhất chính là $\mathbf x$ thỏa mãn $A\mathbf x=\mathbf b$. Với $\mathbf b=(4;5)$ và ma trận của Alice, đó là điểm $(1;2)$. Rời khỏi điểm ấy một mũi tên $\mathbf h$ thì độ cao tăng thêm $\tfrac12\,\mathbf h\cdot A\mathbf h$, và với một chiếc bát thì số này dương. Vậy là một viên bi lăn về đáy đã giải xong hệ phương trình, dù chưa đi học ngày nào.

![Hình 5. Chiếc bát nhìn từ trên xuống, như bản đồ có các đường đồng mức. Điểm thấp nhất (1; 2) là nghiệm của hai phương trình.](figs/05-vi.svg)

## Bao lâu thì về đến đáy?

Máy tính đi tìm điểm thấp nhất thường làm như một viên bi rất mệt. Nó chọn hướng dốc nhất, đi thẳng cho đến khi đường sắp dốc lên lại thì dừng. Rồi nó tìm hướng dốc nhất mới và đi tiếp. Trong chiếc bát gần tròn, việc này xong rất nhanh. Trong chiếc bát dài và hẹp, hướng dốc nhất đâm ngang qua lòng máng chứ không chạy dọc theo đáy, và viên bi cứ chạy qua chạy lại giữa hai thành.

| Bát | Giá trị riêng | Số bước từ $(10;1)$ đến khi còn cách đáy chưa tới $0{,}01$ |
|---|---|---|
| $x^2+2y^2$ | $1$ và $2$ | $4$ |
| $x^2+10y^2$ | $1$ và $10$ | $35$ |

![Hình 6. Đường đi của viên bi mệt trong hai chiếc bát, nhìn từ trên xuống. Trong chiếc bát hẹp, nó phải đi rất nhiều bước ngắn.](figs/06-vi.svg)

Điều quyết định là tỉ số giữa giá trị riêng lớn nhất và nhỏ nhất. Những chiếc máy biết học cũng đi xuống dốc như vậy, với hàng triệu biến số. Bề mặt mà chúng đi không phải là một chiếc bát duy nhất. Nhưng ở gần một chỗ bằng phẳng, bề mặt nào cũng trông gần giống một dạng toàn phương. Nếu ma trận của dạng ấy xác định dương, chỗ đó thấp nhất so với xung quanh. Nếu có cả giá trị riêng dương lẫn âm, đó là yên ngựa, và vẫn còn đường đi xuống. Nếu có một giá trị riêng bằng $0$ còn các số khác dương thì ma trận không trả lời được, phải xem xét kỹ hơn.

## Con đường đã đi

![Hình 7. Năm cánh cửa vào một căn phòng, và chiếc bát dùng để làm gì.](figs/07-vi.svg)

Vậy là không cần rót xúp thử theo mọi hướng, chỉ cần xem vài con số. Alice viết năm câu hỏi lên nắp hộp đựng viên bi. Cô viết thành thơ, vì viên bi không biết đọc bảng.

::: {.verse}
**Có phải chiếc bát không?**

| Có là chiếc bát hay không?
| Đi ra mọi phía đều trông dốc lên.
| Số riêng dương cả đôi bên,
| Tách đôi, hai nửa úp lên nhau vừa.
| Dương từng định thức, chớ chừa,
| Trụ dương tất cả, mới vừa lòng ta.
| Năm câu hỏi, một ngôi nhà:
| Cửa nào bước tới cũng là đáy thôi.
:::

Oliver viết cho bảo tàng một lá thư giận dữ về chiếc đĩa. Thư trả lời đến ngay chuyến sau. Ở đó chưa ai định ăn bằng thứ ấy bao giờ. Bảo tàng có một con ngựa đá, và món đồ kia là cái yên của nó. Ông Frederick hài lòng, vì đất sét của ông không làm sai điều gì. Nhưng ông vẫn nghĩ mãi về cánh cửa thứ ba. Nếu chiếc bát nào cũng do một ma trận và bản chuyển vị của nó ghép thành, người thợ gốm sẽ muốn đúc nó bằng hai nửa khuôn khớp nhau. Giáo sư Abel bảo rằng với những con số bình thường, người ta cũng từng muốn như vậy, và gọi đó là căn bậc hai. Căn bậc hai của một ma trận thì tìm thế nào?

## Bí mật toán học

> Cho $A$ là ma trận đối xứng gồm các số thực, có $n$ hàng. $A$ **xác định dương** nếu $\mathbf x\cdot A\mathbf x>0$ với mọi $\mathbf x\ne\mathbf 0$. Mỗi mệnh đề sau đây đều nói cùng một điều ấy:
>
> 1. Mọi giá trị riêng của $A$ đều dương.
> 2. $A=R^{\mathsf T}R$ với một ma trận $R$ có các cột độc lập tuyến tính.
> 3. Cả $n$ định thức con chính, cắt từ góc trên bên trái, đều dương.
> 4. Phép khử không đổi chỗ các hàng cho $n$ phần tử trụ dương.
>
> $A$ **nửa xác định dương** nếu $\mathbf x\cdot A\mathbf x\ge0$ với mọi $\mathbf x$. Điều này đúng khi và chỉ khi không giá trị riêng nào âm. $A$ **không xác định dấu** nếu dạng toàn phương nhận cả giá trị dương lẫn giá trị âm.
>
> Nếu $A$ xác định dương thì $\tfrac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$ có đúng một điểm thấp nhất, là nghiệm của $A\mathbf x=\mathbf b$.

$\mathbf 0$ là mũi tên không, dấu $\ne$ đọc là "khác". Tại mũi tên không, dạng toàn phương luôn bằng $0$, nên định nghĩa phải chừa nó ra. Bốn mệnh đề cùng với định nghĩa chính là năm cánh cửa. Những tên gọi này chỉ dùng cho ma trận đối xứng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xác định dương | Chiếc bát đưa viên bi về đáy | Biết rằng có đúng một điểm thấp nhất |
| Nửa xác định dương | Chiếc máng có một đường nằm ngang | Biết rằng điểm thấp nhất có thể không chỉ có một |
| Không xác định dấu | Yên ngựa có một lối đi xuống | Biết rằng còn xuống thấp hơn được |
| Năm cách kiểm tra | Năm cánh cửa vào một căn phòng | Chọn cách đỡ tốn công nhất |
| Điểm thấp nhất của bát | Viên bi nằm yên tại $A\mathbf x=\mathbf b$ | Đổi việc giải hệ phương trình thành việc đi xuống dốc |
| Tỉ số các giá trị riêng | Bát tròn và bát hẹp | Đoán xem đi xuống mất bao lâu |

## Thử nghĩ xem

1. Trong hai ma trận $\begin{pmatrix}4&6\\6&8\end{pmatrix}$ và $\begin{pmatrix}1&2\\2&5\end{pmatrix}$, ma trận nào là của một chiếc bát?
2. Số ở góc trên bên trái của một ma trận đối xứng là $-3$. Ma trận ấy có thể xác định dương không?
3. Máy tính đang ở một chỗ bằng phẳng. Ma trận của bề mặt tại đó có các giá trị riêng $7$; $2$ và $-0{,}1$. Nó đã đến nơi chưa?

::: {.answers}
**Lời giải.** 1. Ma trận thứ hai. Hai định thức của nó là $1$ và $5-4=1$. Với ma trận thứ nhất, chúng là $4$ và $32-36=-4$, nên đó là yên ngựa. Theo hướng $(-3;2)$ nó xuống đến $-4$. 2. Không. Con số ấy là độ cao tại $(1;0;\dots;0)$, và ở đó bề mặt đã thấp hơn chính giữa. 3. Chưa. Theo hướng của vector riêng thứ ba, mặt đất vẫn đi xuống, dù rất thoải. Đó là một yên ngựa.
:::

## Ghi chú lịch sử

**Mắc kẹt trên yên ngựa.** Khi học, máy tính đi xuống dốc trên một bề mặt có rất nhiều chiều. Người ta thường lo nó sẽ mắc vào một cái hố nhỏ nằm cao hơn nhiều so với chỗ thấp nhất. Năm 2014, Yann Dauphin và năm tác giả khác viết rằng còn một khó khăn sâu xa hơn: các điểm yên ngựa, vốn rất nhiều khi số chiều lớn. Vùng đất quanh chúng vừa cao vừa gần như bằng phẳng, có thể làm việc học chậm hẳn lại, và còn khiến người ta tưởng nhầm là đã xuống đến đáy một cái hố. Họ đề xuất một phương pháp rời khỏi yên ngựa thật nhanh.

*Nguồn: Y. Dauphin và các tác giả khác, "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization", 2014, arXiv:1406.2572, phần tóm tắt.*
