---
title: Khi hàng rào chẳng cản gì
form: 2
quote: "Con dê có tựa vào rào đâu. Cái rào tựa vào con dê đấy chứ."
by: "Bác nông dân, nói về con dê của mình"
---

Con dê của bác nông dân từ sáng đến tối chỉ có một ước muốn, là được đứng cao hơn. Thả vào đồng nào, nó cũng leo cho tới khi trong tầm chân không còn chỗ nào cao hơn nữa, rồi đứng lại đó và ngước nhìn lên. Hàng rào vì thế mà khổ. Có một cái bác nông dân đã phải chữa bốn lần, và bác hỏi bác sửa đường xem quanh một cánh đồng thì rào nào phải làm thật chắc, rào nào chỉ cần chăng dây.

Cánh đồng thứ nhất nằm trên bản đồ quanh nhà gỗ. Nó có ba cạnh: một hàng rào dọc theo $x=0$, một hàng rào dọc theo $y=0$, và một hàng rào chéo dọc theo $x+y=1$. Con dê được đi tới những chỗ thỏa mãn

$$x\ge0\qquad y\ge0\qquad x+y\le1$$

Đây không còn là một con đường nữa. Con dê đứng sát rào cũng được, mà đứng đâu trong đồng cũng được. Đến tối thì nó ở đâu?

## Con dê bên hàng rào

Cô bé Alice nhìn vào bên trong cánh đồng trước. Một con dê còn bước được về mọi phía thì chỉ có thể ở chỗ cao nhất của nó nếu mặt đất ở đó nằm ngang. Trên cả bản đồ, mặt đất nằm ngang ở bốn chỗ, là $(1;1)$, $(-1;-1)$, $(1;-1)$ và $(-1;1)$, mà không chỗ nào thuộc cánh đồng. Vậy thế nào con dê cũng dừng ở một hàng rào.

Trên hai hàng rào thẳng, chỗ cao nhất là hai đầu $(1;0)$ và $(0;1)$, cao $1400$ mét. Trên hàng rào chéo, đó là chỗ của cái ghế, $(\frac12;\frac12)$, cao $1475$ mét. Con dê đứng đúng ở đấy, hai chân trước gác lên thanh ván dưới cùng.

![Hình 1. Cánh đồng trên bản đồ quanh nhà gỗ. Hàng rào chéo giữ con dê lại, và mũi tên của độ cao chỉ thẳng ra ngoài rào.](figs/01-vi.svg)

Ở đó mũi tên của độ cao là $(225;225)$, gấp $225$ lần mũi tên $(1;1)$ của hàng rào. Bây giờ ta thấy số $\lambda=225$ còn có một nghĩa nữa. Con dê muốn đi theo mũi tên, mà hàng rào không cho. Con số ấy cho biết nó đẩy mạnh chừng nào. Hàng rào nhích ra một chút thì nó lên cao thêm, với mức $225$ mét cho mỗi ki-lô-mét.

"Dê thì lúc nào chẳng đứng sát rào," Oliver nói. "Vậy hàng rào nào cũng có giá."

## Cánh đồng trùm qua đỉnh núi

Bác nông dân còn một cánh đồng lớn hơn. Hàng rào chéo của nó chạy dọc theo $x+y=3$, và hai hàng rào nữa, $x=2$ và $y=2$, khép kín những phía còn lại. Buổi tối, Oliver đi dọc hết các hàng rào để tìm con dê. Cậu đi hơn bảy ki-lô-mét, nhặt được khá nhiều lông dê và một cái mũ.

Con dê đứng ở $(1;1)$, ngay trên đỉnh, nơi Hội những người thích ghế cao vừa bày bữa ăn ngoài trời.

