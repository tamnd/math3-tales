---
title: Con đường có ghế nghỉ
form: 2
quote: "Tôi hỏi con đường đi lối nào thì lên. Nó bảo nó chỉ là con đường thôi."
by: "Oliver, vừa nói vừa thở"
---

Trong thùng có bốn mươi mốt mũi tên bằng gỗ, mũi nào cũng ghi chữ LÊN.

Trụ sở chính thấy đơn đặt hàng của chi nhánh Đỉnh Núi rất hợp lý. Khách muốn biết đi lối nào thì lên dốc, vậy mỗi cọc một mũi tên. Người ta giở giấy chứng nhận của căn nhà gỗ ra, thấy hai độ dốc $300$ và $300$. Thế là họ sơn một mũi tên sang đông bao nhiêu thì lên bắc bấy nhiêu, rồi chép lại bốn mươi lần. Ông Edmund thử ở căn nhà gỗ, thử hai lần. Ở đó thì đúng. Vậy là ông lấy búa, đóng cho mỗi cọc một mũi.

Khách đầu tiên là giáo sư Abel. Ở cây cọc có tọa độ $(1{,}5;\ 1{,}5)$, ông đội mũ lên, vì ông muốn ngắm cảnh trên đỉnh. Ông theo mũi tên về phía đông bắc chừng $0{,}71$ kilômét thì đến góc bản đồ. Suốt đoạn ấy ông đi xuống. Cây cọc đứng ở độ cao $1425$ mét, còn góc $(2;2)$ chỉ cao $800$.

"Trước đây tôi có lên đỉnh rồi," ông nói lúc được đưa về. "Hồi ấy nó đâu có thấp thế này."

![Hình 1. Bản đồ với các mũi tên của trụ sở chính. Cả 41 mũi đều như nhau. Đường màu xanh là lối đi của giáo sư Abel, từ 1425 mét xuống 800 mét. Đỉnh núi nằm ở phía bên kia cây cọc của ông.](figs/01-vi.svg)

Mũi tên ở căn nhà gỗ thì đúng, mà bản chép của nó lại đưa người ta xuống $625$ mét. Một mũi tên như thế biết được điều gì, và biết về chỗ nào?

## Hai độ dốc, một mũi tên

Alice bắt đầu lại từ căn nhà gỗ. Ở đó có tấm ván vừa khít. Đi trên ván $h$ kilômét về đông và $k$ kilômét về bắc thì ta lên thêm $300h+300k$ mét. Vậy ai đi một kilômét trên ván theo hướng $\mathbf u=(u_1;u_2)$ có độ dài $1$ thì lên được

$$300\,u_1+300\,u_2$$

Với $(\frac35;\frac45)$ thì được $180+240=420$, như trong 4.1. Nhưng trong truyện 1.2 cũng đã có những tổng như thế: số đầu nhân số đầu, số sau nhân số sau, rồi cộng lại. Đó là tích vô hướng của hai mũi tên. Một mũi là hướng ta đi. Mũi kia gồm chính hai độ dốc, mà trước giờ chưa ai nhìn chúng như một mũi tên.

**Mũi tên $(300; 300)$, ghép từ độ dốc về đông và độ dốc về bắc, gọi là gradient của độ cao tại căn nhà gỗ.** Người ta viết $\nabla h(0;0)=(300;300)$. Trong cách xếp của 4.4 thì đó là hàng duy nhất của ma trận Jacobi, chỉ khác là bây giờ nó được phép chỉ về một phía. Lấy tích vô hướng của gradient với một hướng có độ dài $1$, ta được độ dốc theo hướng ấy.

Được như vậy là nhờ có tấm ván vừa khít. Tại điểm giữa của mô hình thạch cao thứ hai trong 4.2, cả hai độ dốc đều bằng $0$, nên mũi tên ở đó là $(0;0)$. Tích vô hướng của nó với bước $(1;1)$ bằng $0$. Thế nhưng cứ mỗi bước như vậy mặt đất lên $1$. Ghép hai con số thành một mũi tên thì ở đâu cũng làm được, nhưng không có tấm ván thì mũi tên chẳng biết gì về các hướng khác.

## Bóng của mũi tên

Hướng nào có độ dốc lớn nhất? Oliver định thử hết mọi hướng. Cậu thử đến hướng thứ ba thì Alice đem mũi tên ra phơi nắng.

