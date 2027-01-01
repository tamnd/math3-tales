---
title: Ông Edmund chỉ xem hai độ dốc
form: 2
quote: "Mua nhà, đóng tàu, làm đám cưới, hai chữ ký là xong. Ngọn đồi lấy cớ gì mà đòi hơn?"
by: "Ông Edmund, lúc điền giấy tờ"
---

Trên ngọn núi có bốn mươi mốt cây cọc, và cây nào cũng đang chờ một tờ giấy chứng nhận.

Chính tay ông Edmund đóng cọc. Mỗi chỗ hai đường kẻ kilômét trên bản đồ cắt nhau có một cây, tất cả là $5\cdot5=25$, giữa mỗi ô vuông lại có một cây nữa, thêm $4\cdot4=16$. Cây đầu tiên đứng ở căn nhà gỗ. Đến cọc nào khách cũng phải hỏi mua được một tấm ván vừa khít. Vậy ở cọc nào cũng phải có người thử ván, mà phép thử trong hai truyện trước thì dài: khe hở chia cho khoảng cách phải tiến về $0$ trên mọi lối đi cùng một lúc.

Lúc ấy là giữa trưa. Bốn giờ ông Edmund phải uống trà.

Ông tìm một mẫu giấy ngắn hơn, và ông nghĩ ra thật. Tờ giấy có hai dòng. *Độ dốc về đông: ...... Độ dốc về bắc: ...... Ký tên, Edmund.* Hai con số ấy ngồi ở bàn cũng tính được. Còn phép thử khe hở thì biến mất khỏi tờ giấy.

"Mô hình trong tủ kính cũng có hai độ dốc đấy ạ," Alice nói, mắt nhìn vào chỗ trà đổ hôm trước. Có khi nào được phép bỏ qua phép thử không?

![Hình 1. Bản đồ với 41 cây cọc. Cọc màu đỏ ở căn nhà gỗ. Các đường cong nối những chỗ cao bằng nhau, tính bằng mét.](figs/01-vi.svg)

## Đi đông trước, lên bắc sau

Họ chọn cây cọc ở căn nhà gỗ, nơi cả hai độ dốc đều là $300$ mét mỗi kilômét. Sau khi đi $h$ kilômét về đông và $k$ kilômét về bắc, tấm ván ở đó có độ cao $1200+300h+300k$. Oliver được cử đi từ cọc đến chỗ $(0{,}1;\ 0{,}1)$. Đi chéo thẳng một mạch cũng được, nhưng khi ấy cả $x$ lẫn $y$ cùng thay đổi. Vì thế cậu đi vòng qua một góc vuông: $0{,}1$ về đông trước, rồi $0{,}1$ về bắc. Trên mỗi chặng chỉ một biến thay đổi, mà việc này thì đã có N1, cuốn sách về hàm một biến.

Ở chặng đầu cậu lên từ $1200$ đến $1229{,}9$ mét, đúng như trong bảng của 4.1. Ở chặng sau $x$ đứng yên, và ngoặc chứa $y$ cho thêm $29{,}9$ mét nữa. Vậy cậu đến nơi ở độ cao $1259{,}8$ mét. Tấm ván thì bảo $1200+30+30=1260$. Khe hở là $0{,}2$ mét, chia cho khoảng cách chừng $0{,}1414$ thì được khoảng $1{,}41$.

![Hình 2. Lối đi vòng, nhìn trên bản đồ. Chặng đầu chỉ x thay đổi, chặng sau chỉ y thay đổi. Q và R là hai chỗ trên hai chặng, ở đó độ dốc của mặt đất bằng độ dốc trung bình của cả chặng.](figs/02-vi.svg)

Đó mới là một chuyến đi. Ông Edmund muốn biết với mọi chuyến đi kiểu ấy thì tấm ván sai nhiều nhất bao nhiêu, và muốn biết điều này thì không cần đi.

