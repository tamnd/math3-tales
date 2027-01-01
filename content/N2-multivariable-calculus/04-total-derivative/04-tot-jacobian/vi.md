---
title: Ô vuông nhỏ bị méo
form: 2
quote: "Ô vuông thì ở đâu cũng là ô vuông. Ai nói khác, hẳn người ấy vừa bị kéo."
by: "Nhãn trong hộp đựng khăn trải bàn bằng cao su"
---

Bà khách mang theo cả cái bàn. Con la thồ bàn lên núi. Bàn hình tròn.

Từ tâm ra đến mép bàn là hai foot, mỗi foot chừng ba mươi xentimét, và bà muốn một tấm khăn phủ lên mà không có nếp nhăn nào. Ông Edmund có đúng thứ bà cần. Từ ngăn kéo dưới cùng, ông lôi ra một dải cao su mỏng, in kín những ô vuông nhỏ, mỗi cạnh một phần mười foot. Dải cao su rộng $2$ foot, dài $2\pi$ foot, tức khoảng $6{,}28$. Ông bán theo ô, ô nào cũng cùng một giá. Muốn trải thì đặt mép trái của dải lên tâm bàn, cả cái mép chụm vào đúng một điểm, rồi dắt dải khăn đi trọn một vòng cho hai đầu gặp nhau. Phần còn lại để cao su lo.

Tấm khăn phẳng phiu không một nếp nhăn. Bà khách ngắm nghía, đếm những ô mình đã trả tiền, rồi đỏ mặt tía tai. Gần mép bàn, ô nào cũng béo. Gần tâm bàn, ô nào cũng mảnh như sợi lông mi. Và chẳng còn ô nào vuông.

"Lúc tôi bán thì chúng vẫn vuông mà," ông Edmund nói. Kéo tấm khăn thì những ô vuông in trên đó ra sao?

## Mỗi sợi chỉ nằm ở đâu

Để có cái mà so sánh, Alice trải một dải khăn thứ hai ra quầy, để nguyên không kéo. Trên dải khăn, mỗi chỗ có hai số: $r$ cho biết chỗ ấy cách mép trái bao nhiêu foot, còn $\theta$ cho biết chỗ ấy cách đầu dưới bao nhiêu foot. $\theta$ là một chữ cái Hy Lạp, đọc là "têta".

Trên bàn, muốn tìm lại chỗ ấy thì làm thế này. Đứng ở tâm bàn nhìn sang phải, quay ngược chiều kim đồng hồ một góc $\theta$, rồi đi ra $r$ foot. Góc được đo bằng quãng đường đi trên đường tròn bán kính $1$, nên một vòng là $2\pi$, đúng bằng chiều dài dải khăn. Thế là những sợi chỉ dọc của dải khăn thành các đường tròn, những sợi ngang thành các tia. Chỗ trên bàn cũng có hai số: $x$ foot sang phải và $y$ foot lên phía trên, tính từ tâm bàn. Theo ý nghĩa của cosin và sin,

$$x=r\cos\theta\qquad y=r\sin\theta$$

![Hình 1. Dải khăn trên quầy và tấm khăn trên bàn. Cứ năm sợi chỉ mới vẽ một sợi, nên các ô lớn trong hình có cạnh nửa foot, và hàng ô trên cùng bị cắt ngang. Ô vuông tô màu bên trái chính là mảnh méo tô màu bên phải. P, góc dưới bên trái của ô, là chỗ có r = 1,5 và θ = 0,6.](figs/01-vi.svg)

Ở đây, một chỗ biến thành một chỗ khác, và chuyện này mới. Trên ngọn núi, ta đưa $x$ và $y$ vào thì được một số là độ cao. Bây giờ đưa $r$ và $\theta$ vào thì ra những hai số, là $x$ và $y$.

Hai số thì cũng chẳng có gì phải sợ. Mỗi số đều gắn với một chỗ trên dải khăn, hệt như độ cao gắn với một chỗ trên núi, nên mỗi số có tấm ván của riêng mình.

## Bốn con số tại một chỗ