Tích vô hướng với một mũi tên dài $1$ là một cái bóng. Điều này cũng có trong 1.2. Nếu ánh sáng chiếu vuông góc xuống đường thẳng mà ta đi, mũi tên $(300;300)$ in bóng lên đường thẳng ấy, và độ dài của bóng là độ dốc. Bóng ngả về phía sau lưng thì độ dốc âm. Mà cái bóng trên một đường thẳng không bao giờ dài hơn cây sào in ra nó, và chỉ dài bằng khi cây sào nằm ngay trên đường ấy.

![Hình 2. Mũi tên ở căn nhà gỗ và bóng của nó theo hướng (3/5; 4/5). Bóng dài 420, mũi tên dài khoảng 424.](figs/02-vi.svg)

Vậy độ dốc không bao giờ lớn hơn độ dài của mũi tên, $\sqrt{300^2+300^2}\approx424$. Nó chỉ lớn đến thế theo đúng một hướng, hướng của chính mũi tên. Một mũi tên mà trả lời hai câu hỏi một lúc: hướng của nó cho biết lối lên dốc nhất bắt đầu từ phía nào, còn độ dài cho biết ở đó dốc bao nhiêu.

Nếu hướng đi lệch khỏi mũi tên một góc $\varphi$ thì bóng dài $424\cos\varphi$:

| Lệch khỏi mũi tên | Hướng ở căn nhà gỗ | Độ dốc, tính bằng mét mỗi kilômét |
|---:|---|---:|
| 0° | đông bắc | 424 |
| 45° | bắc, và cả đông | 300 |
| 90° | tây bắc, và cả đông nam | 0 |
| 135° | tây, và cả nam | −300 |
| 180° | tây nam | −424 |

Các số đã được làm tròn. Lối xuống dốc nhất nằm ngược với lối lên dốc nhất, và con số thì bằng nhau. Trên một tấm ván phẳng, điều này cũng dễ đoán. Còn chính giữa bảng là một số $0$.

![Hình 3. Mọi hướng lên dốc ở căn nhà gỗ. Theo mỗi hướng ta vẽ một mũi tên dài bằng độ dốc, tức là dài bằng cái bóng. Ánh sáng chiếu vuông góc với mỗi lối đi, nên từ đầu mỗi mũi tên nhìn hai đầu của gradient dưới một góc vuông. Theo định lý Thales, mọi đầu mũi tên đều nằm trên đường tròn nhận gradient làm đường kính. Vuông góc với gradient thì chẳng còn lại gì.](figs/03-vi.svg)

## Ghế nghỉ đặt ở đâu

Số $0$ trong bảng nghĩa là: đi hướng này thì không lên cũng không xuống. Đến đây ông Edmund tìm ra việc cho bốn mươi bản chép. Gỗ còn tốt, mà ghế thì phải đặt sao cho người ngồi không trượt sang trái hay sang phải. Muốn ngồi cho vững, ghế phải nằm vuông góc với mũi tên.

Họ thử ở cây cọc $(1;0)$, trên độ cao $1400$ mét. Ở đó độ dốc về đông là $0$, độ dốc về bắc là $300$, nên mũi tên là $(0;300)$, chỉ thẳng về bắc. Ghế phải nằm theo chiều tây đông. Oliver tìm đường mức trên bản đồ, tức là đường mà mọi chỗ trên đó đều cao $1400$ mét. Ngay tại cọc, đường ấy cũng chạy theo chiều tây đông. Đó có phải là một quy luật không?

Trước hết hãy nhìn vài con số. Đi $0{,}1$ kilômét về đông, đường mức chỉ nhích lên bắc chừng $0{,}0103$. Đi $0{,}01$ thì chỉ chừng $0{,}0001$. Bước dọc theo đường mức càng ngắn thì càng đúng hướng đông.

Còn đây là lý do. Ta đi một bước ngắn $\mathbf s$ dọc theo đường mức, dài $d$. Bước ấy đi từ $1400$ mét đến $1400$ mét, vậy độ cao thật không thay đổi. Tấm ván thì đoán rằng độ cao thay đổi một lượng bằng tích vô hướng của mũi tên với bước đi. Vậy toàn bộ con số ấy, bỏ dấu đi, chính là khe hở. Đem chia cho khoảng cách:

$$\frac{\text{khe hở}}{d}=\left|\,(0;300)\cdot\frac{\mathbf s}{d}\,\right|$$

Vế trái tiến về $0$, vì tấm ván vừa khít. Vậy vế phải cũng tiến về $0$. Trong đó $\frac{\mathbf s}{d}$ là hướng của bước đi, và bước càng ngắn thì hướng ấy càng gần với hướng của đường mức tại cọc. Vậy tích vô hướng của mũi tên với hướng của đường mức bằng $0$, nghĩa là vuông góc. Ở cọc khác thì mũi tên có những con số khác, còn lý do vẫn thế.

![Hình 4. Bên trái: cây cọc (1; 0) nhìn gần. Mũi tên chỉ về bắc, còn ghế nằm dọc theo đường 1400 mét. Bên phải: đèo (1; −1). Hai đường 1200 mét cắt nhau ở đó, và không có mũi tên.](figs/04-vi.svg)

**Hễ gradient khác $0$ thì nó vuông góc với đường mức.** Điều kiện ấy là cần thiết. Ở đèo $(1;-1)$, cả hai độ dốc đều bằng $0$. Mũi tên là $(0;0)$, không chỉ về đâu cả, và ở đó có hai đường $1200$ mét cắt nhau. Còn ở những nơi khác, các chỗ cao bằng nhau quả thật làm thành một đường trơn: ở đây ta tạm tin như thế. Chương 8 sẽ chứng minh.

Đến chiều tối thì quanh đỉnh núi đã có một con đường lúc nào cũng ở độ cao $1400$ mét, cứ mỗi khúc quanh lại có một cái ghế. Ông Edmund gọi đó là Con đường có ghế nghỉ.

## Bốn mươi mốt mũi tên khác nhau

Rồi họ làm cái việc mà trụ sở chính đã tránh. Họ tính cho mỗi cọc một mũi tên riêng, $\big(300\,(1-x^2);\ 300\,(1-y^2)\big)$:

| Cọc | Độ cao (m) | Mũi tên | Độ dài | Chỉ về phía |
|---|---:|---|---:|---|
| (0; 0) | 1200 | (300; 300) | 424 | đông bắc |
| (1; 0) | 1400 | (0; 300) | 300 | bắc |
| (0; 1) | 1400 | (300; 0) | 300 | đông |
| (1,5; 1,5) | 1425 | (−375; −375) | 530 | tây nam |
| (1,5; 0,5) | 1450 | (−375; 225) | 437 | giữa tây và tây bắc |
| (1; 1) | 1600 | (0; 0) | 0 | không đâu cả |

Trong $41$ cọc, mũi tên in sẵn chỉ đúng ở năm cọc: căn nhà gỗ và bốn cọc gần nhất quanh nó. Ở cọc của giáo sư Abel, đáng ra nó phải chỉ về phía ngược hẳn lại.

Hãy nhìn thêm cây cọc $(1{,}5;\ 0{,}5)$. Đỉnh núi nằm đúng ở phía tây bắc của nó, vậy mà mũi tên lại ngả về phía tây nhiều hơn. Mũi tên chỉ nói được lối nào dốc nhất **ở đây**, ngay tại cọc của nó. Ai muốn nhờ nó thì đi vài bước lại phải hỏi lại. Ở góc $(-2;-2)$, mũi tên còn chỉ ra ngoài bản đồ. Góc ấy cao $1600$ mét, bằng đỉnh núi, và bên ngoài mép mặt đất vẫn lên tiếp.

![Hình 5. Các mũi tên đúng, mỗi mũi ở cọc của mình và dài theo độ dốc ở đó. Chúng vuông góc với các đường mức. Có mũi chỉ ra ngoài bản đồ, vì mặt đất bên ngoài mép còn lên nữa. Bốn cọc không có mũi tên: đỉnh, chỗ trũng và hai đèo.](figs/05-vi.svg)

Bốn tấm biển còn để trống: ở đỉnh, ở chỗ trũng và ở hai đèo. Trụ sở chính gửi thư hỏi từ những chỗ ấy thì đi lối nào mới lên dốc. Ông Edmund đóng luôn bức thư vào cây cọc trên đỉnh, và đó là tấm biển.

::: {.verse}
**Người khách và mũi tên**