Chương 8 của N1 có một định lý dùng cho những chặng như thế, gọi là **định lý giá trị trung bình**. Lấy phần lên cao của cả chặng chia cho độ dài chặng, ta được một độ dốc, và thế nào trên chặng cũng có một chỗ mà mặt đất dốc đúng như vậy. Ở chặng đầu, số ấy là $29{,}9:0{,}1=299$. Ở cọc, mặt đất dốc $300$, đến góc rẽ thì còn $297$, và ở một chỗ Q nào đó xen giữa, độ dốc là $299$. Định lý không nói Q ở đâu, và ta cũng không cần biết. Chỉ cần Q nằm trên chặng ấy là đủ.

Bây giờ hãy nhìn cả vùng quanh cọc, tức là mọi chỗ cách cọc không quá $0{,}1$ kilômét. Hai độ dốc là $300\,(1-x^2)$ và $300\,(1-y^2)$. Trong vùng này, $x^2$ và $y^2$ không quá $0{,}01$, nên độ dốc nằm giữa $297$ và $300$. So với tấm ván, chúng lệch nhiều nhất là $3$. Tại Q cũng vậy, nên điều ấy đúng cho cả chặng đầu: cứ mỗi kilômét, phần lên cao của mặt đất và của tấm ván khác nhau không quá $3$ mét. Đi hết $h$ kilômét, hai bên cách nhau không quá $3h$ mét. Nếu chặng ấy đi về tây thì lấy độ dài, bỏ dấu trừ. Chặng sau cũng thế, không quá $3k$. Mỗi chặng đều không dài hơn khoảng cách $d$ từ cọc đến nơi dừng chân. Cộng lại là không quá $6d$, và thương không quá $6$.

Chặn được ở số $6$ thì chưa có gì để khoe. Nhưng ta có thể chọn vùng nhỏ hơn:

| Cách cọc không quá (km) | Hai độ dốc nằm giữa | Lệch với 300 nhiều nhất | Khe hở chia cho khoảng cách, nhiều nhất |
|---:|---|---:|---:|
| 0,1 | 297 và 300 | 3 | 6 |
| 0,01 | 299,97 và 300 | 0,03 | 0,06 |
| 0,001 | 299,9997 và 300 | 0,0003 | 0,0006 |

Cột cuối tiến về $0$. Và nó nói về mọi chỗ trong vùng, dù người ta đến đó bằng đường thẳng, đường vòng hay đường của con kiến. Lối đi vòng chỉ là một cách để tính. Vậy ở căn nhà gỗ có một tấm ván vừa khít, mà không ai phải hỏi từng hướng một.

## Lối đi vòng cần đến điều gì

Phép tính dựa vào các độ dốc ở **quanh** cọc, và chỉ cần một điều: càng lại gần cọc thì chúng càng gần với hai độ dốc tại cọc, không quấy gì nữa. Nói gọn lại, chúng liên tục. Độ dốc nào nhảy bậc ngay tại cọc thì không được như vậy. Độ dốc nào cứ dao động mãi không yên cũng không.

**Một hàm số gọi là khả vi liên tục trên một vùng mở của bản đồ nếu tại mỗi chỗ của vùng đều có hai đạo hàm riêng, và hai đạo hàm riêng ấy liên tục ở đó.** Vùng "mở" nghĩa là từ mỗi chỗ của vùng, đi hướng nào cũng được một chút mà chưa ra khỏi vùng. Người ta viết tắt tính chất này là $C^1$, đọc là "xê một". Khi ấy, tại mỗi chỗ của vùng đều có một tấm ván vừa khít.

![Hình 3. Độ dốc về đông ở gần một cây cọc. Bên trái: quanh căn nhà gỗ, chỗ nào độ dốc cũng xấp xỉ 300, tại cọc không có gì lạ. Bên phải: trên đường thẳng về phía bắc điểm giữa của mô hình thạch cao thứ nhất, độ dốc là 1/y, còn ngay tại điểm giữa là 0.](figs/03-vi.svg)

Mô hình thứ nhất trong 4.2, có độ cao $\frac{xy}{x^2+y^2}$, có hai độ dốc $0$ và $0$ tại điểm giữa. Lần này ông Edmund nhìn cả bên cạnh điểm giữa. Từ chỗ $(0;y)$, một bước nhỏ $h$ về đông đưa đến độ cao $\frac{hy}{h^2+y^2}$. Chia cho $h$ thì được $\frac{y}{h^2+y^2}$, và khi $h$ nhỏ dần, số này tiến về $\frac1y$.