Alice ghim một cái đinh vào dải khăn tại chỗ P có $r=1{,}5$ và $\theta=0{,}6$. Trên bàn, P nằm ở $x=1{,}5\cdot\cos0{,}6$, khoảng $1{,}238$, và $y=1{,}5\cdot\sin0{,}6$, khoảng $0{,}847$. Rồi cô bé hỏi: một bước nhỏ trên dải khăn thành bước nào trên bàn?

Bước sang phải thì chỉ $r$ thay đổi, còn $\cos\theta$ và $\sin\theta$ đứng yên và ở lại làm thừa số. Độ dốc của $x$ và của $y$ là $\cos0{,}6$ và $\sin0{,}6$, khoảng $0{,}825$ và $0{,}565$. Bước lên trên thì chỉ $\theta$ thay đổi. Đạo hàm của cosin là trừ sin, đạo hàm của sin là cosin, nên hai độ dốc là $-1{,}5\cdot\sin0{,}6$ và $1{,}5\cdot\cos0{,}6$, khoảng $-0{,}847$ và $1{,}238$.

Đó là bốn đạo hàm riêng. Người ta xếp chúng thành hàng thành cột, để số nào có chỗ của số ấy:

$$J=\begin{pmatrix}0{,}825&-0{,}847\\0{,}565&1{,}238\end{pmatrix}$$

**Bảng gồm tất cả các đạo hàm riêng tại một chỗ gọi là ma trận Jacobi của ánh xạ tại chỗ ấy.** Mỗi hàng ứng với một số ở đầu ra, mỗi cột ứng với một bước ở đầu vào.

![Hình 2. Cách đọc bốn con số tại P. Đọc dọc theo cột thì biết một bước thành bước nào. Đọc ngang theo hàng thì biết một số trên bàn thay đổi ra sao.](figs/02-vi.svg)

Từ A1, cuốn sách về mũi tên và ma trận, ta đã biết ma trận làm gì với một bước sang phải $h$ và lên trên $k$: lấy $h$ lần cột thứ nhất, lấy $k$ lần cột thứ hai, rồi cộng lại. Đó lại là định luật của Oliver, lần này cho hai số cùng lúc. Nhưng định luật chỉ đúng ở nơi có tấm ván vừa khít. Vì vậy Alice lấy thước ra so, như đã làm ở chân cọc. Khe hở bây giờ là khoảng cách giữa chỗ sợi chỉ nằm thật và chỗ mà bốn con số đoán trước.

| Bước trên dải khăn | Bước thật trên bàn | Bước theo bốn con số | Khe hở | Khe hở chia cho khoảng cách |
|---|---|---|---:|---:|
| (0,1; 0) | (0,0825; 0,0565) | (0,0825; 0,0565) | 0 | 0 |
| (0; 0,1) | (−0,0907; 0,1194) | (−0,0847; 0,1238) | 0,0075 | 0,075 |
| (0,1; 0,1) | (−0,0143; 0,1838) | (−0,0022; 0,1803) | 0,0126 | 0,089 |
| (0,01; 0,01) | (−0,00033; 0,01807) | (−0,00022; 0,01803) | 0,000125 | 0,0088 |

Các số đều đã làm tròn, còn khe hở thì được tính với nhiều chữ số hơn ở đây. Dòng đầu không có khe hở nào, vì sợi chỉ ngang vẫn thẳng. Ở hai dòng cuối, bước ngắn đi mười lần thì khe hở hẹp đi khoảng một trăm lần, nên theo lối này cột cuối tiến về $0$. Còn chuyện mọi lối đi đều như thế thì xin bạn tạm tin đến truyện sau, ở đó sẽ có lý do.

## Ô vuông dưới kính

Giờ có thể nói chuyện gì đã xảy ra với ô vuông nhỏ cạnh $0{,}1$ có góc dưới bên trái là P. Trên bàn, cạnh dưới của ô thành một đoạn của tia, cạnh trái thành một cung tròn. Đó là mảnh méo tô màu trong Hình 3. Hai cột của ma trận thì cho một hình thứ hai, vẽ nét đứt. Vẽ mỗi cột thành một mũi tên từ P, thu ngắn mười lần, ta được hai cạnh của một hình bình hành. Với tấm khăn này, hình nét đứt là hình chữ nhật, vì đường tròn và tia cắt nhau vuông góc. Với tấm khăn khác thì nó có thể xiên.