| Cánh đồng | Chỗ cao nhất trên hàng rào chéo | Số $\lambda$ ở đó | Con dê đứng ở đâu |
|---|---|---:|---|
| $x+y\le1$ | $(\frac12;\frac12)$, 1475 m | 225 | sát rào, 1475 m |
| $x+y\le3$ | $(\frac32;\frac32)$, 1425 m | $-375$ | trên đỉnh, **1600 m** |

Trên hàng rào của cánh đồng lớn, các phương trình cũng có một nghiệm là $(\frac32;\frac32)$. Nhưng ở đó mũi tên của độ cao là $(-375;-375)$, vì $300\,(1-\frac94)=-375$. Nó chỉ **vào trong** đồng. Đứng ở chỗ ấy thì chẳng ai tựa vào rào. Ai cũng sẽ quay lưng lại mà đi lên.

![Hình 2. Đi từ nhà gỗ thẳng về phía đông bắc. Hàng rào thứ nhất đứng trước đỉnh và giữ con dê lại, hàng rào thứ hai đứng sau đỉnh.](figs/02-vi.svg)

## Dấu của cái giá

Một quy định có dạng $g\le c$ gọi là **ràng buộc bất đẳng thức**. Mũi tên $\nabla g$ của nó chỉ về phía $g$ tăng, tức là chỉ ra ngoài cánh đồng. Nhờ vậy dấu của $\lambda$ có một ý nghĩa mà trên con đường nó không có.

Giả sử chỗ cao nhất của cánh đồng nằm trên hàng rào, và ở đó $\nabla f=\lambda\nabla g$. Nếu $\lambda$ âm thì mũi tên của độ cao ngược hướng với $\nabla g$, tức là chỉ vào trong đồng. Khi ấy bước một bước nhỏ vào trong, ngược với $\nabla g$, ta vẫn ở trong đồng mà lại lên cao hơn. Ở chỗ cao nhất thì không thể như thế. Vậy

$$\lambda\ge0$$

Trên một con đường, lý lẽ này không dùng được, vì ở đó ta không được bước sang bên. Với chỗ thấp nhất thì mọi thứ đảo lại, và $\lambda\le0$.

Nếu chỗ cao nhất nằm bên trong thì mặt đất ở đó nằm ngang, và $\nabla f=\mathbf 0$. Điều này cũng viết được thành $\nabla f=\lambda\nabla g$, với cái giá $\lambda=0$. Thế là cả hai trường hợp nằm gọn trong một dòng:

$$\lambda\,(g-c)=0$$

Nói bằng lời: hoặc ta chạm vào rào, và khi ấy $g-c=0$, hoặc giá của rào bằng $0$. Hàng rào không ai tựa vào thì không mất tiền.

![Hình 3. Hàng rào chéo được dời dần ra ngoài, từ c = 0 đến c = 3. Phía trên: độ cao của con dê. Phía dưới: giá của hàng rào, về tới 0 đúng lúc hàng rào tới đỉnh.](figs/03-vi.svg)

Với hàng rào $x+y\le c$, khi $c$ chưa quá $2$ thì độ cao tốt nhất chính là con số trong bảng lập cho Hội. Cái giá giảm từ $300$ ở $c=0$, qua $225$ ở $c=1$, xuống $0$ ở $c=2$. Từ đó trở đi hàng rào muốn chạy tới đâu thì chạy, con dê không lên cao thêm được nữa.

## Nhiều hàng rào cùng lúc

Thật ra cánh đồng thứ nhất có ba hàng rào. Ta viết cả ba với dấu $\le$ để mũi tên nào cũng chỉ ra ngoài: $-x\le0$, $-y\le0$ và $x+y\le1$. Tại $(\frac12;\frac12)$, con dê chỉ chạm hàng rào thứ ba. Ba cái giá là $0$, $0$ và $225$, và bác nông dân đã có câu trả lời: phía tây và phía nam chỉ cần chăng dây. Dời hai hàng rào ấy mười mét thì với con dê chẳng có gì thay đổi.