| Hỏi rằng: "Lên dốc lối nào?"
| "Từ đây thì phía *kia* cao," người rằng.
| Khách mang câu ấy băng băng,
| Một giờ sau xuống ngang bằng đáy khe.
| Chữ *kia* khách nhớ mang về,
| Chữ *đây* quên bẵng bên hè người ta.
:::

## Mũi tên nằm trên bản đồ

Còn thừa một cây sào để treo cờ của hãng. Sào phải dựng ở căn nhà gỗ, vuông góc với mặt đất. Oliver định cho nó ngả theo mũi tên. Nhưng mũi tên nằm bẹp trên bản đồ. Nó có hai con số, còn cây sào giữa trời thì có ba.

Mặt đất ở căn nhà gỗ là tấm ván. Tính bằng kilômét, độ cao của ván phía trên chỗ $(x;y)$ là

$$z=1{,}2+0{,}3\,x+0{,}3\,y$$

Đây chính là **mặt phẳng tiếp xúc** (tiếp diện) của 4.3, lần này là của ngọn núi tại căn nhà gỗ. Trên đó có hai lối đi $(1;0;0{,}3)$ và $(0;1;0{,}3)$. Cây sào phải vuông góc với cả hai. Mũi tên $(-0{,}3;\ -0{,}3;\ 1)$ làm được việc ấy: cả hai tích vô hướng đều là $-0{,}3+0{,}3=0$. Vậy cây sào ngả về tây nam, ra phía ngoài sườn dốc, lệch chừng $23$ độ so với phương thẳng đứng. Một mũi tên vuông góc với mặt phẳng gọi là **vector pháp tuyến** của mặt phẳng ấy. Ở đây, hai số đầu của nó là gradient đổi dấu.

![Hình 6. Tấm ván, cây sào và mũi tên ở căn nhà gỗ. Bên trái là hình trong không gian, bản đồ nằm bên dưới. Đường mảnh chạy ngang bản đồ là hướng của đường mức tại căn nhà gỗ. Bên phải là nhát cắt thẳng đứng từ tây nam sang đông bắc: cây sào vuông góc với tấm ván, còn mũi tên nằm bẹp trên bản đồ.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Hai độ dốc đã trở thành những gì.](figs/07-vi.svg)

Chiều hôm sau, giáo sư Abel lên đến đỉnh. Trên đường đi ông đọc không sót mũi tên nào, và ở cây cọc cuối cùng ông đứng tìm mũi tên rất lâu.

Bạn hãy thử trên bàn bếp. Kê một vật nhỏ dưới một góc cái thớt cho thớt nghiêng đi, rồi đặt lên đó một cây bút chì tròn. Đặt theo phần lớn các hướng thì bút lăn mất. Hãy xoay cho đến khi nó chịu nằm yên. Lúc ấy bút chỉ về phía nào? Lời giải nằm trong xưởng ở 4.7.

## Bí mật toán học

> Cho $f$ có cả hai đạo hàm riêng tại $\mathbf a=(a;b)$. **Gradient** của $f$ tại $\mathbf a$ là
>
> $$\nabla f(\mathbf a)=\left(\frac{\partial f}{\partial x}(\mathbf a);\ \frac{\partial f}{\partial y}(\mathbf a)\right)$$
>
> **Nếu $f$ khả vi tại $\mathbf a$ thì với mọi $\mathbf u$ có độ dài $1$**
>
> $$D_{\mathbf u}f(\mathbf a)=\nabla f(\mathbf a)\cdot\mathbf u$$
>
> Nếu thêm $\nabla f(\mathbf a)\ne\mathbf 0$ thì $-\lVert\nabla f(\mathbf a)\rVert\le D_{\mathbf u}f(\mathbf a)\le\lVert\nabla f(\mathbf a)\rVert$. Giá trị bên phải chỉ đạt được khi $\mathbf u$ cùng hướng với gradient, giá trị bên trái chỉ đạt được khi $\mathbf u$ ngược hướng. Độ dốc bằng $0$ khi và chỉ khi $\mathbf u$ vuông góc với gradient. Vì vậy gradient vuông góc với đường mức đi qua $\mathbf a$.
>
> **Mặt phẳng tiếp xúc** tại $(a;b;f(a;b))$ là
>
> $$z=f(\mathbf a)+\frac{\partial f}{\partial x}(\mathbf a)\,(x-a)+\frac{\partial f}{\partial y}(\mathbf a)\,(y-b)$$
>
> Gọi hai độ dốc là $p$ và $q$ thì $(p;\ q;\ -1)$ là một vector pháp tuyến của mặt phẳng ấy, và $(-p;\ -q;\ 1)$ cũng vậy.