| Chỗ đứng, mỗi đơn vị 10 cm | Độ dốc về đông |
|---|---:|
| (0; 0,1) | 10 |
| (0; 0,01) | 100 |
| (0; 0,001) | 1000 |
| (0; 0) | 0 |

Các độ dốc cứ lớn mãi, rồi đến đúng điểm giữa thì là $0$. Đó đích thị là một bước nhảy. Người thư ký chỉ chép dòng cuối thì tưởng chỗ ấy bằng phẳng.

::: {.verse}
**Lời dặn người thư ký**

| Hai con số viết xong ngay,
| Khoan cầm bút ký, hãy quay ra ngoài.
| Vòng quanh chân cọc đông đoài,
| Xem hai độ dốc có ai nhảy rào.
| Lại gần mà chẳng xôn xao,
| Thì xin ký xuống, treo vào cọc ngay.
:::

## Bốn mươi mốt tờ một lúc

Có sẵn quy tắc thì chẳng cần đi vòng quanh cọc thật. Trên ngọn núi, hai độ dốc là $300\,(1-x^2)$ và $300\,(1-y^2)$, và những biểu thức như thế liên tục ở mọi nơi. Mười sáu cây cọc đứng ngay mép bản đồ, nhưng mặt đất bên ngoài mép vẫn theo đúng quy tắc ấy, nên từ đó đi hướng nào cũng được một chút. Vậy ông Edmund có thể ký cho cả $41$ cây cọc một lúc, cho cả mọi chỗ ở giữa các cọc nữa. Nhưng tờ nào ông cũng ký hai lần, nên đến ba giờ rưỡi mới xong.

Cái lợi của định lý là ở đó. Biểu thức nào chỉ gồm phép cộng và phép nhân các biến thì các đạo hàm riêng của nó cũng thế, nên liên tục ở mọi nơi. Với phép chia cũng thế, ở chỗ nào mẫu số khác $0$. Sin, cosin và hàm số mũ cũng không gây chuyện. Ở mô hình thạch cao, mẫu số bằng $0$ đúng tại điểm giữa.

Tấm khăn của 4.4 cũng được cấp giấy. Bốn độ dốc của nó là $\cos\theta$, $\sin\theta$, $-r\sin\theta$ và $r\cos\theta$. Cả bốn đều liên tục, nên tại mỗi chỗ của dải khăn, ma trận đúng là đạo hàm. Đó là lý do mà truyện trước còn nợ bạn. Còn nếu có nhiều hơn hai biến thì ta rẽ thêm vài góc nữa, mỗi biến một chặng.

## Cái ao không được cấp giấy

Cạnh cây cọc áp chót có một cái ao, và quy tắc của ngọn núi không nói gì về mặt băng của ao. Ao đã đóng băng, gió để lại trên băng những vòng gợn sóng, ở giữa thì sít nhau, ra ngoài thì thưa dần. Có mấy người khách đang ngồi sát nhau trên một tấm ván nhỏ, đóng chặt trong băng ngay giữa ao, nằm ngang bằng phẳng. Trông họ rất thoải mái.

Ông Edmund tính các độ dốc ở gần giữa ao, rồi nhấc bút khỏi tờ giấy. Chỗ này ông không ký được. Ông mời khách đứng dậy.

Ở cách giữa ao $r$ mét, mặt băng có độ cao, cũng tính bằng mét, là

$$z=r^2\sin\frac1r\ \text{ khi }r\ne0,\qquad z=0\ \text{ khi }r=0$$

Sin luôn nằm giữa $-1$ và $1$, nên mặt băng không bao giờ cao hơn hay thấp hơn tấm ván quá $r^2$. Cách mười xentimét thì chênh không quá một xentimét, cách một xentimét thì không quá một phần mười milimét. Khe hở không quá $r^2$, chia cho khoảng cách $r$ thì không quá $r$. Số này tiến về $0$ trên mọi lối đi cùng một lúc. Vậy tấm ván vừa khít! Hai độ dốc của ván là $0$ và $0$.

