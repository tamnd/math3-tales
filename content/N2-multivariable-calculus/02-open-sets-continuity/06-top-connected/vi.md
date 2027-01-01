---
title: Có gặp được nhau không?
form: 2
quote: "Ba ngày liền chúng tôi không trông thấy nhau. Từ hôm trông thấy, chúng tôi ít chuyện hẳn đi."
by: "Con cừu phía tây, nói về con cừu phía đông"
---

Cừu chỉ biết một từ, và suốt ba ngày, hai con cừu cứ gọi qua gọi lại mỗi từ ấy. Một con nằm ở phía tây đồng cỏ tròn, tại $(-50;\ 0)$. Con kia nằm ở phía đông, tại $(50;\ 0)$. Các con số ở đây là số bước về phía đông và số bước về phía bắc, tính từ cọc giữa, còn hàng rào cách cọc giữa $100$ bước.

Cứ nghe tiếng bạn, con cừu phía tây lại đứng dậy, nhìn về hướng có tiếng kêu rồi đi thẳng tới. Lần nào nó cũng quay về với bộ lông dính đầy gai. Quanh cọc giữa toàn là cây kế, mọc ra đến khoảng cách $20$ bước, mà không con cừu nào đi xuyên qua được đám ấy.

"Mình có nên bảo nó không bác?" Oliver hỏi.

Bác chăn cừu cho rằng có những điều cừu phải tự tìm ra. Nhưng bác để Alice vẽ một tấm bản đồ, trên đó đám cây kế không thuộc về đồng cỏ. Phần còn lại là một vành cỏ.

![Hình 1. Vành cỏ quanh đám cây kế. Lối thẳng vướng đám cây kế, lối vòng phía bắc thì đi được.](figs/01-vi.svg)

## Đường đi là gì

Alice viết ra một lối đi cho con cừu ở mặt sau tấm bản đồ. Một lối đi cho biết ở mỗi lúc con cừu đang ở đâu. Gọi thời gian là $t=0$ khi nó lên đường và $t=1$ khi nó tới nơi. Khi đó một **đường đi** trong tập hợp $A$ là một hàm liên tục $\gamma$, đọc là gam-ma, cho một chỗ $\gamma(t)$ thuộc $A$ ứng với mỗi lúc $t$ từ $0$ đến $1$. "Liên tục" ở đây nghĩa là con cừu không nhảy cóc ở đâu cả, còn "trong $A$" nghĩa là lúc nào nó cũng đứng trên cỏ. Alice chọn nửa đường tròn bán kính $50$ vòng qua phía bắc:

$$\gamma(t)=(-50\cos\pi t,\ 50\sin\pi t)$$

| Lúc $t$ | Chỗ của con cừu | Độ cao ở đó |
|---:|---|---:|
| 0 | $(-50;\ 0)$ | -3 |
| 1/4 | $(-35{,}4;\ 35{,}4)$ | 0,71 |
| 1/2 | $(0;\ 50)$ | 4 |
| 3/4 | $(35{,}4;\ 35{,}4)$ | 4,95 |
| 1 | $(50;\ 0)$ | 3 |

Lúc nào con cừu cũng cách cọc giữa $50$ bước, mà cây kế không mọc xa đến thế. Các độ cao lấy từ sườn dốc của truyện 2.5, $h=\frac{0{,}6x+0{,}8y}{10}$. Lát nữa ta sẽ cần đến chúng.

Vậy hai con cừu gặp được nhau. Với hai chỗ bất kỳ của vành cỏ cũng thế. Từ chỗ thứ nhất, ta đi thẳng ra xa hoặc thẳng vào gần cho đến khi cách cọc giữa $50$ bước, rồi đi theo đường tròn, rồi đi thẳng đến chỗ thứ hai. Nếu hai chỗ bất kỳ của một tập hợp luôn được nối bằng một đường đi trong tập hợp ấy, ta nói tập hợp **liên thông đường**.

Lối đi thẳng cũng là một đường đi. Từ $a$ đến $b$, nó là

$$\gamma(t)=(1-t)a+tb$$