Nhưng ở đây cũng phải hiểu chữ "giá" cho đúng. Nó chỉ nói về một lần dời nhỏ. Nếu dỡ hẳn hàng rào phía tây thì con dê có thể đi dạo tới $(-2;1)$, tít phía tây, và ở đó nó đứng cao $1600$ mét.

Con dê cũng có thể đứng ở một góc. Trong cánh đồng vuông với $x\le\frac12$ và $y\le\frac12$, nó vẫn tới đúng chỗ cũ, nhưng lần này có hai hàng rào cùng giữ. Mũi tên của chúng là $(1;0)$ và $(0;1)$, và

$$(225;225)=225\cdot(1;0)+225\cdot(0;1)$$

![Hình 4. Góc của cánh đồng vuông. Mọi mũi tên nằm giữa hai mũi tên của hai hàng rào đều pha được từ chúng mà không cần số âm. Một mũi tên nằm ngoài hình quạt này sẽ dẫn con dê đi dọc rào hoặc quay vào đồng.](figs/04-vi.svg)

Vậy danh sách đầy đủ cho một chỗ cao nhất có nhiều hàng rào là như sau. Mũi tên của độ cao pha được từ các mũi tên của hàng rào. Không cái giá nào âm. Hàng rào nào không bị chạm tới thì giá bằng $0$. Đó là các **điều kiện Karush, Kuhn và Tucker**. Cũng như ở cái tháp, phải kèm một điều: mũi tên của những hàng rào bị chạm phải độc lập với nhau. Ta mới chứng minh trường hợp một hàng rào. Trường hợp tổng quát thì ta tạm tin. Chứng minh của nó và những điều kiện nhẹ hơn nằm ở tập về tối ưu, tập C4.

## Giá dương vẫn chưa đủ

Giá mà cứ thấy giá dương là biết ngay con dê đã ở chỗ cao nhất thì tiện biết mấy. Một cánh đồng tròn $x^2+y^2\le1$ với độ cao $f=x^2+2y^2-x$ cho thấy không phải vậy. Bên trong, mũi tên $(2x-1;4y)$ chỉ bằng $0$ tại $(\frac12;0)$. Trên hàng rào, các phương trình là $2x-1=2\lambda x$ và $4y=2\lambda y$. Phương trình thứ hai để lại $y=0$ hoặc $\lambda=2$.

| Chỗ | $\lambda$ | Độ cao $f$ |
|---|---:|---:|
| $(\frac12;0)$, bên trong | 0 | $-\frac14$ |
| $(1;0)$ | $\frac12$ | 0 |
| $(-1;0)$ | $\frac32$ | 2 |
| $(-\frac12;\pm\frac{\sqrt3}2)$ | 2 | $\frac94$, **cao nhất** |

![Hình 5. Cánh đồng tròn. Tại (1; 0), con dê tựa vào rào, vậy mà mặt đất vẫn cao dần lên dọc theo rào về cả hai phía.](figs/05-vi.svg)

Tại $(1;0)$, con dê đẩy vào rào với con số $\frac12$. Nhưng chỉ cần đi dọc rào tới $(0{,}87;\ 0{,}5)$ là nó đã cao hơn, khoảng $0{,}38$. Dấu của cái giá chỉ cho biết rằng đi **vào trong** thì không lên được. Về những lối đi dọc theo rào thì nó không nói gì. Vì vậy cuối cùng vẫn phải so sánh, như mọi khi. Còn việc chắc chắn có một chỗ cao nhất để mà tìm thì theo Chương 2, vì cánh đồng kể cả hàng rào là tập compact.

Chỗ nào hàng rào không có mũi tên thì cũng không có giá. Cánh đồng $x^3+y^2\le0$ thon dần về phía đông thành một mũi nhọn ở $(0;0)$. Mũi nhọn ấy là chỗ xa nhất về phía đông, nhưng ở đó mũi tên $(3x^2;2y)$ bằng $(0;0)$, và không số nào nhân với nó mà ra $(1;0)$. Những chỗ như vậy phải tự tay ghi thêm vào danh sách.