Cách đọc các ký hiệu: $\nabla f$ đọc là "gradient của f" hoặc "nabla f". $\lVert\ \rVert$ là độ dài của mũi tên, dấu chấm là tích vô hướng. Nếu có ba biến hoặc nhiều hơn thì gradient có bấy nhiêu số, và các quy tắc về độ dốc vẫn giữ nguyên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Gradient | Hai độ dốc đóng đinh vào nhau | Mỗi chỗ chỉ cần một tấm biển |
| Độ dốc theo một hướng | Bóng của mũi tên | Tính độ dốc nào cũng chỉ mất một tích vô hướng |
| Lối lên dốc nhất | Bóng dài đúng bằng mũi tên | Biết một lúc cả hướng lẫn độ dốc |
| Vuông góc với đường mức | Cái ghế nghỉ | Đọc bản đồ |
| Mặt phẳng tiếp xúc và vector pháp tuyến | Tấm ván và cây sào | Làm việc với mặt đất trong không gian |

## Thử nghĩ xem

1. Cho $f(x;y)=x^2+2y^2$. Gradient tại $(1;\ 0{,}5)$ là gì? Ở đó đi hướng nào thì lên nhanh nhất, độ dốc bao nhiêu, và mặt phẳng tiếp xúc là gì?
2. Sườn tuyết trong 4.3 có độ cao $xy$. Ở cọc $(2;1)$, lối lên dốc nhất đi về phía nào? Một người trượt tuyết muốn đi ngang qua đó mà không lên cũng không xuống. Người ấy có thể đi theo những hướng nào?
3. Trên bản đồ có chỗ các đường mức nằm sít nhau, có chỗ nằm xa nhau. Mỗi đường cao hơn đường trước $100$ mét. Ở chỗ nào gradient dài hơn?

::: {.answers}
**Lời giải.** 1. Gradient là $(2x;4y)$, tại đó là $(2;2)$. Lên nhanh nhất là về đông bắc, với độ dốc $\sqrt8\approx2{,}83$. Vì $f(1;\ 0{,}5)=1{,}5$ nên mặt phẳng tiếp xúc là $z=1{,}5+2(x-1)+2(y-0{,}5)$. 2. Gradient là $(y;x)$, nên tại cọc là $(1;2)$. Lối dốc nhất cứ đi một phần về đông thì đi hai phần về bắc. Vuông góc với nó là $(2;-1)$ và $(-2;1)$, vì $1\cdot2+2\cdot(-1)=0$. 3. Ở chỗ các đường nằm sít nhau. Cũng lên $100$ mét mà quãng đường ngắn hơn, nên độ dốc theo hướng dốc nhất lớn hơn.
:::

## Ghi chú lịch sử

**Cây đàn lộn ngược.** Ký hiệu $\nabla$ là chữ Delta của Hy Lạp lật ngược. Peter Guthrie Tait dùng nó trong một cuốn sách năm 1867 cho một ý tưởng của William Rowan Hamilton, và ông cần một cái tên để gọi. William Robertson Smith đề nghị gọi là *nabla*, vì ông thấy ký hiệu này giống một cây đàn cổ mang tên ấy. Trong một lá thư năm 1870, James Clerk Maxwell hỏi Tait gọi nó là gì. "Atled chăng?" Đó là "Delta" đọc ngược. Năm 1871 ông lại hỏi có phải Tait vẫn còn gảy cây nabla ấy không. Chẳng phải ai cũng thích cái tên này. Năm 1892, Oliver Heaviside chê nó là "kém hiệu quả đến nực cười". Từ *gradient* để gọi mũi tên có trong một cuốn sách của Heinrich Weber năm 1900, và sau đó mới phổ biến dần.

*Nguồn: J. Miller và nhiều người khác, "Earliest Known Uses of Some of the Words of Mathematics", các mục "nabla" và "gradient", MacTutor, Đại học St Andrews.*