Lúc $0$ ta ở $a$, lúc $1$ ta ở $b$, còn lúc $\frac12$ ta ở chính giữa. Với hai con cừu, chỗ chính giữa là $(0;\ 0)$, nơi cây kế mọc dày nhất. Một tập hợp chứa trọn lối thẳng giữa hai chỗ bất kỳ của nó gọi là tập **lồi**. Đồng cỏ tròn, nếu không có cây kế, là tập lồi. Nếu $a$ và $b$ cách cọc giữa nhiều nhất $100$ bước thì theo bất đẳng thức tam giác

$$\lVert(1-t)a+tb\rVert\le(1-t)\cdot100+t\cdot100=100$$

Tập lồi nào cũng liên thông đường, vì lối thẳng là một đường đi. Vành cỏ cho thấy chiều ngược lại không đúng: nó liên thông đường nhưng không lồi.

## Độ cao dọc đường

Chiều hôm ấy, cuối cùng hai con cừu cũng đứng cạnh nhau. Chúng nhìn nhau một lúc, rồi con nào về chỗ cỏ của con nấy.

Oliver đã cầm gậy đo đi theo sau con cừu phía tây. Nó khởi hành ở độ cao $-3$ và tới nơi ở độ cao $3$. "Dọc đường có chỗ nào độ cao bằng $0$ không nhỉ?" cậu hỏi. Lúc đi, cậu chẳng để ý thấy chỗ nào.

Nhất định phải có. Độ cao ở lúc $t$ là $h(\gamma(t))$. Đây là hàm số một biến, biến là thời gian, và hàm này liên tục, vì là hàm hợp của hai hàm liên tục. Theo tập N1, một hàm số liên tục trên một đoạn thì nhận mọi giá trị nằm giữa hai giá trị bất kỳ của nó. Đó là **định lý giá trị trung gian**. Vậy có lúc độ cao bằng $0$, có lúc bằng $1$, có lúc bằng $-\frac12$. Trên nửa đường tròn, độ cao $0$ nằm ở $(-40;\ 30)$, vì $0{,}6\cdot(-40)+0{,}8\cdot30=-24+24=0$.

Giả sử con cừu vòng qua phía nam thì nó gặp độ cao $0$ ở $(40;\ -30)$. Một lối đi có một trăm vòng lượn cũng sẽ gặp. Thế nên ta không cần biết lối đi. Trong một tập liên thông đường, hàm số liên tục đã nhận hai giá trị thì nhận cả mọi giá trị nằm giữa chúng.

![Hình 2. Hai lối đi trên bản đồ và độ cao của chúng theo thời gian. Cả hai bắt đầu ở -3 và kết thúc ở 3, nên cả hai đều cắt đường độ cao 0.](figs/02-vi.svg)

## Con dê trên sống núi

Phía sau đồng cỏ có một lối mòn chạy dọc sống núi, hẹp đến nỗi chỉ có hai hướng để đi. Một buổi sáng, con dê nằm ngay ra đó. Con cừu nào đứng bên trái con dê thì cứ ở bên trái, con nào đứng bên phải thì cứ ở bên phải, cho đến chiều, khi con dê thấy đói.

Còn khi con dê nằm giữa đồng cỏ thì chẳng ai để ý. Ai đi qua cũng chỉ cần bước tránh sang một bên.

![Hình 3. Trên một đường thẳng, chỉ cần thiếu một chỗ, ở đây là chỗ con dê nằm, là tất cả bị chia đôi. Đàn cừu chỉ tới được chỗ các mũi tên. Trong mặt phẳng, cừu đi vòng qua chỗ ấy.](figs/03-vi.svg)

Đường thẳng $\mathbb R$ bỏ đi số $0$ không liên thông đường. Theo định lý vừa rồi, một đường đi từ $-1$ đến $1$ buộc phải nhận giá trị $0$. Nhưng với $n\ge2$, không gian $\mathbb R^n$ bỏ đi một chỗ thì liên thông đường: nếu lối thẳng chạy qua chỗ bị bỏ, ta đi tránh qua một chỗ thứ ba nằm lệch sang bên.

::: {.verse}
**Hai con cừu**

| Cừu tây gọi một tiếng,
| Cừu đông đáp một câu.
| Ba ngày kêu khản cổ
| Chẳng biết bạn nơi đâu.
|
| Vòng qua miền gai góc
| Đến được trước mặt nhau,
| Hai bên nhìn một lúc,
| Rồi ngượng ngập cúi đầu.
|
| "Nghe xa thì tha thiết,"
| Cừu tây bảo cừu đông,
| "Gần, hóa ra cũng chỉ
| Là một con đầy lông."
:::