Cách làm này được dùng ở mọi nơi có giới hạn kiểu "nhiều nhất là": nhiều nhất bấy nhiêu bột mì, bấy nhiêu thời gian, bấy nhiêu tải trọng trên một cây cầu. Phần lớn các giới hạn chẳng bao giờ bị chạm tới. Với những giới hạn bị chạm, cái giá cho biết nên nới cái nào trước.

## Con đường đã đi

![Hình 6. Từ một con dê đến dấu của cái giá.](figs/06-vi.svg)

Bác nông dân dựng một hàng rào thật chắc và chăng hai hàng dây. Con dê ăn mất dây, nhưng không đi ra, vì bên kia dây còn phải đi rất xa mới có chỗ cao hơn.

::: {.verse}
**Giá của hàng rào**

| Rào kề trước đỉnh núi cao
| Ngày đêm dê đẩy, cọc nào cũng rung.
| Rào sau đỉnh đứng ung dung,
| Dê không thèm tới, một vùng cỏ hoa.
| Rào gần thì giá tính ra,
| Rào xa không chạm, người ta chẳng đòi.
:::

Buổi chiều cuối cùng ở thung lũng, bác sửa đường mở một con đường tròn quanh nhà gỗ. Đi hết một vòng thì ba lần lên, ba lần xuống, và sáu lần con đường chạm vào một đường mức. Bác còn đúng một cái ghế. Bạn sẽ đặt nó ở đâu?

## Bí mật toán học

> **Dấu của nhân tử.** Cho $f$ và $g$ có các đạo hàm riêng liên tục, và $f$ có cực đại địa phương tại $\mathbf a$ trên cánh đồng $g\le c$. Giả sử $g(\mathbf a)=c$ và $\nabla g(\mathbf a)\ne\mathbf 0$. Khi đó
> $$\nabla f(\mathbf a)=\lambda\,\nabla g(\mathbf a)\quad\text{với}\quad\lambda\ge0.$$
> Tại một cực tiểu địa phương cũng vậy, nhưng $\lambda\le0$. Nếu $g(\mathbf a)<c$ thì $\nabla f(\mathbf a)=\mathbf 0$.
>
> **Các điều kiện Karush, Kuhn và Tucker.** Cho $f$ có cực đại địa phương tại $\mathbf a$ trên cánh đồng $g_1\le c_1,\ \dots,\ g_m\le c_m$, và giả sử các mũi tên $\nabla g_i(\mathbf a)$ của những hàng rào bị chạm độc lập tuyến tính. Khi đó có các số $\lambda_1,\dots,\lambda_m$ sao cho
> $$\begin{gathered}\nabla f(\mathbf a)=\lambda_1\nabla g_1(\mathbf a)+\dots+\lambda_m\nabla g_m(\mathbf a),\\ \lambda_i\ge0,\qquad \lambda_i\,(g_i(\mathbf a)-c_i)=0\quad\text{với mỗi }i.\end{gathered}$$
> Đó là những điều kiện cần. Chúng không chứng minh được rằng $\mathbf a$ là cực đại.