Còn các độ dốc ở quanh đó? Ở phía đông điểm giữa, tại $(x;0)$ với $x$ dương, ta có tích $x^2\cdot\sin\frac1x$. Độ dốc của nó là $2x\cdot\sin\frac1x$ cộng với $x^2$ nhân độ dốc của $\sin\frac1x$. Độ dốc sau cùng này là $\cos\frac1x\cdot\left(-\frac1{x^2}\right)$, nên $x^2$ giản ước hết:

$$2x\sin\frac1x-\cos\frac1x$$

Phần đầu nhỏ dần. Phần sau dao động giữa $-1$ và $1$, hết lượt này đến lượt khác, lại gần đến đâu cũng vậy. Tại $x=\frac1{2\pi}$, khoảng $0{,}159$, độ dốc là $-1$, tại $\frac1{3\pi}$, khoảng $0{,}106$, là $1$, tại $\frac1{4\pi}$, khoảng $0{,}080$, lại là $-1$. Gợn sóng thấp dần, nhưng không bớt dốc. Các độ dốc ấy không chịu yên.

![Hình 4. Nhát cắt qua giữa ao, độ dài tính bằng mét. Trên: mặt băng chạy giữa hai đường nét đứt có độ cao r² và −r², tấm ván nằm ngang đóng chặt trong băng. Chiều cao được vẽ lớn gấp đôi. Dưới: độ dốc của mặt băng về phía đông. Độ dốc dao động giữa khoảng −1 và 1 cho đến tận giữa ao.](figs/04-vi.svg)

Vậy tờ giấy của ông Edmund chỉ hứa theo một chiều. Nếu các độ dốc liên tục thì có tấm ván vừa khít. Nếu chúng nhảy bậc hay dao động mãi không yên thì tờ giấy không nói gì, và ta phải làm phép thử dài của 4.3.

| Tại một chỗ | Từ đó suy ra | Ví dụ cho thấy không suy ngược lại được |
|---|---|---|
| Các đạo hàm riêng liên tục ở quanh đó | có tấm ván vừa khít | cái ao: có ván mà không có giấy |
| Có tấm ván vừa khít | mặt đất không có bước nhảy | chóp lều: không nhảy mà cũng không có ván |
| Có tấm ván vừa khít | có độ dốc theo mọi đường thẳng, và các độ dốc cộng được | mô hình thứ hai: đủ các độ dốc ấy mà không có ván |
| Có độ dốc theo mọi đường thẳng | có hai đạo hàm riêng | mô hình thứ nhất: chỉ có hai đạo hàm riêng |

![Hình 5. Bốn tính chất, từ mạnh nhất đến yếu nhất. Mũi tên sang phải bao giờ cũng đúng. Dưới mỗi mũi tên là ví dụ chặn đường quay lại.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Vì sao hai độ dốc là đủ, nếu ta nhìn cả chung quanh cây cọc. Nếu ở đó các độ dốc không chịu yên thì phải làm phép thử dài.](figs/06-vi.svg)

Ông Edmund trả ao lại cho khách, kèm một lời xin lỗi, không kèm giấy chứng nhận. Bốn giờ, ông uống trà.

Cọc nào bây giờ cũng treo một tờ giấy đóng khung. Nhưng chẳng ai đọc. Người đi núi không cần hai con số, họ muốn biết đi lối nào thì lên dốc. Nếu hai độ dốc đã đủ thì có gộp được chúng thành một tấm biển chỉ đường không?

## Bí mật toán học

> Cho $f$ xác định trên một vùng mở $U$ của bản đồ. $f$ **khả vi liên tục** trên $U$, viết tắt là $f\in C^1(U)$, nếu $\frac{\partial f}{\partial x}$ và $\frac{\partial f}{\partial y}$ tồn tại tại mỗi chỗ của $U$ và liên tục trên $U$.
>
> **Nếu $f\in C^1(U)$ thì $f$ khả vi tại mỗi chỗ của $U$.**
>
> Lý do tại $\mathbf a=(a;b)$: với mỗi bước ngắn $(h;k)$, có một chỗ $\mathbf q$ trên chặng về đông và một chỗ $\mathbf r$ trên chặng về bắc sao cho
>
> $$f(a+h;b+k)-f(a;b)=\frac{\partial f}{\partial x}(\mathbf q)\,h+\frac{\partial f}{\partial y}(\mathbf r)\,k$$
>
> Khi bước ngắn dần, $\mathbf q$ và $\mathbf r$ tiến về $\mathbf a$, và hai độ dốc tiến về hai độ dốc tại $\mathbf a$.
>
> **Điều kiện này là đủ, nhưng không cần:** $r^2\sin\frac1r$ với $r=\sqrt{x^2+y^2}$, và bằng $0$ tại $(0;0)$, khả vi tại $(0;0)$, nhưng các đạo hàm riêng của nó không liên tục ở đó.