## Con suối

Đêm hôm sau trời mưa. Con suối chảy qua đồng cỏ, từ hàng rào phía bắc đến hàng rào phía nam, ngày thường nhỏ đến mức cừu lội qua không ướt đầu gối. Sáng ra, mọi chỗ có $\lvert x\rvert<10$ đều nằm dưới nước, trong đó có một phần đám cây kế và cả cọc giữa. Con cừu phía tây lại be một tiếng, con cừu phía đông lại be đáp.

Bây giờ chúng có gặp được nhau không? Oliver đi tìm lối dọc hàng rào phía bắc, rồi dọc hàng rào phía nam, và không thấy lối nào. Nhưng biết đâu cậu bỏ sót một lối. Alice chứng minh được là không có lối nào, chỉ bằng một hàm số. Lấy $f(x,y)=x$, số bước về phía đông. Ở chỗ con cừu phía tây $f=-50$, ở chỗ con cừu phía đông $f=50$. Trên mọi đường đi từ con này đến con kia, $f$ buộc phải nhận giá trị $0$. Nhưng nơi $x=0$ là nước. Vậy không có đường đi nào cả.

![Hình 4. Đồng cỏ sau cơn mưa. Đường đi nào từ tây sang đông cũng phải cắt đường x = 0, mà đường ấy nằm dưới nước.](figs/04-vi.svg)

Muốn chứng tỏ một tập hợp liên thông đường, ta chỉ ra các lối đi. Muốn chứng tỏ nó không liên thông đường, ta tìm một hàm số liên tục bỏ sót một giá trị.

| Tập hợp | Lối thẳng có luôn đi được không? | Có luôn có lối nào đó không? |
|---|---|---|
| Đồng cỏ tròn | Có, vì là tập lồi | Có |
| Vành cỏ quanh đám cây kế | Không | Có |
| Mặt phẳng bỏ đi một chỗ | Không | Có |
| Đường thẳng bỏ đi một chỗ | Không | Không |
| Đồng cỏ sau cơn mưa | Không | Không |

## Cừu đội mũ

Để che mưa cho cừu, bác chăn cừu có sẵn một chồng mũ. Trước khi phát mũ, bác ghi cho mỗi chỗ trên cỏ một con số, $1$ hoặc $0$. Con cừu nào đứng ở chỗ ghi số $1$ thì được một cái mũ, con nào đứng ở chỗ ghi số $0$ thì để đầu trần. Bác muốn ghi sao cũng được, chỉ giữ một quy tắc: quanh mỗi chỗ phải có một vòng tròn nhỏ mà trong đó cả mảng cỏ mang cùng một số.

Theo quy tắc ấy, hàm số nhận các giá trị $0$ và $1$ này liên tục, vì ở gần mỗi chỗ nó không hề thay đổi. Trên một đồng cỏ liên thông đường, nó bằng $1$ ở khắp nơi hoặc bằng $0$ ở khắp nơi. Nếu có cả hai số thì trên một đường đi nối hai chỗ ấy phải gặp giá trị $\frac12$, mà bác không bao giờ ghi số này.

Sau cơn mưa, bác có thể ghi số $1$ cho cả phía tây và số $0$ cho cả phía đông. Quanh mỗi chỗ trên cỏ có một vòng tròn nhỏ nằm trọn bên này suối hoặc bên kia suối, nên quy tắc vẫn được giữ.

![Hình 5. Các con số ghi trên cỏ sau cơn mưa, và những chiếc mũ phát theo số. Trong mỗi vòng tròn nhỏ, các số đều giống nhau, vậy mà hai bên suối vẫn khác nhau.](figs/05-vi.svg)

Một tập hợp gọi là **liên thông** nếu mọi hàm số liên tục trên đó chỉ nhận các giá trị $0$ và $1$ đều là hàm hằng. Vậy tập liên thông đường nào cũng liên thông, còn đồng cỏ sau cơn mưa thì không.