![Hình 3. Ô vuông cạnh 0,1 tại P. Bên trái: trên dải khăn, với một bước sang phải và một bước lên trên. Bên phải: trên bàn. Mảnh tô màu là mảnh thật, hình nét đứt dựng từ hai cột.](figs/03-vi.svg)

Mảnh méo và hình thẳng không trùng nhau. Nhưng lấy ô nhỏ hơn và kính mạnh hơn thì hai hình nhập vào nhau, như mặt tuyết và tấm ván lúc trước. Ý nghĩa của ma trận là thế: **với những bước nhỏ từ một chỗ, ánh xạ làm gần đúng như một ma trận.**

![Hình 4. Ba ô vuông tại P, cạnh 0,5, cạnh 0,1 và cạnh 0,02, ô nào cũng được phóng to cho đầy kính. Ô càng nhỏ thì càng khó phân biệt mảnh thật với hình nét đứt.](figs/04-vi.svg)

::: {.verse}
**Lời ô vuông nhỏ**

| Tôi sinh ra vốn ô vuông,
| Bốn bề bằng bặn, không vương nếp nào.
| Người ta kéo thấp kéo cao,
| Mình tôi méo mó, uốn vào vòng cung.
| Cắt tôi bé tí mà trông:
| Nét cong duỗi thẳng, như không méo gì.
:::

## Giá của một ô

Vẫn còn chuyện tiền nong. Một ô che được bao nhiêu mặt bàn?

A1 đã cho ta một con số để trả lời. Định thức của ma trận cho biết diện tích được nhân lên bao nhiêu lần. Với ma trận hai hàng hai cột, ta nhân hai số trên đường chéo chính rồi trừ đi tích của hai số còn lại. Với tấm khăn tại $(r;\theta)$, ta được

$$\cos\theta\cdot r\cos\theta-(-r\sin\theta)\cdot\sin\theta=r\,(\cos^2\theta+\sin^2\theta)=r$$

Vậy gần P, diện tích được nhân lên khoảng $1{,}5$ lần. Nhìn tấm khăn cũng thấy vì sao phải là $r$. Một bước sang phải giữ nguyên độ dài. Nhưng mỗi sợi chỉ dọc dài $2\pi$ foot lại phải nằm vừa một đường tròn, mà đường tròn cách tâm $r$ dài $2\pi r$. Cách tâm $1$ foot thì sợi chỉ không phải giãn. Ở mép bàn nó phải dài gấp đôi, còn cách tâm nửa foot thì nó co lại còn một nửa.

Alice so điều đó với diện tích thật. Mảnh méo nằm từ $1{,}5$ đến $1{,}6$. Cả vành khăn ở đó là hình tròn lớn bỏ đi hình tròn nhỏ, nên có diện tích $\pi\cdot1{,}6^2-\pi\cdot1{,}5^2$. Mảnh méo chiếm góc $0{,}1$ trong cả vòng $2\pi$. Vậy diện tích của nó là

$$\frac{0{,}1}{2\pi}\cdot(\pi\cdot1{,}6^2-\pi\cdot1{,}5^2)=\frac12\cdot0{,}1\cdot(1{,}6^2-1{,}5^2)=0{,}0155$$

Trên dải khăn, diện tích là $0{,}01$.

| Ô từ r đến r + 0,1 | Diện tích trên dải khăn | Diện tích trên bàn | Số lần thật | Định thức tại r |
|---|---:|---:|---:|---:|
| từ 0 | 0,01 | 0,0005 | 0,05 | 0 |
| từ 0,5 | 0,01 | 0,0055 | 0,55 | 0,5 |
| từ 1 | 0,01 | 0,0105 | 1,05 | 1 |
| từ 1,5 | 0,01 | 0,0155 | 1,55 | 1,5 |
| từ 1,9 | 0,01 | 0,0195 | 1,95 | 1,9 |

Số lần thật bao giờ cũng nhỉnh hơn một chút, vì ô vuông không đứng yên tại $r$ mà lấn ra ngoài. Với ô cạnh $0{,}01$ tại P, số lần thật là $1{,}505$. Định thức là con số mà những số ấy tiến về khi ô vuông nhỏ dần.

Ở mép trái, định thức bằng $0$. Tại đó bước lên trên chẳng đi đến đâu, vì cả cái mép nằm gọn trong một điểm. Ai đứng ở tâm bàn thì không biết mình đang đứng ở chỗ nào của cái mép.