Cách đọc các ký hiệu: $m$ là số hàng rào, còn $i$ là số thứ tự của một hàng rào. Một hàng rào bị chạm tại $\mathbf a$ nếu $g_i(\mathbf a)=c_i$. Phương trình cuối nói rằng trong hai thừa số phải có ít nhất một thừa số bằng $0$. Bước vào trong là $\mathbf a-t\,\nabla g(\mathbf a)$ với $t>0$ nhỏ. Theo quy tắc dây chuyền, lúc mới bước thì $g$ thay đổi theo tốc độ $-\lVert\nabla g(\mathbf a)\rVert^2<0$, còn $f$ theo tốc độ $-\lambda\lVert\nabla g(\mathbf a)\rVert^2$, và nếu $\lambda<0$ thì tốc độ này dương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ràng buộc bất đẳng thức | Cánh đồng có hàng rào | Cho phép nhiều chỗ hơn một con đường |
| $\lambda\ge0$ | Con dê đẩy ra ngoài | Gạch bỏ những chỗ giả trên rào |
| $\lambda=0$ | Hàng rào sau đỉnh núi | Biết giới hạn nào không quan trọng |
| $\lambda\,(g-c)=0$ | Hoặc chạm rào, hoặc không mất tiền | Viết hai trường hợp trong một dòng |
| Nhiều hàng rào | Con dê ở góc đồng | Tìm chỗ tốt nhất khi có nhiều giới hạn |
| Chưa đủ | Chỗ $(1;0)$ của cánh đồng tròn | Đừng quên so sánh |

## Thử nghĩ xem

1. Hàng rào chéo đứng ở $x+y=1{,}5$. Con dê ở đâu, và giá là bao nhiêu? Bạn có thể dùng các con số trong truyện "Giá của một ki-lô-mét".
2. Tìm những chỗ cao nhất và thấp nhất của $f=xy$ trên cánh đồng tròn $x^2+y^2\le2$. Chỗ $(0;0)$ thuộc loại nào?
3. Một bác nông dân có hai hàng rào đều bị con dê chạm tới, với giá $5$ và $80$. Bác chỉ dời được một cái, và chỉ dời một mét. Nên dời cái nào, và có điều gì bác chưa biết chắc?

::: {.answers}
**Lời giải.** 1. Ở $(0{,}75;\ 0{,}75)$, cao $1565{,}625$ mét, và giá là $131{,}25$. 2. Bên trong, mũi tên $(y;x)$ chỉ bằng $0$ tại $(0;0)$, với $f=0$. Đó là một cái đèo, vì $f$ dương khi $x=y$ và âm khi $x=-y$. Trên hàng rào, từ $y=2\lambda x$ và $x=2\lambda y$ suy ra $\lambda=\pm\frac12$. Hai chỗ cao nhất là $(1;1)$ và $(-1;-1)$ với $\lambda=\frac12$ và $f=1$, hai chỗ thấp nhất là $(1;-1)$ và $(-1;1)$ với $\lambda=-\frac12$ và $f=-1$. Cả hai dấu đều đúng như phải có. 3. Cái có giá $80$, nếu cả hai giá đều tính cho một mét dời. Nhưng giá chỉ đúng lúc bắt đầu dời. Nó có còn gần $80$ suốt cả mét ấy không thì chỉ nhìn giá không biết được.
:::

## Ghi chú lịch sử

**Một luận văn hai mươi lăm trang.** Các điều kiện này được biết đến nhờ một bài báo của Harold Kuhn và Albert Tucker năm 1951. Nhưng chúng đã có sẵn trong luận văn thạc sĩ của William Karush ở Đại học Chicago, đề tháng 12 năm 1939 và không được công bố. Kuhn biết tới luận văn nhờ một cuốn sách về kinh tế toán của Takayama, và tháng 2 năm 1975 ông viết thư hỏi Karush vì sao. Vài ngày sau Karush trả lời rằng hồi ấy ông chưa bao giờ nghĩ tới chuyện công bố. Ông đoán rằng lúc đó không ai lường được về sau người ta sẽ quan tâm đến loại bài toán này. Ngay trong luận văn, đề tài được nói rất giản dị: trước đây người ta tìm những điểm thỏa mãn các phương trình, còn ở đây là những điểm thỏa mãn các bất đẳng thức. Từ những con đường, ông bước sang những cánh đồng có rào.

*Nguồn: R. W. Cottle, "William Karush and the KKT Theorem", Documenta Mathematica, Extra Volume ISMP (2012), trang 255 đến 269.*