Với các tập mở, chiều ngược lại cũng đúng: tập mở nào liên thông thì liên thông đường. Để thấy điều đó, ta chọn một chỗ $a$ trong tập hợp. Chỗ nào có đường đi từ $a$ đến được thì ghi số $1$, mọi chỗ còn lại ghi số $0$. Bây giờ ta kiểm tra quy tắc của bác chăn cừu.

- Lấy một chỗ ghi số $1$. Theo truyện 2.1, có một hình tròn nhỏ quanh chỗ ấy nằm trong tập hợp. Từ chỗ ấy đi thẳng được đến mọi chỗ khác trong hình tròn, nên tất cả đều ghi số $1$.
- Lấy một chỗ ghi số $0$, và cũng lấy một hình tròn như thế quanh nó. Nếu có đường đi đến được một chỗ nào đó trong hình tròn thì từ đấy đi thẳng tiếp được vào tâm, và tâm phải ghi số $1$. Vậy cả hình tròn ghi số $0$.

Quy tắc được giữ. Vì tập hợp liên thông, mọi số đều giống nhau, mà chính $a$ ghi số $1$. Vậy chỗ nào cũng đến được.

Với tập không mở, điều này có thể sai. Hãy lấy đường cong $y=\sin\frac1x$ với $x>0$, kèm thêm cây cọc ở $(0;\ 0)$. Càng gần cọc, đường cong càng lên tới $1$ rồi xuống tới $-1$ nhiều lần, không bao giờ dứt. Riêng đường cong thì liên thông đường, nên mọi chỗ trên đó ghi cùng một số. Vòng tròn nào quanh cọc cũng chứa những chỗ của đường cong, nên cây cọc cũng mang số ấy, và cả tập hợp liên thông. Nhưng không có đường đi nào theo đường cong đến được cọc. Ngay trước khi tới nơi, độ cao của đường đi phải ở sát $0$, vậy mà đường cong cứ đưa nó lên $1$ rồi xuống $-1$ hết lần này đến lần khác.

![Hình 6. Đường cong kèm thêm cây cọc là một tập liên thông, nhưng trên đó không có đường đi nào dẫn đến cọc.](figs/06-vi.svg)

![Hình 7. Đồng cỏ tròn, vành cỏ, đồng cỏ sau cơn mưa: lồi, chỉ liên thông đường, không lồi cũng không liên thông đường.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Cần hỏi gì về hai con cừu, và lấy gì để trả lời.](figs/08-vi.svg)

Đến chiều thì nước đã rút. Hai con cừu vẫn nằm yên tại chỗ. Chúng gọi nhau qua đám cây kế, mỗi con ở phía của mình, và bác chăn cừu bảo chúng thích như vậy.

Ngày mai là ngày cuối cùng trên núi. Alice và Oliver giờ đã biết đồng cỏ qua những sợi dây, tiếng chuông, nếp gấp và bước chân, mà chưa một lần nhìn thấy nó. Khi sương tan, những điều ấy sẽ còn lại gì?

## Bí mật toán học

> **Đường đi:** một đường đi trong $A\subseteq\mathbb R^n$ là một ánh xạ liên tục $\gamma:[0,1]\to A$. Nó nối $\gamma(0)$ với $\gamma(1)$.
>
> **Liên thông đường:** hai điểm bất kỳ của $A$ được nối bằng một đường đi trong $A$.
>
> **Lồi:** với mọi $a$ và $b$ trong $A$ và $0\le t\le1$, điểm $(1-t)a+tb$ thuộc $A$. Tập lồi thì liên thông đường, chiều ngược lại không phải lúc nào cũng đúng.
>
> **Giá trị trung gian:** nếu $A$ liên thông đường, $f:A\to\mathbb R$ liên tục và $c$ nằm giữa $f(a)$ và $f(b)$ thì $f(x)=c$ với một $x$ nào đó trong $A$.
>
> **Liên thông:** mọi hàm số liên tục từ $A$ vào $\{0,1\}$ đều là hàm hằng. Tập liên thông đường thì liên thông. Với các tập mở trong $\mathbb R^n$, hai từ này có cùng nghĩa.