![Hình 5. Bốn ô cùng giá tiền, cạnh 0,5, và bốn mảnh của chúng trên bàn, vẽ cùng tỉ lệ. Trên bàn, ô trong cùng chỉ che được một phần tư diện tích đã in, còn ô ngoài cùng che được bảy phần tư.](figs/05-vi.svg)

Bà khách không được trả lại đồng nào. Alice đã cộng tất cả: dải khăn có $2\cdot2\pi=4\pi$ foot vuông, và mặt bàn tròn có $\pi\cdot2^2$, cũng là $4\pi$. Những ô ở mép được thêm bao nhiêu thì những ô ở giữa mất đi bấy nhiêu.

## Những ma trận hình dạng khác

Ông Edmund điền thêm vài tờ giấy chứng nhận kiểu mới.

| Đầu vào | Đầu ra | Tại chỗ | Ma trận ở đó |
|---|---|---|---|
| một chỗ trên ngọn núi của 4.1 | độ cao | căn nhà gỗ | một hàng, $(300\;\;300)$ |
| giờ $t$ của con la | chỗ đứng $(t;t^2)$ | $t=1$ | một cột, $\begin{pmatrix}1\\2\end{pmatrix}$ |
| ba cạnh $x,y,z$ của một gói hàng | thể tích $xyz$ và mã bưu kiện $x^2+z$ | $(1;2;3)$ | $\begin{pmatrix}6&3&2\\2&0&1\end{pmatrix}$ |

Cột của con la là vận tốc của nó, như trong Chương 3. Với gói hàng, cột thứ nhất ứng với cạnh $x$. Khi $x$ tăng từ $1$ lên $1{,}01$, thể tích từ $6$ lên $6{,}06$, mã bưu kiện từ $4$ lên $4{,}0201$: phần tăng thêm bằng $6$ lần và khoảng $2$ lần $0{,}01$.

Có những ánh xạ mà giấy chứng nhận không cần ghi chỗ. Nếu chỉ nhân $x$ và $y$ với những số cố định rồi cộng lại, như $(x;y)\mapsto(x+2y+5;\ 4x-1)$, thì ở đâu các đạo hàm cũng như nhau, ở đây là $(1\;\;2)$ và $(4\;\;0)$. Với những ánh xạ ấy, ma trận cho kết quả đúng hẳn, bước dài cũng đúng. Phép dời đi $5$ và $-1$ không để lại dấu vết gì trong ma trận.

Rồi ông Edmund với tay lấy mô hình thạch cao của 4.2, nhưng Alice níu tay áo ông lại. Tại điểm giữa, hai độ dốc đều bằng $0$, nên ông có thể viết ngay ma trận $(0\;\;0)$. Nhưng mô hình có bước nhảy ở đó, và không tấm ván nào vừa. Ma trận Jacobi chỉ là đạo hàm khi khe hở đã qua được phép thử.

## Con đường đã đi

![Hình 6. Các đạo hàm riêng điền đầy ma trận. Phải thử khe hở thì ma trận ấy mới là đạo hàm.](figs/06-vi.svg)

Ông Edmund in mẫu giấy mới: một dòng để ghi chỗ, bên dưới là hai dấu ngoặc lớn bỏ trống. Rồi ông nghĩ đến phần việc. Bốn độ dốc thì tìm nhanh thôi. Nhưng còn phải thử khe hở trên mọi lối đi, tại từng chỗ của từng tấm khăn, từng ngọn núi! Mà ông chỉ có một buổi chiều. Khi nào thì được miễn phép thử ấy?

## Bí mật toán học