Cách đọc các ký hiệu: vùng "mở" nghĩa là quanh mỗi chỗ của $U$ còn có một hình tròn nhỏ nằm trọn trong $U$, nên từ đó đi hướng nào cũng được một chút. $f\in C^1(U)$ đọc là "f thuộc xê một của U". Nếu có nhiều biến hơn, hoặc có nhiều số ở đầu ra, thì mọi đạo hàm riêng đều phải liên tục, và khi ấy ma trận Jacobi là đạo hàm toàn phần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khả vi liên tục | Gần cọc, độ dốc nào cũng yên | Ký được mà không cần thử khe hở |
| Đi đông trước, lên bắc sau | Mỗi chặng chỉ một biến thay đổi | Dùng được những gì N1 đã biết |
| Độ dốc ở bên cạnh cọc | 10, 100, 1000, rồi 0 | Thấy vì sao hai số tại cọc là quá ít |
| Đủ, nhưng không cần | Mấy người khách trên ao | Tờ giấy im lặng thì chưa phải là "không có" |

## Thử nghĩ xem

1. Vì sao với $f(x;y)=\sin(x^2y)+e^{x-y}$, chỗ nào cũng có tấm ván vừa khít? Tại $(0;0)$, hai độ dốc của ván là bao nhiêu?
2. Có người bảo: "Quanh chóp lều trong 4.3, hai độ dốc đều nằm giữa $-1$ và $1$, tức là nhỏ, vậy có tấm ván vừa khít." Sai ở đâu?
3. Gần một cây cọc, các độ dốc về đông nằm giữa $4{,}9$ và $5{,}1$, các độ dốc về bắc nằm giữa $1{,}9$ và $2{,}1$. Ngay tại cọc là $5$ và $2$. Ta đi $0{,}3$ về đông, $0{,}4$ về bắc và vẫn ở trong vùng ấy. Mặt đất có thể lệch với tấm ván nhiều nhất bao nhiêu?

::: {.answers}
**Lời giải.** 1. Hàm số này làm từ phép nhân, sin và hàm số mũ, nên hai đạo hàm riêng $2xy\cos(x^2y)+e^{x-y}$ và $x^2\cos(x^2y)-e^{x-y}$ liên tục ở mọi nơi. Tại $(0;0)$ chúng bằng $1$ và $-1$. 2. Nhỏ hay lớn không phải là chuyện đang hỏi. Ở phía đông chóp lều, độ dốc về đông là $-1$, ở phía tây là $1$, vậy nó nhảy tại chóp. Ngay tại chóp thì độ dốc ấy không tồn tại. 3. Nhiều nhất $0{,}1\cdot0{,}3+0{,}1\cdot0{,}4=0{,}07$.
:::

## Ghi chú lịch sử

**Một cái tên trên bìa.** William Henry Young và Grace Chisholm Young đều là nhà toán học, và là vợ chồng. Năm 1910 có một cuốn sách về các định lý cơ bản của phép tính vi phân ra đời, ngoài bìa chỉ đề tên William. Theo những người viết tiểu sử, phép tính vi phân nhiều biến có lẽ là đóng góp quan trọng nhất của ông. Trong một bức thư gửi Grace, ông từng viết rằng các bài của họ đáng ra phải đứng tên cả hai, nhưng nếu thế thì chẳng ai được lợi gì. "Vòng nguyệt quế và tri thức, bây giờ anh nhận cả. Phần em chỉ là tri thức." Hai người cùng nhau viết khoảng 220 bài báo và vài cuốn sách.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Henry Young" và "Grace Chisholm Young", MacTutor, Đại học St Andrews.*