Cách đọc các ký hiệu: $[0,1]$ là tập hợp mọi lúc từ $0$ đến $1$, kể cả hai đầu. Mũi tên trong $\gamma:[0,1]\to A$ nói rằng mỗi lúc ứng với một điểm của $A$. Dấu ngoặc $\{0,1\}$ chỉ chứa hai số $0$ và $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường đi | Con cừu vòng qua đám cây kế | Nói chính xác một lối đi là gì |
| Liên thông đường, lồi | Vành cỏ, cả đồng cỏ tròn | Biết có lối đi không, và lối thẳng có được không |
| Giá trị trung gian | Độ cao 0 trên mọi lối đi | Tìm ra một giá trị mà không cần biết lối đi |
| Giá trị bị bỏ sót | Con suối ở $x=0$ | Chứng minh rằng không có lối nào |
| Những chiếc mũ | Phía tây là 1, phía đông là 0 | Chứng tỏ một tập hợp tách thành nhiều mảnh |

## Thử nghĩ xem

1. Hai con đường $x=0$ và $y=0$ cắt nhau ở cọc giữa. Gộp lại, chúng là tập hợp $xy=0$. Tập hợp này có liên thông đường không? Có lồi không?
2. Tập hợp mọi chỗ có $xy=1$ là một đường cong hai nhánh. Hãy chứng tỏ nó không liên thông đường.
3. Ở cây cọc của con dê nhiệt độ là $7$ độ, ở cây cọc đối diện qua tâm là $4$ độ. Dọc theo hàng rào, nhiệt độ thay đổi liên tục. Hãy chứng tỏ có hai cây cọc đối diện nhau mà nhiệt độ bằng nhau.

::: {.answers}
**Lời giải.** 1. Tập hợp này liên thông đường: từ chỗ nào cũng đi được đến cọc giữa, rồi từ đó đến mọi chỗ khác. Nó không lồi: chính giữa $(1;\ 0)$ và $(0;\ 1)$ là $(1/2;\ 1/2)$, mà ở đó $xy=\frac14$. 2. Hàm số $f(x,y)=x$ nhận giá trị $1$ tại $(1;\ 1)$ và $-1$ tại $(-1;\ -1)$. Nó không bao giờ nhận giá trị $0$, vì $0\cdot y$ không bằng $1$. 3. Với mỗi chỗ trên hàng rào, gọi $g$ là nhiệt độ ở đó trừ đi nhiệt độ ở chỗ đối diện. Ở cây cọc của con dê $g=3$, ở phía đối diện $g=-3$. Hàng rào là một đường tròn nên liên thông đường, và $g$ liên tục. Vậy $g=0$ ở một chỗ nào đó.
:::

## Ghi chú lịch sử

**Từng chữ số một.** Năm 1594, Simon Stevin in một tập sách mỏng sáu trang về cách giải phương trình bằng phép thử. Một ví dụ của ông là $x^3=300x+33\,915\,024$. Với $x=100$ thì vế trái nhỏ hơn vế phải, với $x=1000$ thì vế trái lớn hơn. Ông thử tiếp $200$, $300$, $400$ và thấy chỗ đổi chiều nằm giữa $300$ và $400$. Rồi ông thử đến hàng chục, hàng đơn vị, và tìm ra $324$. Hai vế liên tục thì phải bằng nhau ở đâu đó giữa "nhỏ hơn" và "lớn hơn": đó là định lý giá trị trung gian. Bản in cuối cùng còn được biết đến đã cháy cùng thư viện Louvain năm 1914, nhưng trước đó nội dung đã được in lại trong một ấn bản các tác phẩm của ông.

*Nguồn: D. J. Struik (chủ biên), "The Principal Works of Simon Stevin", tập II, Amsterdam 1958, tr. 475-476.*

**Một ngôi làng ba mươi mảnh.** Ở Baarle, biên giới giữa Bỉ và Hà Lan không phải là một đường có hai phía. Hai mươi hai mảnh đất của Bỉ nằm ở đó như những hòn đảo trên cạn, và có cả tám mảnh của Hà Lan nữa. Có chỗ biên giới còn chạy xuyên qua nhà. Vì vậy không thể đi từ mảnh nào của Bỉ cũng đến được mọi mảnh khác mà không ra khỏi nước Bỉ. Tập hợp ấy không liên thông đường, và người dân ở đó bước qua biên của nó mỗi khi đi mua bánh mì.

*Nguồn: "The Bizarre Borders of Baarle", Dutch Genealogy.*