> Cho $\mathbf f$ biến mỗi chỗ $\mathbf x=(x_1;\dots;x_n)$ gần $\mathbf a$ thành $m$ số $f_1,\dots,f_m$. Nếu tại $\mathbf a$ có đủ các đạo hàm riêng thì **ma trận Jacobi** là
>
> $$J_{\mathbf f}(\mathbf a)=\begin{pmatrix}\frac{\partial f_1}{\partial x_1}&\cdots&\frac{\partial f_1}{\partial x_n}\\\vdots&&\vdots\\\frac{\partial f_m}{\partial x_1}&\cdots&\frac{\partial f_m}{\partial x_n}\end{pmatrix}$$
>
> trong đó mọi đạo hàm đều lấy tại $\mathbf a$: mỗi số ở đầu ra một hàng, mỗi biến ở đầu vào một cột.
>
> **Nếu $\mathbf f$ khả vi tại $\mathbf a$ thì ma trận này chính là đạo hàm toàn phần:** $D\mathbf f(\mathbf a)\mathbf h=J_{\mathbf f}(\mathbf a)\,\mathbf h$ với mọi bước $\mathbf h$.
>
> Khi $m=n$, định thức của nó là **định thức Jacobi**. Với các đường tròn và các tia,
>
> $$J(r;\theta)=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix},\qquad\det J(r;\theta)=r$$

Cách đọc các ký hiệu: $n$ là số biến ở đầu vào, $m$ là số kết quả ở đầu ra. $\mathbf f$ khả vi nếu độ dài của khe hở, chia cho độ dài của bước, tiến về $0$ trên mọi lối đi cùng một lúc. Điều đó cũng có nghĩa là mỗi $f_i$ có một tấm ván vừa khít. Gần $\mathbf a$, diện tích và thể tích lớn lên theo tỉ lệ xấp xỉ giá trị tuyệt đối của định thức. Nếu định thức mang dấu trừ thì tấm khăn đang nằm ngửa mặt trái lên. Tiếng Anh gọi cả ma trận lẫn định thức là "Jacobian", nên khi đọc sách nhớ xem người viết nói cái nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận Jacobi | Mẫu giấy có hai dấu ngoặc lớn | Xếp mọi độ dốc tại một chỗ cho có thứ tự |
| Một cột | Một bước nhỏ trên dải khăn, nhìn trên bàn | Biết bước ấy thành bước nào |
| Một hàng | Tấm ván của một số ở đầu ra | Biết số ấy phụ thuộc vào những gì |
| Định thức Jacobi | Ô béo ở mép, ô mảnh ở giữa | Biết diện tích thay đổi ra sao gần một chỗ |
| Ma trận mà không có tấm ván | Mô hình thạch cao với $(0\;\;0)$ | Nhớ thử rồi hãy tin |

## Thử nghĩ xem

1. Tìm ma trận Jacobi của $(x;y)\mapsto(x+y;\ xy;\ e^x)$ tại chỗ $(0;1)$. Ma trận có mấy hàng?
2. Một ô vuông cạnh $0{,}15$ có góc dưới bên trái tại $r=1$, $\theta=0{,}6$. Trên bàn, diện tích của mảnh ấy bao nhiêu, và định thức đoán bao nhiêu?
3. Trên dải khăn, ta bước lên trên $0{,}01$. Trên bàn, bước ấy dài khoảng bao nhiêu khi $r=0{,}5$, và khi $r=2$?

::: {.answers}
**Lời giải.** 1. Ba hàng, vì có ba số ở đầu ra: $(1\;\;1)$, $(y\;\;x)=(1\;\;0)$ và $(e^x\;\;0)=(1\;\;0)$. 2. Diện tích thật là $\frac12\cdot0{,}15\cdot(1{,}15^2-1)=0{,}0241875$. Định thức bằng $1$, nên ta đoán $0{,}15^2=0{,}0225$. 3. Cột thứ hai dài $r$. Vậy bước ấy dài khoảng $0{,}005$ khi $r=0{,}5$ và khoảng $0{,}02$ khi $r=2$.
:::

## Ghi chú lịch sử

**Gọi cho gọn.** Năm 1841, Carl Gustav Jacob Jacobi công bố một bài dài bằng tiếng Latinh về định thức lập từ tất cả các đạo hàm riêng của nhiều hàm số. Mười hai năm sau, James Joseph Sylvester cần đến đúng thứ ấy. Trong tập Philosophical Transactions năm 1853, ông viết về "định thức vi phân, Jacobi gọi như vậy, nhưng để cho gọn hơn tôi gọi là Jacobian". Bài của chính ông dài 142 trang, nên ông có lý do để tiết kiệm chữ. Trong tiếng Anh, cái tên gọn ấy còn lại đến ngày nay.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (J)", MacTutor, Đại học St Andrews.*
